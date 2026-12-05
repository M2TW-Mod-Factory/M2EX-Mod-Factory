import os
import unittest
from unittest import mock

from orchestrator.mod_exporter import debug_mod_spec_json
from shells.web.api import create_app


class TestModJsonDebugger(unittest.TestCase):
    def test_catches_syntax_top_level_units_dismount_and_empty_meshes(self) -> None:
        bad_syntax = debug_mod_spec_json('{"edu": ')
        self.assertFalse(bad_syntax["valid"])
        self.assertEqual(bad_syntax["issues"][0]["rule_id"], "json.syntax_error")

        bad_spec = debug_mod_spec_json(
            {
                "edu": {
                    "units": [
                        {
                            "type": "Broken Cav",
                            "dictionary": "Broken_Cav",
                            "category": "cavalry",
                            "class": "heavy",
                            "soldier_model": "missing_cav_model",
                            "can_dismount": True,
                            "dismount_model": "missing_foot_model",
                        }
                    ]
                },
                "modeldb": {
                    "models": {
                        "empty_model": {"name": "empty_model", "meshes": []},
                    }
                },
                "m2ex_modules": {"not_a_real_module": {}},
            }
        )
        self.assertFalse(bad_spec["valid"])
        rule_ids = {i["rule_id"] for i in bad_spec["issues"]}
        self.assertIn("edu.unknown_soldier_model", rule_ids)
        self.assertIn("edu.missing_mount_for_cavalry", rule_ids)
        self.assertIn("edu.missing_dismount_unit", rule_ids)
        self.assertIn("edu.unknown_dismount_model", rule_ids)
        self.assertIn("modeldb.empty_meshes", rule_ids)
        self.assertIn("m2ex.unknown_module", rule_ids)

    def test_valid_spec_and_api_endpoint_even_in_showcase_readonly(self) -> None:
        valid_spec = {
            "schema_version": "m2ex.mod_spec.v1",
            "edu": {
                "units": [
                    {
                        "type": "English Test Mounted Knight",
                        "dictionary": "English_Test_Mounted_Knight",
                        "category": "cavalry",
                        "class": "heavy",
                        "soldier_model": "eng_cav",
                        "mount": "heavy horse",
                        "can_dismount": True,
                        "dismount_unit": "English Test Foot Knight",
                        "dismount_model": "eng_foot",
                    }
                ]
            },
            "modeldb": {
                "models": {
                    "eng_cav": {
                        "name": "eng_cav",
                        "lods": [{"mesh_path": "unit_models/eng_cav.mesh"}],
                        "textures": [{"faction": "england", "diffuse_path": "unit_models/eng.texture"}],
                    },
                    "eng_foot": {
                        "name": "eng_foot",
                        "meshes": ["unit_models/eng_foot.mesh"],
                        "faction_textures": [{"faction": "england", "diffuse": "unit_models/eng.texture"}],
                    },
                }
            },
            "m2ex_modules": {"caps_ex": {"raw_text": "model_battle_source modeldb"}},
        }
        res = debug_mod_spec_json(valid_spec)
        self.assertTrue(res["valid"])
        self.assertEqual(res["summary"]["dismount_pairs"], 1)
        self.assertIn("melee_simple", res["preview"]["edu"])
        self.assertIn("unit_models/eng_cav.mesh", res["preview"]["modeldb"])

        with mock.patch.dict(os.environ, {"M2EX_SHOWCASE_READONLY": "1"}):
            app = create_app()
            route = next(r for r in app.routes if getattr(r, "path", "") == "/api/mod/debug-json")
            out = route.endpoint({"spec": valid_spec})
            self.assertTrue(out["valid"])


if __name__ == "__main__":
    unittest.main()
