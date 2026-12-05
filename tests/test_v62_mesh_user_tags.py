import tempfile
import unittest
from pathlib import Path

from m2tw_core.runtime_db import RuntimeDB


class TestMeshUserTags(unittest.TestCase):
    def test_runtime_db_upsert_and_list_mesh_tags(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            rdb = RuntimeDB(Path(tmp) / "runtime.db")
            saved = rdb.upsert_mesh_tag(
                "AABBCC112233",
                culture="northern_european",
                armour_tier="ug1_mail",
                tags=["knight", "english"],
                note="Mail hauberk",
            )
            self.assertEqual(saved["mesh_sha256"], "aabbcc112233")
            self.assertEqual(saved["culture"], "northern_european")
            self.assertEqual(saved["armour_tier"], "ug1_mail")
            self.assertEqual(saved["tags"], ["english", "knight"])

            all_tags = rdb.list_mesh_tags()
            self.assertIn("aabbcc112233", all_tags)
            self.assertEqual(all_tags["aabbcc112233"]["culture"], "northern_european")

    def test_composer_html_removed_fake_skin_tier_and_added_custom_tag_ui(self) -> None:
        html = (Path(__file__).resolve().parents[1] / "shells" / "web" / "static" / "composer.html").read_text(encoding="utf-8")
        self.assertNotIn('id="skinTier"', html)
        self.assertNotIn('id="skinTint"', html)
        self.assertIn('id="bodyTagFilterSel"', html)
        self.assertIn('id="meshTagCulture"', html)
        self.assertIn('id="meshTagArmour"', html)
        self.assertIn("/api/composer/mesh-tags", html)


if __name__ == "__main__":
    unittest.main()
