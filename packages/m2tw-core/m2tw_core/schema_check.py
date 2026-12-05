"""Schema validation gate: runnable JSON Schema subset validator plus cross-document rules.

Authoritative rules live in `schema/*.schema.json`. The `cue` CLI is optional: when it is
installed we report it via `cue_status()` so CUE mirrors can be vetted too, but the JSON Schema
track is always available (stdlib only), which is what the Ingest/Build gates run today.
"""

from __future__ import annotations

import json
import re
import shutil
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

def _find_schema_dir() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "schema").is_dir():
            return parent / "schema"
    return here.parent.parent / "schema"

_SCHEMA_DIR = _find_schema_dir()


@dataclass(frozen=True)
class SchemaIssue:
    path: str
    message: str
    rule: str = "schema"

    def to_dict(self) -> dict[str, str]:
        return {"path": self.path, "message": self.message, "rule": self.rule}


def cue_status() -> dict[str, Any]:
    exe = shutil.which("cue")
    return {"available": bool(exe), "path": exe}


@lru_cache(maxsize=64)
def _load(schema_dir: str, name: str) -> dict[str, Any]:
    return json.loads((Path(schema_dir) / name).read_text(encoding="utf-8"))


def _is_type(value: Any, t: str) -> bool:
    if t == "object":
        return isinstance(value, dict)
    if t == "array":
        return isinstance(value, list)
    if t == "string":
        return isinstance(value, str)
    if t == "boolean":
        return isinstance(value, bool)
    if t == "null":
        return value is None
    if t == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if t == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return False


class _Validator:
    def __init__(self, schema_dir: Path):
        self.dir = str(schema_dir)
        self.issues: list[SchemaIssue] = []

    def _deref(self, ref: str, cur_file: str) -> tuple[dict[str, Any], str]:
        file_part, _, frag = ref.partition("#")
        fname = file_part or cur_file
        doc = _load(self.dir, fname)
        node: Any = doc
        for seg in [s for s in frag.split("/") if s]:
            node = node[seg]
        return node, fname

    def check(self, value: Any, schema: dict[str, Any], path: str, cur_file: str) -> None:
        if "$ref" in schema:
            target, fname = self._deref(schema["$ref"], cur_file)
            self.check(value, target, path, fname)
        for sub in schema.get("allOf", []):
            self.check(value, sub, path, cur_file)
        if "type" in schema:
            types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
            if not any(_is_type(value, t) for t in types):
                self.issues.append(SchemaIssue(path, f"expected type {types}, got {type(value).__name__}", "type"))
                return
        if "const" in schema and value != schema["const"]:
            self.issues.append(SchemaIssue(path, f"must equal {schema['const']!r}", "const"))
        if "enum" in schema and value not in schema["enum"]:
            self.issues.append(SchemaIssue(path, f"{value!r} not in {schema['enum']}", "enum"))
        if isinstance(value, str):
            if "pattern" in schema and not re.search(schema["pattern"], value):
                self.issues.append(SchemaIssue(path, f"{value!r} does not match /{schema['pattern']}/", "pattern"))
            if "minLength" in schema and len(value) < schema["minLength"]:
                self.issues.append(SchemaIssue(path, f"shorter than {schema['minLength']}", "minLength"))
            if "maxLength" in schema and len(value) > schema["maxLength"]:
                self.issues.append(SchemaIssue(path, f"longer than {schema['maxLength']}", "maxLength"))
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            if "minimum" in schema and value < schema["minimum"]:
                self.issues.append(SchemaIssue(path, f"{value} < minimum {schema['minimum']}", "minimum"))
            if "maximum" in schema and value > schema["maximum"]:
                self.issues.append(SchemaIssue(path, f"{value} > maximum {schema['maximum']}", "maximum"))
        if isinstance(value, dict):
            for req in schema.get("required", []):
                if req not in value:
                    self.issues.append(SchemaIssue(f"{path}.{req}", "required property missing", "required"))
            props = schema.get("properties", {})
            addl = schema.get("additionalProperties", True)
            for k, v in value.items():
                if k in props:
                    self.check(v, props[k], f"{path}.{k}", cur_file)
                elif addl is False:
                    self.issues.append(SchemaIssue(f"{path}.{k}", "additional property not allowed", "additionalProperties"))
                elif isinstance(addl, dict):
                    self.check(v, addl, f"{path}.{k}", cur_file)
        if isinstance(value, list):
            if "minItems" in schema and len(value) < schema["minItems"]:
                self.issues.append(SchemaIssue(path, f"fewer than {schema['minItems']} items", "minItems"))
            if "maxItems" in schema and len(value) > schema["maxItems"]:
                self.issues.append(SchemaIssue(path, f"more than {schema['maxItems']} items", "maxItems"))
            if schema.get("uniqueItems"):
                seen = [json.dumps(v, sort_keys=True) for v in value]
                if len(seen) != len(set(seen)):
                    self.issues.append(SchemaIssue(path, "items are not unique", "uniqueItems"))
            if "items" in schema:
                for i, v in enumerate(value):
                    self.check(v, schema["items"], f"{path}[{i}]", cur_file)


