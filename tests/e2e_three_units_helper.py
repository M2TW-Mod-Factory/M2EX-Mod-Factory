"""E2E data-layer experiment: 1 feudal knight squad + 1 dismounted twin + 1 cannon, end to end.

Pipeline exercised on a throw-away vault: ingest (index v2) -> db rebuild -> schema gate (JSON Schema)
-> canonical-sha256 unit ids -> deterministic dismount derivation -> pair rules -> `->>` extraction ->
reverse lookup -> animation-set-gated recommendation -> idempotency.

Run:  python -m experiments.e2e_three_units
"""

from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path
from typing import Any

from m2tw_indexer import db as fdb
from m2tw_core.canonical import canonical_sha256
from m2tw_core.config import FactoryConfig
from m2tw_indexer.ingest import ingest_mod
from m2tw_core.schema_check import check_dismount_pair, cue_status, validate

_FILES = {
    "data/unit_models/knights/feudal_knight_lod0.mesh": b"MESH-MOUNTED-KNIGHT\x00" * 40,
    "data/unit_models/knights/dismounted_knight_lod0.mesh": b"MESH-FOOT-KNIGHT\x00" * 40,
    "data/unit_models/knights/textures/knights_diff.texture": b"TEX-SHARED-KNIGHT-SKIN\x00" * 60,
    "data/unit_models/artillery/bombard_lod0.mesh": b"MESH-BOMBARD\x00" * 40,
    "data/unit_models/artillery/textures/bombard_diff.texture": b"TEX-BOMBARD-SKIN\x00" * 60,
}


def _sha_for(index: dict[str, Any], rel: str) -> str:
    return index["files"][rel]["sha256"]


