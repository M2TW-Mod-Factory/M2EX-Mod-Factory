"""Tests for Web Showcase i18n switcher (`zh-TW` / `en` / `ja`) and `/static/{asset_name}` serving."""

from __future__ import annotations

import unittest
from pathlib import Path

from shells.web.api import STATIC_DIR, create_app


class WebI18nTest(unittest.TestCase):
    def test_static_i18n_js_and_pages_wired(self) -> None:
        i18n_js = STATIC_DIR / "i18n.js"
        self.assertTrue(i18n_js.is_file())
        js_txt = i18n_js.read_text(encoding="utf-8")
        for lang in ('"zh-TW"', '"en"', '"ja"'):
            self.assertIn(lang, js_txt)
        self.assertIn("setUiLang", js_txt)

        for html_name in ("index.html", "composer.html", "buildings.html", "campaign.html", "voice.html"):
            p = STATIC_DIR / html_name
            self.assertTrue(p.is_file(), f"Missing {html_name}")
            txt = p.read_text(encoding="utf-8")
            self.assertIn('/static/i18n.js', txt, f"{html_name} missing /static/i18n.js")

        idx_txt = (STATIC_DIR / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="uiLangSel"', idx_txt)
        self.assertIn('id="btnOpenManual"', idx_txt)
        self.assertIn('id="btnOpenCopyright"', idx_txt)
        self.assertIn("openManualModal", idx_txt)

        for doc_name in ("manual.html", "copyright.html"):
            doc_txt = (STATIC_DIR / doc_name).read_text(encoding="utf-8")
            for sec in ('id="sec-zh-TW"', 'id="sec-en"', 'id="sec-ja"'):
                self.assertIn(sec, doc_txt, f"{doc_name} missing {sec}")

    def test_static_asset_route_serves_i18n_js_and_voice_html(self) -> None:
        app = create_app()
        paths = {getattr(r, "path", "") for r in app.routes}
        self.assertIn("/static/{asset_name}", paths)
        self.assertIn("/manual", paths)
        self.assertIn("/copyright", paths)


if __name__ == "__main__":
    unittest.main()
