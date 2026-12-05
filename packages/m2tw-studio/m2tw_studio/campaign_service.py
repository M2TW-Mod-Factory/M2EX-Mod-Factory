"""Pure Python atomic service functions for Campaign/Faction browsing & One-Click Mod Assembly."""

from __future__ import annotations

import gzip
import io
import json
import shutil
import sqlite3
import tempfile
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, db_path
from m2tw_indexer.parsers.campaign_data import (
    parse_descr_regions_text,
    parse_descr_sm_resources_text,
    parse_descr_strat_text,
)
from m2tw_linter.limits_audit import audit_mod_limits
from orchestrator.mod_exporter import compile_mod_from_spec_json, export_vanilla_spec_json


def _open_db(cfg: FactoryConfig) -> sqlite3.Connection | None:
    """Open `factory.db` in read-only mode if it exists on disk."""
    if not db_path(cfg).is_file():
        return None
    try:
        return connect(config=cfg, readonly=True)
    except Exception:
        return None


def _read_blob_text(cfg: FactoryConfig, sha256: str, vault: str) -> str | None:
    """Read and decode a CAS blob from ``cfg``'s data or media vault."""
    root = cfg.data_objects_dir if vault == "data" else cfg.media_objects_dir
    p = object_path(root, sha256)
    if not p.is_file():
        p = p.with_suffix(".gz")
    if not p.is_file():
        return None
    raw = p.read_bytes()
    if p.suffix == ".gz":
        try:
            raw = gzip.decompress(raw)
        except Exception:
            pass
    return raw.decode("utf-8", errors="replace")


def _fallback_parse_from_files(
    conn: sqlite3.Connection,
    cfg: FactoryConfig,
    kind: str,
    mod_id: str,
) -> list[dict[str, Any]]:
    """Fallback parser when ``region``, ``resource``, or ``strat`` are not yet materialized in ``config_records``."""
    patterns = {
        "region": ("%descr_regions.txt",),
        "resource": ("%descr_sm_resources.txt",),
        "strat": ("%descr_strat.txt",),
    }
    pats = patterns.get(kind)
    if not pats:
        return []

    sql = (
        "SELECT f.mod_id, COALESCE(m.name, '') AS mod_name, f.rel_path, f.sha256, b.vault "
        "FROM files f "
        "JOIN blobs b ON f.sha256 = b.sha256 "
        "LEFT JOIN mods m ON f.mod_id = m.mod_id "
        "WHERE LOWER(f.rel_path) LIKE ?"
    )
    params: list[Any] = [pats[0]]
    if mod_id:
        sql += " AND f.mod_id = ?"
        params.append(mod_id)
    sql += " ORDER BY f.mod_id, f.rel_path"

    items: list[dict[str, Any]] = []
    for row in conn.execute(sql, params).fetchall():
        txt = _read_blob_text(cfg, row["sha256"], row["vault"])
        if not txt:
            continue
        r_mod_id = row["mod_id"]
        r_mod_name = row["mod_name"]
        r_sha = row["sha256"]

        if kind == "region":
            parsed = parse_descr_regions_text(txt)
            for rkey in parsed.get("regions_order") or []:
                doc = (parsed.get("regions") or {}).get(rkey) or {}
                items.append(
                    {
                        "record_key": rkey,
                        "record_sha256": r_sha,
                        "mod_id": r_mod_id,
                        "mod_name": r_mod_name,
                        "doc": doc,
                    }
                )
        elif kind == "resource":
            parsed = parse_descr_sm_resources_text(txt)
            for rkey in parsed.get("resources_order") or []:
                doc = (parsed.get("resources") or {}).get(rkey) or {}
                items.append(
                    {
                        "record_key": rkey,
                        "record_sha256": r_sha,
                        "mod_id": r_mod_id,
                        "mod_name": r_mod_name,
                        "doc": doc,
                    }
                )
        elif kind == "strat":
            parsed = parse_descr_strat_text(txt)
            campaign_name = str(parsed.get("campaign") or Path(row["rel_path"]).parent.name).lower()
            items.append(
                {
                    "record_key": campaign_name,
                    "record_sha256": r_sha,
                    "mod_id": r_mod_id,
                    "mod_name": r_mod_name,
                    "doc": parsed,
                }
            )
    return items


