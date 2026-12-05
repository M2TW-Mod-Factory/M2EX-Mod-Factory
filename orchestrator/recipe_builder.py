"""Recipe bundle: Definition + Builder Process + Required Art Pack -> self-growing mod.

``export_recipe_bundle`` writes a lightweight redistributable bundle::

    recipe.json   mod_spec (+ campaign_workspace) + asset SHA manifest
    art_pack/     only non-vanilla incremental binary files
    build_mod.py  standalone runner

``build_mod_from_recipe`` rebuilds a playable mod from such a bundle.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path
from typing import Any, Mapping

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_linter.linter import lint_mod_dir, lint_standalone_mod_baseline
from orchestrator.mod_exporter import compile_mod_from_spec_json

RECIPE_SCHEMA = "m2ex.recipe.v1"
_NUT_REL = "script/modules/m2ex_campaign_deltas.nut"

_RUNNER = '''\
#!/usr/bin/env python3
"""Standalone runner: python build_mod.py <out_mod_dir> [--factory-root DIR]"""
import json, os, sys
from pathlib import Path

here = Path(__file__).resolve().parent
args = [a for a in sys.argv[1:]]
root = os.environ.get("M2EX_FACTORY_ROOT")
if "--factory-root" in args:
    i = args.index("--factory-root")
    root = args[i + 1]
    del args[i:i + 2]
if root:
    for sub in ("", "packages/m2tw-core", "packages/m2tw-indexer", "packages/m2tw-linter", "packages/m2tw-studio"):
        sys.path.insert(0, str(Path(root) / sub))
if not args:
    sys.exit("usage: build_mod.py <out_mod_dir> [--factory-root DIR]")

from orchestrator.recipe_builder import build_mod_from_recipe  # noqa: E402

cfg = None
try:
    from m2tw_core.config import FactoryConfig
    cfg = FactoryConfig.default(dev_root=Path(root)) if root else None
except Exception:
    cfg = None
report = build_mod_from_recipe(here, args[0], cfg=cfg)
print(json.dumps(report, indent=2, default=str))
sys.exit(0 if report.get("ok") else 1)
'''


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _norm_rel(rel: str) -> str:
    n = str(rel).replace("\\", "/").lstrip("/")
    parts = [p for p in n.split("/") if p not in ("", ".")]
    if any(p == ".." for p in parts):
        raise ValueError(f"Unsafe asset path: {rel!r}")
    return "/".join(parts)


def _vault_bytes(cfg: FactoryConfig | None, sha: str) -> bytes | None:
    """Return vanilla/DLC bytes for ``sha`` from cfg's media or data vault."""
    if cfg is None:
        return None
    import gzip

    for root in (cfg.media_objects_dir, cfg.data_objects_dir):
        try:
            p = object_path(root, sha)
        except Exception:
            continue
        if not p.is_file():
            p = p.with_suffix(".gz")
        if p.is_file():
            raw = p.read_bytes()
            return gzip.decompress(raw) if p.suffix == ".gz" else raw
    return None


def _art_bytes(v: Any) -> bytes:
    if isinstance(v, (bytes, bytearray)):
        return bytes(v)
    return Path(v).read_bytes()