def validate(instance: Any, schema_name: str, schema_dir: Path | str | None = None) -> list[SchemaIssue]:
    """Validate `instance` against `schema/<schema_name>`; returns a list of issues (empty = pass)."""
    sdir = Path(schema_dir) if schema_dir else _SCHEMA_DIR
    v = _Validator(sdir)
    v.check(instance, _load(str(sdir), schema_name), "$", schema_name)
    return v.issues


def check_dismount_pair(mounted: dict[str, Any], foot: dict[str, Any]) -> list[SchemaIssue]:
    """Cross-document rules for a mounted <-> dismounted unit pair (docs/14 section 6, blueprint 06 section 5)."""
    out: list[SchemaIssue] = []
    if mounted.get("engine") != foot.get("engine"):
        out.append(SchemaIssue("$.engine", "pair members must share the same engine", "pair.engine"))
    if mounted.get("stats", {}).get("upkeep") != foot.get("stats", {}).get("upkeep"):
        out.append(SchemaIssue("$.stats.upkeep", "upkeep must be equal to prevent tax-evasion by dismounting", "pair.upkeep"))
    if not mounted.get("mount"):
        out.append(SchemaIssue("$.mount", "the mounted member must declare a mount", "pair.mount"))
    if foot.get("mount"):
        out.append(SchemaIssue("$.mount", "the dismounted member must not have a mount", "pair.mount"))
    if bool(mounted.get("recruitable")) == bool(foot.get("recruitable")):
        out.append(SchemaIssue("$.recruitable", "exactly one pair member may be recruitable", "pair.recruit"))
    return out


def validate_refit_dismount_spec(
    spec: dict[str, Any],
    *,
    edu_names: set[str] | None = None,
    schema_dir: Path | str | None = None,
) -> list[SchemaIssue]:
    """Validate M2EX strategic Refit/Dismount spec against schema and semantic rules (docs/15)."""
    issues = validate(spec, "engines/m2ex/refit_dismount.schema.json", schema_dir=schema_dir)
    if not isinstance(spec, dict):
        return issues

    pairs = spec.get("dismount_pairs")
    if isinstance(pairs, dict):
        for src, dst in pairs.items():
            if src == dst:
                issues.append(SchemaIssue(f"$.dismount_pairs.{src}", "self-loop dismount pair not allowed", "refit.self_loop"))
            if isinstance(dst, str) and dst in pairs and pairs[dst] != src:
                issues.append(
                    SchemaIssue(
                        f"$.dismount_pairs.{dst}",
                        f"asymmetric pair: {src!r}->{dst!r} but {dst!r}->{pairs[dst]!r}",
                        "refit.asymmetric_pair",
                    )
                )
            if edu_names is not None:
                if src not in edu_names:
                    issues.append(SchemaIssue(f"$.dismount_pairs.{src}", f"unknown EDU {src!r}", "refit.unknown_edu"))
                if isinstance(dst, str) and dst not in edu_names:
                    issues.append(SchemaIssue(f"$.dismount_pairs.{src}", f"unknown target EDU {dst!r}", "refit.unknown_edu"))

    chains = spec.get("refit_chains")
    if isinstance(chains, dict):
        for src, targets in chains.items():
            if edu_names is not None and src not in edu_names:
                issues.append(SchemaIssue(f"$.refit_chains.{src}", f"unknown EDU {src!r}", "refit.unknown_edu"))
            if isinstance(targets, list):
                for i, tgt in enumerate(targets):
                    if tgt == src:
                        issues.append(SchemaIssue(f"$.refit_chains.{src}[{i}]", "self-loop refit target not allowed", "refit.self_loop"))
                    if edu_names is not None and isinstance(tgt, str) and tgt not in edu_names:
                        issues.append(SchemaIssue(f"$.refit_chains.{src}[{i}]", f"unknown target EDU {tgt!r}", "refit.unknown_edu"))

    codes = spec.get("error_codes")
    if isinstance(codes, dict):
        if codes.get("OK") != "E000":
            issues.append(SchemaIssue("$.error_codes.OK", "OK error code must be 'E000'", "refit.error_code_ok"))
        seen_codes: dict[str, str] = {}
        for name, code in codes.items():
            if isinstance(code, str):
                if code in seen_codes:
                    issues.append(
                        SchemaIssue(
                            f"$.error_codes.{name}",
                            f"duplicate error code {code!r} (already used by {seen_codes[code]!r})",
                            "refit.duplicate_error_code",
                        )
                    )
                else:
                    seen_codes[code] = name
    return issues