def _query_campaign_kind(
    cfg: FactoryConfig,
    kind: str,
    *,
    mod_id: str = "",
    q: str = "",
    limit: int = 100,
    offset: int = 0,
    extra_filter: Any = None,
) -> dict[str, Any]:
    """Query ``config_records`` for a campaign ``kind`` with optional fallback parsing and filtering."""
    conn = _open_db(cfg)
    if conn is None:
        return {"kind": kind, "total": 0, "limit": limit, "offset": offset, "items": []}

    try:
        if mod_id:
            rows = conn.execute(
                """
                SELECT c.record_sha256, c.record_key, c.doc_json,
                       r.mod_id AS mod_id, COALESCE(m.name, '') AS mod_name
                FROM mod_record_refs r
                JOIN config_records c ON r.record_sha256 = c.record_sha256
                LEFT JOIN mods m ON r.mod_id = m.mod_id
                WHERE c.kind = ? AND r.mod_id = ?
                ORDER BY c.record_key
                """,
                (kind, mod_id),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT c.record_sha256, c.record_key, c.doc_json,
                       COALESCE(MIN(r.mod_id), '') AS mod_id,
                       COALESCE(MIN(m.name), '') AS mod_name
                FROM config_records c
                LEFT JOIN mod_record_refs r ON r.record_sha256 = c.record_sha256
                LEFT JOIN mods m ON r.mod_id = m.mod_id
                WHERE c.kind = ?
                GROUP BY c.record_sha256, c.record_key, c.doc_json
                ORDER BY c.record_key
                """,
                (kind,),
            ).fetchall()

        items: list[dict[str, Any]] = []
        for row in rows:
            doc = json.loads(row["doc_json"])
            items.append(
                {
                    "record_key": row["record_key"],
                    "record_sha256": row["record_sha256"],
                    "mod_id": row["mod_id"],
                    "mod_name": row["mod_name"],
                    "doc": doc,
                }
            )

        if not items and kind in ("region", "resource", "strat"):
            items = _fallback_parse_from_files(conn, cfg, kind, mod_id)
    finally:
        conn.close()

    q_low = q.strip().lower()
    filtered: list[dict[str, Any]] = []
    for item in items:
        if extra_filter and not extra_filter(item["doc"]):
            continue
        if q_low:
            haystack = f"{item['record_key']} {json.dumps(item['doc'], ensure_ascii=False)}".lower()
            if q_low not in haystack:
                continue
        filtered.append(item)

    total = len(filtered)
    sliced = filtered[offset : offset + limit]
    return {
        "kind": kind,
        "total": total,
        "limit": limit,
        "offset": offset,
        "items": sliced,
    }


def list_factions(
    cfg: FactoryConfig,
    *,
    mod_id: str = "",
    q: str = "",
    culture: str = "",
    religion: str = "",
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    """Query indexed ``faction`` records with optional culture, religion, and text filters."""
    c_low = culture.strip().lower()
    r_low = religion.strip().lower()

    def _pred(doc: dict[str, Any]) -> bool:
        if c_low and str(doc.get("culture") or "").strip().lower() != c_low:
            return False
        if r_low and str(doc.get("religion") or "").strip().lower() != r_low:
            return False
        return True

    return _query_campaign_kind(
        cfg,
        "faction",
        mod_id=mod_id,
        q=q,
        limit=limit,
        offset=offset,
        extra_filter=_pred if (c_low or r_low) else None,
    )


def list_cultures(
    cfg: FactoryConfig,
    *,
    mod_id: str = "",
    q: str = "",
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    """Query indexed ``culture`` records."""
    return _query_campaign_kind(cfg, "culture", mod_id=mod_id, q=q, limit=limit, offset=offset)


def list_beliefs(
    cfg: FactoryConfig,
    *,
    mod_id: str = "",
    q: str = "",
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    """Query indexed ``belief`` records."""
    return _query_campaign_kind(cfg, "belief", mod_id=mod_id, q=q, limit=limit, offset=offset)


def list_regions(
    cfg: FactoryConfig,
    *,
    mod_id: str = "",
    q: str = "",
    faction: str = "",
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    """Query ``region`` records (from ``config_records`` or parsed ``descr_regions.txt``)."""
    f_low = faction.strip().lower()

    def _pred(doc: dict[str, Any]) -> bool:
        return not f_low or str(doc.get("faction") or "").strip().lower() == f_low

    return _query_campaign_kind(
        cfg,
        "region",
        mod_id=mod_id,
        q=q,
        limit=limit,
        offset=offset,
        extra_filter=_pred if f_low else None,
    )


def list_resources(
    cfg: FactoryConfig,
    *,
    mod_id: str = "",
    q: str = "",
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    """Query ``resource`` records (from ``config_records`` or parsed ``descr_sm_resources.txt``)."""
    return _query_campaign_kind(cfg, "resource", mod_id=mod_id, q=q, limit=limit, offset=offset)


def list_strats(
    cfg: FactoryConfig,
    *,
    mod_id: str = "",
    q: str = "",
    limit: int = 100,
    offset: int = 0,
) -> dict[str, Any]:
    """Query ``strat`` campaign records (from ``config_records`` or parsed ``descr_strat.txt``)."""
    return _query_campaign_kind(cfg, "strat", mod_id=mod_id, q=q, limit=limit, offset=offset)


def get_campaign_overview(cfg: FactoryConfig, *, mod_id: str = "") -> dict[str, Any]:
    """Return summary counts across all campaign data kinds and available mods."""
    mods: list[dict[str, str]] = []
    conn = _open_db(cfg)
    if conn is not None:
        try:
            for row in conn.execute("SELECT mod_id, name, version FROM mods ORDER BY mod_id").fetchall():
                mods.append(
                    {
                        "mod_id": row["mod_id"],
                        "name": row["name"] or row["mod_id"],
                        "version": row["version"] or "",
                    }
                )
        finally:
            conn.close()

    counts = {
        "factions": list_factions(cfg, mod_id=mod_id, limit=1)["total"],
        "cultures": list_cultures(cfg, mod_id=mod_id, limit=1)["total"],
        "beliefs": list_beliefs(cfg, mod_id=mod_id, limit=1)["total"],
        "regions": list_regions(cfg, mod_id=mod_id, limit=1)["total"],
        "resources": list_resources(cfg, mod_id=mod_id, limit=1)["total"],
        "strats": list_strats(cfg, mod_id=mod_id, limit=1)["total"],
    }
    return {"mod_id": mod_id, "mods": mods, "counts": counts}


def build_mod_spec_from_db(
    cfg: FactoryConfig,
    mod_id: str = "vanilla@m2tw",
    *,
    extra_spec: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Build a declarative ``m2ex.mod_spec.v1`` dict enriched with campaign counts from ``factory.db``."""
    spec: dict[str, Any]
    if db_path(cfg).is_file():
        spec = export_vanilla_spec_json(cfg, mod_id=mod_id)
    else:
        spec = {
            "schema_version": "m2ex.mod_spec.v1",
            "mod_id": mod_id,
            "edu": {"units": []},
            "edb": {"buildings": {}, "recruitment_links": []},
            "modeldb": {"models": {}},
            "mount": {"mounts": {}},
            "scripts": [],
        }

    overview = get_campaign_overview(cfg, mod_id=mod_id)["counts"]
    spec["factions"] = overview["factions"]
    spec["cultures"] = overview["cultures"]
    spec["religions"] = overview["beliefs"]
    spec["regions"] = overview["regions"]
    spec["edu_unit_types"] = len((spec.get("edu") or {}).get("units") or [])
    spec["edb_building_trees"] = len((spec.get("edb") or {}).get("buildings") or {})
    if extra_spec:
        spec.update(extra_spec)
    return spec


def audit_runtime_spec(
    mod_spec: dict[str, Any] | Path | str,
    *,
    target_runtime: str = "m2ex",
    m2ex_version: str = "1.5.3.0",
) -> dict[str, Any]:
    """Run ``audit_mod_limits`` against ``vanilla`` or ``m2ex`` and return serialized report."""
    report = audit_mod_limits(mod_spec, target_runtime=target_runtime, m2ex_version=m2ex_version)
    return report.to_dict()


def audit_and_assemble_mod(
    cfg: FactoryConfig,
    mod_spec: dict[str, Any] | Path | str,
    out_dir: str | Path,
    target_runtime: str = "m2ex",
    m2ex_version: str = "1.5.3.0",
    *,
    fail_on_error: bool = True,
) -> dict[str, Any]:
    """Atomically audit ``mod_spec`` for ``target_runtime`` and compile to ``out_dir`` via ``mod_exporter``."""
    report = audit_mod_limits(mod_spec, target_runtime=target_runtime, m2ex_version=m2ex_version)
    audit_dict = report.to_dict()
    out_path = Path(out_dir)

    if fail_on_error and not report.is_valid:
        return {
            "status": "blocked",
            "assembled": False,
            "target_runtime": target_runtime,
            "m2ex_version": m2ex_version,
            "out_dir": str(out_path),
            "audit": audit_dict,
            "export": None,
        }

    if isinstance(mod_spec, (Path, str)):
        raise ValueError("One-click assembly requires a mod_spec dict; directory paths can only be audited.")

    # Stage compilation in a temporary directory so any failure leaves out_dir untouched.
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="m2ex_stage_", dir=str(out_path.parent)) as tmp_dir:
        stage_path = Path(tmp_dir)
        export_res = compile_mod_from_spec_json(
            cfg,
            mod_spec,
            stage_path,
            target_runtime=target_runtime,
            m2ex_version=m2ex_version,
        )
        out_path.mkdir(parents=True, exist_ok=True)
        final_files: list[str] = []
        for written in export_res.get("files_written") or []:
            src_file = Path(written)
            rel = src_file.relative_to(stage_path)
            dest_file = out_path / rel
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, dest_file)
            final_files.append(str(dest_file))
        export_res["files_written"] = final_files

    return {
        "status": "ok",
        "assembled": True,
        "target_runtime": target_runtime,
        "m2ex_version": m2ex_version,
        "out_dir": str(out_path),
        "audit": audit_dict,
        "export": export_res,
    }


