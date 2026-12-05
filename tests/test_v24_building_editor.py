"""Tests for Building Editor (`🏛 建築工坊`): `building_service`, `buildings_api` router, and Web UI."""

from __future__ import annotations

import hashlib
import io
import json
import pathlib
import struct
import tempfile
import unittest
from types import SimpleNamespace

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, Response
from PIL import Image

try:
    import httpx  # noqa: F401
    from fastapi.testclient import TestClient
except Exception:  # pragma: no cover - fallback when httpx is not installed
    TestClient = None  # type: ignore[assignment]

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import connect, init_schema
from m2tw_studio.building_service import (
    export_building_json,
    get_building_cas_mesh3d,
    get_building_detail,
    import_building_json,
    list_building_cas_assets,
    list_building_cultures,
    list_buildings,
    validate_building_json,
)
from shells.web import buildings_api


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _put_blob(conn, cfg: FactoryConfig, data: bytes, *, vault: str = "media") -> str:
    sha = _sha256(data)
    conn.execute(
        "INSERT OR IGNORE INTO blobs(sha256, vault, size) VALUES (?, ?, ?)",
        (sha, vault, len(data)),
    )
    if vault == "media":
        dst = object_path(cfg.media_objects_dir, sha)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
    return sha


def _build_synthetic_cas(
    *,
    version: float = 3.20,
    nodes: list[dict] | None = None,
    textures: list[str] | None = None,
) -> bytes:
    buf = bytearray()
    buf.extend(struct.pack("<f", version))
    buf.extend(b"\x00" * (0x1D0 - len(buf)))
    sr = b"Scene Root\x00"
    buf.extend(struct.pack("<I", len(sr)))
    buf.extend(sr)
    buf.extend(b"\x00" * (36 if version < 3.15 else 41))
    node_list = nodes or []
    buf.extend(struct.pack("<II", 1, len(node_list)))
    for idx, node in enumerate(node_list):
        name_b = node["name"].encode("ascii") + b"\x00"
        buf.extend(struct.pack("<I", len(name_b)))
        buf.extend(name_b)
        buf.extend(struct.pack("<IB", 1, 0))
        if version >= 3.10:
            buf.extend(struct.pack("<IB", 1, 0))
        buf.extend(struct.pack("<I", 0))
        buf.extend(struct.pack("<7f", 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0))
        verts = node["positions"]
        norms = node["normals"]
        tris = node["indices"]
        uvs = node.get("uvs")
        vcount = len(verts) // 3
        tcount = len(tris) // 3
        has_uv = 1 if uvs is not None else 0
        buf.extend(struct.pack("<HHBB", vcount, tcount, has_uv, 0))
        buf.extend(struct.pack(f"<{len(verts)}f", *verts))
        buf.extend(struct.pack(f"<{len(norms)}f", *norms))
        buf.extend(struct.pack(f"<{len(tris)}H", *tris))
        buf.extend(struct.pack("<i", node.get("material_index", 0)))
        if has_uv and uvs is not None:
            buf.extend(struct.pack(f"<{len(uvs)}f", *uvs))
        if idx < len(node_list) - 1:
            buf.extend(struct.pack("<II", 1, 1))
    tex_list = textures or []
    buf.extend(struct.pack("<II", 5, len(tex_list)))
    for tex in tex_list:
        buf.extend(b"\x01\x01\x00\x00\x00\x00")
        buf.extend(tex.encode("ascii") + b"\x00")
        buf.extend(b"\x00" * 56)
    return bytes(buf)


