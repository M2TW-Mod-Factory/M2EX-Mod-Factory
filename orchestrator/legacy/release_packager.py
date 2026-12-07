"""Atomic release, art-pack, and isolated unit-capsule packagers for M2EX-Mod-Factory."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from m2tw_atlas.reskin import make_tga_unit_card
from m2tw_core.cas import object_path, sha256_file
from m2tw_core.config import FactoryConfig
from m2tw_core.contracts import CopyrightManifest, DiagnosticReport, ModelDBPatch, normalize_rel_path
from m2tw_linter.limits_audit import audit_mod_limits
from m2tw_linter.linter import lint_mod_dir
from orchestrator.mod_exporter import build_copyright_entry, infer_source_tier, write_copyright_manifest

_ART_PACK_EXTENSIONS = {".mesh", ".texture", ".cas", ".wav", ".dds", ".tga"}
_INTERNAL_DEBUG_FILES = {
    "build_sourcemap.json",
    ".factory_build_state.json",
    ".ds_store",
    "thumbs.db",
}
_INTERNAL_DEBUG_DIRS = {"__pycache__", ".git", ".pytest_cache"}


def _now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def _slug(text: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_]+", "_", text).strip("_").lower() or "asset"


def _len_str(val: str) -> str:
    return f"{len(val)} {val}" if val else "0"


def _write_default_tga_unit_card(out_tga: Path, size: tuple[int, int] = (160, 210)) -> dict[str, Any]:
    """Generate a valid 32-bit RGBA TGA unit card placeholder when no source image is supplied."""
    from PIL import Image

    out_tga.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", size, (48, 56, 72, 255))
    img.save(out_tga, format="TGA")
    return {"output_tga": str(out_tga), "width": size[0], "height": size[1]}


def _build_modeldb_patch(
    *,
    model_name: str,
    mesh_rel: str,
    texture_rel: str,
    faction: str,
    skeleton: str = "fs_swordsman",
    normal_rel: str = "",
    sprite_rel: str = "",
    raw_block: str = "",
) -> ModelDBPatch:
    """Create a `ModelDBPatch` with exact Boost `serialization::archive 3` length prefixes."""
    if raw_block.strip():
        return ModelDBPatch(unit_name=model_name, raw_block=raw_block.strip())

    mesh_clean = normalize_rel_path(mesh_rel)
    if mesh_clean.lower().startswith("data/"):
        mesh_clean = mesh_clean[5:]
    tex_clean = normalize_rel_path(texture_rel)
    if tex_clean.lower().startswith("data/"):
        tex_clean = tex_clean[5:]
    norm_clean = normalize_rel_path(normal_rel)[5:] if normalize_rel_path(normal_rel).lower().startswith("data/") else normalize_rel_path(normal_rel)
    spr_clean = normalize_rel_path(sprite_rel)[5:] if normalize_rel_path(sprite_rel).lower().startswith("data/") else normalize_rel_path(sprite_rel)

    lines = [
        _len_str(model_name),
        "1",
        "1",
        f"{_len_str(mesh_clean)} 121",
        "1",
        _len_str(faction),
        _len_str(tex_clean),
        _len_str(norm_clean),
        _len_str(spr_clean),
        "0",
        "1",
        _len_str("None"),
        _len_str(skeleton),
        "0",
        "1",
        _len_str(skeleton),
        "0",
        "16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002",
    ]
    return ModelDBPatch(unit_name=model_name, raw_block="\n".join(lines))


def _build_edu_block(capsule_spec: dict[str, Any], *, unit_type: str, dict_key: str, model_name: str, ownership: list[str]) -> str:
    """Build an `export_descr_unit.txt` block for a capsule unit."""
    if capsule_spec.get("edu_block"):
        return str(capsule_spec["edu_block"]).strip()

    category = str(capsule_spec.get("category") or "infantry")
    unit_class = str(capsule_spec.get("class") or "heavy")
    soldier_count = int(capsule_spec.get("soldier_count", 40) or 40)
    mount = str(capsule_spec.get("mount") or "").strip()
    lines = [
        f"type             {unit_type}",
        f"dictionary       {dict_key}      ; {unit_type}",
        f"category         {category}",
        f"class            {unit_class}",
        f"voice_type       Heavy",
        f"soldier          {model_name}, {soldier_count}, 0, 1",
        f"attributes       sea_faring, hide_forest, can_withdraw",
        f"formation        1.2, 1.2, 2.4, 2.4, 4, square",
        f"stat_health      1, 0",
        f"stat_pri         10, 4, no, 0, 0, melee, melee_blade, slashing, sword, 25, 1",
        f"stat_pri_attr    no",
        f"stat_sec         0, 0, no, 0, 0, no, melee_simple, blunt, none, 25, 1",
        f"stat_sec_attr    no",
        f"stat_pri_armour  6, 5, 4, metal",
        f"stat_sec_armour  0, 0, flesh",
        f"stat_heat        2",
        f"stat_ground      1, -2, 3, 2",
        f"stat_mental      9, normal, disciplined",
        f"stat_charge_dist 30",
        f"stat_fire_delay  0",
        f"stat_food        60, 300",
        f"stat_cost        1, 650, 200, 65, 50, 650, 4, 160",
        f"armour_ug_levels 0",
        f"armour_ug_models {model_name}",
        f"ownership        {', '.join(ownership)}",
    ]
    if mount:
        lines.append(f"mount            {mount}")
    return "\n".join(lines)


def _resolve_asset_bytes(cfg: FactoryConfig, spec: dict[str, Any], *, bytes_key: str, path_key: str, sha_key: str, default_vault: str = "media") -> tuple[bytes, str]:
    """Resolve raw bytes and optional source sha256 from in-memory bytes, file path, or CAS."""
    if spec.get(bytes_key) is not None:
        raw = bytes(spec[bytes_key])
        return raw, str(spec.get(sha_key) or "")
    if spec.get(path_key):
        p = Path(spec[path_key])
        if not p.is_file():
            raise FileNotFoundError(f"Asset file not found for '{path_key}': {p}")
        return p.read_bytes(), str(spec.get(sha_key) or sha256_file(p))
    if spec.get(sha_key):
        sha = str(spec[sha_key])
        vault = str(spec.get("vault") or default_vault)
        obj = object_path(cfg.objects_dir_for_vault(vault), sha)
        if not obj.is_file():
            raise FileNotFoundError(f"CAS object not found for {sha_key}={sha} in vault '{vault}'")
        return obj.read_bytes(), sha
    raise ValueError(f"Missing asset source: provide '{bytes_key}', '{path_key}', or '{sha_key}'.")


def _write_zip_from_dir(src_dir: Path, zip_path: Path) -> Path:
    """Create a deterministic deflated ZIP archive from all files under ``src_dir``."""
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(src_dir.rglob("*")):
            if file_path.is_file():
                zf.write(file_path, arcname=file_path.relative_to(src_dir).as_posix())
    return zip_path


def _assert_zero_errors(report: DiagnosticReport, *, stage: str) -> None:
    errors = [i for i in report.issues if i.severity == "error"]
    if not report.is_valid or errors:
        summary = "; ".join(f"[{e.rule_id}] {e.source_file}: {e.message}" for e in errors[:5])
        raise ValueError(f"{stage} failed with {len(errors)} error(s): {summary}")


def export_unit_capsule(
    cfg: FactoryConfig,
    capsule_spec: dict[str, Any],
    out_dir: Path | str,
    *,
    fallback_paths: list[str] | tuple[str, ...] = (),
    target_runtime: str | None = None,
) -> dict[str, Any]:
    """Export a self-contained unit capsule into ``<out_dir>/layers/02_custom_units/`` and gate with ``m2tw-linter``."""
    root = Path(out_dir).resolve()
    capsule_dir = root / "layers" / "02_custom_units"
    data_dir = capsule_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    unit_type = str(capsule_spec.get("unit_type") or capsule_spec.get("type") or "Custom Capsule Unit").strip()
    dict_key = str(capsule_spec.get("dictionary") or _slug(unit_type))
    model_name = str(capsule_spec.get("model_name") or _slug(dict_key))
    ownership = [str(f).strip() for f in (capsule_spec.get("ownership") or ["england"]) if str(f).strip()]
    primary_faction = ownership[0]
    skeleton = str(capsule_spec.get("skeleton") or "fs_swordsman")

    mesh_rel = normalize_rel_path(str(capsule_spec.get("mesh_rel_path") or f"unit_models/{model_name}.mesh"))
    if mesh_rel.lower().startswith("data/"):
        mesh_rel = mesh_rel[5:]
    tex_rel = normalize_rel_path(str(capsule_spec.get("texture_rel_path") or f"unit_models/textures/{model_name}.texture"))
    if tex_rel.lower().startswith("data/"):
        tex_rel = tex_rel[5:]

    mesh_bytes, mesh_sha = _resolve_asset_bytes(cfg, capsule_spec, bytes_key="mesh_bytes", path_key="mesh_path", sha_key="mesh_sha256")
    tex_bytes, tex_sha = _resolve_asset_bytes(cfg, capsule_spec, bytes_key="texture_bytes", path_key="texture_path", sha_key="texture_sha256")

    files_written: list[str] = []
    manifest_entries: list[dict[str, Any]] = []
    now_iso = _now_iso()
    source_mod = str(capsule_spec.get("source_mod") or "generated")
    src_tier, c_status = infer_source_tier(source_mod, str(capsule_spec.get("source_tier") or ""))
    credits = str(capsule_spec.get("mod_declared_credits") or capsule_spec.get("credits") or "")

    def _write_asset(rel_under_data: str, payload: bytes, sha_hint: str = "") -> Path:
        dst = data_dir / Path(*rel_under_data.split("/"))
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(payload)
        files_written.append(str(dst))
        sha = sha_hint or sha256_file(dst)
        manifest_entries.append(
            build_copyright_entry(
                sha256=sha,
                source_tier=src_tier,
                copyright_status=c_status,
                observed_in_mods=[source_mod],
                imported_mod_filename=f"data/{rel_under_data}",
                mod_declared_credits=credits,
                generated_at=now_iso,
            )
        )
        return dst

    _write_asset(mesh_rel, mesh_bytes, mesh_sha)
    _write_asset(tex_rel, tex_bytes, tex_sha)

    # 32-bit RGBA TGA unit card for each owning faction
    card_paths: list[str] = []
    card_src_img = capsule_spec.get("unit_card_image")
    card_tga_bytes = capsule_spec.get("unit_card_tga_bytes")
    card_sha = str(capsule_spec.get("unit_card_sha256") or "")
    auto_rendered_cards: dict[str, bytes] | None = None
    if card_tga_bytes is None and not card_src_img and not card_sha:
        try:
            from m2tw_studio.studio import render_headless_studio_card_pair

            auto_rendered_cards = render_headless_studio_card_pair(
                mesh_bytes,
                tex_bytes,
                category=str(edu_doc.get("category") or "infantry"),
            )
        except Exception:
            auto_rendered_cards = None
    for fac in ownership:
        tga_dst = data_dir / "ui" / "units" / fac / f"#{dict_key}.tga"
        if card_tga_bytes is not None:
            tga_dst.parent.mkdir(parents=True, exist_ok=True)
            tga_dst.write_bytes(bytes(card_tga_bytes))
        elif card_src_img:
            make_tga_unit_card(card_src_img, tga_dst)
        elif card_sha:
            vault = str(capsule_spec.get("unit_card_vault") or "unit_cards")
            src_obj = object_path(cfg.objects_dir_for_vault(vault), card_sha)
            if not src_obj.is_file():
                src_obj = object_path(cfg.media_objects_dir, card_sha)
            if not src_obj.is_file():
                raise FileNotFoundError(f"Unit card CAS object not found: {card_sha}")
            tga_dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_obj, tga_dst)
        elif auto_rendered_cards is not None:
            tga_dst.parent.mkdir(parents=True, exist_ok=True)
            tga_dst.write_bytes(auto_rendered_cards["card_48x64"])
            info_dst = data_dir / "ui" / "unit_info" / fac / f"{dict_key}_info.tga"
            info_dst.parent.mkdir(parents=True, exist_ok=True)
            info_dst.write_bytes(auto_rendered_cards["card_160x210"])
            files_written.append(str(info_dst))
        else:
            _write_default_tga_unit_card(tga_dst)
        files_written.append(str(tga_dst))
        card_paths.append(str(tga_dst))

    # ModelDBPatch & battle_models.modeldb
    raw_patch = capsule_spec.get("modeldb_patch")
    if isinstance(raw_patch, ModelDBPatch):
        mdb_patch = raw_patch
    else:
        mdb_patch = _build_modeldb_patch(
            model_name=model_name,
            mesh_rel=mesh_rel,
            texture_rel=tex_rel,
            faction=primary_faction,
            skeleton=skeleton,
            raw_block=str(raw_patch or ""),
        )
    mdb_out = data_dir / "unit_models" / "battle_models.modeldb"
    mdb_out.parent.mkdir(parents=True, exist_ok=True)
    mdb_out.write_text(f"22 serialization::archive 3 0 0 1\n{mdb_patch.raw_block}\n", encoding="latin-1")
    files_written.append(str(mdb_out))

    # EDU entry
    edu_block = _build_edu_block(
        capsule_spec,
        unit_type=unit_type,
        dict_key=dict_key,
        model_name=model_name,
        ownership=ownership,
    )
    edu_out = data_dir / "export_descr_unit.txt"
    edu_out.write_text(edu_block + "\n", encoding="latin-1")
    files_written.append(str(edu_out))

    # Copyright manifest inside capsule
    cm = CopyrightManifest(mod_name=f"capsule:{dict_key}", generated_at=now_iso, entries=manifest_entries)
    cm_json, cm_md = write_copyright_manifest(capsule_dir, cm)
    files_written.extend([str(cm_json), str(cm_md)])

    # Gate with m2tw-linter
    lint_report = lint_mod_dir(
        capsule_dir,
        fallback_paths=fallback_paths,
        target_runtime=target_runtime,
    )
    _assert_zero_errors(lint_report, stage="Capsule m2tw-linter gate")

    return {
        "schema": "m2ex-unit-capsule/v1",
        "capsule_dir": str(capsule_dir),
        "unit_type": unit_type,
        "dictionary": dict_key,
        "model_name": model_name,
        "modeldb_patch": {"unit_name": mdb_patch.unit_name, "raw_block": mdb_patch.raw_block},
        "unit_cards": card_paths,
        "edu_path": str(edu_out),
        "modeldb_path": str(mdb_out),
        "copyright_manifest_path": str(cm_json),
        "files_written": files_written,
        "lint_report": lint_report.to_dict(),
    }


def _asset_matches_scope(
    *,
    ext: str,
    src_mod: str,
    src_tier: str,
    c_status: str,
    scope: dict[str, Any],
) -> tuple[bool, str]:
    """Check whether an art-pack asset satisfies `scope` (mods, tiers, copyright, extensions)."""
    if not scope:
        return True, "ok"
    src_mods = {str(x).strip().lower() for x in (scope.get("source_mods") or []) if str(x).strip()}
    exc_mods = {str(x).strip().lower() for x in (scope.get("exclude_mods") or []) if str(x).strip()}
    tiers = {str(x).strip().lower() for x in (scope.get("allowed_source_tiers") or []) if str(x).strip()}
    statuses = {str(x).strip().lower() for x in (scope.get("allowed_copyright_statuses") or []) if str(x).strip()}
    exts = {str(x).strip().lower() for x in (scope.get("extensions") or []) if str(x).strip()}

    m_low = src_mod.strip().lower()
    if exc_mods and m_low in exc_mods:
        return False, f"excluded_mod:{src_mod}"
    if src_mods and m_low not in src_mods:
        return False, f"outside_source_mods:{src_mod}"
    if tiers and src_tier.lower() not in tiers:
        return False, f"disallowed_tier:{src_tier}"
    if statuses and c_status.lower() not in statuses:
        return False, f"disallowed_copyright:{c_status}"
    if exts and ext.lower() not in exts:
        return False, f"disallowed_ext:{ext}"
    return True, "ok"


def collect_art_pack_assets_from_db(
    cfg: FactoryConfig,
    scope: dict[str, Any],
    *,
    limit: int = 5000,
) -> list[dict[str, Any]]:
    """Collect deduplicated art-pack assets from catalog DB filtered by mod/tier/copyright scope."""
    from m2tw_indexer.db import connect

    conn = connect(config=cfg)
    rows = conn.execute(
        """
        SELECT f.sha256, f.rel_path, m.mod_id, b.vault
        FROM files f
        JOIN mods m ON f.mod_id = m.mod_id
        JOIN blobs b ON f.sha256 = b.sha256
        WHERE b.vault = 'media'
        ORDER BY m.mod_id, f.rel_path
        """
    ).fetchall()

    # Group by sha256 first, prioritizing official vanilla/DLC attribution
    by_sha: dict[str, dict[str, Any]] = {}
    _official = {"vanilla", "official_dlc"}
    for sha, rel_path, mod_id, _vault in rows:
        ext = Path(rel_path).suffix.lower()
        if ext not in _ART_PACK_EXTENSIONS:
            continue
        tier, c_status = infer_source_tier(mod_id, "")
        cur = by_sha.get(sha)
        if cur is None or (tier in _official and cur["source_tier"] not in _official):
            by_sha[sha] = {
                "sha256": sha,
                "rel_path": normalize_rel_path(rel_path),
                "source_mod": mod_id,
                "source_tier": tier,
                "copyright_status": c_status,
                "ext": ext,
            }

    out: list[dict[str, Any]] = []
    for entry in by_sha.values():
        ok, _ = _asset_matches_scope(
            ext=entry["ext"],
            src_mod=entry["source_mod"],
            src_tier=entry["source_tier"],
            c_status=entry["copyright_status"],
            scope=scope,
        )
        if ok:
            out.append({
                "sha256": entry["sha256"],
                "rel_path": entry["rel_path"],
                "source_mod": entry["source_mod"],
                "source_tier": entry["source_tier"],
            })
            if len(out) >= limit:
                break
    return out


def export_art_pack(
    cfg: FactoryConfig,
    pack_spec: dict[str, Any],
    out_archive_or_dir: Path | str,
) -> dict[str, Any]:
    """Export a standalone Art Pack (`.mesh`/`.texture`/`.cas`/`.wav` + modeldb snippets + copyright_manifest + preview metadata + `.zip`)."""
    target = Path(out_archive_or_dir).resolve()
    is_zip_target = target.suffix.lower() == ".zip"
    pack_name = str(pack_spec.get("pack_name") or pack_spec.get("name") or target.stem or "art_pack")
    scope = dict(pack_spec.get("scope") or {})
    now_iso = _now_iso()

    def _populate(stage_dir: Path) -> dict[str, Any]:
        stage_dir.mkdir(parents=True, exist_ok=True)
        assets_dir = stage_dir / "assets"
        snippets_dir = stage_dir / "modeldb_snippets"
        assets_meta: list[dict[str, Any]] = []
        manifest_entries: list[dict[str, Any]] = []
        excluded_by_scope: list[dict[str, str]] = []
        ext_counts: dict[str, int] = {}

        raw_assets = list(pack_spec.get("assets") or [])
        if not raw_assets and scope:
            raw_assets = collect_art_pack_assets_from_db(cfg, scope)

        for idx, item in enumerate(raw_assets):
            rel_path = normalize_rel_path(str(item.get("rel_path") or f"asset_{idx}.mesh"))
            ext = Path(rel_path).suffix.lower()
            if ext and ext not in _ART_PACK_EXTENSIONS:
                raise ValueError(f"Unsupported art-pack asset extension '{ext}' for '{rel_path}'")

            src_mod = str(item.get("source_mod") or pack_spec.get("source_mod") or "generated")
            src_tier, c_status = infer_source_tier(src_mod, str(item.get("source_tier") or ""))
            ok_scope, scope_reason = _asset_matches_scope(
                ext=ext,
                src_mod=src_mod,
                src_tier=src_tier,
                c_status=c_status,
                scope=scope,
            )
            if not ok_scope:
                excluded_by_scope.append({"rel_path": rel_path, "source_mod": src_mod, "reason": scope_reason})
                continue

            payload, sha_hint = _resolve_asset_bytes(
                cfg,
                item,
                bytes_key="bytes",
                path_key="src_path",
                sha_key="sha256",
                default_vault="media",
            )
            dst = assets_dir / Path(*rel_path.split("/"))
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(payload)

            sha = sha_hint or sha256_file(dst)
            ext_counts[ext or "other"] = ext_counts.get(ext or "other", 0) + 1
            credits = str(item.get("mod_declared_credits") or pack_spec.get("credits") or "")

            assets_meta.append(
                {
                    "rel_path": f"assets/{rel_path}",
                    "extension": ext,
                    "size_bytes": len(payload),
                    "sha256": sha,
                    "source_mod": src_mod,
                }
            )
            manifest_entries.append(
                build_copyright_entry(
                    sha256=sha,
                    source_tier=src_tier,
                    copyright_status=c_status,
                    observed_in_mods=[src_mod],
                    imported_mod_filename=rel_path,
                    mod_declared_credits=credits,
                    generated_at=now_iso,
                )
            )

        snippet_files: list[str] = []
        raw_snippets = list(pack_spec.get("modeldb_snippets") or [])
        if raw_snippets:
            snippets_dir.mkdir(parents=True, exist_ok=True)
            combined_blocks: list[str] = []
            for s_idx, snip in enumerate(raw_snippets):
                if isinstance(snip, ModelDBPatch):
                    uname, block = snip.unit_name, snip.raw_block
                elif isinstance(snip, dict):
                    uname = str(snip.get("unit_name") or f"model_{s_idx}")
                    block = str(snip.get("raw_block") or "").strip()
                else:
                    uname = f"model_{s_idx}"
                    block = str(snip).strip()
                if not block:
                    continue
                s_file = snippets_dir / f"{_slug(uname)}.modeldb_snippet.txt"
                s_file.write_text(block + "\n", encoding="latin-1")
                snippet_files.append(f"modeldb_snippets/{s_file.name}")
                combined_blocks.append(block)
            if combined_blocks:
                comb = snippets_dir / "battle_models_snippets.modeldb"
                comb.write_text(
                    f"22 serialization::archive 3 0 0 {len(combined_blocks)}\n" + "\n".join(combined_blocks) + "\n",
                    encoding="latin-1",
                )
                snippet_files.append("modeldb_snippets/battle_models_snippets.modeldb")

        cm = CopyrightManifest(mod_name=pack_name, generated_at=now_iso, entries=manifest_entries)
        write_copyright_manifest(stage_dir, cm)

        preview_meta = dict(pack_spec.get("preview") or {})
        preview_meta.setdefault("title", pack_name)
        preview_meta.setdefault("author", str(pack_spec.get("author") or "M2EX-Mod-Factory"))
        preview_meta.setdefault("description", str(pack_spec.get("description") or ""))
        preview_meta.setdefault("version", str(pack_spec.get("version") or "1.0.0"))

        metadata = {
            "schema": "m2ex-art-pack/v1",
            "pack_name": pack_name,
            "generated_at": now_iso,
            "decoupled_from_campaign": True,
            "scope": scope,
            "excluded_by_scope": excluded_by_scope,
            "preview": preview_meta,
            "asset_counts": ext_counts,
            "assets": assets_meta,
            "modeldb_snippets": snippet_files,
        }
        meta_path = stage_dir / "art_pack_metadata.json"
        meta_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return metadata

    if is_zip_target:
        with tempfile.TemporaryDirectory() as td:
            stage = Path(td) / _slug(pack_name)
            meta = _populate(stage)
            zip_out = _write_zip_from_dir(stage, target)
        return {
            "schema": "m2ex-art-pack/v1",
            "pack_name": pack_name,
            "archive_path": str(zip_out),
            "output_dir": None,
            "metadata": meta,
        }

    meta = _populate(target)
    zip_out = _write_zip_from_dir(target, target.with_suffix(".zip"))
    return {
        "schema": "m2ex-art-pack/v1",
        "pack_name": pack_name,
        "archive_path": str(zip_out),
        "output_dir": str(target),
        "metadata": meta,
    }


def _is_excluded_rel(rel_parts: tuple[str, ...]) -> bool:
    if any(part.lower() in _INTERNAL_DEBUG_DIRS for part in rel_parts[:-1]):
        return True
    name_low = rel_parts[-1].lower()
    if name_low in _INTERNAL_DEBUG_FILES or name_low.endswith(".pyc"):
        return True
    return False


def _create_archive(stage_dir: Path, out_archive: Path) -> tuple[Path, str, str | None]:
    """Package ``stage_dir`` into ``.zip`` or ``.7z`` (falling back to ``.zip`` if 7z is unavailable)."""
    out_archive.parent.mkdir(parents=True, exist_ok=True)
    if out_archive.suffix.lower() == ".7z":
        seven_z = shutil.which("7z") or shutil.which("7za")
        if seven_z:
            if out_archive.exists():
                out_archive.unlink()
            subprocess.run([seven_z, "a", "-t7z", str(out_archive), "."], cwd=stage_dir, check=True, capture_output=True)
            return out_archive, "7z", None
        try:
            import py7zr  # type: ignore[import-not-found]

            with py7zr.SevenZipFile(out_archive, "w") as szf:
                for fp in sorted(stage_dir.rglob("*")):
                    if fp.is_file():
                        szf.write(fp, arcname=fp.relative_to(stage_dir).as_posix())
            return out_archive, "7z", None
        except ImportError:
            fallback_zip = out_archive.with_suffix(".zip")
            _write_zip_from_dir(stage_dir, fallback_zip)
            return fallback_zip, "zip", "7z/py7zr unavailable; fell back to .zip"

    zip_target = out_archive if out_archive.suffix.lower() == ".zip" else out_archive.with_suffix(".zip")
    _write_zip_from_dir(stage_dir, zip_target)
    return zip_target, "zip", None


def package_mod_release(
    cfg: FactoryConfig,
    mod_dir: Path | str,
    out_archive: Path | str,
    target_runtime: str = "m2ex",
    *,
    fallback_paths: list[str] | tuple[str, ...] = (),
    m2ex_version: str | None = None,
    release_version: str = "1.0.0",
) -> dict[str, Any]:
    """Validate ``mod_dir`` (0 lint & limits errors), strip internal debug files, generate manifests, and archive."""
    src_mod = Path(mod_dir).resolve()
    if not src_mod.is_dir():
        raise FileNotFoundError(f"Mod directory does not exist: {src_mod}")

    # 1. Run m2tw-linter and audit_mod_limits (0 errors required)
    lint_report = lint_mod_dir(src_mod, fallback_paths=fallback_paths)
    _assert_zero_errors(lint_report, stage="m2tw-linter")

    limits_report = audit_mod_limits(src_mod, target_runtime=target_runtime, m2ex_version=m2ex_version)
    _assert_zero_errors(limits_report, stage=f"audit_mod_limits ({target_runtime})")

    now_iso = _now_iso()
    mod_name = src_mod.name
    excluded_files: list[str] = []
    packaged_files: list[str] = []

    with tempfile.TemporaryDirectory() as td:
        stage = Path(td) / mod_name
        stage.mkdir(parents=True, exist_ok=True)

        for item in sorted(src_mod.rglob("*")):
            if not item.is_file():
                continue
            rel = item.relative_to(src_mod)
            if _is_excluded_rel(rel.parts):
                excluded_files.append(rel.as_posix())
                continue
            dst = stage / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dst)
            packaged_files.append(rel.as_posix())

        # 2. Ensure copyright_manifest.json + COPYRIGHT_MANIFEST.md exist
        existing_cm = stage / "copyright_manifest.json"
        if existing_cm.is_file():
            cm_raw = json.loads(existing_cm.read_text(encoding="utf-8"))
            cm = CopyrightManifest(
                mod_name=str(cm_raw.get("mod_name") or mod_name),
                generated_at=str(cm_raw.get("generated_at") or now_iso),
                entries=list(cm_raw.get("entries") or []),
            )
        else:
            src_tier, c_status = infer_source_tier(mod_name)
            entries = [
                build_copyright_entry(
                    sha256=sha256_file(stage / Path(*rel_p.split("/"))),
                    source_tier=src_tier,
                    copyright_status=c_status,
                    observed_in_mods=[mod_name],
                    imported_mod_filename=rel_p,
                    generated_at=now_iso,
                )
                for rel_p in packaged_files
                if rel_p.lower() not in {"release_notes.md", "copyright_manifest.md", "copyright_manifest.json"}
            ]
            cm = CopyrightManifest(mod_name=mod_name, generated_at=now_iso, entries=entries)
        cm_json, cm_md = write_copyright_manifest(stage, cm)

        # 3. Generate RELEASE_NOTES.md
        lint_warnings = sum(1 for i in lint_report.issues if i.severity == "warning")
        limits_warnings = sum(1 for i in limits_report.issues if i.severity == "warning")
        notes_lines = [
            f"# Release Notes — `{mod_name}` ({release_version})",
            "",
            f"- **Target Runtime**: `{target_runtime}`",
            f"- **Generated At**: {now_iso}",
            f"- **Packaged Files**: {len(packaged_files)}",
            f"- **Excluded Internal/Debug Files**: {len(excluded_files)}",
            f"- **Linter Status**: PASS (0 errors, {lint_warnings} warnings)",
            f"- **Limits Audit Status**: PASS (0 errors, {limits_warnings} warnings)",
            f"- **Copyright Tracked Assets**: {len(cm.entries)}",
            "",
        ]
        if excluded_files:
            notes_lines.append("## Excluded Debug Files")
            notes_lines.extend(f"- `{ef}`" for ef in excluded_files)
            notes_lines.append("")
        notes_path = stage / "RELEASE_NOTES.md"
        notes_path.write_text("\n".join(notes_lines), encoding="utf-8")

        final_archive, archive_format, format_note = _create_archive(stage, Path(out_archive).resolve())

    return {
        "schema": "m2ex-mod-release/v1",
        "mod_name": mod_name,
        "release_version": release_version,
        "target_runtime": target_runtime,
        "archive_path": str(final_archive),
        "archive_format": archive_format,
        "format_note": format_note,
        "files_packaged": len(packaged_files),
        "excluded_files": excluded_files,
        "lint_report": lint_report.to_dict(),
        "limits_report": limits_report.to_dict(),
        "copyright_entries": len(cm.entries),
        "release_notes_filename": "RELEASE_NOTES.md",
        "copyright_manifest_filename": "copyright_manifest.json",
    }