def validate_logistics_spec(
    spec: dict[str, Any],
    *,
    schema_dir: Path | str | None = None,
) -> list[SchemaIssue]:
    """Validate provincial CAP, Royal Stockpile, and recipe references (docs/14)."""
    issues = validate(spec, "engines/m2ex/logistics.schema.json", schema_dir=schema_dir)
    if not isinstance(spec, dict):
        return issues

    resources = set(spec.get("resources", {}).keys()) if isinstance(spec.get("resources"), dict) else set()
    goods = set(spec.get("goods", {}).keys()) if isinstance(spec.get("goods"), dict) else set()
    known_items = resources | goods

    for i, rec in enumerate(spec.get("recipes", []) if isinstance(spec.get("recipes"), list) else []):
        if not isinstance(rec, dict):
            continue
        req_res = rec.get("requires_region_resource")
        if isinstance(req_res, str) and req_res not in resources:
            issues.append(SchemaIssue(f"$.recipes[{i}].requires_region_resource", f"unknown resource {req_res!r}", "logistics.unknown_resource"))
        for k in (rec.get("inputs") or {}):
            if k not in known_items:
                issues.append(SchemaIssue(f"$.recipes[{i}].inputs.{k}", f"unknown input {k!r}", "logistics.unknown_item"))
        for k in (rec.get("outputs") or {}):
            if k not in goods:
                issues.append(SchemaIssue(f"$.recipes[{i}].outputs.{k}", f"unknown output good {k!r}", "logistics.unknown_good"))

    auth = (spec.get("royal_stockpile") or {}).get("authority")
    if isinstance(auth, dict):
        k, h, f, o = auth.get("king", 0), auth.get("heir", 0), auth.get("family_general", 0), auth.get("other_general", 0)
        if not (k >= h >= f >= o):
            issues.append(SchemaIssue("$.royal_stockpile.authority", "authority must be monotonic: king >= heir >= family_general >= other_general", "logistics.authority_order"))

    pen = (spec.get("royal_stockpile") or {}).get("battle_death_penalty")
    if isinstance(pen, dict):
        if pen.get("defeat_cap_ratio", 0) < pen.get("victory_cap_ratio", 0):
            issues.append(SchemaIssue("$.royal_stockpile.battle_death_penalty", "defeat_cap_ratio must be >= victory_cap_ratio", "logistics.penalty_order"))
    return issues


def validate_mongol_and_ai_spec(
    spec: dict[str, Any],
    *,
    schema_dir: Path | str | None = None,
) -> list[SchemaIssue]:
    """Validate AI .nut behavior & Mongol dual-path event spec (docs/blueprints/07)."""
    issues = validate(spec, "engines/m2ex/mongol_and_ai.schema.json", schema_dir=schema_dir)
    if not isinstance(spec, dict):
        return issues

    nodes = (spec.get("ai_behavior") or {}).get("fort_nodes")
    if isinstance(nodes, list):
        seen_coords: set[tuple[int, int]] = set()
        for i, node in enumerate(nodes):
            if isinstance(node, dict) and "x" in node and "y" in node:
                xy = (node["x"], node["y"])
                if xy in seen_coords:
                    issues.append(SchemaIssue(f"$.ai_behavior.fort_nodes[{i}]", f"duplicate fort coordinate {xy}", "mongol_ai.duplicate_fort"))
                seen_coords.add(xy)
    return issues
