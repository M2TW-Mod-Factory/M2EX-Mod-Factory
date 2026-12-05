"""Unit tests for v3.3 Campaign/Faction Editor & One-Click Mod Assembly + Runtime Audit UI."""

from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, Response

import orchestrator  # noqa: F401
from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema
from m2tw_studio.campaign_service import (
    audit_and_assemble_mod,
    build_mod_spec_from_db,
    get_campaign_overview,
    list_beliefs,
    list_cultures,
    list_factions,
    list_regions,
    list_resources,
    list_strats,
)
from shells.web.campaign_api import router as campaign_router


class _RouterResponse:
    def __init__(self, status_code: int, headers: dict[str, str], payload: object) -> None:
        self.status_code = status_code
        self.headers = headers
        self._payload = payload
        self.text = payload if isinstance(payload, str) else json.dumps(payload)

    def json(self) -> dict:
        if isinstance(self._payload, dict):
            return self._payload
        return json.loads(self.text)


class _RouterClient:
    """Synchronous FastAPI route-table client (works when `httpx` is unavailable)."""

    def __init__(self, app: FastAPI) -> None:
        self.app = app

    def request(self, method: str, path: str, *, params: dict | None = None, json_body: dict | None = None) -> _RouterResponse:
        from starlette.routing import Match

        def _find_route(routes: list, cur_path: str):
            for r in routes:
                if hasattr(r, "endpoint"):
                    s = {"type": "http", "method": method.upper(), "path": cur_path, "headers": []}
                    m, cs = r.matches(s)
                    if m == Match.FULL:
                        return r, cs
                elif hasattr(r, "original_router"):
                    found = _find_route(r.original_router.routes, cur_path)
                    if found is not None:
                        return found
                elif hasattr(r, "routes"):
                    pref = getattr(r, "prefix", "")
                    if not pref or cur_path.startswith(pref):
                        sub_path = cur_path[len(pref) :] if pref else cur_path
                        found = _find_route(r.routes, sub_path)
                        if found is not None:
                            return found
            return None

        hit = _find_route(self.app.routes, path)
        if hit is None:
            return _RouterResponse(404, {"content-type": "application/json"}, {"detail": "Not Found"})
        r, cs = hit
        if True:
            kwargs: dict = dict(cs.get("path_params") or {})
            dep = getattr(r, "dependant", None)
            if dep:
                if dep.request_param_name:
                    kwargs[dep.request_param_name] = SimpleNamespace(app=self.app)
                for qp in dep.query_params:
                    if qp.name in (params or {}):
                        kwargs[qp.name] = params[qp.name]  # type: ignore[index]
                    else:
                        kwargs[qp.name] = qp.field_info.default
                if json_body is not None and dep.body_params:
                    bparam = dep.body_params[0]
                    model_cls = getattr(bparam, "type_", None) or bparam.field_info.annotation
                    kwargs[bparam.name] = model_cls(**json_body)
            try:
                res = r.endpoint(**kwargs)
            except HTTPException as exc:
                return _RouterResponse(exc.status_code, {"content-type": "application/json"}, {"detail": exc.detail})
            if isinstance(res, HTMLResponse):
                return _RouterResponse(res.status_code, {"content-type": "text/html"}, res.body.decode("utf-8"))
            if isinstance(res, Response):
                return _RouterResponse(res.status_code, {"content-type": res.media_type or "application/octet-stream"}, "")
            return _RouterResponse(200, {"content-type": "application/json"}, res)
        return _RouterResponse(404, {"content-type": "application/json"}, {"detail": "Not Found"})

    def get(self, path: str, *, params: dict | None = None) -> _RouterResponse:
        return self.request("GET", path, params=params)

    def post(self, path: str, *, json: dict | None = None) -> _RouterResponse:
        return self.request("POST", path, json_body=json)