def run_experiment(verbose: bool = True) -> dict[str, Any]:
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, bool(ok), detail))
        if verbose:
            print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))

    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        cfg = FactoryConfig(
            factory_root=root / "factory",
            data_vault=root / "data_vault",
            media_vault=root / "media_vault",
            inbox_dir=root / "inbox",
            projects_dir=root / "projects",
        )
        cfg.ensure_dirs()
        src = root / "src"
        for rel, data in _FILES.items():
            p = src / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)

        ingest_mod(src, "ExpMod", "1.0", cfg, commit=True)
        index = json.loads((cfg.indexes_dir / "ExpMod@1.0.json").read_text(encoding="utf-8"))
        check("ingest writes index v2", index.get("schema_version") == 2 and index.get("engine") == "m2ex", index.get("schema", ""))
        check("index passes core/index.schema.json", not validate(index, "core/index.schema.json"))

        db_file = root / "db" / "factory.db"
        res = fdb.rebuild_db(cfg, db_file=db_file)
        check("db rebuild: blobs == files (no dedup yet)", res["blobs"] == len(_FILES) and res["files"] == len(_FILES), f"blobs={res['blobs']}")
        conn = fdb.connect(path=db_file)

        k_mesh = _sha_for(index, "data/unit_models/knights/feudal_knight_lod0.mesh")
        f_mesh = _sha_for(index, "data/unit_models/knights/dismounted_knight_lod0.mesh")
        k_skin = _sha_for(index, "data/unit_models/knights/textures/knights_diff.texture")
        b_mesh = _sha_for(index, "data/unit_models/artillery/bombard_lod0.mesh")
        b_skin = _sha_for(index, "data/unit_models/artillery/textures/bombard_diff.texture")

        mounted = {
            "_v": 1, "engine": "m2ex", "unit_key": "feudal_knights", "dictionary": "feudal_knights",
            "category": "cavalry", "unit_class": "heavy", "mount": "warhorse",
            "ownership": ["hre", "france"], "culture_tags": ["germanic", "latin"],
            "stats": {"soldiers": 40, "cost": 900, "upkeep": 300},
            "anim_set": ["fs_knight_mounted"],
            "atoms": [{"sha256": k_mesh, "role": "geometry"}, {"sha256": k_skin, "role": "skin"}],
            "recruitable": True,
        }
        cannon = {
            "_v": 1, "engine": "m2ex", "unit_key": "bombard", "dictionary": "bombard",
            "category": "siege", "unit_class": "missile", "mount": "",
            "ownership": ["hre"], "culture_tags": ["germanic"],
            "stats": {"soldiers": 4, "cost": 700, "upkeep": 250},
            "anim_set": ["fs_cannon"],
            "atoms": [{"sha256": b_mesh, "role": "geometry"}, {"sha256": b_skin, "role": "skin"}],
            "recruitable": True,
        }

        # --- deterministic dismount derivation + id idempotency
        foot = fdb.derive_dismounted_doc(mounted, anim_set=["fs_swordsman"], keep_atoms=False)
        foot["atoms"] = [{"sha256": f_mesh, "role": "geometry"}, {"sha256": k_skin, "role": "skin"}]
        foot = fdb.normalize_unit_doc(foot)
        foot_again = fdb.derive_dismounted_doc(mounted, anim_set=["fs_swordsman"], keep_atoms=False)
        foot_again["atoms"] = list(reversed(foot["atoms"]))  # different order, same set
        check("derived dismount id is deterministic", fdb.unit_id_of(foot) == fdb.unit_id_of(foot_again))
        shuffled = json.loads(json.dumps(mounted))
        shuffled["culture_tags"] = list(reversed(shuffled["culture_tags"]))
        shuffled["atoms"] = list(reversed(shuffled["atoms"]))
        check("key/array order does not change unit id", fdb.unit_id_of(shuffled) == fdb.unit_id_of(mounted))
        check("derived doc points to parent id", foot["derived_from"] == fdb.unit_id_of(mounted))

        # --- schema gate (playable schema) on the three units
        for name, d in (("mounted", mounted), ("dismounted", foot), ("cannon", cannon)):
            issues = validate(fdb.normalize_unit_doc(d), "core/unit_playable.schema.json")
            check(f"schema gate passes: {name}", not issues, "; ".join(f"{i.path} {i.message}" for i in issues))

        ids = {}
        for name, d in (("mounted", mounted), ("dismounted", foot), ("cannon", cannon)):
            uid, created, issues = fdb.upsert_unit(conn, d, mod_id="ExpMod@1.0", schema_name="core/unit_playable.schema.json")
            ids[name] = uid
            check(f"upsert created: {name}", created and not issues, uid[:12])
        conn.commit()
        check("three distinct unit ids", len(set(ids.values())) == 3)
        check("unit id equals canonical sha256 of stored doc", canonical_sha256(json.loads(conn.execute("SELECT doc_json FROM units WHERE unit_id=?", (ids["mounted"],)).fetchone()[0])) == ids["mounted"])

        # --- pair rules
        pair_issues = fdb.link_pair(conn, ids["mounted"], ids["dismounted"])
        check("pair rules pass for derived twin", not pair_issues)
        bad_foot = json.loads(json.dumps(foot))
        bad_foot["stats"]["upkeep"] = 100
        bad_issues = check_dismount_pair(fdb.normalize_unit_doc(mounted), fdb.normalize_unit_doc(bad_foot))
        check("pair gate rejects unequal upkeep", any(i.rule == "pair.upkeep" for i in bad_issues), ", ".join(i.rule for i in bad_issues))
        both_recruit = json.loads(json.dumps(foot))
        both_recruit["recruitable"] = True
        check("pair gate rejects two recruitable members", any(i.rule == "pair.recruit" for i in check_dismount_pair(mounted, both_recruit)))
        check("rejected pair was not written to the database", conn.execute("SELECT COUNT(*) FROM units").fetchone()[0] == 3)

        # --- schema gate negatives
        no_anim = json.loads(json.dumps(cannon)); no_anim["anim_set"] = []
        check("schema gate rejects empty anim_set", any(i.rule == "minItems" for i in validate(fdb.normalize_unit_doc(no_anim), "core/unit_playable.schema.json")))
        bad_sha = json.loads(json.dumps(cannon)); bad_sha["atoms"][0]["sha256"] = "XYZ"
        check("schema gate rejects malformed sha256", any(i.rule == "pattern" for i in validate(bad_sha, "core/unit_playable.schema.json")))
        ghost = json.loads(json.dumps(cannon)); ghost["unit_key"] = "ghost"; ghost["atoms"][0]["sha256"] = "0" * 64
        try:
            fdb.upsert_unit(conn, ghost)
            check("unknown blob is an integrity error", False)
        except ValueError:
            check("unknown blob is an integrity error", True)

        # --- `->>` extraction through the view and directly
        rows = {r["unit_key"]: r for r in conn.execute("SELECT * FROM v_units WHERE unit_key IN ('feudal_knights','feudal_knights_dismounted','bombard')")}
        check("->> extracts mount via view", rows["feudal_knights"]["mount"] == "warhorse" and rows["feudal_knights_dismounted"]["mount"] == "")
        check("->> extracts nested stats.upkeep", {r["upkeep"] for r in rows.values()} == {300, 250})
        soldiers = conn.execute("SELECT doc_json ->> '$.stats.soldiers' FROM units WHERE doc_json ->> '$.unit_key' = 'bombard'").fetchone()[0]
        check("->> direct extraction", soldiers == 4)
        heavy = conn.execute("SELECT COUNT(*) FROM units u, json_each(u.doc_json, '$.culture_tags') j WHERE j.value='latin'").fetchone()[0]
        check("json_each over arrays", heavy == 2, f"latin-tagged units={heavy}")

        # --- relation reverse lookup (skin shared between mounted and dismounted)
        rev = fdb.reverse_lookup(conn, k_skin)
        keys = sorted(u["unit_key"] for u in rev["units"])
        check("reverse lookup: shared skin -> both knight units", keys == ["feudal_knights", "feudal_knights_dismounted"], str(keys))
        check("reverse lookup: file path resolved", [f["rel_path"] for f in rev["files"]] == ["data/unit_models/knights/textures/knights_diff.texture"])
        check("atom classified as surface", rev["atom"] and rev["atom"]["kind"] == "surface")

        # --- recommendation: hard animation gate, soft culture score
        r1 = fdb.recommend_assets(conn, anim_set=["fs_swordsman"], culture_tags=["germanic"])
        check("recommend: animation gate keeps only compatible", [r["unit_key"] for r in r1] == ["feudal_knights_dismounted"] and r1[0]["score"] == 1.0, str([r["unit_key"] for r in r1]))
        r2 = fdb.recommend_assets(conn, anim_set=["fs_swordsman", "fs_cannon"], culture_tags=["germanic"])
        check("recommend: unmet animation set returns nothing (hard filter)", r2 == [])
        r3 = fdb.recommend_assets(conn, anim_set=["fs_cannon"], culture_tags=["germanic", "latin"], culture_weights={"germanic": 2.0})
        check("recommend: weighted culture score", r3 and r3[0]["unit_key"] == "bombard" and r3[0]["score"] == 2.0)

        # --- idempotency
        before = conn.execute("SELECT COUNT(*) FROM units").fetchone()[0]
        again = [fdb.upsert_unit(conn, d, mod_id="ExpMod@1.0", schema_name="core/unit_playable.schema.json") for d in (mounted, foot, cannon)]
        conn.commit()
        check("re-upsert is idempotent (same ids, nothing created)", [a[0] for a in again] == [ids["mounted"], ids["dismounted"], ids["cannon"]] and not any(a[1] for a in again))
        check("unit count unchanged after re-upsert", conn.execute("SELECT COUNT(*) FROM units").fetchone()[0] == before)
        conn.close()

        # --- rebuild determinism for blobs
        res2 = fdb.rebuild_db(cfg, db_file=root / "db" / "second.db")
        c2 = fdb.connect(path=root / "db" / "second.db")
        c1 = fdb.connect(path=db_file)
        b1 = {r[0] for r in c1.execute("SELECT sha256 FROM blobs")}
        b2 = {r[0] for r in c2.execute("SELECT sha256 FROM blobs")}
        check("rebuild yields identical primary-key set", b1 == b2 and len(b1) == res2["blobs"])
        c1.close(); c2.close()

    summary = {
        "cue_cli": cue_status(),
        "passed": sum(1 for _, ok, _ in checks if ok),
        "failed": sum(1 for _, ok, _ in checks if not ok),
        "checks": [{"name": n, "ok": ok, "detail": d} for n, ok, d in checks],
    }
    if verbose:
        print(f"\nE2E result: {summary['passed']} passed, {summary['failed']} failed (cue CLI available: {summary['cue_cli']['available']})")
    return summary


if __name__ == "__main__":
    out = run_experiment()
    sys.exit(1 if out["failed"] else 0)