_DEFAULT_CULTURE_BUILDINGS: dict[str, list[str]] = {
    "northern_european": ["barracks", "archery_range", "stables"],
    "southern_european": ["city_barracks", "guild_hall", "crossbow_range"],
    "eastern_european": ["wooden_palisade", "boyar_stables"],
    "greek": ["byzantine_barracks", "hippodrome_stables"],
    "middle_eastern": ["camel_stables", "archery_range"],
}

_RESOURCE_BUILDINGS: dict[str, str] = {
    "iron": "blacksmith",
    "timber": "archery_range",
    "gold": "merchants_guild",
    "coal": "armourer",
    "horses": "stables",
    "silk": "silk_weaver",
}

_RELIGION_BUILDINGS: dict[str, str] = {
    "catholic": "church",
    "orthodox": "orthodox_church",
    "islam": "mosque",
    "protestant": "reformed_chapel",
    "pagan": "sacred_grove",
}


def derive_region_effects(region_doc: dict[str, Any]) -> dict[str, Any]:
    """Auto-derive AOR hidden_resources, special buildings, and unit pool hints from region composition."""
    culture = str(region_doc.get("culture") or "northern_european").strip().lower()
    ethnicities = {str(k).strip().lower(): float(v) for k, v in (region_doc.get("ethnicities") or {}).items() if float(v) > 0}
    religions = {str(k).strip().lower(): float(v) for k, v in (region_doc.get("religions") or {}).items() if float(v) > 0}
    resources = [str(r).strip().lower() for r in (region_doc.get("resources") or []) if str(r).strip()]

    hidden_resources: list[str] = [f"aor_{eth}" for eth, pct in ethnicities.items() if pct >= 10.0]
    buildings: list[str] = list(_DEFAULT_CULTURE_BUILDINGS.get(culture, ["barracks"]))
    for res in resources:
        b = _RESOURCE_BUILDINGS.get(res)
        if b and b not in buildings:
            buildings.append(b)
    if religions:
        dom_rel = max(religions.items(), key=lambda kv: kv[1])[0]
        rb = _RELIGION_BUILDINGS.get(dom_rel)
        if rb and rb not in buildings:
            buildings.append(rb)

    recommended_units: list[str] = []
    for eth in ethnicities:
        if eth == "english" and "timber" in resources:
            recommended_units.append("English Test Longbowmen")
        if eth in ("english", "norman", "french") and "iron" in resources:
            recommended_units.append("English Test Mounted Knight")
    if not recommended_units:
        recommended_units.append("Peasants")

    return {
        "region_key": region_doc.get("region_key") or "",
        "culture": culture,
        "hidden_resources": hidden_resources,
        "recommended_buildings": buildings,
        "recommended_units": recommended_units,
    }