def export_recipe_bundle(
    cfg: FactoryConfig | None,
    mod_spec: dict[str, Any],
    out_dir: str | Path,
    *,
    campaign_workspace: dict[str, Any] | None = None,
    art_files: Mapping[str, Any] | None = None,
    include_runner: bool = True,
) -> dict[str, Any]:
    """Export a lightweight recipe bundle (with or without ``build_mod.py`` self-builder)."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    art_dir = out / "art_pack"

    assets: list[dict[str, Any]] = []
    included = 0
    vanilla = 0
    for rel, src in sorted((art_files or {}).items()):
        nrel = _norm_rel(rel)
        data = _art_bytes(src)
        sha = _sha256(data)
        is_vanilla = _vault_bytes(cfg, sha) is not None
        assets.append({"path": nrel, "sha256": sha, "size": len(data), "vanilla": is_vanilla})
        if is_vanilla:
            vanilla += 1
            continue
        dest = art_dir / nrel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        included += 1

    recipe: dict[str, Any] = {
        "schema_version": RECIPE_SCHEMA,
        "mod_spec": mod_spec,
        "assets": assets,
    }
    if campaign_workspace is not None:
        recipe["campaign_workspace"] = campaign_workspace
    recipe_path = out / "recipe.json"
    recipe_path.write_text(json.dumps(recipe, indent=2, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    runner = out / "build_mod.py"
    if include_runner:
        runner.write_text(_RUNNER, encoding="utf-8")
    elif runner.exists():
        runner.unlink()
    art_dir.mkdir(parents=True, exist_ok=True)
    return {
        "bundle_dir": str(out),
        "recipe_path": str(recipe_path),
        "build_script": str(runner) if include_runner else None,
        "include_runner": include_runner,
        "art_pack_dir": str(art_dir),
        "assets_total": len(assets),
        "art_pack_files": included,
        "vanilla_referenced": vanilla,
    }


def build_mod_from_recipe(
    recipe_dir: str | Path,
    out_mod_dir: str | Path,
    *,
    cfg: FactoryConfig | None = None,
) -> dict[str, Any]:
    """Rebuild a mod from a recipe bundle and return a structured build report."""
    rdir = Path(recipe_dir)
    out = Path(out_mod_dir)
    recipe = json.loads((rdir / "recipe.json").read_text(encoding="utf-8"))
    if recipe.get("schema_version") != RECIPE_SCHEMA:
        raise ValueError(f"Unsupported recipe schema: {recipe.get('schema_version')!r}")
    out.mkdir(parents=True, exist_ok=True)
    (out / "data").mkdir(parents=True, exist_ok=True)

    errors: list[str] = []
    warnings: list[str] = []
    resolved_vanilla: list[str] = []
    from_art_pack: list[str] = []
    missing: list[str] = []

    # 1. Assets: art_pack override > vanilla vault resolution.
    art_dir = rdir / "art_pack"
    for a in recipe.get("assets") or []:
        rel = _norm_rel(a["path"])
        sha = a.get("sha256", "")
        dest = out / rel
        pack = art_dir / rel
        data: bytes | None = None
        if pack.is_file():
            data = pack.read_bytes()
            kind = from_art_pack
            if sha and _sha256(data) != sha:
                warnings.append(f"art_pack file differs from recorded sha256: {rel}")
        else:
            data = _vault_bytes(cfg, sha) if sha else None
            kind = resolved_vanilla
        if data is None:
            missing.append(rel)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        kind.append(rel)
    for m in missing:
        errors.append(f"unresolved asset (not in art_pack, not in vanilla vault): {m}")

    # 2. Compile spec.
    if cfg is None:
        import tempfile

        cfg = FactoryConfig.default(dev_root=Path(tempfile.mkdtemp(prefix="m2ex_recipe_")))
        cfg.ensure_dirs()
    compile_report: dict[str, Any] | None = None
    try:
        compile_report = compile_mod_from_spec_json(cfg, recipe.get("mod_spec") or {}, out, check_lint=False)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"compile_mod_from_spec_json failed: {exc}")

    # 3. Campaign workspace snapshot.
    campaign_report: dict[str, Any] | None = None
    ws = recipe.get("campaign_workspace")
    if ws is not None:
        try:
            from m2tw_studio.campaign_service import compile_snapshot_workspace

            snap = compile_snapshot_workspace(ws)
            nut = out / _NUT_REL
            nut.parent.mkdir(parents=True, exist_ok=True)
            nut.write_bytes(str(snap.get("nut_script_text", "")).encode("utf-8"))
            campaign_report = {k: v for k, v in snap.items() if k != "nut_script_text"}
            campaign_report["nut_written"] = str(nut)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"compile_snapshot_workspace failed: {exc}")

    # 4. Remove stale map.rwm (must be regenerated by the game/tools).
    stale = out / "data" / "world" / "maps" / "base" / "map.rwm"
    stale_removed = False
    if stale.is_file():
        stale.unlink()
        stale_removed = True

    # 5. Lint.
    lint_rep = lint_mod_dir(out)
    baseline = lint_standalone_mod_baseline(out)
    lint_errors = [i for i in lint_rep.issues if str(getattr(i, "severity", "")).lower().endswith("error")]
    lint = {
        "is_valid": bool(lint_rep.is_valid),
        "issues": [i.to_dict() if hasattr(i, "to_dict") else str(i) for i in lint_rep.issues],
        "error_count": len(lint_errors),
        "standalone_baseline_issues": [
            i.to_dict() if hasattr(i, "to_dict") else str(i) for i in baseline
        ],
    }
    if not lint_rep.is_valid:
        errors.append(f"lint_mod_dir reported {len(lint_errors) or 'some'} blocking issue(s)")

    return {
        "ok": not errors,
        "schema_version": "m2ex.recipe_build_report.v1",
        "out_mod_dir": str(out),
        "assets_from_art_pack": from_art_pack,
        "assets_from_vanilla": resolved_vanilla,
        "assets_missing": missing,
        "compile": compile_report,
        "campaign": campaign_report,
        "stale_map_rwm_removed": stale_removed,
        "lint": lint,
        "warnings": warnings,
        "errors": errors,
    }
