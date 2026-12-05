"""Unit tests for v0.4: M2TW .mesh binary parser, i18n UTF-16LE, units_spec.json compiler, and fetch-url guard."""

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
from m2tw_core.fonts import generate_m2ex_font_db
from m2tw_core.i18n import decode_m2tw_text, patch_m2tw_text_file, resolve_unit_strings
from m2tw_mesh.cas_anim import (
    check_mesh_skeleton_compatibility,
    parse_cas_skeleton_bytes,
    parse_descr_skeleton_text,
    validate_skeleton_hit_events,
)
from m2tw_indexer.parsers.edu import parse_edu_text
from m2tw_mesh.mesh import (
    classify_mesh_rig_bytes,
    classify_submesh_role,
    grade_mesh_detail,
    parse_mesh_bytes,
)
from orchestrator.project import build_project, init_project


def _make_synthetic_mesh(tri_count: int) -> bytes:
    """Build a minimal valid M2TW Boost-binary .mesh payload with 1 group & tri_count triangles."""
    hdr = b"\x16\x00\x00\x00serialization::archive\x03\x04\x04\x04\x08" + (b"\x00" * 52)
    g = b"torso"
    s = b"torso_01"
    body = struct.pack("<I", len(g)) + g + struct.pack("<I", len(s)) + s + b"\x00\x00"
    body += struct.pack("<I", tri_count)
    # Build tri_count triangles referencing vertices 0..(tri_count)
    idxs = []
    for t in range(tri_count):
        v0 = t % 60000
        idxs.extend((v0, (v0 + 1) % 60000, (v0 + 2) % 60000))
    body += struct.pack(f"<{len(idxs)}H", *idxs)
    return hdr + body + (b"\x00" * 32)


def _put_bytes(raw: bytes, objects_root: Path) -> str:
    digest = hashlib.sha256(raw).hexdigest()
    dst = object_path(objects_root, digest)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(raw)
    return digest


def _make_synthetic_mesh_with_rig(
    groups: list[tuple[str, str, int]],
    bone_pairs: list[tuple[int, int]],
) -> bytes:
    """Build a synthetic Boost-binary .mesh with SoA positions + 4-byte bone indices."""
    hdr = b"\x16\x00\x00\x00serialization::archive\x03\x04\x04\x04\x08" + (b"\x00" * 52)
    body = bytearray()
    v_cursor = 0
    for idx, (grp, name, tri_count) in enumerate(groups):
        gb = grp.encode("ascii")
        nb = name.encode("ascii")
        body += struct.pack("<I", len(gb)) + gb
        body += struct.pack("<I", len(nb)) + nb
        body += struct.pack("<I", tri_count)
        for t in range(tri_count):
            v0 = v_cursor % len(bone_pairs)
            v1 = (v_cursor + 1) % len(bone_pairs)
            v2 = (v_cursor + 2) % len(bone_pairs)
            body += struct.pack("<3H", v0, v1, v2)
            v_cursor += 3
    vcount = len(bone_pairs)
    tail = bytearray()
    tail += struct.pack("<I", vcount)
    for vi in range(vcount):
        tail += struct.pack("<3f", 0.1 * (vi + 1), 0.2 * (vi + 1), 0.3)
    tail += struct.pack("<I", vcount)
    for b1, b2 in bone_pairs:
        tail += struct.pack("<4B", 0, b1, b2, 0)
    return hdr + bytes(body) + bytes(tail)