def _seed_synthetic_factory(root: Path) -> FactoryConfig:
    cfg = FactoryConfig.default(dev_root=root)
    cfg.ensure_dirs()
    conn = connect(config=cfg)
    try:
        init_schema(conn)
        conn.execute(
            "INSERT INTO mods(mod_id, engine, name, version, tier) VALUES (?, 'm2tw', ?, '1.0', 'base')",
            ("testmod@1.0", "Test Mod"),
        )

        # Seed config_records for faction, culture, belief
        records = [
            ("faction", "england", {"faction": "england", "culture": "northern_european", "religion": "catholic", "primary_colour": {"r": 200, "g": 20, "b": 20}}),
            ("faction", "france", {"faction": "france", "culture": "northern_european", "religion": "catholic", "primary_colour": {"r": 20, "g": 60, "b": 200}}),
            ("culture", "northern_european", {"culture": "northern_european", "portrait_mapping": "northern_european"}),
            ("belief", "catholic", {"belief": "catholic", "order_tooltip": "CATHOLIC_ORDER"}),
        ]
        for idx, (kind, rkey, doc) in enumerate(records, start=1):
            rsha = f"{idx:064x}"
            src_sha = f"{idx + 100:064x}"
            conn.execute(
                "INSERT OR IGNORE INTO blobs(sha256, vault, size) VALUES (?, 'data', 10)",
                (src_sha,),
            )
            conn.execute(
                "INSERT INTO config_records(record_sha256, engine, kind, record_key, doc_json) VALUES (?, 'm2tw', ?, ?, ?)",
                (rsha, kind, rkey, json.dumps(doc)),
            )
            conn.execute(
                "INSERT INTO mod_record_refs(mod_id, rel_path, kind, record_key, record_sha256, source_file_sha256) VALUES (?, ?, ?, ?, ?, ?)",
                ("testmod@1.0", f"data/{kind}.txt", kind, rkey, rsha, src_sha),
            )

        # Seed raw files for fallback parsing of region, resource, strat
        raw_files = {
            "data/world/maps/base/descr_regions.txt": (
                "London_Province\n    London\n    england\n    English_Rebels\n"
                "    200 40 40\n    grain, wool\n    5\n    4\n    religions { catholic 95 }\n"
            ),
            "data/descr_sm_resources.txt": (
                "type gold\ntrade_value 20\nhas_mine\n\n"
                "type slaves\ntrade_value 4\nis_slave\n"
            ),
            "data/world/maps/campaign/imperial_campaign/descr_strat.txt": (
                "campaign imperial_campaign\nplayable\n    england\nend\n"
                "unlockable\n    france\nend\nnonplayable\n    slave\nend\n"
                "start_date 1080 summer\nend_date 1530 winter\n"
            ),
        }
        for rel_path, content in raw_files.items():
            raw = content.encode("utf-8")
            sha = hashlib.sha256(raw).hexdigest()
            size_bytes = len(raw)
            obj_p = object_path(cfg.data_objects_dir, sha)
            obj_p.parent.mkdir(parents=True, exist_ok=True)
            obj_p.write_bytes(raw)
            conn.execute(
                "INSERT OR IGNORE INTO blobs(sha256, vault, size) VALUES (?, 'data', ?)",
                (sha, size_bytes),
            )
            conn.execute(
                "INSERT INTO files(mod_id, rel_path, sha256) VALUES (?, ?, ?)",
                ("testmod@1.0", rel_path, sha),
            )

        conn.commit()
    finally:
        conn.close()
    return cfg


