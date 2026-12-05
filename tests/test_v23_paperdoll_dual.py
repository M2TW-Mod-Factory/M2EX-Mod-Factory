"""Unit tests for Paperdoll Dual-Track Infantry & Cavalry Skeleton + Weapon Separation."""

from __future__ import annotations

import hashlib
import json
import struct
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema
from m2tw_studio.composer_service import (
    classify_skeleton,
    list_composer_parts,
    list_composer_skeletons,
    matches_weapon_types,
    preview_composed_3d,
    resolve_effective_weapon_types,
    weapon_types_for_skeleton,
)
from shells.web.api import create_app


def _make_synthetic_mesh(groups: list[tuple[str, str, int, tuple[int, int, int]]]) -> bytes:
    """Build a valid Boost-binary `.mesh` with full SoA (UV, Weight, Pos, Bone)."""
    hdr = b"\x16\x00\x00\x00serialization::archive\x03\x04\x04\x04\x08" + (b"\x00" * 52)
    body = bytearray()
    for g, n, tc, idxs in groups:
        gb, nb = g.encode("ascii"), n.encode("ascii")
        body += struct.pack("<I", len(gb)) + gb + struct.pack("<I", len(nb)) + nb
        body += struct.pack("<I", tc) + struct.pack("<3H", *idxs)

    vcount = max(idx for _, _, _, tri in groups for idx in tri) + 1
    vc_b = struct.pack("<I", vcount)
    uvs = [(0.1 + 0.05 * i, 0.2) for i in range(vcount)]
    weights = [(1.0, 0.0)] * vcount
    pos = [(0.1 * (i + 1), 0.2 * (i + 1), 0.3) for i in range(vcount)]
    bones = [(0, 4, 6, 0)] * vcount

    tail = bytearray()
    tail += vc_b + b"".join(struct.pack("<2f", *uv) for uv in uvs)
    tail += vc_b + b"".join(struct.pack("<2f", *w) for w in weights)
    tail += vc_b + b"".join(struct.pack("<3f", *p) for p in pos)
    tail += vc_b + b"".join(struct.pack("<4B", *b) for b in bones)
    return hdr + bytes(body) + bytes(tail)


def _store_media_blob(cfg: FactoryConfig, data: bytes) -> str:
    sha = hashlib.sha256(data).hexdigest()
    p = object_path(cfg.media_objects_dir, sha)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)
    return sha