def _make_tga_bytes(color: tuple[int, int, int, int] = (200, 160, 80, 255)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGBA", (8, 8), color).save(buf, format="TGA")
    return buf.getvalue()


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
    """Synchronous FastAPI route-table client (works when `httpx` / `socketpair` is unavailable)."""

    def __init__(self, app: FastAPI) -> None:
        self.app = app

    def request(self, method: str, path: str, *, params: dict | None = None, json_body: dict | None = None) -> _RouterResponse:
        from starlette.routing import Match

        def _find_route(routes, cur_path: str):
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

        route, child_scope = hit
        kwargs: dict = dict(child_scope.get("path_params") or {})
        dep = getattr(route, "dependant", None)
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
            res = route.endpoint(**kwargs)
        except HTTPException as exc:
            return _RouterResponse(exc.status_code, {"content-type": "application/json"}, {"detail": exc.detail})
        if isinstance(res, HTMLResponse):
            return _RouterResponse(res.status_code, {"content-type": "text/html"}, res.body.decode("utf-8"))
        if isinstance(res, Response):
            return _RouterResponse(res.status_code, {"content-type": res.media_type or "application/octet-stream"}, "")
        return _RouterResponse(200, {"content-type": "application/json"}, res)

    def get(self, path: str, *, params: dict | None = None) -> _RouterResponse:
        return self.request("GET", path, params=params)

    def post(self, path: str, *, json: dict | None = None) -> _RouterResponse:
        return self.request("POST", path, json_body=json)


class TestV24BuildingEditor(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        self.cfg = FactoryConfig.default(dev_root=self.root)
        self.cfg_file = self.root / "factory.config.json"
        self.cfg_file.write_text(
            json.dumps({
                "paths": {
                    "factory_root": str(self.cfg.factory_root),
                    "data_vault": str(self.cfg.data_vault),
                    "media_vault": str(self.cfg.media_vault),
                    "inbox_dir": str(self.cfg.inbox_dir),
                    "projects_dir": str(self.cfg.projects_dir),
                }
            }),
            encoding="utf-8",
        )

        conn = connect(config=self.cfg)
        try:
            init_schema(conn)
            conn.execute(
                "INSERT INTO mods(mod_id, engine, name, version, tier) VALUES (?, 'm2tw', ?, '1.0', 'base')",
                ("test_mod@1.0", "Test Mod"),
            )
            edb_file_sha = _put_blob(conn, self.cfg, b"; synthetic edb", vault="data")
            edu_file_sha = _put_blob(conn, self.cfg, b"; synthetic edu", vault="data")

            # Two buildings: wall_core (prerequisite) and grand_barracks (with M2EX fields)
            wall_doc = {
                "building": "wall_core",
                "convert_to": "",
                "religion": "",
                "levels_order": ["wooden_palisade"],
                "levels": {
                    "wooden_palisade": {
                        "name": "wooden_palisade",
                        "settlement_type": "city",
                        "requires": "",
                        "recruit_pools": [],
                        "capabilities": ["wall_level 1"],
                        "faction_capabilities": [],
                        "upgrades": [],
                        "props": {"construction": 1, "cost": 400, "settlement_min": "village"},
                    }
                },
                "plugins": [],
                "has_plugins": False,
            }
            barracks_doc = {
                "building": "grand_barracks",
                "convert_to": "castle_barracks",
                "religion": "catholic",
                "convert_cost": 350,
                "downgrade_cost": 150,
                "sidegrade_cost": 200,
                "levels_order": ["town_watch", "city_barracks"],
                "levels": {
                    "town_watch": {
                        "name": "town_watch",
                        "settlement_type": "city",
                        "requires": "requires building_present wall_core",
                        "recruit_pools": [
                            {
                                "unit": "Town Militia",
                                "initial": 1.0,
                                "rate": 0.25,
                                "max": 2.0,
                                "exp": 0,
                                "requires": "requires factions { england, }",
                            }
                        ],
                        "capabilities": ["happiness_bonus bonus 1"],
                        "faction_capabilities": [],
                        "upgrades": ["city_barracks"],
                        "props": {"construction": 2, "cost": 800, "settlement_min": "town", "convert_cost": 350},
                    },
                    "city_barracks": {
                        "name": "city_barracks",
                        "settlement_type": "city",
                        "requires": "",
                        "recruit_pools": [],
                        "capabilities": ["law_bonus bonus 1"],
                        "faction_capabilities": [],
                        "upgrades": [],
                        "props": {"construction": 3, "cost": 1600, "settlement_min": "large_town"},
                    },
                },
                "plugins": ["m2ex_barracks_plugin 1"],
                "has_plugins": True,
            }
            unit_doc = {"unit_key": "Town Militia", "dictionary": "town_militia", "category": "infantry"}

            self.wall_sha = _sha256(json.dumps(wall_doc, sort_keys=True).encode())
            self.barracks_sha = _sha256(json.dumps(barracks_doc, sort_keys=True).encode())
            self.unit_sha = _sha256(json.dumps(unit_doc, sort_keys=True).encode())

            for k, sha, doc, kind, rpath in (
                ("wall_core", self.wall_sha, wall_doc, "edb", "data/export_descr_buildings.txt"),
                ("grand_barracks", self.barracks_sha, barracks_doc, "edb", "data/export_descr_buildings.txt"),
                ("Town Militia", self.unit_sha, unit_doc, "edu", "data/export_descr_unit.txt"),
            ):
                conn.execute(
                    "INSERT INTO config_records(record_sha256, engine, kind, record_key, doc_json) VALUES (?, 'm2tw', ?, ?, ?)",
                    (sha, kind, k, json.dumps(doc)),
                )
                src_sha = edb_file_sha if kind == "edb" else edu_file_sha
                conn.execute(
                    "INSERT INTO mod_record_refs(mod_id, rel_path, kind, record_key, record_sha256, source_file_sha256) VALUES (?, ?, ?, ?, ?, ?)",
                    ("test_mod@1.0", rpath, kind, k, sha, src_sha),
                )

            # Dynamic cultures (>5, including custom cultures!)
            self.cultures = [
                "northern_european",
                "southern_european",
                "eastern_european",
                "middle_eastern",
                "greek",
                "mesopotamian",
                "nordic",
            ]
            tga_bytes = _make_tga_bytes()
            self.icon_sha = _put_blob(conn, self.cfg, tga_bytes, vault="media")
            for cul in self.cultures:
                rel_icon = f"data/ui/{cul}/buildings/#{cul}_town_watch.tga"
                conn.execute(
                    "INSERT OR IGNORE INTO files(mod_id, rel_path, sha256) VALUES (?, ?, ?)",
                    ("test_mod@1.0", rel_icon, self.icon_sha),
                )
                conn.execute(
                    "INSERT OR IGNORE INTO asset_relations(parent_sha256, child_sha256, relation_type, faction, source_mod_id) VALUES (?, ?, 'has_building_icon', ?, ?)",
                    (self.barracks_sha, self.icon_sha, cul, "test_mod@1.0"),
                )

            conn.execute(
                "INSERT INTO asset_relations(parent_sha256, child_sha256, relation_type, faction, source_mod_id) VALUES (?, ?, 'recruits_unit', '', ?)",
                (self.barracks_sha, self.unit_sha, "test_mod@1.0"),
            )
            conn.execute(
                "INSERT INTO asset_relations(parent_sha256, child_sha256, relation_type, faction, source_mod_id) VALUES (?, ?, 'requires_building', '', ?)",
                (self.barracks_sha, self.wall_sha, "test_mod@1.0"),
            )

            # Static building .cas + texture
            tex_tga = _make_tga_bytes((120, 110, 100, 255))
            self.tex_sha = _put_blob(conn, self.cfg, tex_tga, vault="media")
            conn.execute(
                "INSERT INTO files(mod_id, rel_path, sha256) VALUES (?, ?, ?)",
                ("test_mod@1.0", "data/models_building/textures/stone_barracks.tga.dds", self.tex_sha),
            )
            cas_bytes = _build_synthetic_cas(
                version=3.20,
                nodes=[
                    {
                        "name": "symbol",
                        "positions": [0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0],
                        "normals": [0.0, 0.0, 1.0] * 3,
                        "indices": [0, 1, 2],
                        "material_index": -1,
                    },
                    {
                        "name": "town_watch_keep",
                        "positions": [0.0, 0.0, 0.0, 2.0, 0.0, 0.0, 0.0, 2.0, 0.0],
                        "normals": [0.0, 0.0, 1.0] * 3,
                        "indices": [0, 1, 2],
                        "uvs": [0.0, 0.0, 1.0, 0.0, 0.0, 1.0],
                        "material_index": 0,
                    },
                ],
                textures=["textures\\stone_barracks.tga"],
            )
            self.cas_sha = _put_blob(conn, self.cfg, cas_bytes, vault="media")
            conn.execute(
                "INSERT INTO files(mod_id, rel_path, sha256) VALUES (?, ?, ?)",
                ("test_mod@1.0", "data/models_building/town_watch_keep.cas", self.cas_sha),
            )
            conn.execute(
                "INSERT INTO asset_relations(parent_sha256, child_sha256, relation_type, faction, source_mod_id) VALUES (?, ?, 'has_building_model', 'northern_european', ?)",
                (self.barracks_sha, self.cas_sha, "test_mod@1.0"),
            )
            conn.commit()
        finally:
            conn.close()

        app = FastAPI()
        app.state.config_path = str(self.cfg_file)
        app.include_router(buildings_api.router)
        self.client = TestClient(app) if TestClient is not None else _RouterClient(app)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_service_dynamic_cultures_and_m2ex_fields(self) -> None:
        cultures = list_building_cultures(self.cfg)
        self.assertEqual(cultures, sorted(self.cultures))
        self.assertIn("mesopotamian", cultures)
        self.assertIn("nordic", cultures)

        res = list_buildings(self.cfg, culture="mesopotamian", has_m2ex=True)
        self.assertEqual(res["total"], 1)
        item = res["items"][0]
        self.assertEqual(item["building"], "grand_barracks")
        self.assertTrue(item["has_m2ex"])
        self.assertEqual(item["m2ex"]["convert_cost"], 350)
        self.assertEqual(item["m2ex"]["downgrade_cost"], 150)
        self.assertEqual(item["m2ex"]["sidegrade_cost"], 200)

        detail = get_building_detail(self.cfg, "grand_barracks")
        self.assertEqual(len(detail["cultures"]), len(self.cultures))
        self.assertEqual(detail["recruits"][0]["unit_key"], "Town Militia")
        self.assertEqual(detail["requires_buildings"][0]["building"], "wall_core")
        self.assertTrue(any(c["sha256"] == self.cas_sha for c in detail["cas_assets"]))

        wall_detail = get_building_detail(self.cfg, "wall_core")
        self.assertEqual(wall_detail["required_by"][0]["building"], "grand_barracks")

    def test_service_cas_mesh3d_and_json_validation(self) -> None:
        cas_list = list_building_cas_assets(self.cfg, q="town_watch")
        self.assertEqual(cas_list["total"], 1)

        mesh = get_building_cas_mesh3d(self.cfg, self.cas_sha, include_symbol=False)
        self.assertTrue(mesh["valid"])
        self.assertEqual(mesh["vertex_count"], 3)
        self.assertEqual(mesh["tri_count"], 1)
        self.assertEqual(mesh["textures"][0]["sha256"], self.tex_sha)

        exported = export_building_json(self.cfg, "grand_barracks")
        self.assertEqual(exported["schema"], "m2ex.building.v1")
        self.assertIn("building grand_barracks", exported["edb_text"])

        val_ok = validate_building_json(exported, cfg=self.cfg)
        self.assertTrue(val_ok["valid"])
        self.assertEqual(val_ok["errors"], [])

        imp = import_building_json(exported, cfg=self.cfg)
        self.assertTrue(imp["imported"])

        bad = {"building": "bad name!", "convert_cost": -10, "levels": {}}
        val_bad = validate_building_json(bad, cfg=self.cfg)
        self.assertFalse(val_bad["valid"])
        self.assertGreaterEqual(len(val_bad["errors"]), 3)

    def test_buildings_api_routes(self) -> None:
        r_list = self.client.get("/api/buildings", params={"q": "grand"})
        self.assertEqual(r_list.status_code, 200)
        self.assertEqual(r_list.json()["total"], 1)

        r_cul = self.client.get("/api/buildings/cultures")
        self.assertEqual(r_cul.status_code, 200)
        self.assertIn("nordic", r_cul.json()["cultures"])

        r_det = self.client.get("/api/buildings/grand_barracks")
        self.assertEqual(r_det.status_code, 200)
        self.assertEqual(r_det.json()["m2ex"]["sidegrade_cost"], 200)

        r_cas = self.client.get("/api/buildings/cas")
        self.assertEqual(r_cas.status_code, 200)
        self.assertEqual(r_cas.json()["total"], 1)

        r_mesh = self.client.get(f"/api/buildings/cas/{self.cas_sha}/mesh3d")
        self.assertEqual(r_mesh.status_code, 200)
        self.assertTrue(r_mesh.json()["valid"])

        r_icon = self.client.get(f"/api/buildings/icon/{self.icon_sha}.png")
        self.assertEqual(r_icon.status_code, 200)
        self.assertEqual(r_icon.headers["content-type"], "image/png")

        r_exp = self.client.get("/api/buildings/grand_barracks/export")
        self.assertEqual(r_exp.status_code, 200)
        exp_json = r_exp.json()

        r_val = self.client.post("/api/buildings/validate", json=exp_json)
        self.assertEqual(r_val.status_code, 200)
        self.assertTrue(r_val.json()["valid"])

        r_imp = self.client.post("/api/buildings/import", json=exp_json)
        self.assertEqual(r_imp.status_code, 200)
        self.assertTrue(r_imp.json()["imported"])

        r_imp_bad = self.client.post("/api/buildings/import", json={"building": "", "levels": {}})
        self.assertEqual(r_imp_bad.status_code, 422)

        r_ui = self.client.get("/api/buildings/ui")
        self.assertEqual(r_ui.status_code, 200)
        self.assertIn("建築工坊", r_ui.text)


if __name__ == "__main__":
    unittest.main()