class TestV04MeshI18nAndCompiler(unittest.TestCase):
    def test_mesh_parser_and_grading(self) -> None:
        m_hi = _make_synthetic_mesh(4200)
        info = parse_mesh_bytes(m_hi)
        self.assertTrue(info["valid"])
        self.assertEqual(info["soldier_triangles"], 4200)
        self.assertEqual(grade_mesh_detail(info["soldier_triangles"]), "S")
        self.assertEqual(grade_mesh_detail(2100), "A")
        self.assertEqual(grade_mesh_detail(1400), "B")
        self.assertEqual(grade_mesh_detail(750), "C")

    def test_mesh_rig_classification(self) -> None:
        # 1. Standard humanoid: head on bone 6, weapon on bone 20, max_bone=20
        std = _make_synthetic_mesh_with_rig(
            [("head", "h_01", 1), ("primaryactive0", "sword_0", 1)],
            [(4, 6), (4, 6), (4, 6), (0, 20), (0, 20), (20, 20)],
        )
        r_std = classify_mesh_rig_bytes(std)
        self.assertEqual(r_std["rig_family"], "humanoid_std")
        self.assertTrue(r_std["can_decompose"])
        self.assertFalse(r_std["lock_whole_mesh"])
        self.assertIn(6, r_std["head_bones"])
        self.assertIn(20, r_std["weapon_bones"])

        # 2. Extended humanoid: head on bone 6, extra bone 22
        ext = _make_synthetic_mesh_with_rig(
            [("head", "h_01", 1), ("quiver", "q_01", 1)],
            [(4, 6), (4, 6), (4, 6), (255, 22), (255, 22), (255, 22)],
        )
        r_ext = classify_mesh_rig_bytes(ext)
        self.assertEqual(r_ext["rig_family"], "humanoid_ext")
        self.assertTrue(r_ext["can_decompose"])
        self.assertTrue(r_ext["uses_255_sentinel"])

        # 3. Head shifted (missing bone 6, bound to 5) -> locked
        shifted = _make_synthetic_mesh_with_rig(
            [("head", "h_01", 1)],
            [(255, 5), (255, 5), (255, 5)],
        )
        r_sh = classify_mesh_rig_bytes(shifted)
        self.assertEqual(r_sh["rig_family"], "humanoid_head_shifted")
        self.assertFalse(r_sh["can_decompose"])
        self.assertTrue(r_sh["lock_whole_mesh"])

        # 4. Anomalous max_bone=254 -> locked
        anom = _make_synthetic_mesh_with_rig(
            [("head", "h_01", 1)],
            [(127, 254), (111, 254), (255, 254)],
        )
        r_an = classify_mesh_rig_bytes(anom)
        self.assertEqual(r_an["rig_family"], "anomalous_rig")
        self.assertTrue(r_an["lock_whole_mesh"])

        # 5. Non-humanoid prop (no head) -> locked
        prop = _make_synthetic_mesh_with_rig(
            [("body", "horse_01", 1)],
            [(4, 4), (2, 3), (0, 1)],
        )
        r_prop = classify_mesh_rig_bytes(prop)
        self.assertEqual(r_prop["rig_family"], "non_humanoid_or_prop")
        self.assertTrue(r_prop["lock_whole_mesh"])

    def test_cas_skeleton_parser_and_compatibility(self) -> None:
        # Build synthetic humanoid .cas with 21 bones (bone_head at index 6)
        bones = [
            "bone_pelvis", "bone_RThigh", "bone_Rlowerleg", "bone_Rfoot",
            "bone_abs", "bone_torso", "bone_head", "bone_cloak_top",
            "bone_cloak_mid", "bone_cloak_bottom", "bone_Rupperarm", "bone_Relbow",
            "bone_Rhand", "bone_Lupperarm", "bone_Lelbow", "bone_Lhand",
            "bone_LThigh", "bone_Llowerleg", "bone_Lfoot", "bone_Lweapon", "bone_Rweapon",
        ]
        cas_bytes = struct.pack("<fII", 3.21, 38, len(bones)) + b"\x00".join(b.encode("ascii") for b in bones) + b"\x00"
        skel_info = parse_cas_skeleton_bytes(cas_bytes, rel_path="data/animations/MTW2_Sword.cas")
        self.assertTrue(skel_info["valid"])
        self.assertEqual(skel_info["bone_count"], 21)
        self.assertEqual(skel_info["skeleton_family"], "humanoid")
        self.assertEqual(skel_info["head_bone_indices"], [6])

        std_mesh = {"rig_family": "humanoid_std", "max_bone": 20, "head_bones": [6, 4]}
        ok_std, _ = check_mesh_skeleton_compatibility(std_mesh, skel_info)
        self.assertTrue(ok_std)

        mount_mesh = {"rig_family": "non_humanoid_mount", "max_bone": 22, "head_bones": [4]}
        ok_mnt, reason_mnt = check_mesh_skeleton_compatibility(mount_mesh, skel_info)
        self.assertFalse(ok_mnt)
        self.assertIn("max_bone=22 >= skeleton bone_count=21", reason_mnt or "")

        parsed_ds = parse_descr_skeleton_text("type MTW2_Sword\nanim default data/animations/MTW2_Sword.cas\n")
        self.assertEqual(parsed_ds["mtw2_sword"]["default_cas"], "data/animations/MTW2_Sword.cas")

        skel_txt = (
            "type MTW2_Test\n"
            "anim eager_attack_centre_stab_success data/animations/a.cas -fr -id: 0.1, 0.2, 1.0 -if:15 -evt:data/animations/a.evt\n"
            "anim eager_attack_centre_slash_success data/animations/b.cas -fr\n"
        )
        hit_issues = validate_skeleton_hit_events(skel_txt)
        self.assertEqual(len(hit_issues), 1)
        self.assertEqual(hit_issues[0]["slot"], "eager_attack_centre_slash_success")
        self.assertIn("-evt", hit_issues[0]["message"])

        # Submesh role classification: cosmetic vs structural attachment vs weapon_kit
        self.assertEqual(
            classify_submesh_role("attachments", "ln_gothic_plate_shoulder_armor", tri_count=332)["role"],
            "cosmetic_attachment",
        )
        self.assertEqual(
            classify_submesh_role("attachments3", "teeth", tri_count=24, bones_used=(6,))["role"],
            "body_structural",
        )
        self.assertEqual(
            classify_submesh_role("primaryactive0", "musket_30", tri_count=78)["role"],
            "weapon_kit",
        )

    def test_i18n_native_title_and_utf16_patch(self) -> None:
        strs = resolve_unit_strings(
            dict_key="prussian_musketeer",
            native_name="Preußische Musketiere",
            i18n_map={
                "zh-TW": {"name": "普魯士藍衣火槍手", "desc": "精銳線列火槍步兵。"},
                "ja": {"name": "プロイセン銃士隊", "desc": "精鋭プロイセン戦列銃士。"},
            },
            ui_lang="zh-TW",
            title_mode="native",
        )
        self.assertEqual(strs["prussian_musketeer"], "Preußische Musketiere")
        self.assertIn("【普魯士藍衣火槍手】", strs["prussian_musketeer_descr"])

        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "export_units.txt"
            patch_m2tw_text_file(p, strs)
            raw = p.read_bytes()
            self.assertTrue(raw.startswith(b"\xff\xfe"))
            decoded = decode_m2tw_text(raw)
            self.assertIn("{prussian_musketeer}Preußische Musketiere", decoded)

    def test_font_db_generation(self) -> None:
        db = generate_m2ex_font_db("zh-TW", serif_rel="data/fonts/NotoSerifTC-Regular.ttf", sans_rel="data/fonts/NotoSansTC-Regular.ttf")
        self.assertEqual(db.count("FT_FONT "), 7)

    def test_end_to_end_units_spec_compiler_shared_and_per_faction(self) -> None:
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

            base_edu = (
                "type Base Spearmen\n"
                "dictionary base_spearmen\n"
                "category infantry\n"
                "class spearmen\n"
                "soldier base_spear_m, 100, 0, 1\n"
                "stat_pri 8, 2, no, 0, 0, melee, melee_simple, piercing, spear, 25, 1\n"
                "stat_sec 0, 0, no, 0, 0, no, melee_simple, blunt, none, 25, 1\n"
                "stat_pri_armour 4, 4, 3, metal\n"
                "stat_mental 7, normal, trained\n"
                "stat_cost 1, 350, 120, 50, 50, 350\n"
                "ownership france, teutonic_order\n"
            ).encode("utf-8")
            base_edb = (
                "building barracks\n{\n  levels town_watch\n  {\n    town_watch city requires factions { france, teutonic_order, }\n"
                "    {\n      capability\n      {\n      }\n    }\n  }\n}\n"
            ).encode("utf-8")
            base_mdb = (
                "22 serialization::archive 3 0 0\n"
                "1\n"
                "12 base_spear_m\n"
                "1 1\n"
                "31 unit_models/base_spear_lod0.mesh 121\n"
            ).encode("utf-8")
            base_txt = b"\xff\xfe" + "{base_spearmen}Base Spearmen\r\n".encode("utf-16-le")

            base_idx = {
                "schema": "m2ex-mod-index/v1",
                "mod_id": "Base@1.0",
                "mod_name": "Base",
                "version": "1.0",
                "tier": "mod",
                "files": {
                    "data/export_descr_unit.txt": {"sha256": _put_bytes(base_edu, cfg.data_objects_dir), "size": len(base_edu), "vault": "data"},
                    "data/export_descr_buildings.txt": {"sha256": _put_bytes(base_edb, cfg.data_objects_dir), "size": len(base_edb), "vault": "data"},
                    "data/unit_models/battle_models.modeldb": {"sha256": _put_bytes(base_mdb, cfg.data_objects_dir), "size": len(base_mdb), "vault": "data"},
                    "data/text/export_units.txt": {"sha256": _put_bytes(base_txt, cfg.data_objects_dir), "size": len(base_txt), "vault": "data"},
                },
            }
            (cfg.indexes_dir / "Base@1.0.json").write_text(json.dumps(base_idx, indent=2), encoding="utf-8")

            # Source donor mod with 17c musketeer + mesh
            donor_edu = (
                "type Prussian Musketeers\n"
                "dictionary prussian_musketeers\n"
                "category infantry\n"
                "class missile\n"
                "soldier musk_17c, 120, 0, 1\n"
                "stat_pri 15, 3, musket_shot, 130, 30, missile, missile_gunpowder, piercing, none, 25, 1\n"
                "stat_sec 7, 2, no, 0, 0, melee, melee_blade, piercing, sword, 25, 1\n"
                "stat_pri_armour 3, 4, 0, leather\n"
                "stat_mental 8, disciplined, trained\n"
                "stat_cost 1, 600, 190, 70, 80, 600\n"
                "ownership brandenburg\n"
            ).encode("utf-8")
            donor_mdb = (
                "22 serialization::archive 3 0 0\n"
                "1\n"
                "8 musk_17c\n"
                "1 1\n"
                "29 unit_models/musk_17c_lod0.mesh 121\n"
            ).encode("utf-8")
            donor_mesh = _make_synthetic_mesh(2400)
            donor_idx = {
                "schema": "m2ex-mod-index/v1",
                "mod_id": "Mod1648@2.0",
                "mod_name": "Mod1648",
                "version": "2.0",
                "tier": "mod",
                "files": {
                    "data/export_descr_unit.txt": {"sha256": _put_bytes(donor_edu, cfg.data_objects_dir), "size": len(donor_edu), "vault": "data"},
                    "data/unit_models/battle_models.modeldb": {"sha256": _put_bytes(donor_mdb, cfg.data_objects_dir), "size": len(donor_mdb), "vault": "data"},
                    "data/unit_models/musk_17c_lod0.mesh": {"sha256": _put_bytes(donor_mesh, cfg.media_objects_dir), "size": len(donor_mesh), "vault": "media"},
                },
            }
            (cfg.indexes_dir / "Mod1648@2.0.json").write_text(json.dumps(donor_idx, indent=2), encoding="utf-8")

            cat = {
                "schema": "m2ex-units-catalog/v3",
                "units": {
                    "Mod1648__prussian_musketeers": {
                        "source_mod": "Mod1648@2.0",
                        "original_type": "Prussian Musketeers",
                        "dictionary": "prussian_musketeers",
                        "orig_name": "Musketiere",
                        "ownership": ["brandenburg"],
                    }
                },
            }
            (cfg.catalog_dir / "units_catalog.json").write_text(json.dumps(cat, indent=2), encoding="utf-8")

            pdir = cfg.projects_dir / "my-30yw"
            init_project(pdir, "Base@1.0", cfg, git_init=False)
            spec = {
                "schema": "m2ex-unit-layer/v1",
                "base_overrides": [
                    {"base_unit_type": "Base Spearmen", "stat_overrides": {"armour": 9}}
                ],
                "added_units": [
                    {
                        "id": "line_musketeer",
                        "source_asset_id": "Mod1648__prussian_musketeers",
                        "naming_mode": "per_faction",
                        "factions": [
                            {
                                "faction_id": "teutonic_order",
                                "native_name": "Preußische Musketiere",
                                "i18n": {"zh-TW": {"name": "普魯士火槍手", "desc": "普魯士精銳火槍。"}},
                                "stat_overrides": {"pri_ammo": 45},
                            },
                            {
                                "faction_id": "france",
                                "native_name": "Mousquetaires du Roi",
                                "i18n": {"zh-TW": {"name": "法王火槍衛隊", "desc": "法蘭西王室火槍。"}},
                                "stat_overrides": {"pri_attack": 19},
                            },
                        ],
                        "recruit": {"building_chain": "barracks", "initial_pool": 2, "max_pool": 4},
                    }
                ],
            }
            (pdir / "layers" / "01_core_tuning" / "units_spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")

            out_dir = root / "assembled"
            rep = build_project(pdir, "dev", cfg, output_override=out_dir)
            uc = rep.unit_compile
            self.assertEqual(uc["base_overrides_applied"], 1)
            self.assertEqual(uc["added_edu_entries"], 2)  # per_faction -> 2 EDU entries
            self.assertEqual(uc["modeldb_entries_added"], 1)  # sharing 1 modeldb entry -> 0 extra VRAM!
            self.assertEqual(uc["assets_copied"], 1)
            self.assertEqual(uc["edb_pools_added"], 2)

            # Verify compiled EDU, EDB, modeldb, and UTF-16 export_units.txt
            compiled_units = parse_edu_text((out_dir / "data" / "export_descr_unit.txt").read_text(encoding="latin-1"))
            self.assertEqual(len(compiled_units), 3)
            by_dict = {u["dictionary"]: u for u in compiled_units}
            self.assertEqual(by_dict["base_spearmen"]["stats"]["armour"], 9)
            self.assertEqual(by_dict["line_musketeer_teutonic_order"]["stats"]["pri_ammo"], 45)
            self.assertEqual(by_dict["line_musketeer_france"]["stats"]["pri_attack"], 19)
            self.assertTrue((out_dir / "data" / "unit_models" / "musk_17c_lod0.mesh").is_file())

            txt_dec = decode_m2tw_text((out_dir / "data" / "text" / "export_units.txt").read_bytes())
            self.assertIn("{line_musketeer_teutonic_order}Preußische Musketiere", txt_dec)
            self.assertIn("【普魯士火槍手】", txt_dec)
            self.assertIn("{line_musketeer_france}Mousquetaires du Roi", txt_dec)


if __name__ == "__main__":
    unittest.main()