class TestV23PaperdollDual(unittest.TestCase):
    """Verify dual-track skeleton classification, linked weapon filtering, and 3D preview."""

    def test_skeleton_classification_and_weapon_helpers(self) -> None:
        inf = classify_skeleton("mtw2_bowman")
        self.assertEqual(inf["track"], "infantry")
        self.assertEqual(inf["category"], "bow")
        self.assertEqual(tuple(inf["compatible_weapon_types"]), ("bow", "quiver", "sword"))

        cav = classify_skeleton("mtw2_hr_lance")
        self.assertEqual(cav["track"], "cavalry")
        self.assertEqual(cav["category"], "lance")
        self.assertEqual(tuple(cav["compatible_weapon_types"]), ("spear", "shield"))

        camel = classify_skeleton("mtw2_cr_arquebus")
        self.assertEqual(camel["track"], "cavalry")
        self.assertEqual(camel["category"], "gun")

        mnt = classify_skeleton("fs_heavy_horse")
        self.assertEqual(mnt["track"], "mount")
        self.assertEqual(weapon_types_for_skeleton("fs_heavy_horse"), ())

        other = classify_skeleton("strat_diplomat")
        self.assertEqual(other["track"], "other")

        # Linked weapon filtering: bowman accepts bow, rejects gun
        self.assertEqual(resolve_effective_weapon_types("", "mtw2_bowman"), ("bow", "quiver", "sword"))
        self.assertEqual(resolve_effective_weapon_types("bow", "mtw2_bowman"), ("bow",))
        self.assertEqual(resolve_effective_weapon_types("gun", "mtw2_bowman"), ())
        self.assertTrue(matches_weapon_types("data/unit_models/bow_lod0.mesh primaryactive0", ("bow", "quiver")))
        self.assertFalse(matches_weapon_types("data/unit_models/musket_lod0.mesh primaryactive0", ("bow", "quiver")))

    def _build_temp_env(self, tmpdir: str) -> tuple[FactoryConfig, dict[str, str]]:
        root = Path(tmpdir)
        cfg_path = root / "factory.config.json"
        cfg_data = {
            "paths": {
                "factory_root": str(root),
                "data_vault": str(root / "data-vault"),
                "media_vault": str(root / "media-vault"),
                "projects_dir": str(root / "projects"),
                "game_root": "",
            },
            "defaults": {"max_workers": 2},
        }
        cfg_path.write_text(json.dumps(cfg_data), encoding="utf-8")
        cfg = FactoryConfig.load(str(cfg_path))
        self.assertEqual(cfg.data_vault, root / "data-vault")
        conn = connect(config=cfg)
        init_schema(conn)

        body_bytes = _make_synthetic_mesh([
            ("head", "head_01", 1, (0, 1, 2)),
            ("primaryactive0", "base_sword", 1, (3, 4, 5)),
        ])
        bow_bytes = _make_synthetic_mesh([
            ("head", "head_b", 1, (0, 1, 2)),
            ("primaryactive0", "longbow_01", 1, (3, 4, 5)),
        ])
        lance_bytes = _make_synthetic_mesh([
            ("head", "head_l", 1, (0, 1, 2)),
            ("primaryactive0", "heavy_lance_01", 1, (3, 4, 5)),
        ])
        gun_bytes = _make_synthetic_mesh([
            ("head", "head_g", 1, (0, 1, 2)),
            ("primaryactive0", "arquebus_01", 1, (3, 4, 5)),
        ])
        mount_bytes = _make_synthetic_mesh([
            ("horse_body", "warhorse_01", 1, (0, 1, 2)),
        ])

        shas = {
            "body": _store_media_blob(cfg, body_bytes),
            "bow": _store_media_blob(cfg, bow_bytes),
            "lance": _store_media_blob(cfg, lance_bytes),
            "gun": _store_media_blob(cfg, gun_bytes),
            "mount": _store_media_blob(cfg, mount_bytes),
        }

        conn.execute(
            "INSERT INTO mods (mod_id, name, version, engine, tier) VALUES (?, ?, ?, ?, ?)",
            ("vanilla@m2tw", "vanilla", "1.0", "m2tw", "official_base"),
        )

        def _reg(sha: str, rel_path: str, rf: str, wgroups: list[str], can_decomp: bool = True) -> None:
            conn.execute("INSERT OR IGNORE INTO blobs (sha256, vault, size) VALUES (?, ?, ?)", (sha, "media", 128))
            conn.execute("INSERT INTO files (mod_id, rel_path, sha256) VALUES (?, ?, ?)", ("vanilla@m2tw", rel_path, sha))
            meta = {
                "sample_rel_path": rel_path,
                "rig_family": rf,
                "can_decompose": can_decomp,
                "soldier_triangles": 100,
                "body_groups": ["head"] if rf != "non_humanoid_mount" else ["horse_body"],
                "weapon_kit_groups": wgroups,
            }
            conn.execute(
                "INSERT OR REPLACE INTO atoms (sha256, engine, kind, format_id, meta_json) VALUES (?, ?, ?, ?, ?)",
                (sha, "m2tw", "geometry", "m2tw_mesh", json.dumps(meta)),
            )

        _reg(shas["body"], "data/unit_models/test_body_lod0.mesh", "m2tw_humanoid", ["primaryactive0"])
        _reg(shas["bow"], "data/unit_models/test_longbow_lod0.mesh", "m2tw_humanoid", ["primaryactive0"])
        _reg(shas["lance"], "data/unit_models/test_lance_lod0.mesh", "m2tw_humanoid", ["primaryactive0"])
        _reg(shas["gun"], "data/unit_models/test_arquebus_lod0.mesh", "m2tw_humanoid", ["primaryactive0"])
        _reg(shas["mount"], "data/unit_models/mounts/test_warhorse_lod0.mesh", "non_humanoid_mount", [], can_decomp=False)

        for sk_name in ("mtw2_swordsman", "mtw2_bowman", "mtw2_hr_lance", "mtw2_hr_bow", "fs_heavy_horse"):
            doc_str = json.dumps({"name": sk_name, "slots": {"stand_a_idle": f"{sk_name}_idle.cas"}, "cas_paths": []})
            r_sha = hashlib.sha256(f"skeleton:{sk_name}".encode("utf-8")).hexdigest()
            conn.execute(
                "INSERT INTO config_records (record_sha256, engine, kind, record_key, doc_json) VALUES (?, ?, ?, ?, ?)",
                (r_sha, "m2tw", "skeleton", sk_name, doc_str),
            )
        conn.commit()
        conn.close()
        return cfg, shas

    def test_dual_track_filtering_and_preview_modes(self) -> None:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
            cfg, shas = self._build_temp_env(tmpdir)

            # 1. Skeleton track filtering
            inf_skels = list_composer_skeletons(cfg, track="infantry")
            self.assertEqual([s["name"] for s in inf_skels["skeletons"]], ["mtw2_bowman", "mtw2_swordsman"])
            cav_skels = list_composer_skeletons(cfg, track="cavalry")
            self.assertEqual([s["name"] for s in cav_skels["skeletons"]], ["mtw2_hr_bow", "mtw2_hr_lance"])

            # 2. Skeleton-linked weapon filtering
            bow_parts = list_composer_parts(cfg, category="weapon_kit", skeleton="mtw2_bowman")
            self.assertEqual([it.get("base_name", it["name"]) for it in bow_parts["items"]], ["test_longbow"])
            self.assertEqual(bow_parts["compatible_weapon_types"], ["bow", "quiver", "sword"])

            # Requesting incompatible weapon_type with skeleton yields 0 results
            bow_gun = list_composer_parts(cfg, category="weapon_kit", skeleton="mtw2_bowman", weapon_type="gun")
            self.assertEqual(bow_gun["total"], 0)

            lance_parts = list_composer_parts(cfg, category="weapon_kit", skeleton="mtw2_hr_lance")
            self.assertEqual([it.get("base_name", it["name"]) for it in lance_parts["items"]], ["test_lance"])

            # 3. Preview: Infantry-only
            res_inf = preview_composed_3d(cfg, {
                "body_mesh_sha": shas["body"],
                "infantry_track": {
                    "enabled": True,
                    "skeleton": "mtw2_bowman",
                    "extra_parts": [
                        {"mesh_sha": shas["bow"], "name": "longbow", "weapon_type": "bow"},
                        {"mesh_sha": shas["gun"], "name": "arquebus", "weapon_type": "gun"},
                    ],
                    "keep_base_weapons": False,
                },
                "cavalry_track": {
                    "enabled": False,
                    "skeleton": "mtw2_hr_lance",
                    "mount_mesh_sha": shas["mount"],
                    "extra_parts": [],
                },
            })
            self.assertIsNone(res_inf["mount_geometry"])
            self.assertIsNotNone(res_inf["infantry_preview"])
            self.assertIsNone(res_inf["cavalry_preview"])
            self.assertTrue(res_inf["tracks"]["infantry"]["enabled"])
            self.assertFalse(res_inf["tracks"]["cavalry"]["enabled"])
            self.assertEqual(res_inf["tracks"]["infantry"]["applied_extra_count"], 1)
            self.assertEqual(res_inf["tracks"]["infantry"]["skipped_incompatible"], ["arquebus"])

            # 4. Preview: Cavalry-only
            res_cav = preview_composed_3d(cfg, {
                "body_mesh_sha": shas["body"],
                "infantry_track": {"enabled": False, "skeleton": "mtw2_swordsman", "extra_parts": []},
                "cavalry_track": {
                    "enabled": True,
                    "skeleton": "mtw2_hr_lance",
                    "mount_mesh_sha": shas["mount"],
                    "extra_parts": [{"mesh_sha": shas["lance"], "name": "lance", "weapon_type": "spear"}],
                    "keep_base_weapons": False,
                },
            })
            self.assertIsNotNone(res_cav["mount_geometry"])
            self.assertIsNone(res_cav["infantry_preview"])
            self.assertIsNotNone(res_cav["cavalry_preview"])
            self.assertFalse(res_cav["tracks"]["infantry"]["enabled"])
            self.assertTrue(res_cav["tracks"]["cavalry"]["enabled"])
            self.assertEqual(res_cav["tracks"]["cavalry"]["applied_extra_count"], 1)

            # 5. Preview: Both parallel tracks enabled
            res_both = preview_composed_3d(cfg, {
                "body_mesh_sha": shas["body"],
                "infantry_track": {
                    "enabled": True,
                    "skeleton": "mtw2_bowman",
                    "extra_parts": [{"mesh_sha": shas["bow"], "name": "longbow", "weapon_type": "bow"}],
                    "keep_base_weapons": False,
                },
                "cavalry_track": {
                    "enabled": True,
                    "skeleton": "mtw2_hr_lance",
                    "mount_mesh_sha": shas["mount"],
                    "extra_parts": [{"mesh_sha": shas["lance"], "name": "lance", "weapon_type": "spear"}],
                    "keep_base_weapons": False,
                },
            })
            self.assertIsNotNone(res_both["mount_geometry"])
            self.assertIsNotNone(res_both["infantry_preview"])
            self.assertIsNotNone(res_both["cavalry_preview"])
            self.assertTrue(res_both["tracks"]["infantry"]["enabled"])
            self.assertTrue(res_both["tracks"]["cavalry"]["enabled"])

            # 6. FastAPI endpoints via create_app()
            app = create_app(str(Path(tmpdir) / "factory.config.json"))
            route_map = {getattr(r, "path", None): r.endpoint for r in app.routes if hasattr(r, "endpoint")}

            r_sk = route_map["/api/composer/skeletons"](track="cavalry", category="")
            self.assertEqual([s["name"] for s in r_sk["skeletons"]], ["mtw2_hr_bow", "mtw2_hr_lance"])

            r_pt = route_map["/api/composer/parts"](
                category="weapon_kit", q="", mod_id="", culture="", rig_family="",
                weapon_type="", skeleton="mtw2_bowman", track="infantry", limit=24, offset=0,
            )
            self.assertEqual([it.get("base_name", it["name"]) for it in r_pt["items"]], ["test_longbow"])

            r_pv = route_map["/api/composer/preview3d"]({
                "body_mesh_sha": shas["body"],
                "infantry_track": {"enabled": True, "skeleton": "mtw2_bowman", "extra_parts": []},
                "cavalry_track": {"enabled": True, "skeleton": "mtw2_hr_lance", "mount_mesh_sha": shas["mount"], "extra_parts": []},
            })
            self.assertTrue(r_pv["tracks"]["infantry"]["enabled"])
            self.assertTrue(r_pv["tracks"]["cavalry"]["enabled"])

            r_html = route_map["/composer"]()
            for marker in ("chkTrackInfantry", "chkTrackCavalry", "step-infantry", "step-cavalry", "infSkelSel", "cavSkelSel"):
                self.assertIn(marker, r_html)


if __name__ == "__main__":
    unittest.main()
