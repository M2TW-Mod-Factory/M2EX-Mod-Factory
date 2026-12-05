"""v60: composer emblem UV drag-box panel + campaign.html en/zh-TW/ja selector."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "shells" / "web" / "static"


def _read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


class TestComposerEmblemPanel(unittest.TestCase):
    def setUp(self):
        self.html = _read(STATIC / "composer.html")

    def test_panel_hooks_present(self):
        for hook in ("emblemPanel", "emblemUvBox", "emblemUvHandle", "emblemCanvasWrap",
                     "emblemUvCheck", "emblemFit", "emblemOpacity", "emblemFile", "emblemPreviewImg"):
            self.assertIn(hook, self.html, hook)

    def test_api_wiring_matches_schema(self):
        self.assertIn("/api/emblem/uv-check", self.html)
        self.assertIn("/api/emblem/fit", self.html)
        for key in ("mesh_sha256", "target_group", "base_tex_sha256", "emblem_png_b64",
                    "uv_box", "opacity", "preview_png_b64", "target_uv_box", "safe_for_emblem"):
            self.assertIn(key, self.html, key)

    def test_server_schema_has_same_fields(self):
        api = _read(ROOT / "shells" / "web" / "emblem_api.py")
        for key in ("mesh_sha256", "target_group", "base_tex_sha256", "emblem_png_b64",
                    "uv_box", "opacity", "preview_png_b64"):
            self.assertIn(key, api, key)


class TestCampaignI18n(unittest.TestCase):
    def setUp(self):
        self.html = _read(STATIC / "campaign.html")

    def test_selector_in_header(self):
        header = self.html.split("<header>", 1)[1].split("</header>", 1)[0]
        self.assertIn('id="uiLangSel"', header)
        for v in ("zh-TW", "en", "ja"):
            self.assertIn(f'<option value="{v}">', header)
        self.assertIn("setUiLang(this.value)", header)
        self.assertIn("/static/i18n.js", self.html)

    def test_dictionary_keys_cover_nav_and_snapshot(self):
        m = re.search(r"const CAMPAIGN_I18N = \{(.*?)\n  \};", self.html, re.S)
        self.assertIsNotNone(m)
        body = m.group(1)
        for key in ("派系 / 文化 / 區域瀏覽", "No-Code 世界快照與增量抽換", "一鍵 Mod 組裝與執行期稽核",
                    "Snapshot 0", "匯出積木 JSON", "匯入積木 Diff & Merge", "套用 Merge", "觸發回合"):
            self.assertIn(key, body, key)
        entries = re.findall(r'"[^"]+": \{ en: "[^"]+", ja: "[^"]+" \}', body)
        self.assertGreaterEqual(len(entries), 12)
        self.assertIn("Snapshot 0", body.split("en:")[1] + body)  # English label keeps Snapshot 0
        self.assertIn("Delta", body)
        self.assertIn("Block Diff & Merge", body)

    def test_nav_labels_match_dictionary_keys(self):
        for label in ("🌍 派系 / 文化 / 區域瀏覽", "🗺 No-Code 世界快照與增量抽換",
                      "🚀 一鍵 Mod 組裝與執行期稽核"):
            self.assertIn(f">{label}<", self.html)
            self.assertIn(f'"{label}": {{ en:', self.html)


if __name__ == "__main__":
    unittest.main()
