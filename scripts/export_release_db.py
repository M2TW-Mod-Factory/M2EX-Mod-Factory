"""Export a sanitized, publishable base `factory.db` (vanilla + official Kingdoms DLCs + M2EX only).

Strips third-party mods, personal projects, and local filesystem paths while optionally
baking pre-parsed province selection coordinates (`x`, `y`, `bbox`, `pixel_count`) from
`map_regions.tga` into `config_records.doc_json` so province selection works without
redistributing copyrighted `.tga` artwork.
"""

from __future__ import annotations

import argparse
import json
import sqlite3
from pathlib import Path
from typing import Any

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_studio.campaign_service import list_regions, parse_map_regions_tga

ALLOWED_TIERS = ("official_base", "m2ex_ext")


def export_clean_release_db(
    src_db: Path,
    out_db: Path,
    *,
    cfg: FactoryConfig | None = None,
    bake_region_coords: bool = True,
) -> dict[str, Any]:
    """Create a sanitized release SQLite DB from ``src_db`` at ``out_db``."""
    out_db.parent.mkdir(parents=True, exist_ok=True)
    if out_db.exists():
        out_db.unlink()

    src_conn = sqlite3.connect(str(src_db))
    dst_conn = sqlite3.connect(str(out_db))
    try:
        src_conn.backup(dst_conn)
    finally:
        src_conn.close()

    dst_conn.row_factory = sqlite3.Row
    try:
        # 1. Remove non-official / third-party mods and scrub local root_path
        placeholders = ",".join("?" for _ in ALLOWED_TIERS)
        removed_mods = [
            r[0]
            for r in dst_conn.execute(
                f"SELECT mod_id FROM mods WHERE tier NOT IN ({placeholders})",
                ALLOWED_TIERS,
            ).fetchall()
        ]
        dst_conn.execute(f"DELETE FROM mods WHERE tier NOT IN ({placeholders})", ALLOWED_TIERS)
        mod_cols = {r[1] for r in dst_conn.execute("PRAGMA table_info(mods)").fetchall()}
        if "root_path" in mod_cols:
            dst_conn.execute("UPDATE mods SET root_path = ''")

        allowed_mods = [r[0] for r in dst_conn.execute("SELECT mod_id FROM mods").fetchall()]
        mod_ph = ",".join("?" for _ in allowed_mods) if allowed_mods else "''"

        # 2. Cascade-clean per-mod reference tables
        for tbl in ("files", "mod_record_refs", "unit_sources", "asset_mod_refs"):
            if allowed_mods:
                dst_conn.execute(f"DELETE FROM {tbl} WHERE mod_id NOT IN ({mod_ph})", allowed_mods)
            else:
                dst_conn.execute(f"DELETE FROM {tbl}")

        # 3. Strip personal workspace / project tables
        for tbl in ("projects", "layers", "layer_overrides", "validations"):
            dst_conn.execute(f"DELETE FROM {tbl}")

        # 4. Bake pre-parsed province coordinates from map_regions.tga into config_records
        baked_regions = 0
        if bake_region_coords and cfg is not None:
            for mod_id in allowed_mods:
                row = dst_conn.execute(
                    "SELECT sha256, rel_path FROM files WHERE mod_id = ? AND lower(rel_path) LIKE '%map_regions.tga' "
                    "ORDER BY CASE WHEN lower(rel_path) LIKE '%base/%' THEN 0 ELSE 1 END, length(rel_path) LIMIT 1",
                    (mod_id,),
                ).fetchone()
                if not row:
                    continue
                tga_path = object_path(cfg.media_objects_dir, str(row["sha256"]))
                if not tga_path.is_file():
                    continue
                regs = list_regions(cfg, mod_id=mod_id, limit=400).get("items") or []
                if not regs:
                    continue
                parsed = parse_map_regions_tga(tga_path, regs)
                geo_map = parsed.get("regions") or {}
                for reg in regs:
                    rk = reg["record_key"]
                    geo = geo_map.get(rk)
                    if not geo:
                        continue
                    doc = dict(reg.get("doc") or {})
                    doc["x"] = geo["x"]
                    doc["y"] = geo["y"]
                    doc["pixel_count"] = geo["pixel_count"]
                    doc["bbox"] = geo["bbox"]
                    dst_conn.execute(
                        "UPDATE config_records SET doc_json = ? WHERE record_sha256 = ?",
                        (json.dumps(doc, ensure_ascii=False, sort_keys=True), reg["record_sha256"]),
                    )
                    baked_regions += 1

        dst_conn.commit()
        dst_conn.execute("VACUUM")
        return {
            "out_db": str(out_db),
            "kept_mods": allowed_mods,
            "removed_mods": removed_mods,
            "baked_regions": baked_regions,
            "size_bytes": out_db.stat().st_size,
        }
    finally:
        dst_conn.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Export sanitized base factory.db for release.")
    parser.add_argument("--out", type=Path, required=True, help="Output SQLite .db path")
    parser.add_argument("--no-bake-coords", action="store_true", help="Skip baking TGA province coords")
    args = parser.parse_args()
    cfg = FactoryConfig.default()
    src_db = cfg.data_vault / "db" / "factory.db"
    res = export_clean_release_db(src_db, args.out, cfg=cfg, bake_region_coords=not args.no_bake_coords)
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
