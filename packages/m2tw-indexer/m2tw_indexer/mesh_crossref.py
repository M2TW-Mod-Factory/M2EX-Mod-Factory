"""Cross-mod reverse lookup and export for deduplicated .mesh geometry assets (with LOD grouping)."""
from __future__ import annotations

import csv
import json
import re
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

_LOD_RE = re.compile(r"([_-]?lod(\d+))(?=\.mesh$)", re.IGNORECASE)


def _normalize_lod_path(rel_path: str) -> str:
    return _LOD_RE.sub("", rel_path.replace("\\", "/").lower())


def _extract_lod_label(rel_path: str) -> str:
    m = _LOD_RE.search(rel_path)
    return f"lod{m.group(2)}" if m else "base"


def _extract_path_keywords(rel_paths: list[str]) -> list[str]:
    """Extract informative folder/file tokens from original .mesh relative paths."""
    ignore = {
        "data",
        "mods",
        "unit_models",
        "_units",
        "_generals_and_captains",
        "banners",
        "models_strat",
        "lod0",
        "lod1",
        "lod2",
        "lod3",
    }
    tokens: Counter[str] = Counter()
    for p in rel_paths:
        parts = p.replace("\\", "/").split("/")
        for part in parts:
            stem = part[:-5] if part.lower().endswith(".mesh") else part
            for tok in stem.lower().split("_"):
                if len(tok) >= 3 and tok not in ignore and not tok.startswith("lod"):
                    tokens[tok] += 1
    return [tok for tok, _ in tokens.most_common(12)]


def _summarize_usages(
    usages_by_mod: dict[str, list[dict[str, Any]]],
    rel_paths: list[str],
) -> dict[str, Any]:
    """Infer categories, classes, top factions, and keywords across mod usages."""
    categories: Counter[str] = Counter()
    unit_classes: Counter[str] = Counter()
    factions: Counter[str] = Counter()
    unit_names: list[str] = []

    for mod_units in usages_by_mod.values():
        for u in mod_units:
            cat = u.get("category")
            if cat:
                categories[cat] += 1
            ucls = u.get("unit_class")
            if ucls:
                unit_classes[ucls] += 1
            for fac in u.get("ownership") or []:
                factions[fac] += 1
            if u.get("unit_key"):
                unit_names.append(u["unit_key"])

    return {
        "categories": [k for k, _ in categories.most_common(5)],
        "unit_classes": [k for k, _ in unit_classes.most_common(5)],
        "top_factions": [k for k, _ in factions.most_common(10)],
        "keywords": _extract_path_keywords(rel_paths + unit_names),
    }


def _hydrate_meshes(conn: sqlite3.Connection, sha_list: list[str]) -> list[dict[str, Any]]:
    """Hydrate cross-mod paths and unit usages for a batch of mesh sha256 hashes."""
    if not sha_list:
        return []

    placeholders = ",".join("?" for _ in sha_list)
    cur = conn.cursor()

    cur.execute(
        f"SELECT sha256, primary_mod_id, rig_family, size FROM assets WHERE sha256 IN ({placeholders})",
        sha_list,
    )
    meta_map: dict[str, dict[str, Any]] = {}
    for sha, primary_mod, rig_family, size in cur.fetchall():
        meta_map[sha] = {
            "sha256": sha,
            "primary_mod_id": primary_mod or "",
            "rig_family": rig_family or "unparsed",
            "size": size or 0,
        }

    cur.execute(
        f"""
        SELECT sha256, mod_id, rel_path
        FROM asset_mod_refs
        WHERE sha256 IN ({placeholders}) AND rel_path LIKE '%.mesh'
        ORDER BY mod_id, rel_path
        """,
        sha_list,
    )
    paths_by_sha: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    flat_paths_by_sha: dict[str, list[str]] = defaultdict(list)
    for sha, mod_id, rel_path in cur.fetchall():
        if rel_path not in paths_by_sha[sha][mod_id]:
            paths_by_sha[sha][mod_id].append(rel_path)
            flat_paths_by_sha[sha].append(rel_path)

    cur.execute(
        f"""
        SELECT DISTINCT ua.atom_sha256, us.mod_id, us.unit_key, u.doc_json
        FROM unit_atoms ua
        JOIN unit_sources us ON ua.unit_id = us.unit_id
        JOIN units u ON ua.unit_id = u.unit_id
        WHERE ua.role IN ('geometry', 'officer') AND ua.atom_sha256 IN ({placeholders})
        ORDER BY us.mod_id, us.unit_key
        """,
        sha_list,
    )
    usages_by_sha: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(lambda: defaultdict(list))
    unit_keys_by_sha: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for sha, mod_id, unit_key, doc_json in cur.fetchall():
        key = (mod_id, unit_key)
        if key in unit_keys_by_sha[sha]:
            continue
        unit_keys_by_sha[sha].add(key)
        doc = json.loads(doc_json) if doc_json else {}
        usages_by_sha[sha][mod_id].append(
            {
                "unit_key": unit_key,
                "category": doc.get("category", ""),
                "unit_class": doc.get("unit_class", ""),
                "ownership": doc.get("ownership") or [],
            }
        )

    results: list[dict[str, Any]] = []
    for sha in sha_list:
        meta = meta_map.get(sha, {"sha256": sha, "primary_mod_id": "", "rig_family": "unparsed", "size": 0})
        mods_paths = {m: ps for m, ps in paths_by_sha[sha].items()}
        usages_by_mod = {m: us for m, us in usages_by_sha[sha].items()}
        flat_paths = flat_paths_by_sha[sha]
        summary = _summarize_usages(usages_by_mod, flat_paths)

        results.append(
            {
                **meta,
                "mod_count": len(mods_paths),
                "unit_mod_count": len(usages_by_mod),
                "unit_count": sum(len(v) for v in usages_by_mod.values()),
                "sample_rel_path": flat_paths[0] if flat_paths else "",
                "mods_paths": mods_paths,
                "usages_by_mod": usages_by_mod,
                "inferred": summary,
            }
        )
    return results


