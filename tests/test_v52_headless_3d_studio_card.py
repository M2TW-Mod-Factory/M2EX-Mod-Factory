import io
import unittest
from pathlib import Path

from PIL import Image

from m2tw_core.config import FactoryConfig
from m2tw_studio.studio import render_headless_studio_card_pair


class TestHeadless3DStudioCard(unittest.TestCase):
    def test_render_headless_studio_card_pair_from_real_mesh_if_present(self) -> None:
        cfg = FactoryConfig.load()
        obj_root = cfg.media_vault / "objects"
        mesh_sha = "400a0289d4b183459a394174854889d73a9a3a3f74f8376d79cff90b97093f0b"
        tex_sha = "c1000a47a1cee1d9d95867290c870bc71ced0fa4647cfec4a4a7e57d3e8bf070"
        att_sha = "94c9cc6bd745f12838e0e4fe99319d9347fdf7e7c060d46f895b52d7f998be5c"
        mesh_p = obj_root / mesh_sha[:2] / mesh_sha
        tex_p = obj_root / tex_sha[:2] / tex_sha
        if not (mesh_p.is_file() and tex_p.is_file()):
            self.skipTest("Live CAS vault blobs not present in this environment")
        att_p = obj_root / att_sha[:2] / att_sha
        out = render_headless_studio_card_pair(
            mesh_p.read_bytes(),
            tex_p.read_bytes(),
            att_tex_bytes=att_p.read_bytes() if att_p.is_file() else None,
            category="infantry",
        )
        im_small = Image.open(io.BytesIO(out["card_48x64"]))
        im_info = Image.open(io.BytesIO(out["card_160x210"]))
        self.assertEqual(im_small.size, (48, 64))
        self.assertEqual(im_info.size, (160, 210))
        self.assertEqual(im_small.mode, "RGBA")
        self.assertEqual(im_info.mode, "RGBA")

        # Cavalry with mount compositing
        m_mesh = obj_root / "a3" / "a3d2a6231d9ad0089052073c19a0f3011067c18c40247d57c4e72ee0f4fd9a87"
        m_tex = obj_root / "c1" / "c136afa975dcf9b44c545e1c8de49075851d6613137b25be524794400291afdf"
        if m_mesh.is_file() and m_tex.is_file():
            cav = render_headless_studio_card_pair(
                mesh_p.read_bytes(),
                tex_p.read_bytes(),
                att_tex_bytes=att_p.read_bytes() if att_p.is_file() else None,
                mount_mesh_bytes=m_mesh.read_bytes(),
                mount_tex_bytes=m_tex.read_bytes(),
                category="cavalry",
            )
            self.assertEqual(Image.open(io.BytesIO(cav["card_48x64"])).size, (48, 64))
            self.assertEqual(Image.open(io.BytesIO(cav["card_160x210"])).size, (160, 210))


if __name__ == "__main__":
    unittest.main()