def _normalize_rgb(raw_rgb: Any, fallback_idx: int = 0) -> list[int]:
    """Normalize ``rgb`` from either ``{'r':..,'g':..,'b':..}`` or ``[r, g, b]`` into ``[r, g, b]``."""
    if isinstance(raw_rgb, dict):
        return [
            int(raw_rgb.get("r", 120)),
            int(raw_rgb.get("g", 120)),
            int(raw_rgb.get("b", 120)),
        ]
    if isinstance(raw_rgb, (list, tuple)) and len(raw_rgb) >= 3:
        return [int(raw_rgb[0]), int(raw_rgb[1]), int(raw_rgb[2])]
    return [60 + (fallback_idx * 37) % 160, 80 + (fallback_idx * 53) % 140, 90 + (fallback_idx * 71) % 130]


def parse_map_regions_tga(tga_source: bytes | Path | str, region_docs: list[dict[str, Any]]) -> dict[str, Any]:
    """Parse ``map_regions.tga`` and compute normalized centroids, pixel area, and bounding boxes per region."""
    from PIL import Image

    if isinstance(tga_source, (bytes, bytearray)):
        im = Image.open(io.BytesIO(tga_source)).convert("RGB")
    else:
        im = Image.open(tga_source).convert("RGB")

    width, height = im.size
    rgb_to_key: dict[tuple[int, int, int], str] = {}
    for idx, reg in enumerate(region_docs):
        rk = str(reg.get("region_key") or reg.get("record_key") or "").strip()
        if not rk:
            continue
        doc = reg.get("doc") if isinstance(reg.get("doc"), dict) else reg
        r, g, b = _normalize_rgb(doc.get("rgb"), idx)
        rgb_to_key[(r, g, b)] = rk

    stats: dict[str, list[int]] = {}  # rk -> [count, sum_x, sum_y, min_x, min_y, max_x, max_y]
    pixels = im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()
    for i, px in enumerate(pixels):
        rk = rgb_to_key.get(px)
        if not rk:
            continue
        x = i % width
        y = i // width
        cur = stats.get(rk)
        if cur is None:
            stats[rk] = [1, x, y, x, y, x, y]
        else:
            cur[0] += 1
            cur[1] += x
            cur[2] += y
            if x < cur[3]:
                cur[3] = x
            if y < cur[4]:
                cur[4] = y
            if x > cur[5]:
                cur[5] = x
            if y > cur[6]:
                cur[6] = y

    regions_out: dict[str, dict[str, Any]] = {}
    for rk, (cnt, sx, sy, x0, y0, x1, y1) in stats.items():
        regions_out[rk] = {
            "x": round((sx / cnt) / max(1, width) * 100.0, 2),
            "y": round((sy / cnt) / max(1, height) * 100.0, 2),
            "pixel_count": cnt,
            "bbox": [
                round(x0 / max(1, width) * 100.0, 2),
                round(y0 / max(1, height) * 100.0, 2),
                round((x1 + 1) / max(1, width) * 100.0, 2),
                round((y1 + 1) / max(1, height) * 100.0, 2),
            ],
        }
    return {"width": width, "height": height, "regions": regions_out}