def _build_all_groups(conn: sqlite3.Connection, *, unit_models_only: bool = True) -> list[dict[str, Any]]:
    """Build LOD-merged mesh groups across all mods using Union-Find on (mod_id, normalized_path)."""
    cur = conn.cursor()

    cur.execute("SELECT sha256, primary_mod_id, rig_family, size FROM assets WHERE kind = 'geometry'")
    assets_meta: dict[str, tuple[str, str, int]] = {
        sha: (pm or "", rf or "unparsed", sz or 0) for sha, pm, rf, sz in cur.fetchall()
    }

    path_filter = "rel_path LIKE '%unit_models%.mesh'" if unit_models_only else "rel_path LIKE '%.mesh'"
    cur.execute(
        f"SELECT sha256, mod_id, rel_path FROM asset_mod_refs WHERE {path_filter} ORDER BY mod_id, rel_path"
    )
    parent: dict[str, str] = {}

    def find(x: str) -> str:
        while parent.get(x, x) != x:
            parent[x] = parent.get(parent[x], parent[x])
            x = parent[x]
        return x

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    by_mod_norm: dict[tuple[str, str], str] = {}
    paths_by_sha: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    lod_labels_by_sha: dict[str, Counter[str]] = defaultdict(Counter)
    all_shas: set[str] = set()

    for sha, mod_id, rel_path in cur.fetchall():
        all_shas.add(sha)
        if rel_path not in paths_by_sha[sha][mod_id]:
            paths_by_sha[sha][mod_id].append(rel_path)
        lod_labels_by_sha[sha][_extract_lod_label(rel_path)] += 1
        norm = _normalize_lod_path(rel_path)
        key = (mod_id, norm)
        if key in by_mod_norm:
            union(by_mod_norm[key], sha)
        else:
            by_mod_norm[key] = sha

    cur.execute(
        """
        SELECT DISTINCT ua.atom_sha256, us.mod_id, us.unit_key, u.doc_json
        FROM unit_atoms ua
        JOIN unit_sources us ON ua.unit_id = us.unit_id
        JOIN units u ON ua.unit_id = u.unit_id
        WHERE ua.role IN ('geometry', 'officer')
        ORDER BY us.mod_id, us.unit_key
        """
    )
    usages_by_sha: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(lambda: defaultdict(list))
    seen_sha_unit: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for sha, mod_id, unit_key, doc_json in cur.fetchall():
        if unit_models_only and sha not in paths_by_sha:
            continue
        all_shas.add(sha)
        k = (mod_id, unit_key)
        if k in seen_sha_unit[sha]:
            continue
        seen_sha_unit[sha].add(k)
        doc = json.loads(doc_json) if doc_json else {}
        usages_by_sha[sha][mod_id].append(
            {
                "unit_key": unit_key,
                "category": doc.get("category", ""),
                "unit_class": doc.get("unit_class", ""),
                "ownership": doc.get("ownership") or [],
            }
        )

    members_by_root: dict[str, list[str]] = defaultdict(list)
    for sha in sorted(all_shas):
        members_by_root[find(sha)].append(sha)

    groups: list[dict[str, Any]] = []
    for root, shas in members_by_root.items():
        lods: dict[str, str] = {}
        mods_paths: dict[str, list[str]] = defaultdict(list)
        flat_paths: list[str] = []
        usages_by_mod: dict[str, list[dict[str, Any]]] = defaultdict(list)
        seen_group_unit: set[tuple[str, str]] = set()
        rig_counts: Counter[str] = Counter()
        primary_mod = ""

        for s in shas:
            pm, rf, _ = assets_meta.get(s, ("", "unparsed", 0))
            if not primary_mod and pm:
                primary_mod = pm
            if rf and rf != "unparsed":
                rig_counts[rf] += 1

            lbl_cnt = lod_labels_by_sha.get(s)
            lbl = lbl_cnt.most_common(1)[0][0] if lbl_cnt else "base"
            if lbl not in lods:
                lods[lbl] = s
            elif s not in lods.values():
                lods[f"{lbl}_{s[:6]}"] = s

            for m, ps in paths_by_sha.get(s, {}).items():
                for p in ps:
                    if p not in mods_paths[m]:
                        mods_paths[m].append(p)
                        flat_paths.append(p)

            for m, us in usages_by_sha.get(s, {}).items():
                for u in us:
                    uk = (m, u["unit_key"])
                    if uk not in seen_group_unit:
                        seen_group_unit.add(uk)
                        usages_by_mod[m].append(u)

        rep_sha = lods.get("lod0") or lods.get("base") or shas[0]
        rig_family = rig_counts.most_common(1)[0][0] if rig_counts else "unparsed"
        base_path = _normalize_lod_path(flat_paths[0]) if flat_paths else ""
        inferred = _summarize_usages(usages_by_mod, flat_paths)

        groups.append(
            {
                "sha256": rep_sha,
                "group_id": root,
                "base_path": base_path,
                "sample_rel_path": flat_paths[0] if flat_paths else "",
                "lods": dict(sorted(lods.items())),
                "lod_count": len(shas),
                "rig_family": rig_family,
                "primary_mod_id": primary_mod,
                "mod_count": len(mods_paths),
                "unit_mod_count": len(usages_by_mod),
                "unit_count": sum(len(v) for v in usages_by_mod.values()),
                "mods_paths": dict(mods_paths),
                "usages_by_mod": dict(usages_by_mod),
                "inferred": inferred,
            }
        )

    groups.sort(key=lambda x: (-x["unit_mod_count"], -x["mod_count"], x["base_path"] or x["sha256"]))
    return groups


