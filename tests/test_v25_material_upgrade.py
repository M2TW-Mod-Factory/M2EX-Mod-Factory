"""Tests for v25 atomic material-upgrade & SHA-only `.texture` auto-exporter."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
for pkg in ("m2tw-core", "m2tw-indexer", "m2tw-atlas"):
    p = str(ROOT / "packages" / pkg)
    if p not in sys.path:
        sys.path.insert(0, p)

from m2tw_atlas.material_upgrade import (
    export_upgraded_textures,
    upgrade_diffuse_image,
    upgrade_normal_image,
)
from m2tw_atlas.reskin import decode_texture_bytes, encode_image_to_m2tw_texture
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import DDL, connect


class TestV25MaterialUpgrade(unittest.TestCase):
    def test_diffuse_and_normal_upgrade_preserve_alpha_and_unit_normals(self) -> None:
        diff = Image.new("RGBA", (64, 64), (110, 120, 130, 200))
        up_diff = upgrade_diffuse_image(diff, target_size=128)
        self.assertEqual(up_diff.size, (128, 128))
        self.assertEqual(up_diff.getpixel((32, 32))[3], 200)

        norm = Image.new("RGBA", (64, 64), (150, 128, 230, 100))
        up_norm = upgrade_normal_image(norm, target_size=128, normal_strength=1.4, specular_boost=1.5)
        self.assertEqual(up_norm.size, (128, 128))
        nr, ng, nb, na = up_norm.getpixel((32, 32))
        nx = (nr / 255.0) * 2.0 - 1.0
        ny = (ng / 255.0) * 2.0 - 1.0
        nz = (nb / 255.0) * 2.0 - 1.0
        mag = (nx * nx + ny * ny + nz * nz) ** 0.5
        self.assertAlmostEqual(mag, 1.0, delta=0.05)
        self.assertGreater(na, 100)

    def test_export_upgraded_textures_by_sha256_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            cfg = FactoryConfig.default(dev_root=tpath)
            conn = connect(config=cfg)
            conn.executescript(DDL)
            try:
                conn.execute(
                    "INSERT INTO mods(mod_id, engine, name, tier, official_base) VALUES(?,?,?,?,?)",
                    ("vanilla@m2tw", "m2tw", "Vanilla", "official_base", 1),
                )
                diff_bytes = encode_image_to_m2tw_texture(Image.new("RGBA", (32, 32), (80, 90, 100, 255)))
                norm_bytes = encode_image_to_m2tw_texture(Image.new("RGBA", (32, 32), (140, 128, 240, 90)))
                d_sha = hashlib.sha256(diff_bytes).hexdigest()
                n_sha = hashlib.sha256(norm_bytes).hexdigest()
                p_sha = hashlib.sha256(b"synthetic_parent").hexdigest()

                for sha, raw in ((d_sha, diff_bytes), (n_sha, norm_bytes)):
                    op = object_path(cfg.media_vault / "objects", sha)
                    op.parent.mkdir(parents=True, exist_ok=True)
                    op.write_bytes(raw)
                for sha, rp in ((d_sha, "data/unit_models/test_diff.texture"), (n_sha, "data/unit_models/test_norm.texture")):
                    conn.execute("INSERT INTO blobs(sha256, vault, size) VALUES(?,?,?)", (sha, "media", len(diff_bytes)))
                    conn.execute(
                        "INSERT INTO files(mod_id, rel_path, sha256) VALUES(?,?,?)",
                        ("vanilla@m2tw", rp, sha),
                    )
                conn.execute(
                    "INSERT INTO asset_relations(parent_sha256, child_sha256, relation_type, faction, source_mod_id) VALUES(?,?,?,?,?)",
                    (p_sha, d_sha, "uses_diffuse", "hre", "vanilla@m2tw"),
                )
                conn.execute(
                    "INSERT INTO asset_relations(parent_sha256, child_sha256, relation_type, faction, source_mod_id) VALUES(?,?,?,?,?)",
                    (p_sha, n_sha, "uses_normal", "hre", "vanilla@m2tw"),
                )
                conn.commit()
            finally:
                conn.close()

            out_dir = tpath / "out_mod"
            res = export_upgraded_textures(cfg, out_dir, scope="unit_relations", target_size=64, workers=2)
            self.assertEqual(res["processed_blobs"], 2)
            self.assertEqual(res["written_files"], 2)
            out_d = out_dir / "data/unit_models/test_diff.texture"
            out_n = out_dir / "data/unit_models/test_norm.texture"
            self.assertTrue(out_d.is_file() and out_n.is_file())
            im_d, _ = decode_texture_bytes(out_d.read_bytes())
            im_n, _ = decode_texture_bytes(out_n.read_bytes())
            self.assertEqual(im_d.size, (64, 64))
            self.assertEqual(im_n.size, (64, 64))


if __name__ == "__main__":
    unittest.main()