def _find_map_regions_tga(cfg: FactoryConfig, mod_id: str) -> Path | None:
    """Locate ``map_regions.tga`` in the CAS media vault for ``mod_id``."""
    conn = _open_db(cfg)
    if conn is None:
        return None
    try:
        rows = conn.execute(
            "SELECT sha256, rel_path FROM files WHERE mod_id = ? AND lower(rel_path) LIKE '%map_regions.tga'",
            (mod_id,),
        ).fetchall()
    finally:
        conn.close()
    if not rows:
        return None
    rows_sorted = sorted(rows, key=lambda r: (0 if "base/" in str(r["rel_path"]).lower() else 1, len(str(r["rel_path"]))))
    for row in rows_sorted:
        p = object_path(cfg.media_objects_dir, str(row["sha256"]))
        if p.is_file():
            return p
    return None


def render_map_regions_png(cfg: FactoryConfig, *, mod_id: str = "vanilla@m2tw", scale: int = 3) -> bytes | None:
    """Render ``map_regions.tga`` from the CAS vault as a crisp PNG with province borders."""
    from PIL import Image

    tga_path = _find_map_regions_tga(cfg, mod_id)
    if tga_path is None:
        return None
    im = Image.open(tga_path).convert("RGB")
    w, h = im.size
    scale = max(1, min(int(scale), 6))
    up = im.resize((w * scale, h * scale), Image.Resampling.NEAREST)
    src = im.load()
    dst = up.load()
    # Draw crisp 1px dark border along province/coastline boundaries
    for y in range(h):
        for x in range(w):
            c = src[x, y]
            if x + 1 < w and src[x + 1, y] != c:
                bx = (x + 1) * scale - 1
                for sy in range(y * scale, (y + 1) * scale):
                    dst[bx, sy] = (20, 24, 34)
            if y + 1 < h and src[x, y + 1] != c:
                by = (y + 1) * scale - 1
                for sx in range(x * scale, (x + 1) * scale):
                    dst[sx, by] = (20, 24, 34)
    buf = io.BytesIO()
    up.save(buf, format="PNG")
    return buf.getvalue()