def query_mesh_crossrefs(
    conn: sqlite3.Connection,
    *,
    q: str = "",
    mod_id: str = "",
    rig_family: str = "",
    min_mods: int = 0,
    only_with_units: bool = False,
    group_lods: bool = True,
    limit: int = 50,
    offset: int = 0,
) -> dict[str, Any]:
    """Search deduplicated .mesh assets (LOD-merged by default) and return cross-mod unit mappings."""
    if group_lods:
        groups = _build_all_groups(conn, unit_models_only=True)
        q_low = q.strip().lower()
        filtered: list[dict[str, Any]] = []
        for g in groups:
            if rig_family and g["rig_family"] != rig_family:
                continue
            if mod_id and mod_id not in g["mods_paths"] and mod_id not in g["usages_by_mod"]:
                continue
            if only_with_units and g["unit_count"] == 0:
                continue
            if min_mods > 1 and max(g["mod_count"], g["unit_mod_count"]) < min_mods:
                continue
            if q_low:
                haystack = [
                    g["sha256"].lower(),
                    g["base_path"].lower(),
                    *(s.lower() for s in g["lods"].values()),
                    *(p.lower() for ps in g["mods_paths"].values() for p in ps),
                    *(u["unit_key"].lower() for us in g["usages_by_mod"].values() for u in us),
                ]
                if not any(q_low in h for h in haystack):
                    continue
            filtered.append(g)

        return {
            "total": len(filtered),
            "limit": limit,
            "offset": offset,
            "group_lods": True,
            "items": filtered[offset : offset + limit],
        }

    where_clauses = ["a.kind = 'geometry'"]
    params: list[Any] = []

    if rig_family:
        where_clauses.append("a.rig_family = ?")
        params.append(rig_family)

    if mod_id:
        where_clauses.append(
            "EXISTS (SELECT 1 FROM asset_mod_refs r WHERE r.sha256 = a.sha256 AND r.mod_id = ?)"
        )
        params.append(mod_id)

    if only_with_units:
        where_clauses.append(
            "EXISTS (SELECT 1 FROM unit_atoms ua WHERE ua.atom_sha256 = a.sha256 AND ua.role = 'geometry')"
        )

    if min_mods > 1:
        where_clauses.append(
            "(SELECT COUNT(DISTINCT r.mod_id) FROM asset_mod_refs r WHERE r.sha256 = a.sha256) >= ?"
        )
        params.append(min_mods)

    q_clean = q.strip()
    if q_clean:
        like = f"%{q_clean}%"
        where_clauses.append(
            "("
            "a.sha256 LIKE ? "
            "OR EXISTS (SELECT 1 FROM asset_mod_refs r WHERE r.sha256 = a.sha256 AND r.rel_path LIKE ?) "
            "OR EXISTS (SELECT 1 FROM unit_atoms ua JOIN unit_sources us ON ua.unit_id = us.unit_id "
            "           WHERE ua.atom_sha256 = a.sha256 AND ua.role = 'geometry' AND us.unit_key LIKE ?)"
            ")"
        )
        params.extend([like, like, like])

    where_sql = " AND ".join(where_clauses)
    cur = conn.cursor()

    cur.execute(f"SELECT COUNT(*) FROM assets a WHERE {where_sql}", params)
    total = int(cur.fetchone()[0])

    cur.execute(
        f"""
        SELECT a.sha256
        FROM assets a
        WHERE {where_sql}
        ORDER BY a.primary_mod_id, a.sha256
        LIMIT ? OFFSET ?
        """,
        [*params, limit, offset],
    )
    sha_list = [row[0] for row in cur.fetchall()]
    items = _hydrate_meshes(conn, sha_list)
    items.sort(key=lambda x: (-x["unit_mod_count"], -x["mod_count"], x["sample_rel_path"]))

    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "group_lods": False,
        "items": items,
    }