class TestV33CampaignServiceAndAssembly(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.cfg = _seed_synthetic_factory(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_campaign_queries_and_overview(self) -> None:
        ov = get_campaign_overview(self.cfg)
        self.assertEqual(ov["counts"]["factions"], 2)
        self.assertEqual(ov["counts"]["cultures"], 1)
        self.assertEqual(ov["counts"]["beliefs"], 1)
        self.assertEqual(ov["counts"]["regions"], 1)
        self.assertEqual(ov["counts"]["resources"], 2)
        self.assertEqual(ov["counts"]["strats"], 1)

        facs = list_factions(self.cfg, q="eng")
        self.assertEqual(facs["total"], 1)
        self.assertEqual(facs["items"][0]["record_key"], "england")

        self.assertEqual(list_cultures(self.cfg)["total"], 1)
        self.assertEqual(list_beliefs(self.cfg)["total"], 1)
        self.assertEqual(list_regions(self.cfg, faction="england")["total"], 1)

        res = list_resources(self.cfg)
        by_key = {it["record_key"]: it["doc"] for it in res["items"]}
        self.assertTrue(by_key["gold"]["has_mine"])
        self.assertTrue(by_key["slaves"]["is_slave"])

        strats = list_strats(self.cfg)
        self.assertEqual(strats["items"][0]["doc"]["campaign"], "imperial_campaign")

    def test_audit_and_assemble_atomic_gate_and_export(self) -> None:
        mod_spec = {
            "schema_version": "m2ex.mod_spec.v1",
            "mod_id": "testmod@1.0",
            "factions": 40,
            "cultures": 10,
            "descr_ex": {"max_factions": 40},
            "edu": {
                "units": [
                    {
                        "type": "Town Militia",
                        "dictionary": "Town_Militia",
                        "category": "infantry",
                        "class": "light",
                        "soldier_model": "peasant",
                        "ownership": ["england"],
                    }
                ]
            },
            "edb": {"buildings": {}, "recruitment_links": []},
        }

        blocked_dir = self.root / "out_vanilla_blocked"
        blocked = audit_and_assemble_mod(
            self.cfg,
            mod_spec,
            blocked_dir,
            target_runtime="vanilla",
            fail_on_error=True,
        )
        self.assertEqual(blocked["status"], "blocked")
        self.assertFalse(blocked["assembled"])
        self.assertFalse(blocked["audit"]["is_valid"])
        self.assertIsNone(blocked["export"])
        self.assertFalse(blocked_dir.exists())

        ok_dir = self.root / "out_m2ex_ok"
        ok_res = audit_and_assemble_mod(
            self.cfg,
            mod_spec,
            ok_dir,
            target_runtime="m2ex",
            m2ex_version="1.5.3.0",
            fail_on_error=True,
        )
        self.assertEqual(ok_res["status"], "ok")
        self.assertTrue(ok_res["assembled"])
        self.assertTrue(ok_res["audit"]["is_valid"])
        self.assertTrue((ok_dir / "data" / "export_descr_unit.txt").is_file())
        self.assertEqual(ok_res["export"]["edu_units"], 1)

    def test_build_mod_spec_from_db(self) -> None:
        spec = build_mod_spec_from_db(self.cfg, mod_id="testmod@1.0")
        self.assertEqual(spec["factions"], 2)
        self.assertEqual(spec["cultures"], 1)
        self.assertEqual(spec["regions"], 1)


class TestV33CampaignApiRoutes(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.cfg = _seed_synthetic_factory(self.root)
        cfg_file = self.root / "factory.config.json"
        cfg_file.write_text(
            json.dumps(
                {
                    "paths": {
                        "factory_root": str(self.cfg.factory_root),
                        "data_vault": str(self.cfg.data_vault),
                        "media_vault": str(self.cfg.media_vault),
                        "inbox_dir": str(self.cfg.inbox_dir),
                        "projects_dir": str(self.cfg.projects_dir),
                    }
                }
            ),
            encoding="utf-8",
        )
        app = FastAPI()
        app.state.config_path = str(cfg_file)
        app.include_router(campaign_router)
        self.client = _RouterClient(app)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_ui_and_browse_endpoints(self) -> None:
        ui = self.client.get("/api/campaign/ui")
        self.assertEqual(ui.status_code, 200)
        self.assertIn("M2EX Campaign", ui.text)

        ov = self.client.get("/api/campaign/overview")
        self.assertEqual(ov.status_code, 200)
        self.assertEqual(ov.json()["counts"]["factions"], 2)

        for ep in ("factions", "cultures", "beliefs", "regions", "resources", "strats"):
            r = self.client.get(f"/api/campaign/{ep}")
            self.assertEqual(r.status_code, 200, ep)
            self.assertGreaterEqual(r.json()["total"], 1, ep)

        tmpl = self.client.get("/api/campaign/spec-template", params={"mod_id": "testmod@1.0"})
        self.assertEqual(tmpl.status_code, 200)
        self.assertEqual(tmpl.json()["factions"], 2)

    def test_audit_and_assemble_endpoints(self) -> None:
        bad_audit = self.client.post(
            "/api/campaign/audit",
            json={"mod_spec": {"factions": 40}, "target_runtime": "vanilla"},
        )
        self.assertEqual(bad_audit.status_code, 200)
        self.assertFalse(bad_audit.json()["is_valid"])

        invalid_rt = self.client.post(
            "/api/campaign/audit",
            json={"mod_spec": {}, "target_runtime": "unknown_rt"},
        )
        self.assertEqual(invalid_rt.status_code, 400)

        out_dir = str(self.root / "api_assembled_mod")
        assembled = self.client.post(
            "/api/campaign/assemble",
            json={
                "mod_spec": {
                    "schema_version": "m2ex.mod_spec.v1",
                    "factions": 35,
                    "descr_ex": {"max_factions": 35},
                    "edu": {
                        "units": [
                            {
                                "type": "Peasant",
                                "dictionary": "Peasant",
                                "category": "infantry",
                                "class": "light",
                                "soldier_model": "peasant",
                                "ownership": ["england"],
                            }
                        ]
                    },
                },
                "out_dir": out_dir,
                "target_runtime": "m2ex",
                "m2ex_version": "1.5.3.0",
            },
        )
        self.assertEqual(assembled.status_code, 200)
        body = assembled.json()
        self.assertTrue(body["assembled"])
        self.assertTrue((Path(out_dir) / "data" / "export_descr_unit.txt").is_file())


if __name__ == "__main__":
    unittest.main()