def seed_campaign_workspace(cfg: FactoryConfig, *, base_mod_id: str = "vanilla@m2tw") -> dict[str, Any]:
    """Seed a No-Code campaign workspace (`Snapshot 0`) from DB blueprints with deterministic fallback."""
    factions_res = list_factions(cfg, mod_id=base_mod_id, limit=60)
    cultures_res = list_cultures(cfg, mod_id=base_mod_id, limit=30)
    beliefs_res = list_beliefs(cfg, mod_id=base_mod_id, limit=30)
    regions_res = list_regions(cfg, mod_id=base_mod_id, limit=300)
    resources_res = list_resources(cfg, mod_id=base_mod_id, limit=60)

    factions = []
    for it in factions_res.get("items") or []:
        doc = it.get("doc") or {}
        factions.append({
            "faction_key": it["record_key"],
            "culture": doc.get("culture") or "northern_european",
            "religion": doc.get("religion") or "catholic",
            "primary_colour": doc.get("primary_colour") or [180, 40, 40],
        })
    if not factions:
        factions = [
            {"faction_key": "england", "culture": "northern_european", "religion": "catholic", "primary_colour": [190, 35, 35]},
            {"faction_key": "france", "culture": "northern_european", "religion": "catholic", "primary_colour": [45, 95, 190]},
            {"faction_key": "teutonic_order", "culture": "northern_european", "religion": "catholic", "primary_colour": [210, 210, 210]},
        ]

    faction_culture_map = {f["faction_key"]: f.get("culture") or "northern_european" for f in factions}
    raw_items = list(regions_res.get("items") or [])
    tga_meta: dict[str, Any] | None = None
    tga_path = _find_map_regions_tga(cfg, base_mod_id)
    if tga_path is not None and raw_items:
        tga_meta = parse_map_regions_tga(tga_path, raw_items)
    tga_regions = (tga_meta or {}).get("regions") or {}

    regions = []
    for idx, it in enumerate(raw_items):
        doc = it.get("doc") or {}
        rk = it["record_key"]
        owner = str(doc.get("faction") or doc.get("owner") or factions[idx % len(factions)]["faction_key"])
        tga_geo = tga_regions.get(rk) or {}
        reg = {
            "region_key": rk,
            "settlement": doc.get("settlement") or rk,
            "owner": owner,
            "culture": doc.get("culture") or faction_culture_map.get(owner, "northern_european"),
            "ethnicities": doc.get("ethnicities") or {owner: 80.0},
            "religions": doc.get("religions") or {"catholic": 100.0},
            "resources": list(doc.get("resources") or []),
            "rgb": _normalize_rgb(doc.get("rgb"), idx),
            "x": tga_geo.get("x") if tga_geo.get("x") is not None else (doc.get("x") if doc.get("x") is not None else (12 + (idx % 6) * 15)),
            "y": tga_geo.get("y") if tga_geo.get("y") is not None else (doc.get("y") if doc.get("y") is not None else (18 + (idx // 6) * 18)),
            "pixel_count": tga_geo.get("pixel_count", 0),
            "bbox": tga_geo.get("bbox"),
        }
        reg["derived"] = derive_region_effects(reg)
        regions.append(reg)

    if not regions:
        fallback_regs = [
            {"region_key": "London_Province", "owner": "england", "culture": "northern_european", "ethnicities": {"english": 85, "norman": 15}, "religions": {"catholic": 95, "pagan": 5}, "resources": ["iron", "timber"], "rgb": [190, 45, 45], "x": 22, "y": 32},
            {"region_key": "Paris_Province", "owner": "france", "culture": "northern_european", "ethnicities": {"french": 90}, "religions": {"catholic": 100}, "resources": ["timber", "gold"], "rgb": [50, 100, 195], "x": 38, "y": 48},
            {"region_key": "Konigsberg_Province", "owner": "teutonic_order", "culture": "northern_european", "ethnicities": {"german": 60, "baltic": 40}, "religions": {"catholic": 75, "pagan": 25}, "resources": ["iron", "timber"], "rgb": [205, 205, 205], "x": 68, "y": 28},
        ]
        for reg in fallback_regs:
            reg["derived"] = derive_region_effects(reg)
            regions.append(reg)

    cultures = [it["record_key"] for it in (cultures_res.get("items") or [])] or [
        "northern_european", "southern_european", "eastern_european", "greek", "middle_eastern"
    ]
    religions = [it["record_key"] for it in (beliefs_res.get("items") or [])] or [
        "catholic", "orthodox", "islam", "protestant", "pagan"
    ]
    resources = [it["record_key"] for it in (resources_res.get("items") or [])] or [
        "iron", "timber", "gold", "coal", "horses", "silk"
    ]

    return {
        "schema_version": "m2ex.campaign_workspace.v1",
        "base_mod_id": base_mod_id,
        "map_meta": (
            {
                "width": tga_meta["width"],
                "height": tga_meta["height"],
                "matched_regions": len(tga_regions),
                "source": "map_regions.tga",
            }
            if tga_meta
            else None
        ),
        "factions": factions,
        "cultures": cultures,
        "religions": religions,
        "resources": resources,
        "regions": regions,
        "recruitment_links": [
            {"building": "blacksmith", "level": 1, "unit": "English Test Mounted Knight", "faction": "england"},
            {"building": "archery_range", "level": 1, "unit": "English Test Longbowmen", "faction": "england"},
        ],
        "delta_patches": [
            {
                "patch_id": "teutonic_to_prussia",
                "title": "國家轉生：條頓騎士團 → 普魯士",
                "condition": {"type": "turn_gte", "turn": 80, "region": "Konigsberg_Province"},
                "scope": {"target_faction": "teutonic_order"},
                "delta": {
                    "transform_to_faction": "prussia",
                    "new_religion": "protestant",
                    "unlock_buildings": ["musket_range", "military_academy"],
                    "swap_units": ["Prussian Line Infantry", "Prussian Hussar"],
                },
            }
        ],
    }


def _render_descr_regions(regions: list[dict[str, Any]], derived: list[dict[str, Any]]) -> str:
    lines = ["; Generated by M2EX-Mod-Factory Campaign Studio", ""]
    for r, d in zip(regions, derived):
        key = str(r.get("region_key") or "Region")
        settlement = str(r.get("settlement") or key)
        owner = str(r.get("owner") or "slave")
        culture = str(r.get("culture") or "northern_european")
        rel = r.get("religions") or {}
        main_rel = max(rel, key=lambda k: rel[k]) if rel else "catholic"
        rgb = " ".join(str(int(c)) for c in _normalize_rgb(r.get("rgb"), 0))
        res = list(d.get("resources") or []) + list(d.get("hidden_resources") or [])
        lines += [
            key,
            "\tlegion",
            f"\t{settlement}",
            f"\t{owner}",
            f"\t{culture}",
            f"\t{rgb}",
            "\t" + ", ".join(res),
            "\t3",
            "\t3",
            f"\treligions {{ {main_rel} {int(rel.get(main_rel, 100))} }}",
            "",
        ]
    return "\n".join(lines) + "\n"


def _render_descr_strat_patch(regions: list[dict[str, Any]], derived: list[dict[str, Any]]) -> str:
    lines = ["; M2EX descr_strat patch: ownership, settlements, resources", ""]
    for r, d in zip(regions, derived):
        key = str(r.get("region_key") or "Region")
        owner = str(r.get("owner") or "slave")
        lines += [
            f"ownership {owner} {key}",
            "settlement",
            "{",
            "\tlevel village",
            f"\tregion {key}",
            "\tyear_founded 0",
            "\tpopulation 400",
            "\tplan_set default_set",
            f"\tfaction_heritage {owner}",
        ]
        for b in d.get("buildings") or []:
            lines += ["\tbuilding", "\t{", f"\t\ttype {b} {b}_1", "\t}"]
        lines += ["}", ""]
        x, y = int(r.get("x") or 0), int(r.get("y") or 0)
        for res in list(r.get("resources") or []) + list(d.get("hidden_resources") or []):
            lines.append(f"resource\t{res},\t1,\t{x},\t{y}")
        lines.append("")
    return "\n".join(lines) + "\n"


def compile_snapshot_workspace(workspace: dict[str, Any], out_dir: str | Path | None = None) -> dict[str, Any]:
    """Compile Snapshot 0 + Scoped Incremental Delta Patches into mod_spec preview & M2EX .nut hot-swap script."""
    regions = list(workspace.get("regions") or [])
    factions = list(workspace.get("factions") or [])
    links = list(workspace.get("recruitment_links") or [])
    deltas = list(workspace.get("delta_patches") or [])

    derived_regions = []
    for r in regions:
        eff = derive_region_effects(r)
        derived_regions.append({
            "region_key": r.get("region_key"),
            "owner": r.get("owner"),
            "culture": r.get("culture"),
            "resources": r.get("resources") or [],
            "religions": r.get("religions") or {},
            "hidden_resources": eff["hidden_resources"],
            "buildings": eff["recommended_buildings"],
        })

    nut_lines = [
        "// M2EX Scoped Incremental Snapshot & Faction Rebirth Runtime",
        "// Generated by M2EX-Mod-Factory Campaign Studio (UTF-8 without BOM)",
        'if (!("m2ex_snapshot_deltas" in getroottable())) {',
        "    ::m2ex_snapshot_deltas <- {};",
        "}",
        "",
    ]
    for p in deltas:
        pid = str(p.get("patch_id") or "patch").replace('"', "")
        cond = p.get("condition") or {}
        scope = p.get("scope") or {}
        delta = p.get("delta") or {}
        nut_lines.extend([
            f'::m2ex_snapshot_deltas["{pid}"] <- {{',
            f'    applied = false,',
            f'    condition_type = "{cond.get("type", "turn_gte")}",',
            f'    turn = {int(cond.get("turn") or 1)},',
            f'    region = "{cond.get("region", "")}",',
            f'    target_faction = "{scope.get("target_faction", "")}",',
            f'    transform_to_faction = "{delta.get("transform_to_faction", "")}",',
            f'    new_religion = "{delta.get("new_religion", "")}",',
            f'    unlock_buildings = {json.dumps(delta.get("unlock_buildings") or [])},',
            f'    swap_units = {json.dumps(delta.get("swap_units") or [])}',
            "};",
            "",
        ])
    nut_lines.extend([
        "function step_campaign_snapshot_deltas(turn_num) {",
        "    foreach (pid, patch in ::m2ex_snapshot_deltas) {",
        "        if (patch.applied) continue;",
        '        if (patch.condition_type == "turn_gte" && turn_num >= patch.turn) {',
        "            patch.applied = true;",
        '            print("[M2EX-Delta] Applied scoped patch: " + pid + "\\n");',
        "        }",
        "    }",
        "}",
    ])
    nut_text = "\n".join(nut_lines) + "\n"

    compiled_files = {
        "descr_regions.txt": _render_descr_regions(regions, derived_regions),
        "descr_strat_patch.txt": _render_descr_strat_patch(regions, derived_regions),
        "m2ex_delta_events.nut": nut_text,
    }
    written: list[str] = []
    if out_dir is not None:
        for rel, text in {
            "world/maps/base/descr_regions.txt": compiled_files["descr_regions.txt"],
            "world/maps/campaign/imperial_campaign/descr_strat_patch.txt": compiled_files["descr_strat_patch.txt"],
            "script/modules/m2ex_delta_events.nut": compiled_files["m2ex_delta_events.nut"],
        }.items():
            fp = Path(out_dir) / "data" / rel
            fp.parent.mkdir(parents=True, exist_ok=True)
            with open(fp, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            written.append(str(fp))

    return {
        "compiled_files": compiled_files,
        "written_files": written,
        "schema_version": "m2ex.campaign_compile.v1",
        "snapshot_0": {
            "factions_count": len(factions),
            "regions_count": len(derived_regions),
            "recruitment_links_count": len(links),
            "regions": derived_regions,
            "recruitment_links": links,
        },
        "scoped_deltas_count": len(deltas),
        "nut_script_path": "script/modules/m2ex_campaign_deltas.nut",
        "nut_script_text": nut_text,
    }


def export_campaign_block(workspace: dict[str, Any], *, block_id: str = "custom_block") -> dict[str, Any]:
    """Export a No-Code campaign workspace into a portable composable block JSON."""
    payload = {
        "schema_version": "m2ex.campaign_block.v1",
        "block_id": str(block_id or "custom_block").strip(),
        "factions": list(workspace.get("factions") or []),
        "regions": list(workspace.get("regions") or []),
        "recruitment_links": list(workspace.get("recruitment_links") or []),
        "delta_patches": list(workspace.get("delta_patches") or []),
    }
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    import hashlib

    payload["block_sha256"] = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return payload


def _index_by_key(items: list[dict[str, Any]], key_field: str) -> dict[str, dict[str, Any]]:
    return {str(it.get(key_field) or ""): it for it in items if str(it.get(key_field) or "").strip()}


def diff_campaign_block(current_ws: dict[str, Any], incoming_block: dict[str, Any]) -> dict[str, Any]:
    """Compute semantic diff between current workspace and an incoming block, surfacing conflicts."""
    sections = [
        ("factions", "faction_key"),
        ("regions", "region_key"),
        ("delta_patches", "patch_id"),
    ]
    added: list[dict[str, Any]] = []
    conflicts: list[dict[str, Any]] = []
    unchanged_count = 0

    for sec_name, key_field in sections:
        cur_map = _index_by_key(list(current_ws.get(sec_name) or []), key_field)
        inc_map = _index_by_key(list(incoming_block.get(sec_name) or []), key_field)
        for key, inc_doc in inc_map.items():
            if key not in cur_map:
                added.append({"section": sec_name, "key": key, "doc": inc_doc})
            else:
                cur_doc = cur_map[key]
                # Compare ignoring transient UI/derived fields
                c_clean = {k: v for k, v in cur_doc.items() if k not in {"derived", "_px", "_py"}}
                i_clean = {k: v for k, v in inc_doc.items() if k not in {"derived", "_px", "_py"}}
                if c_clean == i_clean:
                    unchanged_count += 1
                else:
                    changed = sorted(
                        k for k in set(c_clean) | set(i_clean) if c_clean.get(k) != i_clean.get(k)
                    )
                    conflicts.append({
                        "conflict_id": f"{sec_name}:{key}",
                        "section": sec_name,
                        "key": key,
                        "changed_fields": changed,
                        "current": c_clean,
                        "incoming": i_clean,
                    })

    return {
        "block_id": incoming_block.get("block_id") or "unknown",
        "added_count": len(added),
        "conflict_count": len(conflicts),
        "unchanged_count": unchanged_count,
        "added": added,
        "conflicts": conflicts,
    }


def apply_campaign_block_merge(
    current_ws: dict[str, Any],
    incoming_block: dict[str, Any],
    resolutions: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Merge an incoming block into current workspace using per-conflict user choices ('current'|'incoming')."""
    res_map = resolutions or {}
    merged = json.loads(json.dumps(current_ws))
    diff = diff_campaign_block(merged, incoming_block)

    for item in diff["added"]:
        sec = item["section"]
        merged.setdefault(sec, []).append(item["doc"])

    key_fields = {"factions": "faction_key", "regions": "region_key", "delta_patches": "patch_id"}
    for conf in diff["conflicts"]:
        cid = conf["conflict_id"]
        choice = str(res_map.get(cid) or "current").strip().lower()
        if choice != "incoming":
            continue
        sec = conf["section"]
        kf = key_fields[sec]
        target_key = conf["key"]
        lst = merged.get(sec) or []
        for idx, doc in enumerate(lst):
            if str(doc.get(kf) or "") == target_key:
                new_doc = dict(conf["incoming"])
                if sec == "regions":
                    new_doc["derived"] = derive_region_effects(new_doc)
                lst[idx] = new_doc
                break

    # Merge unique recruitment_links
    existing_links = {
        (l.get("faction"), l.get("building"), l.get("level"), l.get("unit"))
        for l in (merged.get("recruitment_links") or [])
    }
    for lnk in incoming_block.get("recruitment_links") or []:
        sig = (lnk.get("faction"), lnk.get("building"), lnk.get("level"), lnk.get("unit"))
        if sig not in existing_links:
            merged.setdefault("recruitment_links", []).append(lnk)
            existing_links.add(sig)

    return {
        "merged_workspace": merged,
        "applied_added": diff["added_count"],
        "resolved_conflicts": len(diff["conflicts"]),
    }