def get_mesh_crossref_detail(conn: sqlite3.Connection, sha256: str) -> dict[str, Any] | None:
    """Return full cross-mod paths and unit usages for a single mesh sha256."""
    items = _hydrate_meshes(conn, [sha256])
    if not items:
        return None
    item = items[0]
    if item["mod_count"] == 0 and item["unit_count"] == 0 and not item["primary_mod_id"]:
        return None
    return item


def export_mesh_crossref(
    conn: sqlite3.Connection,
    *,
    json_path: Path | None = None,
    csv_path: Path | None = None,
    unit_models_only: bool = True,
    group_lods: bool = True,
) -> dict[str, Any]:
    """Batch-export cross-mod mesh -> mod/unit mappings (LOD-merged by default) to JSON and/or CSV."""
    if group_lods:
        rows = _build_all_groups(conn, unit_models_only=unit_models_only)
    else:
        cur = conn.cursor()
        cur.execute("SELECT sha256 FROM assets WHERE kind = 'geometry'")
        rows = _hydrate_meshes(conn, [r[0] for r in cur.fetchall()])
        if unit_models_only:
            rows = [r for r in rows if r["sample_rel_path"] or r["unit_count"] > 0]
        rows.sort(key=lambda x: (-x["unit_mod_count"], -x["mod_count"], x["sample_rel_path"]))

    if json_path is not None:
        json_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "total_meshes": len(rows),
            "with_unit_links": sum(1 for r in rows if r["unit_count"] > 0),
            "unit_models_only": unit_models_only,
            "group_lods": group_lods,
            "items": rows,
        }
        json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(
                [
                    "rep_sha256",
                    "lod_count",
                    "lods",
                    "rig_family",
                    "mod_count",
                    "unit_mod_count",
                    "unit_count",
                    "inferred_categories",
                    "inferred_classes",
                    "top_factions",
                    "keywords",
                    "base_path",
                    "mod_unit_summary",
                    "all_mods",
                ]
            )
            for r in rows:
                summary_parts = []
                for m, us in r["usages_by_mod"].items():
                    ukeys = ", ".join(u["unit_key"] for u in us)
                    summary_parts.append(f"{m}: {ukeys}")
                inf = r["inferred"]
                lods_str = ",".join(f"{k}:{v[:10]}" for k, v in (r.get("lods") or {}).items())
                writer.writerow(
                    [
                        r["sha256"],
                        r.get("lod_count", 1),
                        lods_str,
                        r["rig_family"],
                        r["mod_count"],
                        r["unit_mod_count"],
                        r["unit_count"],
                        ",".join(inf["categories"]),
                        ",".join(inf["unit_classes"]),
                        ",".join(inf["top_factions"]),
                        ",".join(inf["keywords"]),
                        r.get("base_path") or r["sample_rel_path"],
                        " | ".join(summary_parts),
                        ",".join(sorted(r["mods_paths"].keys())),
                    ]
                )

    return {
        "total_meshes": len(rows),
        "with_unit_links": sum(1 for r in rows if r["unit_count"] > 0),
        "group_lods": group_lods,
        "json_path": str(json_path) if json_path else None,
        "csv_path": str(csv_path) if csv_path else None,
    }
