import os
import unittest
from unittest import mock

from shells.web.api import create_app


class TestAppModes(unittest.TestCase):
    def _health(self, env: dict[str, str]) -> dict:
        with mock.patch.dict(os.environ, env, clear=False):
            app = create_app()
            route = next(r for r in app.routes if getattr(r, "path", "") == "/api/health")
            return route.endpoint()

    def test_single_user_default_mode(self) -> None:
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("M2EX_APP_MODE", None)
            os.environ.pop("M2EX_SHOWCASE_READONLY", None)
            app = create_app()
            route = next(r for r in app.routes if getattr(r, "path", "") == "/api/health")
            h = route.endpoint()
            self.assertEqual(h["app_mode"], "single_user")
            self.assertFalse(h["auth_required"])
            self.assertFalse(h["showcase_readonly"])

    def test_multi_user_mode(self) -> None:
        h = self._health({"M2EX_APP_MODE": "multi_user", "M2EX_SHOWCASE_READONLY": "0"})
        self.assertEqual(h["app_mode"], "multi_user")
        self.assertTrue(h["auth_required"])
        self.assertFalse(h["showcase_readonly"])

    def test_demo_mode_and_legacy_showcase_env(self) -> None:
        h1 = self._health({"M2EX_APP_MODE": "demo"})
        self.assertEqual(h1["app_mode"], "demo")
        self.assertTrue(h1["showcase_readonly"])

        with mock.patch.dict(os.environ, {"M2EX_SHOWCASE_READONLY": "1"}, clear=False):
            os.environ.pop("M2EX_APP_MODE", None)
            app = create_app()
            route = next(r for r in app.routes if getattr(r, "path", "") == "/api/health")
            h2 = route.endpoint()
            self.assertEqual(h2["app_mode"], "demo")
            self.assertTrue(h2["showcase_readonly"])


if __name__ == "__main__":
    unittest.main()
