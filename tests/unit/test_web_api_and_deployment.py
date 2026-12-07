"""Tests for CLI, FastAPI Web Studio, Voice API, and Docker deployment artifacts."""

from __future__ import annotations

import io
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from m2tw_core.config import FactoryConfig
from m2tw_studio.campaign_service import seed_campaign_workspace
from m2tw_studio.voice_studio import build_tts_command
from shells.cli.main import build_parser
from shells.web.api import create_app
from shells.web.campaign_api import api_campaign_export_recipe_zip

REPO_ROOT = Path(__file__).resolve().parents[2]


class TestWebAPIAndDeployment(unittest.TestCase):
    def test_cli_build_parser_succeeds_on_python314(self) -> None:
        parser = build_parser()
        args = parser.parse_args(["doctor", "--strict"])
        self.assertEqual(args.command, "doctor")
        self.assertTrue(args.strict)

    def test_demo_mode_allows_asset_free_recipe_zip_and_blocks_mutations(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = FactoryConfig(
                factory_root=REPO_ROOT,
                data_vault=tmp_path / "data_vault",
                media_vault=tmp_path / "media_vault",
                inbox_dir=tmp_path / "inbox",
                projects_dir=tmp_path / "projects",
            )
            ws = seed_campaign_workspace(cfg, base_mod_id="kingdoms_teutonic_data@official")
            resp = api_campaign_export_recipe_zip({"workspace": ws, "include_runner": True})
            self.assertEqual(resp.status_code, 200)
            zf = zipfile.ZipFile(io.BytesIO(resp.body), "r")
            self.assertIn("recipe.json", zf.namelist())
            self.assertIn("build_mod.py", zf.namelist())
            self.assertIn("install_mod.bat", zf.namelist())
            bat_bytes = zf.read("install_mod.bat")
            self.assertIn(b"\r\n", bat_bytes)
            self.assertIn(b"recipe.json", bat_bytes)
            self.assertIn(b'del /f /q "%~f0"', bat_bytes)

            with patch.dict(os.environ, {"M2EX_APP_MODE": "demo"}):
                app = create_app()
                with TestClient(app) as client:
                    r_mut = client.post("/api/campaign/assemble", json={})
                    self.assertEqual(r_mut.status_code, 403)
                    r_preset = client.get("/api/showcase/england-chaos-preset")
                    self.assertEqual(r_preset.status_code, 200)
                    preset = r_preset.json()
                    self.assertEqual(preset.get("faction"), "england")
                    self.assertTrue(preset.get("units"))
                    r_chaos = client.post("/api/showcase/export-mod-zip", json=preset)
                    self.assertEqual(r_chaos.status_code, 200)
                    czf = zipfile.ZipFile(io.BytesIO(r_chaos.content), "r")
                    self.assertIn("install_mod.bat", czf.namelist())
                    self.assertIn("recipe.json", czf.namelist())
                    self.assertIn("data/export_descr_unit.txt", czf.namelist())
                    edu_txt = czf.read("data/export_descr_unit.txt").decode("utf-8")
                    self.assertIn("can_dismount", edu_txt)
                    self.assertIn("dismount_model   ", edu_txt)
                    self.assertNotIn("dismount_model=", edu_txt)
                    self.assertNotIn("dismount_skeleton=", edu_txt)
                    d_idx = edu_txt.index("dismount_stat_pri")
                    self.assertLess(edu_txt.index("attributes", edu_txt.rfind("type ", 0, d_idx)), d_idx)
                    self.assertLess(d_idx, edu_txt.index("formation", d_idx))
                    self.assertTrue(any(n.startswith("art_pack/data/ui/units/") and n.endswith(".tga") for n in czf.namelist()))
                    self.assertTrue(any(n.startswith("art_pack/data/ui/unit_info/") and n.endswith("_info.tga") for n in czf.namelist()))
                    import json as _json
                    import shutil as _sh
                    cue_bin = _sh.which("cue")
                    if cue_bin:
                        cue_path = Path(__file__).resolve().parents[2] / "schema" / "engines" / "m2ex" / "mod_output_format.cue"
                        unit_cnt = sum(1 for l in edu_txt.splitlines() if l.startswith("type "))
                        doc_file = tmp_path / "cue_check.json"
                        doc_file.write_text(_json.dumps({
                            "schema_version": 1,
                            "engine": "m2ex",
                            "edu": {
                                "include_vanilla_base": unit_cnt >= 400,
                                "unit_count": unit_cnt,
                                "has_dismount_skeleton_attr": "dismount_skeleton=" in edu_txt,
                                "siege_missing_engine": 0,
                                "has_dismount_units": "can_dismount" in edu_txt,
                            },
                            "modeldb": {"present": False},
                            "cfg": {"file_first": "1", "log_level": "* warning", "target_exe": "M2EX.exe"},
                            "art_pack": {"tga_unit_cards": sum(1 for n in czf.namelist() if n.endswith(".tga"))},
                        }), encoding="utf-8")
                        import subprocess
                        proc = subprocess.run([cue_bin, "vet", str(cue_path), str(doc_file), "-d", "#ModOutputCheck"], capture_output=True, text=True)
                        self.assertEqual(proc.returncode, 0, proc.stderr)
                        edu_cue_path = Path(__file__).resolve().parents[2] / "schema" / "engines" / "m2ex" / "edu_unit.cue"
                        stat_rows = []
                        for ln in edu_txt.splitlines():
                            for prefix in ("stat_pri ", "stat_sec ", "dismount_stat_pri "):
                                if ln.startswith(prefix):
                                    parts = [p.strip() for p in ln[len(prefix):].split(",")]
                                    if len(parts) >= 9:
                                        stat_rows.append({
                                            "attack": int(parts[0]),
                                            "charge": int(parts[1]),
                                            "projectile": parts[2],
                                            "range": int(parts[3]),
                                            "ammo": int(parts[4]),
                                            "weapon_type": parts[5],
                                            "tech_type": parts[6],
                                            "damage_type": parts[7],
                                            "sound_type": parts[8],
                                        })
                        self.assertTrue(stat_rows)
                        # Verify projectiles dynamically against vanilla descr_projectile.txt in factory.db
                        from m2tw_core.cas import object_path as _obj_path
                        from m2tw_core.config import FactoryConfig as _FC
                        import sqlite3 as _sq
                        _fcfg = _FC.load()
                        _dbp = _fcfg.data_vault / "db" / "factory.db"
                        if _dbp.is_file():
                            _conn = _sq.connect(str(_dbp))
                            _prows = _conn.execute("SELECT sha256 FROM files WHERE LOWER(rel_path) LIKE '%descr_projectile%'").fetchall()
                            _conn.close()
                            if _prows:
                                valid_proj = {"no"}
                                for (_psha,) in _prows:
                                    _pp = _obj_path(_fcfg.data_objects_dir, _psha)
                                    if _pp.is_file():
                                        _ptxt = _pp.read_text(encoding="utf-8", errors="ignore")
                                        for l in _ptxt.splitlines():
                                            parts_p = l.split()
                                            if len(parts_p) >= 2 and parts_p[0] == "projectile":
                                                valid_proj.add(parts_p[1].strip())
                                for row_s in stat_rows:
                                    self.assertIn(row_s["projectile"], valid_proj, f"Unknown projectile in {row_s}")
                        stat_file = tmp_path / "edu_stats_check.json"
                        for row_s in stat_rows[-30:]:
                            stat_file.write_text(_json.dumps(row_s), encoding="utf-8")
                            p2 = subprocess.run([cue_bin, "vet", str(edu_cue_path), str(stat_file), "-d", "#EduAttackStat"], capture_output=True, text=True)
                            self.assertEqual(p2.returncode, 0, f"{row_s}: {p2.stderr}")
            with patch.dict(os.environ, {"M2EX_APP_MODE": "single"}):
                app_single = create_app()
                with TestClient(app_single) as client_single:
                    self.assertEqual(client_single.get("/api/showcase/england-chaos-preset").status_code, 404)

    def test_voice_api_and_tts_command(self) -> None:
        cmd, stdin_txt = build_tts_command("edge-tts", text="Forward!", output_wav="out.wav")
        self.assertEqual(cmd[1:3], ["-m", "edge_tts"])
        self.assertIsNone(stdin_txt)

        app = create_app()
        with TestClient(app) as client:
            r_eng = client.get("/api/voice/engines")
            self.assertEqual(r_eng.status_code, 200)
            self.assertIn("engines", r_eng.json())

    def test_docker_and_ui_files_exist(self) -> None:
        self.assertTrue((REPO_ROOT / "docker" / "Dockerfile").is_file())
        self.assertTrue((REPO_ROOT / "docker" / "docker-compose.yml").is_file())
        self.assertTrue((REPO_ROOT / "docker" / "docker-compose.simple.yml").is_file())
        composer_html = (REPO_ROOT / "shells" / "web" / "static" / "composer.html").read_text(encoding="utf-8")
        self.assertIn("uStudioMode", composer_html)
        self.assertIn("rig_family", composer_html)


    def test_m2ex_soldiers_variation_and_crowd_spacing_edu(self) -> None:
        from orchestrator.mod_exporter import _serialize_edu_doc

        edu = _serialize_edu_doc(
            {
                "type": "M2EX Mixed Guards",
                "dictionary": "M2EX_Mixed_Guards",
                "category": "infantry",
                "class": "heavy",
                "soldier_model": "feudal_knights",
                "soldier_variants": ["feudal_knights_v1", "feudal_knights_v2"],
                "armour_variants": {"1": ["gothic_knights_v1", "gothic_knights_v2"]},
                "spacing_factor": 0.4,
                "dismount_model": "feudal_knights",
                "dismount_stat_pri": "14, 4, no, 0, 0, melee, melee_simple, slashing, sword, 25, 1",
                "replenish_rate": 15,
                "ownership": ["england"],
            }
        )
        self.assertIn("soldiers         40, 0, 1.0", edu)
        self.assertIn("skeleton     feudal_knights", edu)
        self.assertIn("    default\n    {\n        feudal_knights_v1\n        feudal_knights_v2\n    }", edu)
        self.assertIn("    armour 1\n    {\n        gothic_knights_v1\n        gothic_knights_v2\n    }", edu)
        self.assertIn("spacing_factor   0.4", edu)
        self.assertIn("dismount_model   feudal_knights", edu)
        self.assertIn("dismount_stat_pri_attr no", edu)
        self.assertLess(edu.index("attributes"), edu.index("dismount_stat_pri"))
        self.assertLess(edu.index("dismount_stat_pri"), edu.index("formation"))
        self.assertLess(edu.index("ownership"), edu.index("era 0"))
        self.assertIn("replenish_rate   15", edu)
        self.assertLess(edu.index("era 0"), edu.index("replenish_rate"))

    def test_m2ex_squirrel_incremental_export(self) -> None:
        from orchestrator.mod_exporter import compile_mod_from_spec_json

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cfg = FactoryConfig.default(dev_root=tmp_path / "_cfg")
            cfg.ensure_dirs()
            spec = {
                "schema_version": "m2ex.mod_spec.v1",
                "mod_id": "squirrel_test_mod",
                "export_mode": "m2ex_squirrel",
                "edu": {
                    "units": [
                        {
                            "type": "Squirrel Guard",
                            "dictionary": "Squirrel_Guard",
                            "category": "infantry",
                            "class": "heavy",
                            "soldier_model": "feudal_knights",
                            "ownership": ["england"],
                            "voice_set": "guard_voice",
                        }
                    ]
                },
                "squirrel_bootstrap": {
                    "generate_sprites": ["feudal_knights"],
                    "voice_sets": {"guard_voice": ["data/sounds/voices/guard_01.wav"]},
                    "garrison_seeds": [{"faction": "england", "settlement_index": 0, "units": [{"type": "Squirrel Guard", "exp": 1}]}],
                },
                "logistics": {
                    "base_cap": 250,
                    "ai_auto_refit": True,
                    "refit_chains": {"Peasant_Archers": ["Squirrel Guard"]},
                    "equip_gated_units": {"Squirrel Guard": {"firearm": 20.0}},
                    "settlement_ethnicity": {"London": {"saxon": 0.65, "norman": 0.35}},
                    "faction_ethnicity": {"england": "norman"},
                    "aor_units": {"Saxon_Huscarls": "saxon"},
                    "aor_to_standard_map": {"Saxon_Huscarls": "Squirrel Guard"},
                    "vassal_tribute_ratio": 0.25,
                    "decline_region_threshold": 4,
                },
                "reincarnation_rules": [
                    {
                        "faction": "saxons",
                        "source_faction": "england",
                        "trigger_religion_id": 2,
                        "new_religion_id": 2,
                        "settlement": "London",
                        "min_turn": 5,
                        "transfer_all_settlements": True,
                        "handover_player": True,
                        "ai_label": "balanced",
                        "units": [{"type": "Squirrel Guard", "exp": 2}],
                    }
                ],
                "mongol_invasion": {
                    "faction": "mongols",
                    "waves": [{"turn": 20, "x": 180, "y": 90, "leader_unit": "Mongol_Bodyguard", "units": [{"type": "Squirrel Guard", "exp": 3}]}],
                    "fort_nodes": [{"x": 175, "y": 88, "min_turn": 21}],
                },
                "hoi_events": [
                    {
                        "id": "prussia_reform",
                        "faction": "england",
                        "min_turn": 5,
                        "title": "Royal Military Reform",
                        "body": "Adopt standardized firearms and armor stockpiles?",
                        "is_choice": True,
                        "on_accept": {
                            "money_delta": -1500,
                            "add_royal_goods": {"firearm": 80.0, "armor": 60.0},
                            "settlement_policy": {"settlement": "London", "policy": "forced"},
                        },
                        "on_decline": {"money_delta": 500},
                    }
                ],
                "descr_ex": {"max_factions": 48},
                "factions": {
                    "england": {
                        "faction": "england",
                        "culture": "northern_european",
                        "primary_colour": {"r": 180, "g": 20, "b": 20},
                        "secondary_colour": {"r": 240, "g": 240, "b": 240},
                    }
                },
                "descr_strat": {
                    "campaign": "imperial_campaign",
                    "playable": ["england"],
                    "nonplayable": [],
                    "factions": {},
                },
                "reserve_factions": [
                    {"faction": "prussia", "template": "england", "culture": "northern_european"}
                ],
                "clear_legacy_campaign_script": "imperial_campaign",
                "ai_refit_chains": {"Peasant_Archers": ["Squirrel Guard"]},
            }
            rep = compile_mod_from_spec_json(cfg, spec, tmp_path / "out", check_lint=False)
            self.assertEqual(rep["export_mode"], "m2ex_squirrel")
            self.assertFalse((tmp_path / "out" / "data" / "export_descr_unit.txt").exists())

            manifest_txt = (tmp_path / "out" / "script" / "manifest.nut").read_text(encoding="utf-8")
            self.assertIn('name = "squirrel_test_mod"', manifest_txt)
            self.assertIn('entry = "main"', manifest_txt)
            self.assertIn("apiVersion = 1", manifest_txt)

            lib_txt = (tmp_path / "out" / "script" / "lib" / "m2ex_factory.nut").read_text(encoding="utf-8")
            self.assertIn("registerCustomUnits", lib_txt)
            self.assertIn("seedFactionGarrison", lib_txt)

            logi_lib_txt = (tmp_path / "out" / "script" / "lib" / "m2ex_logistics_runtime.nut").read_text(encoding="utf-8")
            self.assertIn("attemptUnitRefit", logi_lib_txt)
            self.assertIn("attemptEquipmentUpgrade", logi_lib_txt)
            self.assertIn("stepSettlementDemographics", logi_lib_txt)
            self.assertIn("stepVassalRelations", logi_lib_txt)
            self.assertIn("getReligionMultiplier", logi_lib_txt)
            self.assertIn("unit.type = targetType", logi_lib_txt)
            self.assertIn('::persistent["m2ex_factory"]', logi_lib_txt)

            reinc_txt = (tmp_path / "out" / "script" / "modules" / "m2ex_reincarnation.nut").read_text(encoding="utf-8")
            self.assertIn("isPlayerControlled", reinc_txt)
            self.assertIn("trigger_religion_id", reinc_txt)

            ev_txt = (tmp_path / "out" / "script" / "modules" / "m2ex_events.nut").read_text(encoding="utf-8")
            self.assertIn("camp.raiseEvent", ev_txt)
            self.assertIn("prussia_reform", ev_txt)

            self.assertIn("max_factions 48", (tmp_path / "out" / "data" / "descr_ex.txt").read_text(encoding="utf-8"))
            self.assertIn("prussia", (tmp_path / "out" / "data" / "descr_sm_factions.txt").read_text(encoding="utf-8"))
            strat_txt = (
                tmp_path / "out" / "data" / "world" / "maps" / "campaign" / "imperial_campaign" / "descr_strat.txt"
            ).read_text(encoding="utf-8")
            self.assertIn("dead_until_resurrected", strat_txt)
            self.assertIn("prussia", strat_txt)
            self.assertEqual(
                (tmp_path / "out" / "data" / "world" / "maps" / "campaign" / "imperial_campaign" / "campaign_script.txt").read_text(encoding="utf-8"),
                "script\nend_script\n",
            )

            logi_mod_txt = (tmp_path / "out" / "script" / "modules" / "m2ex_logistics_turn.nut").read_text(encoding="utf-8")
            self.assertIn('::events.on("FactionTurnStart"', logi_mod_txt)

            main_txt = (tmp_path / "out" / "script" / "main.nut").read_text(encoding="utf-8")
            self.assertIn('::events.on("unitDbParsed"', main_txt)
            self.assertIn('require("lib/m2ex_factory")', main_txt)
            self.assertIn("data/custom_units/01_Squirrel_Guard.txt", main_txt)
            self.assertIn("factory.generateModelSprites", main_txt)
            self.assertIn("factory.registerVoiceSets", main_txt)
            self.assertIn("factory.seedFactionGarrison", main_txt)

            unit_txt = (tmp_path / "out" / "data" / "custom_units" / "01_Squirrel_Guard.txt").read_text(encoding="utf-8")
            self.assertIn("type             Squirrel Guard", unit_txt)
            self.assertNotIn(";", unit_txt)

            eu_text_bytes = (tmp_path / "out" / "data" / "text" / "export_units.txt").read_bytes()
            self.assertTrue(eu_text_bytes.startswith(b"\xff\xfe"))
            eu_text_str = eu_text_bytes[2:].decode("utf-16-le")
            self.assertIn("{Squirrel_Guard}\tSquirrel Guard", eu_text_str)

            vc_txt = (tmp_path / "out" / "data" / "unit_campaign_voicelines.txt").read_text(encoding="utf-8")
            self.assertIn("Squirrel Guard = guard_voice", vc_txt)

            sq_check = REPO_ROOT / "tools" / "quirrel_check" / "bin" / "sq_check"
            if sq_check.is_file():
                import subprocess
                chk = subprocess.run(
                    [
                        str(sq_check),
                        str(tmp_path / "out" / "script" / "manifest.nut"),
                        str(tmp_path / "out" / "script" / "lib" / "m2ex_factory.nut"),
                        str(tmp_path / "out" / "script" / "lib" / "m2ex_logistics_runtime.nut"),
                        str(tmp_path / "out" / "script" / "modules" / "m2ex_logistics_turn.nut"),
                        str(tmp_path / "out" / "script" / "modules" / "m2ex_reincarnation.nut"),
                        str(tmp_path / "out" / "script" / "modules" / "m2ex_mongol_invasion.nut"),
                        str(tmp_path / "out" / "script" / "modules" / "m2ex_ai_refit_rotation.nut"),
                        str(tmp_path / "out" / "script" / "modules" / "m2ex_events.nut"),
                        str(tmp_path / "out" / "script" / "modules" / "m2ex_player_actions.nut"),
                        str(tmp_path / "out" / "script" / "main.nut"),
                    ],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(chk.returncode, 0, f"sq_check failed: {chk.stderr}")

        with patch.dict(os.environ, {"M2EX_APP_MODE": "demo"}):
            app = create_app()
            with TestClient(app) as client:
                preset = client.get("/api/showcase/england-chaos-preset").json()
                preset["export_mode"] = "m2ex_squirrel"
                r_sq = client.post("/api/showcase/export-mod-zip", json=preset)
                self.assertEqual(r_sq.status_code, 200)
                szf = zipfile.ZipFile(io.BytesIO(r_sq.content), "r")
                names = szf.namelist()
                self.assertNotIn("data/export_descr_unit.txt", names)
                self.assertIn("script/manifest.nut", names)
                self.assertIn("script/main.nut", names)
                self.assertTrue(any(n.startswith("data/custom_units/") and n.endswith(".txt") for n in names))

                r_seed = client.post("/api/mod/seed-features", json={"base_mod_id": "vanilla@m2tw", "features": {"hoi_logistics_refit": True}})
                self.assertEqual(r_seed.status_code, 200)
                self.assertTrue(r_seed.json()["ok"])

                r_sample = client.get("/api/mod/sample-spec?name=teutonic_prussia_exp")
                self.assertEqual(r_sample.status_code, 200)
                self.assertTrue(r_sample.json()["ok"])

                r_val = client.post("/api/mod/validate-spec", json={"features": {"hoi_logistics_refit": True}, "logistics": {}})
                self.assertEqual(r_val.status_code, 200)
                self.assertFalse(r_val.json()["ok"])

                r_zip = client.post(
                    "/api/mod/compile-spec-zip",
                    json={
                        "mod_id": "api_spec_test",
                        "edu": {"units": [{"type": "API Guard", "dictionary": "API_Guard", "category": "infantry", "class": "heavy", "soldier_model": "feudal_knights", "ownership": ["england"]}]},
                        "hoi_events": [{"id": "ev_1", "faction": "england", "min_turn": 2, "title": "Reform", "body": "Go?", "is_choice": True}],
                    },
                )
                self.assertEqual(r_zip.status_code, 200)
                azf = zipfile.ZipFile(io.BytesIO(r_zip.content), "r")
                self.assertIn("script/modules/m2ex_events.nut", azf.namelist())
                self.assertIn("art_pack/data/ui/units/england/#API_Guard.tga", azf.namelist())
                self.assertIn("install_mod.bat", azf.namelist())

    def test_legacy_campaign_script_transpiler(self) -> None:
        from orchestrator.script_transpiler import render_empty_campaign_script_stub, transpile_campaign_script

        legacy = """
script
declare_counter mongols_arrived
monitor_event FactionTurnStart FactionType mongols
    if I_TurnNumber >= 20
        if I_CompareCounter mongols_arrived == 0
            set_counter mongols_arrived 1
            add_money mongols 5000
            spawn_army
                faction mongols
                character Subutai, named character, age 32, x 180, y 90
                unit Mongol Heavy Archers exp 3 armour 1 weapon_lvl 1
                unit Mongol Raiders exp 2 armour 0 weapon_lvl 0
            end
            move_strat_camera 180, 90
            terminate_monitor
        end_if
    end_if
end_monitor
end_script
"""
        res = transpile_campaign_script(legacy, module_name="test_migrated")
        nut = res["nut_text"]
        self.assertEqual(res["monitors_count"], 1)
        self.assertEqual(res["counters"], ["mongols_arrived"])
        self.assertEqual(res["todo_count"], 1)
        self.assertIn('::events.on("FactionTurnStart"', nut)
        self.assertIn("_fac.spawnArmy", nut)
        self.assertIn("_army.createUnit", nut)
        self.assertIn("// TODO(manual): move_strat_camera 180, 90", nut)
        self.assertEqual(render_empty_campaign_script_stub(), "script\nend_script\n")

        sq_check = REPO_ROOT / "tools" / "quirrel_check" / "bin" / "sq_check"
        if sq_check.is_file():
            import subprocess
            with tempfile.TemporaryDirectory() as tmp:
                p = Path(tmp) / "migrated.nut"
                p.write_text(nut, encoding="utf-8")
                chk = subprocess.run([str(sq_check), str(p)], capture_output=True, text=True)
                self.assertEqual(chk.returncode, 0, f"sq_check failed: {chk.stderr}")


if __name__ == "__main__":
    unittest.main()
