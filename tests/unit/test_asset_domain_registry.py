"""Unit tests for secondary asset domains registry, mod_exporter integration, and Web API."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_indexer.db import _classify_asset
from orchestrator.asset_domain_registry import (
    apply_domain_overrides,
    build_domain_registry_from_index,
    classify_asset_domain,
    reconstruct_domain_assets_from_registry,
    summarize_domain_registry,
)
from orchestrator.mod_exporter import compile_full_mod_spec
from shells.web.api import create_app


class TestAssetDomainRegistry(unittest.TestCase):
    def test_domain_and_db_classification(self) -> None:
        self.assertEqual(classify_asset_domain("data/settlements/northern_european/city.world"), ("settlements", "settlements"))
        self.assertEqual(classify_asset_domain("data/blockset/walls/wall.cas"), ("settlements", "blockset"))
        self.assertEqual(classify_asset_domain("data/models_strat/captain.cas"), ("strat_models", "models_strat"))
        self.assertEqual(classify_asset_domain("data/banners/hre_banner.tga"), ("strat_models", "banners"))
        self.assertEqual(classify_asset_domain("data/siege_engines/trebuchet.cas"), ("siege_engines", "siege_engines"))
        self.assertEqual(classify_asset_domain("data/terrain/grass.tga"), ("environment", "terrain"))
        self.assertEqual(classify_asset_domain("data/shaders/water.fx"), ("lighting_fx", "shaders"))
        self.assertEqual(classify_asset_domain("data/fmv/intro.bik"), ("media_fonts", "fmv"))
        self.assertIsNone(classify_asset_domain("data/unit_models/knight.mesh"))

        self.assertEqual(_classify_asset("data/fmv/intro.bik"), ("fmv", "core_asset"))
        self.assertEqual(_classify_asset("data/cursors/sword.cur"), ("cursor", "core_asset"))
        self.assertEqual(_classify_asset("data/shaders/water.fx"), ("shader", "core_asset"))
        self.assertEqual(_classify_asset("data/settlements/city.world"), ("settlement_layout", "core_asset"))
        self.assertEqual(_classify_asset("data/terrain/grass.tga"), ("surface", "core_asset"))

    def test_override_reconstruct_and_api_guard(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            cfg_file = root / "factory.config.local.json"
            cfg_file.write_text(
                json.dumps(
                    {
                        "schema": "m2ex-factory-config/v1",
                        "paths": {
                            "data_vault": "./data-vault",
                            "media_vault": "./media-vault",
                            "inbox": "./inbox",
                            "projects": "./projects",
                        },
                    }
                ),
                encoding="utf-8",
            )
            cfg = FactoryConfig.load(str(cfg_file))
            cfg.ensure_dirs()

            orig_bytes = b"ORIG_SHADER_FX"
            rep_bytes = b"MODDED_SHADER_FX"
            orig_sha = hashlib.sha256(orig_bytes).hexdigest()
            rep_sha = hashlib.sha256(rep_bytes).hexdigest()
            for sha, raw in ((orig_sha, orig_bytes), (rep_sha, rep_bytes)):
                p = object_path(cfg.media_objects_dir, sha)
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(raw)

            (cfg.indexes_dir / "vanilla@m2tw.json").write_text(
                json.dumps(
                    {
                        "mod_id": "vanilla@m2tw",
                        "files": {
                            "data/shaders/water.fx": {"sha256": orig_sha, "vault": "media", "size": len(orig_bytes)},
                            "data/fmv/intro.bik": {"sha256": orig_sha, "vault": "media", "size": len(orig_bytes)},
                        },
                    }
                ),
                encoding="utf-8",
            )

            reg = build_domain_registry_from_index(cfg, mod_id="vanilla@m2tw")
            self.assertEqual(summarize_domain_registry(reg)["total"], 2)
            over = apply_domain_overrides(reg, [{"rel_path": "data/shaders/water.fx", "replacement_sha256": rep_sha}])
            out_dir = root / "out_mod"
            rep = reconstruct_domain_assets_from_registry(cfg, over, out_dir)
            self.assertEqual(rep["written_count"], 1)
            self.assertEqual((out_dir / "data" / "shaders" / "water.fx").read_bytes(), rep_bytes)

            # mod_exporter integration
            spec = {
                "schema_version": "m2ex.mod_spec.v2",
                "mod_id": "test_dom_mod",
                "asset_domains": reg,
                "asset_domain_overrides": [{"rel_path": "data/shaders/water.fx", "replacement_sha256": rep_sha}],
            }
            comp_out = root / "compiled_mod"
            comp_res = compile_full_mod_spec(cfg, spec, comp_out)
            self.assertEqual(comp_res["asset_domains_report"]["written_count"], 1)
            self.assertEqual((comp_out / "data" / "shaders" / "water.fx").read_bytes(), rep_bytes)

            # Web API + demo guard
            app = create_app(str(cfg_file))
            with TestClient(app) as client:
                self.assertEqual(client.get("/asset-domains").status_code, 200)
                r_list = client.get("/api/asset-domains", params={"domain": "lighting_fx"})
                self.assertEqual(r_list.status_code, 200)
                self.assertEqual(r_list.json()["total"], 1)

                r_ov = client.post(
                    "/api/asset-domains/override",
                    json={"rel_path": "data/shaders/water.fx", "replacement_sha256": rep_sha, "verify_cas": True},
                )
                self.assertEqual(r_ov.status_code, 200)
                self.assertEqual(r_ov.json()["summary"]["overridden"], 1)

                r_del = client.delete("/api/asset-domains/override", params={"rel_path": "data/shaders/water.fx"})
                self.assertEqual(r_del.status_code, 200)

            with patch.dict(os.environ, {"M2EX_APP_MODE": "demo"}):
                demo_app = create_app(str(cfg_file))
                with TestClient(demo_app) as client:
                    self.assertEqual(client.get("/api/asset-domains").status_code, 200)
                    self.assertEqual(
                        client.post(
                            "/api/asset-domains/override",
                            json={"rel_path": "data/shaders/water.fx", "replacement_sha256": rep_sha},
                        ).status_code,
                        403,
                    )


if __name__ == "__main__":
    unittest.main()
