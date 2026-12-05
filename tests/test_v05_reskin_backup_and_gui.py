"""Unit tests for v0.5: .texture <-> .png, ug0/ug1/ug2 reskinning, heraldry, modeldb clone, incremental backup, and GUI APIs."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import orchestrator  # noqa: F401
from m2tw_core.backup import pack_cloud_backup
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_atlas.reskin import (
    clone_modeldb_block_for_reskin,
    decode_texture_bytes,
    encode_image_to_m2tw_texture,
    extract_texture_to_png,
    generate_ug_reskin_bundle,
    make_tga_unit_card,
    pack_png_to_texture,
)


def _put_bytes(raw: bytes, objects_root: Path) -> str:
    digest = hashlib.sha256(raw).hexdigest()
    dst = object_path(objects_root, digest)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(raw)
    return digest


class TestV05ReskinAndBackup(unittest.TestCase):
    def test_texture_roundtrip_ug_bundle_heraldry_and_tga_card(self) -> None:
        from PIL import Image

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            img = Image.new("RGBA", (128, 128), (110, 110, 120, 255))
            heraldry = Image.new("RGBA", (32, 32), (20, 20, 20, 255))
            heraldry_path = root / "black_eagle.png"
            heraldry.save(heraldry_path)

            tex_bytes = encode_image_to_m2tw_texture(img)
            self.assertEqual(tex_bytes.find(b"DDS "), 48)
            orig_tex = root / "knight_diff.texture"
            orig_tex.write_bytes(tex_bytes)

            # Extract -> PNG -> Pack roundtrip
            png_out = root / "knight_diff.png"
            ext = extract_texture_to_png(orig_tex, png_out)
            self.assertEqual((ext["width"], ext["height"]), (128, 128))
            self.assertTrue(ext["had_m2_header"])

            repacked = root / "knight_repacked.texture"
            pk = pack_png_to_texture(png_out, repacked)
            self.assertEqual(pk["width"], 128)
            dec_im, hdr = decode_texture_bytes(repacked.read_bytes())
            self.assertEqual(dec_im.size, (128, 128))
            self.assertEqual(len(hdr or b""), 48)

            # Generate ug0 / ug1 / ug2 with Prussian blue tint + heraldry emblem
            ug = generate_ug_reskin_bundle(
                tex_bytes,
                root / "ug_out",
                "prussian_guard",
                tint_hex="#1d3557",
                heraldry_path=heraldry_path,
            )
            self.assertEqual(len(ug["variants"]), 3)
            for v in ug["variants"]:
                self.assertTrue(Path(v["texture_path"]).is_file())
                self.assertTrue(Path(v["preview_png"]).is_file())

            # Clone modeldb entry
            tpl = (
                "12 old_knight_m\n"
                "1 1\n"
                "31 unit_models/old_knight_lod0.mesh 121\n"
                "37 unit_models/textures/knight_diff.texture 1\n"
            )
            cloned = clone_modeldb_block_for_reskin(
                tpl,
                "old_knight_m",
                "prussian_guard_ug2",
                "data/unit_models/textures/knight_diff.texture",
                "data/unit_models/custom_reskins/prussian_guard_ug2.texture",
            )
            self.assertTrue(cloned.startswith("18 prussian_guard_ug2\n"))
            self.assertIn("53 unit_models/custom_reskins/prussian_guard_ug2.texture 1", cloned)

            # TGA unit card generation
            card_tga = root / "#prussian_guard.tga"
            cres = make_tga_unit_card(heraldry_path, card_tga)
            self.assertEqual((cres["width"], cres["height"]), (160, 210))
            self.assertTrue(card_tga.is_file())

    def test_incremental_cloud_backup_excludes_official_base(self) -> None:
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

            off_sha = _put_bytes(b"OFFICIAL_VANILLA_DATA" * 10, cfg.media_objects_dir)
            mod_sha = _put_bytes(b"CUSTOM_MOD_TEXTURE_DATA" * 10, cfg.media_objects_dir)

            (cfg.indexes_dir / "vanilla@m2tw.json").write_text(
                json.dumps({
                    "mod_id": "vanilla@m2tw",
                    "tier": "official_base",
                    "files": {"data/vanilla.texture": {"sha256": off_sha, "size": 210, "vault": "media"}},
                }),
                encoding="utf-8",
            )
            (cfg.indexes_dir / "ROCSS@1.0.json").write_text(
                json.dumps({
                    "mod_id": "ROCSS@1.0",
                    "tier": "mod",
                    "files": {
                        "data/vanilla.texture": {"sha256": off_sha, "size": 210, "vault": "media"},
                        "data/custom.texture": {"sha256": mod_sha, "size": 230, "vault": "media"},
                    },
                }),
                encoding="utf-8",
            )

            dry = pack_cloud_backup(cfg, dry_run=True)
            self.assertEqual(dry.total_third_party_objects, 1)  # official excluded!
            self.assertEqual(dry.new_objects_count, 1)

            # Real pack if 7z installed, then second run must be 0 new objects (incremental!)
            from m2tw_core.archive import find_7z

            if find_7z():
                p1 = pack_cloud_backup(cfg, dry_run=False, volume_mb=50)
                self.assertEqual(p1.new_objects_count, 1)
                self.assertTrue(len(p1.archive_files) >= 1)
                p2 = pack_cloud_backup(cfg, dry_run=True)
                self.assertEqual(p2.already_backed_up, 1)
                self.assertEqual(p2.new_objects_count, 0)


if __name__ == "__main__":
    unittest.main()
