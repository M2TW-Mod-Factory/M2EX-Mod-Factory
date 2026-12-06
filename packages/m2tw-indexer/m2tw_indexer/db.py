"""SQLite derived query layer (`db/factory.db`): thin relational skeleton + JSON documents.

Everything in here is rebuildable from `indexes/*.json` (+ the transitional units catalog) and the
CAS, so the database is never committed. Identity rules (docs/13 section 5.0): blobs/atoms are keyed
by `sha256`; units are keyed by the SHA-256 of their canonical JSON identity document.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import gzip
import json
import os
import re
import sqlite3
from pathlib import Path
from typing import Any, Callable, Iterable

from m2tw_core.canonical import canonical_json, canonical_sha256
from m2tw_core.cas import object_path, sha256_file
from m2tw_core.config import FactoryConfig
from m2tw_mesh.cas_anim import (
    check_mesh_skeleton_compatibility,
    parse_cas_skeleton_bytes,
    parse_descr_skeleton_text,
    validate_skeleton_hit_events,
)
from m2tw_indexer.parsers.building_battle import parse_descr_building_battle_text
from m2tw_indexer.parsers.campaign_data import (
    parse_ancillaries_text,
    parse_character_traits_text,
    parse_descr_climates_text,
    parse_descr_regions_text,
    parse_descr_sm_resources_text,
    parse_descr_strat_text,
)
from m2tw_indexer.parsers.cultures import parse_descr_cultures_text
from m2tw_indexer.parsers.edb import parse_edb_text
from m2tw_indexer.parsers.edu import parse_edu_text
from m2tw_indexer.parsers.factions import parse_descr_beliefs_text, parse_descr_sm_factions_text
from m2tw_indexer.parsers.m2ex_configs import (
    parse_campaign_ai_db_ex_text,
    parse_descr_strategy_lighting_ex_text,
    parse_descr_water_effects_ex_text,
    parse_descr_water_ex_text,
)
from m2tw_indexer.parsers.projectiles import (
    parse_descr_engines_text,
    parse_descr_mounted_engines_text,
    parse_descr_projectile_text,
)
from m2tw_indexer.parsers.settlement_world import parse_world_bytes, parse_worldpkgdesc_bytes
from m2tw_indexer.parsers.sounds import parse_sounds_text
from m2tw_indexer.parsers.units_text import (
    group_unit_texts,
    parse_export_units_text,
    parse_export_vnvs_text,
    parse_names_text,
)
from m2tw_indexer.voice_semantics import lookup_vocal_semantics, normalize_vocal_key
from m2tw_mesh.mesh import classify_submesh_role, extract_mesh_geometry_bytes, parse_mesh_bytes
from m2tw_modeldb.modeldb import parse_modeldb_text
from m2tw_indexer.parsers.mount import parse_descr_mount_text
from m2tw_indexer.relations import (
    TIER_RANK as _TIER_RANK,
    normalize_source_tier as _normalize_source_tier,
    populate_asset_relations as _populate_asset_relations,
    resolve_rel_sha as _resolve_rel_sha,
)
from m2tw_core.schema_check import SchemaIssue, check_dismount_pair, validate

DB_SCHEMA_VERSION = 1

DDL = """
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);

CREATE TABLE mods(
  mod_id TEXT PRIMARY KEY, engine TEXT NOT NULL, name TEXT, version TEXT,
  parent_mod_id TEXT, tier TEXT, official_base INTEGER DEFAULT 0, ingested_at TEXT,
  index_sha256 TEXT);

CREATE TABLE blobs(
  sha256 TEXT PRIMARY KEY CHECK(length(sha256)=64 AND sha256 = lower(sha256)),
  vault TEXT NOT NULL, size INTEGER NOT NULL);

CREATE TABLE files(
  mod_id TEXT NOT NULL REFERENCES mods(mod_id) ON DELETE CASCADE,
  rel_path TEXT NOT NULL, sha256 TEXT NOT NULL REFERENCES blobs(sha256),
  PRIMARY KEY(mod_id, rel_path));
CREATE INDEX files_sha ON files(sha256);

CREATE TABLE atoms(
  sha256 TEXT PRIMARY KEY REFERENCES blobs(sha256),
  engine TEXT NOT NULL, kind TEXT NOT NULL, format_id TEXT NOT NULL, meta_json TEXT);

CREATE TABLE atom_edges(
  src TEXT NOT NULL REFERENCES atoms(sha256), dst TEXT NOT NULL REFERENCES atoms(sha256),
  rel TEXT NOT NULL, constraint_json TEXT, confidence TEXT DEFAULT 'observed',
  PRIMARY KEY(src, dst, rel));

CREATE TABLE units(
  unit_id TEXT PRIMARY KEY CHECK(length(unit_id)=64),
  engine TEXT NOT NULL, doc_json TEXT NOT NULL, quality_json TEXT);

CREATE TABLE unit_sources(
  mod_id TEXT NOT NULL, unit_key TEXT NOT NULL, unit_id TEXT NOT NULL REFERENCES units(unit_id),
  PRIMARY KEY(mod_id, unit_key));

CREATE TABLE unit_atoms(
  unit_id TEXT NOT NULL REFERENCES units(unit_id), atom_sha256 TEXT NOT NULL REFERENCES atoms(sha256),
  role TEXT NOT NULL, PRIMARY KEY(unit_id, atom_sha256, role));
CREATE INDEX unit_atoms_sha ON unit_atoms(atom_sha256);

CREATE TABLE unit_pairs(
  a_id TEXT NOT NULL REFERENCES units(unit_id), b_id TEXT NOT NULL REFERENCES units(unit_id),
  kind TEXT NOT NULL, PRIMARY KEY(a_id, b_id, kind));

CREATE TABLE validations(
  id INTEGER PRIMARY KEY, gate TEXT NOT NULL, subject TEXT NOT NULL, rule_id TEXT NOT NULL,
  severity TEXT NOT NULL, message TEXT, at TEXT DEFAULT CURRENT_TIMESTAMP);

CREATE TABLE config_records(
  record_sha256 TEXT PRIMARY KEY CHECK(length(record_sha256)=64 AND record_sha256 = lower(record_sha256)),
  engine TEXT NOT NULL, kind TEXT NOT NULL, record_key TEXT NOT NULL, doc_json TEXT NOT NULL);
CREATE INDEX config_records_kind_key ON config_records(kind, record_key);

CREATE TABLE mod_record_refs(
  mod_id TEXT NOT NULL REFERENCES mods(mod_id) ON DELETE CASCADE,
  rel_path TEXT NOT NULL, kind TEXT NOT NULL, record_key TEXT NOT NULL,
  record_sha256 TEXT NOT NULL REFERENCES config_records(record_sha256),
  source_file_sha256 TEXT NOT NULL REFERENCES blobs(sha256),
  PRIMARY KEY(mod_id, rel_path, kind, record_key));
CREATE INDEX mod_record_refs_sha ON mod_record_refs(record_sha256);

CREATE TABLE assets(
  sha256 TEXT PRIMARY KEY CHECK(length(sha256)=64 AND sha256 = lower(sha256)) REFERENCES blobs(sha256),
  kind TEXT NOT NULL,
  source_tier TEXT NOT NULL,
  primary_mod_id TEXT NOT NULL REFERENCES mods(mod_id),
  role_tag TEXT NOT NULL,
  vault TEXT NOT NULL,
  size INTEGER NOT NULL,
  copyright_status TEXT NOT NULL DEFAULT 'unverified',
  meta_json TEXT,
  rig_family TEXT);
CREATE INDEX assets_role_tag ON assets(role_tag);
CREATE INDEX assets_kind ON assets(kind);
CREATE INDEX assets_tier ON assets(source_tier);
CREATE INDEX assets_rig_family ON assets(rig_family);

CREATE TABLE asset_mod_refs(
  sha256 TEXT NOT NULL REFERENCES assets(sha256) ON DELETE CASCADE,
  mod_id TEXT NOT NULL REFERENCES mods(mod_id) ON DELETE CASCADE,
  rel_path TEXT NOT NULL,
  PRIMARY KEY(sha256, mod_id, rel_path));
CREATE INDEX asset_mod_refs_sha ON asset_mod_refs(sha256);
CREATE INDEX asset_mod_refs_mod ON asset_mod_refs(mod_id);

CREATE TABLE asset_relations(
  parent_sha256 TEXT NOT NULL CHECK(length(parent_sha256)=64 AND parent_sha256 = lower(parent_sha256)),
  child_sha256 TEXT NOT NULL CHECK(length(child_sha256)=64 AND child_sha256 = lower(child_sha256)),
  relation_type TEXT NOT NULL,
  faction TEXT NOT NULL DEFAULT '',
  source_mod_id TEXT NOT NULL REFERENCES mods(mod_id) ON DELETE CASCADE,
  PRIMARY KEY(parent_sha256, child_sha256, relation_type, faction, source_mod_id));
CREATE INDEX asset_relations_parent ON asset_relations(parent_sha256);
CREATE INDEX asset_relations_child ON asset_relations(child_sha256);
CREATE INDEX asset_relations_type ON asset_relations(relation_type);

CREATE VIEW v_units AS
SELECT unit_id,
       doc_json ->> '$.unit_key'           AS unit_key,
       doc_json ->> '$.dictionary'         AS dictionary,
       doc_json ->> '$.mount'              AS mount,
       doc_json ->> '$.stats.upkeep'       AS upkeep,
       doc_json ->> '$.recruitable'        AS recruitable,
       quality_json ->> '$.mesh_grade'     AS mesh_grade,
       quality_json ->> '$.skin_grade'     AS skin_grade
FROM units;
"""

_ATOM_BY_EXT = {
    ".mesh": ("geometry", "m2tw.mesh"),
    ".texture": ("surface", "m2tw.texture"),
    ".dds": ("surface", "dds"),
    ".tga": ("ui_image", "tga"),
}
_ROLE_BY_EXT = {".mesh": "geometry", ".texture": "skin", ".dds": "skin", ".tga": "card"}
_GRADE_RANK = {"S": 0, "A": 1, "B": 2, "C": 3}


def resolve_db_backend(config: FactoryConfig | None = None) -> dict[str, Any]:
    """Resolve database backend; keeps SQL server extension seam while restricting runtime to SQLite."""
    backend = (
        os.environ.get("M2EX_DB_BACKEND")
        or (getattr(config, "db_backend", None) if config is not None else None)
        or "sqlite"
    ).strip().lower()
    if backend != "sqlite":
        raise NotImplementedError(
            f"Database backend '{backend}' is not supported yet; "
            "pure SQLite .db files are currently required (SQL server support is reserved for future use)."
        )
    return {
        "backend": "sqlite",
        "dsn": os.environ.get("M2EX_DB_URL", ""),
        "supported_backends": ["sqlite"],
        "reserved_backends": ["postgres", "mysql", "mssql"],
    }


def db_path(config: FactoryConfig) -> Path:
    env_db = os.environ.get("M2EX_CATALOG_DB")
    if env_db:
        return Path(env_db).resolve()
    cfg_db = getattr(config, "catalog_db", None)
    if cfg_db:
        return Path(cfg_db).resolve()
    return config.data_vault / "db" / "factory.db"


def _migrate_assets_rig_family(conn: sqlite3.Connection) -> None:
    """Safely add ``rig_family`` column to ``assets`` when opening an existing DB that lacks it."""
    has_assets = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='assets'"
    ).fetchone()
    if not has_assets:
        return
    cols = {r[1] for r in conn.execute("PRAGMA table_info(assets)").fetchall()}
    if "rig_family" not in cols:
        conn.execute("ALTER TABLE assets ADD COLUMN rig_family TEXT")
        conn.execute("CREATE INDEX IF NOT EXISTS assets_rig_family ON assets(rig_family)")
        conn.commit()


def connect(config: FactoryConfig | None = None, path: Path | str | None = None, *, readonly: bool = False) -> sqlite3.Connection:
    resolve_db_backend(config)
    target = Path(path) if path else db_path(config)  # type: ignore[arg-type]
    if readonly:
        conn = sqlite3.connect(f"file:{target.as_posix()}?mode=ro", uri=True)
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    if not readonly:
        _migrate_assets_rig_family(conn)
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(DDL)
    conn.execute("INSERT INTO meta(key,value) VALUES('db_schema_version',?)", (str(DB_SCHEMA_VERSION),))
    conn.commit()


def log_validation(conn: sqlite3.Connection, gate: str, subject: str, rule_id: str, message: str, severity: str = "error") -> None:
    conn.execute(
        "INSERT INTO validations(gate,subject,rule_id,severity,message) VALUES(?,?,?,?,?)",
        (gate, subject, rule_id, severity, message),
    )


# ---------------------------------------------------------------- unit documents


def normalize_unit_doc(doc: dict[str, Any]) -> dict[str, Any]:
    """Sort set-like arrays so equal definitions hash identically."""
    d = json.loads(canonical_json(doc))
    for key in ("ownership", "culture_tags", "anim_set", "armour_models"):
        if isinstance(d.get(key), list):
            d[key] = sorted(set(d[key])) if key != "armour_models" else d[key]
    if isinstance(d.get("atoms"), list):
        d["atoms"] = sorted(
            {(a["sha256"], a["role"]) for a in d["atoms"] if isinstance(a, dict) and "sha256" in a and "role" in a}
        )
        d["atoms"] = [{"sha256": s, "role": r} for s, r in d["atoms"]]
    return d


def unit_id_of(doc: dict[str, Any]) -> str:
    return canonical_sha256(normalize_unit_doc(doc))


def derive_dismounted_doc(mounted: dict[str, Any], *, anim_set: Iterable[str], keep_atoms: bool = True) -> dict[str, Any]:
    """Deterministically derive the hidden dismounted twin of a mounted unit (idempotent)."""
    base = normalize_unit_doc(mounted)
    foot = json.loads(canonical_json(base))
    foot["unit_key"] = f"{base['unit_key']}_dismounted"
    if base.get("dictionary"):
        foot["dictionary"] = f"{base['dictionary']}_dismounted"
    foot["mount"] = ""
    foot["recruitable"] = False
    foot["anim_set"] = sorted(set(anim_set))
    foot["derived_from"] = unit_id_of(base)
    if not keep_atoms:
        foot["atoms"] = []
    return normalize_unit_doc(foot)


def upsert_unit(
    conn: sqlite3.Connection,
    doc: dict[str, Any],
    *,
    mod_id: str | None = None,
    quality: dict[str, Any] | None = None,
    schema_name: str = "core/unit.schema.json",
) -> tuple[str, bool, list[SchemaIssue]]:
    """Validate, canonicalise and insert a unit. Returns (unit_id, created, issues).

    On schema issues nothing is written (the caller records quarantine rows). Referencing an atom whose
    blob is not in the vault raises ValueError (integrity error, not a shape error).
    """
    norm = normalize_unit_doc(doc)
    issues = validate(norm, schema_name)
    if issues:
        return "", False, issues
    for a in norm["atoms"]:
        if conn.execute("SELECT 1 FROM blobs WHERE sha256=?", (a["sha256"],)).fetchone() is None:
            raise ValueError(f"unit {norm['unit_key']!r} references unknown blob {a['sha256']}")
    uid = canonical_sha256(norm)
    cur = conn.execute(
        "INSERT OR IGNORE INTO units(unit_id,engine,doc_json,quality_json) VALUES(?,?,?,?)",
        (uid, norm["engine"], canonical_json(norm), json.dumps(quality, ensure_ascii=False) if quality else None),
    )
    created = cur.rowcount == 1
    if not created and quality:
        conn.execute("UPDATE units SET quality_json=? WHERE unit_id=?", (json.dumps(quality, ensure_ascii=False), uid))
    if mod_id:
        conn.execute("INSERT OR REPLACE INTO unit_sources(mod_id,unit_key,unit_id) VALUES(?,?,?)", (mod_id, norm["unit_key"], uid))
    for a in norm["atoms"]:
        ext_kind = _kind_for_role(a["role"])
        conn.execute(
            "INSERT OR IGNORE INTO atoms(sha256,engine,kind,format_id,meta_json) VALUES(?,?,?,?,?)",
            (a["sha256"], norm["engine"], ext_kind[0], ext_kind[1], None),
        )
        conn.execute("INSERT OR IGNORE INTO unit_atoms(unit_id,atom_sha256,role) VALUES(?,?,?)", (uid, a["sha256"], a["role"]))
    return uid, created, []


def _kind_for_role(role: str) -> tuple[str, str]:
    return {
        "geometry": ("geometry", "m2tw.mesh"),
        "skin": ("surface", "m2tw.texture"),
        "normal": ("surface", "m2tw.texture"),
        "attachment": ("attachment", "m2tw.attachment"),
        "card": ("ui_image", "tga"),
    }.get(role, ("other", "unknown"))


def link_pair(conn: sqlite3.Connection, mounted_id: str, foot_id: str, kind: str = "dismount") -> list[SchemaIssue]:
    """Validate pair rules on the stored documents and record the relation (relations never live inside docs)."""
    rows = {r["unit_id"]: json.loads(r["doc_json"]) for r in conn.execute("SELECT unit_id,doc_json FROM units WHERE unit_id IN (?,?)", (mounted_id, foot_id))}
    if mounted_id not in rows or foot_id not in rows:
        raise ValueError("both pair members must exist in units")
    issues = check_dismount_pair(rows[mounted_id], rows[foot_id])
    if not issues:
        conn.execute("INSERT OR IGNORE INTO unit_pairs(a_id,b_id,kind) VALUES(?,?,?)", (mounted_id, foot_id, kind))
    return issues


# ---------------------------------------------------------------- rebuild from vault


def _doc_from_catalog_entry(entry: dict[str, Any], culture_by_faction: dict[str, str]) -> dict[str, Any]:
    atoms = []
    for dep in entry.get("dependencies", []) or []:
        ext = Path(dep.get("rel_path", "")).suffix.lower()
        role = _ROLE_BY_EXT.get(ext)
        if role is None:
            continue
        low = dep["rel_path"].lower()
        if role == "skin" and ("normal" in low or "_n." in low or "_nm" in low or "_norm" in low):
            role = "normal"
        atoms.append({"sha256": dep["sha256"], "role": role})
    owners = [o.lower() for o in entry.get("ownership", [])]
    cultures = sorted({culture_by_faction[o].lower() for o in owners if culture_by_faction.get(o)})
    names = {k: entry[k] for k in ("orig_name", "orig_desc_short") if entry.get(k)}
    checks = entry.get("checks") or {}
    stats = {k: v for k, v in (entry.get("stats") or {}).items() if isinstance(v, (int, float, str, bool))}
    for k in ("soldiers", "cost", "upkeep"):
        if k in stats and isinstance(stats[k], str):
            try:
                stats[k] = int(stats[k])
            except ValueError:
                stats.pop(k)
    doc = {
        "_v": 1,
        "engine": "m2ex",
        "unit_key": entry.get("original_type", ""),
        "dictionary": entry.get("dictionary", ""),
        "category": entry.get("category", ""),
        "unit_class": entry.get("unit_class", ""),
        "soldier_model": entry.get("soldier_model", ""),
        "mount": entry.get("mount", "") or "",
        "ownership": owners,
        "culture_tags": [c for c in cultures if c],
        "armour_models": entry.get("armour_models", []) or [],
        "names": names,
        "stats": stats,
        "anim_set": sorted({s.lower() for s in checks.get("skeletons", []) if str(s).lower().startswith("fs_")}),
        "atoms": atoms,
        "recruitable": True,
    }
    return doc


def rebuild_db(config: FactoryConfig, *, db_file: Path | str | None = None, include_catalog_units: bool = True) -> dict[str, Any]:
    """Drop and rebuild the whole derived database from indexes (+ transitional catalog units)."""
    target = Path(db_file) if db_file else db_path(config)
    target.parent.mkdir(parents=True, exist_ok=True)
    for suffix in ("", "-wal", "-shm"):
        p = Path(str(target) + suffix)
        if p.exists():
            p.unlink()
    conn = connect(path=target)
    init_schema(conn)

    seen_blobs: dict[str, tuple[str, int]] = {}
    mods_n = files_n = conflicts = 0
    for idx_path in sorted(config.indexes_dir.glob("*.json")):
        idx = json.loads(idx_path.read_text(encoding="utf-8"))
        mod_id = idx.get("mod_id") or idx_path.stem
        tier = idx.get("tier", "")
        conn.execute(
            "INSERT INTO mods(mod_id,engine,name,version,parent_mod_id,tier,official_base,ingested_at,index_sha256) VALUES(?,?,?,?,?,?,?,?,?)",
            (
                mod_id,
                idx.get("engine", "m2ex"),
                idx.get("mod_name"),
                idx.get("version"),
                idx.get("parent_mod_id"),
                tier,
                1 if tier == "official_base" else 0,
                idx.get("ingested_at"),
                sha256_file(idx_path),
            ),
        )
        mods_n += 1
        new_blobs = []
        file_rows = []
        for rel, meta in idx.get("files", {}).items():
            sha = meta.get("sha256", "")
            if not sha:
                # Pack-only index entry (--from-packs) has no CAS blob bytes.
                continue
            prev = seen_blobs.get(sha)
            if prev is None:
                seen_blobs[sha] = (meta["vault"], meta["size"])
                new_blobs.append((sha, meta["vault"], meta["size"]))
            elif prev[0] != meta["vault"]:
                conflicts += 1
                log_validation(conn, "rebuild", sha, "blob.vault_conflict", f"{mod_id}:{rel} vault {meta['vault']} != {prev[0]}", "warning")
            file_rows.append((mod_id, rel, sha))
        conn.executemany("INSERT INTO blobs(sha256,vault,size) VALUES(?,?,?)", new_blobs)
        conn.executemany("INSERT INTO files(mod_id,rel_path,sha256) VALUES(?,?,?)", file_rows)
        files_n += len(file_rows)
    conn.commit()

    # Auto-classify all physical .mesh blobs into atoms with rig_family & decomposition flags
    mesh_rows = conn.execute(
        """
        SELECT b.sha256, b.vault, MIN(f.rel_path)
        FROM blobs b
        JOIN files f ON b.sha256 = f.sha256
        WHERE LOWER(f.rel_path) LIKE '%.mesh'
        GROUP BY b.sha256
        """
    ).fetchall()
    atom_rows = []
    for m_sha, m_vault, m_rel in mesh_rows:
        obj_root = config.data_objects_dir if m_vault == "data" else config.media_objects_dir
        obj_p = object_path(obj_root, m_sha)
        if not obj_p.is_file():
            gz_p = obj_p.with_suffix(".gz")
            if gz_p.is_file():
                obj_p = gz_p
            else:
                continue
        try:
            raw = obj_p.read_bytes()
            if obj_p.suffix == ".gz":
                raw = gzip.decompress(raw)
        except OSError:
            continue
        mi = parse_mesh_bytes(raw, rel_path=m_rel)
        rig = mi.get("rig") or {}
        uv_layout = _compute_mesh_uv_layout(raw)
        meta_doc = {
            "sample_rel_path": m_rel,
            "soldier_triangles": mi.get("soldier_triangles", 0),
            "vertices": mi.get("vertices", 0),
            "submeshes": mi.get("submeshes", 0),
            "uv_layout": uv_layout,
            **rig,
        }
        atom_rows.append((m_sha, "m2ex", "geometry", "m2tw.mesh", json.dumps(meta_doc, ensure_ascii=False)))
        if rig.get("rig_warning") and rig.get("rig_family") in ("anomalous_rig", "humanoid_head_shifted", "unparsed"):
            log_validation(conn, "ingest", m_rel, f"mesh.{rig['rig_family']}", rig["rig_warning"], "warning")
    if atom_rows:
        conn.executemany(
            "INSERT OR REPLACE INTO atoms(sha256,engine,kind,format_id,meta_json) VALUES(?,?,?,?,?)",
            atom_rows,
        )
        conn.commit()

    # Auto-classify all physical .cas animation/skeleton blobs into atoms
    mesh_meta_by_sha = {r[0]: json.loads(r[4]) for r in atom_rows}
    cas_rows = conn.execute(
        """
        SELECT b.sha256, b.vault, MIN(f.rel_path)
        FROM blobs b
        JOIN files f ON b.sha256 = f.sha256
        WHERE LOWER(f.rel_path) LIKE '%.cas'
        GROUP BY b.sha256
        """
    ).fetchall()
    cas_atom_rows = []
    cas_meta_by_sha: dict[str, dict[str, Any]] = {}
    for c_sha, c_vault, c_rel in cas_rows:
        obj_root = config.data_objects_dir if c_vault == "data" else config.media_objects_dir
        obj_p = object_path(obj_root, c_sha)
        if not obj_p.is_file():
            gz_p = obj_p.with_suffix(".gz")
            if gz_p.is_file():
                obj_p = gz_p
            else:
                continue
        try:
            raw = obj_p.read_bytes()
            if obj_p.suffix == ".gz":
                raw = gzip.decompress(raw)
        except OSError:
            continue
        ci = parse_cas_skeleton_bytes(raw, rel_path=c_rel)
        ci_doc = {"sample_rel_path": c_rel, **ci}
        cas_meta_by_sha[c_sha] = ci_doc
        cas_atom_rows.append((c_sha, "m2ex", "animation", "m2tw.cas", json.dumps(ci_doc, ensure_ascii=False)))
    if cas_atom_rows:
        conn.executemany(
            "INSERT OR REPLACE INTO atoms(sha256,engine,kind,format_id,meta_json) VALUES(?,?,?,?,?)",
            cas_atom_rows,
        )
        conn.commit()

    # Build verified compatible_with edges in atom_edges from modeldb + descr_skeleton.txt / official_skeletons
    global_cas_by_rel: dict[str, str] = {}
    global_skel_by_name: dict[str, str] = {}
    for g_mod, g_rel, g_sha in conn.execute(
        """
        SELECT m.name, LOWER(f.rel_path), f.sha256
        FROM files f JOIN mods m ON f.mod_id = m.mod_id
        WHERE LOWER(f.rel_path) LIKE '%.cas'
        """
    ).fetchall():
        if g_sha not in cas_meta_by_sha:
            continue
        global_cas_by_rel.setdefault(g_rel, g_sha)
        if g_rel.startswith("data/animations/_skeletons/") and g_rel.endswith(".cas"):
            skel_key = g_rel.rsplit("/", 1)[-1][:-4]
            global_skel_by_name.setdefault(skel_key, g_sha)
        if g_mod.startswith("kingdoms_"):
            dlc = g_mod.removeprefix("kingdoms_")
            global_cas_by_rel.setdefault(f"mods/{dlc}/{g_rel}", g_sha)

    edge_rows = []
    seen_edges: set[tuple[str, str]] = set()
    for mod_id_row in conn.execute("SELECT DISTINCT mod_id FROM files WHERE LOWER(rel_path) LIKE '%battle_models.modeldb'").fetchall():
        m_id = mod_id_row[0]
        mod_files = {
            r[0].lower(): (r[1], r[2])
            for r in conn.execute(
                "SELECT f.rel_path, f.sha256, b.vault FROM files f JOIN blobs b ON f.sha256=b.sha256 WHERE f.mod_id=?",
                (m_id,),
            ).fetchall()
        }
        mdb_entry = next((v for k, v in mod_files.items() if k.endswith("battle_models.modeldb")), None)
        skel_entry = next((v for k, v in mod_files.items() if k.endswith("descr_skeleton.txt")), None)
        if not mdb_entry or not skel_entry:
            continue
        def _read_txt(sha_vault: tuple[str, str]) -> str:
            s, v = sha_vault
            rt = config.data_objects_dir if v == "data" else config.media_objects_dir
            p = object_path(rt, s)
            if not p.is_file():
                p = p.with_suffix(".gz")
            if not p.is_file():
                return ""
            b = p.read_bytes()
            return (gzip.decompress(b) if p.suffix == ".gz" else b).decode("utf-8", errors="replace")

        mdb_txt = _read_txt(mdb_entry)
        skel_txt = _read_txt(skel_entry)
        mdb_models = parse_modeldb_text(mdb_txt)
        skel_map = parse_descr_skeleton_text(skel_txt)

        def _evt_reader(evt_rel: str) -> str | None:
            el = evt_rel.lower()
            sv = mod_files.get(el)
            if not sv and el.startswith("mods/"):
                parts = el.split("/", 2)
                if len(parts) == 3:
                    sv = mod_files.get(parts[2])
            return _read_txt(sv) if sv else None

        for iss in validate_skeleton_hit_events(skel_txt, evt_reader=_evt_reader):
            log_validation(conn, "ingest", f"{iss['skeleton']}:{iss['slot']}", iss["rule"], iss["message"], "warning")
        for m_name, entry in mdb_models.items():
            mesh_shas = []
            for mp in entry.get("meshes", []):
                ml = mp.replace("\\", "/").lstrip("/").lower()
                if not ml.startswith("data/"):
                    ml = f"data/{ml}"
                if ml in mod_files and mod_files[ml][0] in mesh_meta_by_sha:
                    mesh_shas.append(mod_files[ml][0])
            if not mesh_shas:
                continue
            for sk_name in entry.get("skeletons", []):
                rep_cas_sha = global_skel_by_name.get(sk_name.lower())
                sk = skel_map.get(sk_name.lower())
                if not rep_cas_sha and sk:
                    for cp in ([sk["default_cas"]] if sk.get("default_cas") else []) + sk.get("cas_paths", []):
                        cl = cp.lower()
                        if cl in mod_files and mod_files[cl][0] in cas_meta_by_sha:
                            rep_cas_sha = mod_files[cl][0]
                            break
                        if cl in global_cas_by_rel:
                            rep_cas_sha = global_cas_by_rel[cl]
                            break
                        if cl.startswith("mods/"):
                            parts = cl.split("/", 2)
                            if len(parts) == 3 and parts[2] in global_cas_by_rel:
                                rep_cas_sha = global_cas_by_rel[parts[2]]
                                break
                if not rep_cas_sha:
                    continue
                skel_info = cas_meta_by_sha[rep_cas_sha]
                if skel_info.get("skeleton_family") == "weapon_attachment":
                    continue
                for m_sha in mesh_shas:
                    if (m_sha, rep_cas_sha) in seen_edges:
                        continue
                    seen_edges.add((m_sha, rep_cas_sha))
                    ok, reason = check_mesh_skeleton_compatibility(mesh_meta_by_sha[m_sha], skel_info)
                    if ok:
                        c_json = json.dumps({"skeleton": sk_name, "bone_count": skel_info["bone_count"]}, ensure_ascii=False)
                        edge_rows.append((m_sha, rep_cas_sha, "compatible_with", c_json, "verified"))
                    elif reason:
                        log_validation(conn, "ingest", f"{m_name}:{sk_name}", "rig.skeleton_mismatch", reason, "warning")
    if edge_rows:
        conn.executemany(
            "INSERT OR IGNORE INTO atom_edges(src,dst,rel,constraint_json,confidence) VALUES(?,?,?,?,?)",
            edge_rows,
        )
        conn.commit()

    _ingest_config_records(conn, config)
    _populate_assets_and_refs(conn, mesh_meta_by_sha=mesh_meta_by_sha)
    _populate_asset_relations(conn, config)

    units_ok = units_rejected = units_new = 0
    if include_catalog_units:
        cat_path = config.catalog_dir / "units_catalog.json"
        if cat_path.is_file():
            from m2tw_indexer.catalog import list_base_factions_and_mounts

            cat = json.loads(cat_path.read_text(encoding="utf-8"))
            culture_cache: dict[str, dict[str, str]] = {}
            for entry in cat.get("units", {}).values():
                mod_id = entry.get("source_mod", "")
                if mod_id not in culture_cache:
                    try:
                        meta = list_base_factions_and_mounts(mod_id, config)
                        culture_cache[mod_id] = {f["id"].lower(): f.get("culture", "") for f in meta["factions"]}
                    except Exception:
                        culture_cache[mod_id] = {}
                doc = _doc_from_catalog_entry(entry, culture_cache[mod_id])
                quality = {
                    "mesh_grade": entry.get("mesh_grade"),
                    "skin_grade": entry.get("skin_grade"),
                    "reskin_candidate": entry.get("reskin_candidate"),
                    "soldier_triangles": (entry.get("checks") or {}).get("soldier_triangles"),
                }
                try:
                    uid, created, issues = upsert_unit(conn, doc, mod_id=mod_id, quality=quality)
                except ValueError as exc:
                    log_validation(conn, "ingest", f"{mod_id}:{doc['unit_key']}", "unit.integrity", str(exc))
                    units_rejected += 1
                    continue
                if issues:
                    units_rejected += 1
                    for i in issues[:3]:
                        log_validation(conn, "ingest", f"{mod_id}:{doc['unit_key']}", f"unit.{i.rule}", f"{i.path}: {i.message}")
                    continue
                units_ok += 1
                units_new += int(created)
            conn.commit()

    conn.execute("INSERT OR REPLACE INTO meta(key,value) VALUES('rebuilt_at', datetime('now'))")
    conn.commit()
    result = stats(conn)
    result.update({"units_accepted": units_ok, "units_rejected": units_rejected, "units_unique_ids": units_new, "blob_vault_conflicts": conflicts})
    conn.close()
    return result


# ---------------------------------------------------------------- queries


def stats(conn: sqlite3.Connection) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for t in (
        "mods",
        "blobs",
        "files",
        "atoms",
        "atom_edges",
        "assets",
        "asset_mod_refs",
        "asset_relations",
        "units",
        "unit_sources",
        "unit_atoms",
        "unit_pairs",
        "validations",
    ):
        out[t] = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
    out["files_per_blob_dedup"] = round(out["files"] / out["blobs"], 3) if out["blobs"] else 0
    out["mesh_grades"] = {r[0] or "?": r[1] for r in conn.execute("SELECT mesh_grade, COUNT(*) FROM v_units GROUP BY mesh_grade")}
    out["mesh_rig_families"] = _mesh_rig_family_counts(conn)
    return out


def _mesh_rig_family_counts(conn: sqlite3.Connection) -> dict[str, int]:
    """Count geometry assets by ``rig_family``, falling back to legacy ``atoms`` if needed."""
    cols = {r[1] for r in conn.execute("PRAGMA table_info(assets)").fetchall()}
    has_atoms = bool(
        conn.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='atoms'").fetchone()
    )
    if "rig_family" in cols:
        if has_atoms:
            rows = conn.execute(
                """
                SELECT COALESCE(NULLIF(a.rig_family, ''), json_extract(at.meta_json, '$.rig_family')), COUNT(*)
                FROM assets a
                LEFT JOIN atoms at ON a.sha256 = at.sha256 AND at.kind = 'geometry'
                WHERE a.kind = 'geometry'
                GROUP BY 1
                """
            ).fetchall()
            if rows:
                return {r[0] or "?": r[1] for r in rows}
        else:
            rows = conn.execute(
                "SELECT rig_family, COUNT(*) FROM assets WHERE kind='geometry' GROUP BY 1"
            ).fetchall()
            if rows:
                return {r[0] or "?": r[1] for r in rows}
    if has_atoms:
        return {
            r[0] or "?": r[1]
            for r in conn.execute(
                "SELECT json_extract(meta_json, '$.rig_family'), COUNT(*) FROM atoms WHERE kind='geometry' AND meta_json IS NOT NULL GROUP BY 1"
            )
        }
    return {}


def reverse_lookup(conn: sqlite3.Connection, sha256: str) -> dict[str, Any]:
    """Who uses this object? files (mod/path), atoms, and the units referencing it."""
    files = [dict(r) for r in conn.execute("SELECT mod_id, rel_path FROM files WHERE sha256=? ORDER BY mod_id, rel_path", (sha256,))]
    units = [
        dict(r)
        for r in conn.execute(
            """SELECT DISTINCT u.unit_id, v.unit_key, ua.role FROM unit_atoms ua
               JOIN units u ON u.unit_id=ua.unit_id JOIN v_units v ON v.unit_id=u.unit_id
               WHERE ua.atom_sha256=? ORDER BY v.unit_key""",
            (sha256,),
        )
    ]
    atom = conn.execute("SELECT kind, format_id FROM atoms WHERE sha256=?", (sha256,)).fetchone()
    return {"sha256": sha256, "atom": dict(atom) if atom else None, "files": files, "units": units}


def recommend_assets(
    conn: sqlite3.Connection,
    *,
    anim_set: Iterable[str],
    culture_tags: Iterable[str] = (),
    culture_weights: dict[str, float] | None = None,
    limit: int = 20,
) -> list[dict[str, Any]]:
    """Recommend existing units as asset donors.

    HARD filter: the candidate's animation set must contain every required animation (`.cas` skeleton
    name). SOFT score: weighted overlap of culture tags; ties break on mesh grade, then unit_id.
    """
    required = sorted(set(anim_set))
    where = " AND ".join(
        ["EXISTS (SELECT 1 FROM json_each(u.doc_json, '$.anim_set') j WHERE j.value = ?)"] * len(required)
    ) or "1=1"
    rows = conn.execute(
        f"SELECT u.unit_id, v.unit_key, v.mesh_grade, u.doc_json ->> '$.culture_tags' AS cultures "
        f"FROM units u JOIN v_units v ON v.unit_id = u.unit_id WHERE {where}",
        required,
    ).fetchall()
    weights = dict(culture_weights or {})
    wanted = {t: weights.get(t, 1.0) for t in culture_tags}
    scored = []
    for r in rows:
        tags = set(json.loads(r["cultures"] or "[]"))
        score = sum(w for t, w in wanted.items() if t in tags)
        scored.append(
            {
                "unit_id": r["unit_id"],
                "unit_key": r["unit_key"],
                "mesh_grade": r["mesh_grade"],
                "score": score,
                "matched_cultures": sorted(t for t in wanted if t in tags),
            }
        )
    scored.sort(key=lambda x: (-x["score"], _GRADE_RANK.get(x["mesh_grade"] or "", 9), x["unit_id"]))
    return scored[:limit]


ConfigRecordList = list[tuple[str, str, dict[str, Any]]]


@dataclass(frozen=True)
class _ConfigDispatchSpec:
    kind: str
    sql_like: tuple[str, ...]
    matcher: Callable[[str, str], bool]
    parser: Callable[[bytes, str], ConfigRecordList]


def _decode_utf8(raw_bytes: bytes) -> str:
    return raw_bytes.decode("utf-8", errors="replace")


def _dict_text_parser(
    kind: str,
    parse_fn: Callable[[str], dict[str, Any]],
    *,
    subkey: str | None = None,
    lower_key: bool = False,
) -> Callable[[bytes, str], ConfigRecordList]:
    def _parse(raw_bytes: bytes, _rp_low: str) -> ConfigRecordList:
        parsed = parse_fn(_decode_utf8(raw_bytes))
        mapping = parsed.get(subkey, {}) if subkey else parsed
        return [(kind, k.lower() if lower_key else k, doc) for k, doc in mapping.items()]

    return _parse


def _single_text_parser(
    kind: str,
    parse_fn: Callable[[str], dict[str, Any]],
    key_fn: Callable[[dict[str, Any], str], str] | None = None,
) -> Callable[[bytes, str], ConfigRecordList]:
    def _parse(raw_bytes: bytes, rp_low: str) -> ConfigRecordList:
        doc = parse_fn(_decode_utf8(raw_bytes))
        rkey = key_fn(doc, rp_low) if key_fn else rp_low
        return [(kind, rkey, doc)]

    return _parse


def _world_bytes_parser(
    kind: str,
    parse_fn: Callable[[bytes], dict[str, Any]],
) -> Callable[[bytes, str], ConfigRecordList]:
    def _parse(raw_bytes: bytes, rp_low: str) -> ConfigRecordList:
        doc = parse_fn(raw_bytes)
        return [(kind, rp_low, doc)] if doc.get("valid") else []

    return _parse


def _kv_bytes_parser(
    kind: str,
    parse_fn: Callable[[bytes], dict[str, Any]],
) -> Callable[[bytes, str], ConfigRecordList]:
    def _parse(raw_bytes: bytes, _rp_low: str) -> ConfigRecordList:
        return [(kind, k.lower(), {"key": k, "text": val}) for k, val in parse_fn(raw_bytes).items()]

    return _parse


def _parse_edu_records(raw_bytes: bytes, _rp_low: str) -> ConfigRecordList:
    items: ConfigRecordList = []
    for doc in parse_edu_text(_decode_utf8(raw_bytes)):
        ukey = str(doc.get("type") or doc.get("dictionary") or "").strip().lower()
        if ukey:
            items.append(("edu", ukey, doc))
    return items


def _parse_unit_text_records(raw_bytes: bytes, _rp_low: str) -> ConfigRecordList:
    grouped = group_unit_texts(parse_export_units_text(raw_bytes))
    return [("unit_text", k.lower(), doc) for k, doc in grouped.items()]


def _parse_sounds_and_voice_records(raw_bytes: bytes, rp_low: str) -> ConfigRecordList:
    doc = parse_sounds_text(_decode_utf8(raw_bytes), source_name=rp_low)
    records: ConfigRecordList = [("sounds", rp_low, doc)]

    accents_by_key: dict[str, set[str]] = defaultdict(set)
    classes_by_key: dict[str, set[str]] = defaultdict(set)
    samples_by_key: dict[str, int] = defaultdict(int)
    canonical_keys: dict[str, str] = {}

    for ev in doc.get("events") or ():
        ctx = ev.get("context") or {}
        raw_vocal = ctx.get("vocal", "")
        vkey = normalize_vocal_key(raw_vocal) if raw_vocal else ""
        if not vkey:
            continue
        vlow = vkey.lower()
        canonical_keys.setdefault(vlow, vkey)
        if ctx.get("accent"):
            accents_by_key[vlow].add(ctx["accent"])
        if ctx.get("class"):
            classes_by_key[vlow].add(ctx["class"])
        samples_by_key[vlow] += len(ev.get("samples") or ())

    for vlow, vkey in sorted(canonical_keys.items()):
        sem = lookup_vocal_semantics(vkey)
        if sem is None:
            continue
        sem_doc = {
            **sem,
            "source_file": rp_low,
            "observed_accents": sorted(accents_by_key[vlow]),
            "observed_classes": sorted(classes_by_key[vlow]),
            "sample_count": samples_by_key[vlow],
        }
        records.append(("voice_semantics", vlow, sem_doc))

    return records


def _exact_spec(rel_path: str, kind: str, parser: Callable[[bytes, str], ConfigRecordList]) -> _ConfigDispatchSpec:
    return _ConfigDispatchSpec(kind, (rel_path,), lambda rp, _bn: rp == rel_path, parser)


def _suffix_spec(suffix: str, kind: str, parser: Callable[[bytes, str], ConfigRecordList]) -> _ConfigDispatchSpec:
    return _ConfigDispatchSpec(kind, (f"%{suffix}",), lambda rp, _bn: rp.endswith(suffix), parser)


def _basename_spec(filename: str, kind: str, parser: Callable[[bytes, str], ConfigRecordList]) -> _ConfigDispatchSpec:
    return _ConfigDispatchSpec(kind, (filename, f"%/{filename}"), lambda _rp, bn: bn == filename, parser)


def _prefix_ext_spec(
    prefix: str, ext: str, kind: str, parser: Callable[[bytes, str], ConfigRecordList]
) -> _ConfigDispatchSpec:
    return _ConfigDispatchSpec(
        kind,
        (f"{prefix}%{ext}", f"%/{prefix}%{ext}"),
        lambda _rp, bn: bn.startswith(prefix) and bn.endswith(ext),
        parser,
    )


CONFIG_DISPATCH_TABLE: tuple[_ConfigDispatchSpec, ...] = (
    _suffix_spec("descr_mount.txt", "mount", _dict_text_parser("mount", parse_descr_mount_text)),
    _suffix_spec("descr_skeleton.txt", "skeleton", _dict_text_parser("skeleton", parse_descr_skeleton_text)),
    _suffix_spec("battle_models.modeldb", "modeldb", _dict_text_parser("modeldb", parse_modeldb_text, lower_key=True)),
    _suffix_spec("export_descr_unit.txt", "edu", _parse_edu_records),
    _exact_spec("data/export_descr_buildings.txt", "edb", _dict_text_parser("edb", parse_edb_text)),
    _exact_spec("data/descr_cultures.txt", "culture", _dict_text_parser("culture", parse_descr_cultures_text)),
    _exact_spec("data/descr_sm_factions.txt", "faction", _dict_text_parser("faction", parse_descr_sm_factions_text)),
    _exact_spec("data/descr_beliefs.txt", "belief", _dict_text_parser("belief", parse_descr_beliefs_text)),
    _exact_spec(
        "data/descr_building_battle.txt",
        "building_battle",
        _dict_text_parser("building_battle", parse_descr_building_battle_text),
    ),
    _suffix_spec(".worldpkgdesc", "worldpkgdesc", _world_bytes_parser("worldpkgdesc", parse_worldpkgdesc_bytes)),
    _suffix_spec(".world", "world", _world_bytes_parser("world", parse_world_bytes)),
    _basename_spec(
        "descr_strat.txt",
        "descr_strat",
        _single_text_parser("descr_strat", parse_descr_strat_text, lambda d, rp: str(d.get("campaign") or rp).strip().lower()),
    ),
    _basename_spec("descr_regions.txt", "region", _dict_text_parser("region", parse_descr_regions_text, subkey="regions", lower_key=True)),
    _basename_spec("descr_sm_resources.txt", "resource", _dict_text_parser("resource", parse_descr_sm_resources_text, subkey="resources", lower_key=True)),
    _basename_spec("descr_climates.txt", "climate", _dict_text_parser("climate", parse_descr_climates_text, subkey="climates", lower_key=True)),
    _basename_spec("export_descr_character_traits.txt", "trait", _dict_text_parser("trait", parse_character_traits_text, subkey="traits", lower_key=True)),
    _basename_spec("export_descr_ancillaries.txt", "ancillary", _dict_text_parser("ancillary", parse_ancillaries_text, subkey="ancillaries", lower_key=True)),
    _basename_spec("export_units.txt", "unit_text", _parse_unit_text_records),
    _basename_spec("names.txt", "name_text", _kv_bytes_parser("name_text", parse_names_text)),
    _basename_spec("export_vnvs.txt", "vnv_text", _kv_bytes_parser("vnv_text", parse_export_vnvs_text)),
    _basename_spec("descr_projectile.txt", "projectile", _dict_text_parser("projectile", parse_descr_projectile_text, subkey="projectiles", lower_key=True)),
    _basename_spec("descr_engines.txt", "engine", _dict_text_parser("engine", parse_descr_engines_text, subkey="engines", lower_key=True)),
    _basename_spec("descr_mounted_engines.txt", "mounted_engine", _dict_text_parser("mounted_engine", parse_descr_mounted_engines_text, subkey="engines", lower_key=True)),
    _basename_spec("descr_campaign_ai_db_ex.xml", "campaign_ai_ex", _single_text_parser("campaign_ai_ex", parse_campaign_ai_db_ex_text)),
    _basename_spec("descr_water_ex.txt", "water_ex", _single_text_parser("water_ex", parse_descr_water_ex_text)),
    _basename_spec("descr_water_effects_ex.txt", "water_effects_ex", _single_text_parser("water_effects_ex", parse_descr_water_effects_ex_text)),
    _basename_spec("descr_strategy_lighting_ex.txt", "strategy_lighting_ex", _single_text_parser("strategy_lighting_ex", parse_descr_strategy_lighting_ex_text)),
    _prefix_ext_spec("descr_sounds", ".txt", "sounds", _parse_sounds_and_voice_records),
    _prefix_ext_spec("export_descr_sounds", ".txt", "sounds", _parse_sounds_and_voice_records),
)


def _match_config_spec(rp_low: str) -> _ConfigDispatchSpec | None:
    basename = rp_low.rsplit("/", 1)[-1]
    for spec in CONFIG_DISPATCH_TABLE:
        if spec.matcher(rp_low, basename):
            return spec
    return None


def _read_blob_bytes(config: FactoryConfig, vault: str, sha256: str) -> bytes | None:
    rt = config.data_objects_dir if vault == "data" else config.media_objects_dir
    p = object_path(rt, sha256)
    if not p.is_file():
        p = p.with_suffix(".gz")
    if not p.is_file():
        return None
    raw = p.read_bytes()
    return gzip.decompress(raw) if p.suffix == ".gz" else raw


def _ingest_config_records(conn: sqlite3.Connection, config: FactoryConfig) -> int:
    """Dissect structured game text configs into content-addressed ``config_records`` with mod provenance."""
    like_patterns = [pat for spec in CONFIG_DISPATCH_TABLE for pat in spec.sql_like]
    where_sql = " OR ".join("LOWER(f.rel_path) LIKE ?" for _ in like_patterns)
    target_rows = conn.execute(
        f"""
        SELECT f.mod_id, m.engine, f.rel_path, f.sha256, b.vault
        FROM files f
        JOIN blobs b ON f.sha256 = b.sha256
        JOIN mods m ON f.mod_id = m.mod_id
        WHERE {where_sql}
        """,
        like_patterns,
    ).fetchall()

    parsed_cache: dict[tuple[str, str], ConfigRecordList] = {}
    rec_rows: list[tuple[str, str, str, str, str]] = []
    ref_rows: list[tuple[str, str, str, str, str, str]] = []

    for mod_id, engine, rel_path, file_sha, vault in target_rows:
        rp_low = rel_path.replace("\\", "/").lower()
        spec = _match_config_spec(rp_low)
        if spec is None:
            continue

        ckey = (spec.kind, file_sha)
        if ckey not in parsed_cache:
            raw_bytes = _read_blob_bytes(config, vault, file_sha)
            parsed_cache[ckey] = spec.parser(raw_bytes, rp_low) if raw_bytes is not None else []

        for rec_kind, rkey, doc in parsed_cache[ckey]:
            payload = {"kind": rec_kind, "key": rkey, "doc": doc}
            rsha = canonical_sha256(payload)
            rec_rows.append((rsha, engine, rec_kind, rkey, canonical_json(doc)))
            ref_rows.append((mod_id, rel_path, rec_kind, rkey, rsha, file_sha))

    if rec_rows:
        conn.executemany(
            "INSERT OR IGNORE INTO config_records(record_sha256,engine,kind,record_key,doc_json) VALUES(?,?,?,?,?)",
            rec_rows,
        )
    if ref_rows:
        conn.executemany(
            "INSERT OR REPLACE INTO mod_record_refs(mod_id,rel_path,kind,record_key,record_sha256,source_file_sha256) VALUES(?,?,?,?,?,?)",
            ref_rows,
        )
    conn.commit()
    return len(ref_rows)


def query_config_provenance(conn: sqlite3.Connection, kind: str, record_key: str) -> list[dict[str, Any]]:
    """Return every distinct value-hash for ``(kind, record_key)`` along with the mods using it."""
    rows = conn.execute(
        """
        SELECT r.record_sha256, c.doc_json, GROUP_CONCAT(DISTINCT m.name) AS mod_names, COUNT(*) AS ref_count
        FROM mod_record_refs r
        JOIN config_records c ON r.record_sha256 = c.record_sha256
        JOIN mods m ON r.mod_id = m.mod_id
        WHERE r.kind = ? AND r.record_key = ?
        GROUP BY r.record_sha256
        ORDER BY ref_count DESC
        """,
        (kind, record_key.lower()),
    ).fetchall()
    return [
        {
            "record_sha256": r["record_sha256"],
            "mods": sorted((r["mod_names"] or "").split(",")),
            "ref_count": r["ref_count"],
            "doc": json.loads(r["doc_json"]),
        }
        for r in rows
    ]


_COPYRIGHT_BY_TIER = {
    "vanilla": "verified_vanilla",
    "official_dlc": "verified_dlc",
    "third_party_mod": "unverified",
}


def _classify_asset(rel_path: str) -> tuple[str, str]:
    """Return ``(kind, role_tag)`` separating ``derived_unit_card``, ``script_template``, and ``core_asset``."""
    low = rel_path.replace("\\", "/").lower()
    name = low.rsplit("/", 1)[-1]
    ext = Path(low).suffix
    if ext == ".tga" and (
        "/ui/units/" in f"/{low}"
        or "/ui/unit_info/" in f"/{low}"
        or name.startswith("#")
        or name.endswith("_info.tga")
    ):
        return ("derived_unit_card", "derived_unit_card")
    if ext in (".nut", ".lua") or ("/scripts/" in f"/{low}" and ext == ".txt"):
        return ("script_template", "script_template")
    if ext == ".mesh":
        return ("geometry", "core_asset")
    if ext in (".texture", ".dds"):
        is_norm = "normal" in low or "_norm" in low or "_nm" in low or "_n." in low
        return ("normal_map" if is_norm else "surface", "core_asset")
    if ext == ".spr":
        return ("sprite", "core_asset")
    if ext == ".cas":
        return ("skeleton" if "_skeletons/" in low else "animation", "core_asset")
    if ext == ".bik":
        return ("fmv", "core_asset")
    if ext == ".cur":
        return ("cursor", "core_asset")
    if ext in (".cuf", ".ttf", ".otf"):
        return ("font", "core_asset")
    if ext in (".fx", ".vsh", ".psh", ".hlsl"):
        return ("shader", "core_asset")
    if ext in (".world", ".worldpkgdesc"):
        return ("settlement_layout", "core_asset")
    if ext == ".tga":
        if any(seg in f"/{low}" for seg in ("/terrain/", "/vegetation/", "/new_vegetation/", "/banners/", "/overlaytextures/", "/textures/", "/models_effects/")):
            return ("surface", "core_asset")
        return ("ui_image", "core_asset")
    if ext in (".wav", ".mp3", ".ogg"):
        return ("audio", "core_asset")
    if ext in (".txt", ".modeldb", ".xml", ".cfg", ".json"):
        return ("config", "core_asset")
    return ("other", "core_asset")


def _compute_mesh_uv_layout(raw: bytes) -> dict[str, float]:
    """Precompute 2:1 atlas UV layout flags for a `.mesh` blob."""
    default = {
        "body_uv_u_scale": 1.0,
        "body_uv_u_offset": 0.0,
        "att_uv_u_scale": 1.0,
        "att_uv_u_offset": 0.0,
    }
    try:
        geom = extract_mesh_geometry_bytes(raw)
    except Exception:
        return default
    uvs = geom.get("uvs") or []
    groups = geom.get("groups") or {}
    if not uvs or not groups:
        return default
    body_u_max: float | None = None
    att_u_min: float | None = None
    for grp, items in groups.items():
        for it in items or []:
            idxs = it.get("indices") or []
            if not idxs:
                continue
            role = classify_submesh_role(grp, it.get("name") or "", tri_count=it.get("tri_count", 0))
            slot = role.get("texture_slot")
            for idx in idxs:
                u = float(uvs[idx * 2])
                if slot == "attachment":
                    att_u_min = u if att_u_min is None else min(att_u_min, u)
                else:
                    body_u_max = u if body_u_max is None else max(body_u_max, u)
    att_half = att_u_min is not None and att_u_min >= 0.49
    body_half = body_u_max is not None and body_u_max <= 0.51 and (att_u_min is None or att_half)
    return {
        "body_uv_u_scale": 2.0 if body_half else 1.0,
        "body_uv_u_offset": 0.0,
        "att_uv_u_scale": 2.0 if att_half else 1.0,
        "att_uv_u_offset": -1.0 if att_half else 0.0,
    }


def _populate_assets_and_refs(
    conn: sqlite3.Connection,
    *,
    mesh_meta_by_sha: dict[str, dict[str, Any]] | None = None,
) -> None:
    """Populate Tier-1 ``assets`` and ``asset_mod_refs`` with provenance tier priority."""
    best_by_sha: dict[str, tuple[int, str, str, str, str, int]] = {}
    ref_rows: list[tuple[str, str, str]] = []

    rows = conn.execute(
        """
        SELECT f.sha256, f.mod_id, f.rel_path, m.tier, b.vault, b.size
        FROM files f
        JOIN blobs b ON f.sha256 = b.sha256
        JOIN mods m ON f.mod_id = m.mod_id
        ORDER BY f.mod_id, f.rel_path
        """
    ).fetchall()

    for sha, mod_id, rel_path, raw_tier, vault, size in rows:
        ref_rows.append((sha, mod_id, rel_path))
        stier = _normalize_source_tier(raw_tier)
        rank = _TIER_RANK[stier]
        prev = best_by_sha.get(sha)
        if prev is None or (rank, mod_id, rel_path) < (prev[0], prev[2], prev[3]):
            best_by_sha[sha] = (rank, stier, mod_id, rel_path, vault, size)

    mesh_meta = mesh_meta_by_sha or {}
    asset_rows = []
    for sha, (_rank, stier, primary_mod_id, rel_path, vault, size) in best_by_sha.items():
        kind, role_tag = _classify_asset(rel_path)
        cstatus = _COPYRIGHT_BY_TIER[stier]
        meta_json = None
        rig_family = None
        if kind == "geometry" and sha in mesh_meta:
            if "uv_layout" in mesh_meta[sha]:
                meta_json = json.dumps({"uv_layout": mesh_meta[sha]["uv_layout"]}, ensure_ascii=False)
            rig_val = mesh_meta[sha].get("rig_family")
            if rig_val:
                rig_family = str(rig_val)
        asset_rows.append((sha, kind, stier, primary_mod_id, role_tag, vault, size, cstatus, meta_json, rig_family))

    if asset_rows:
        conn.executemany(
            """
            INSERT OR REPLACE INTO assets(
              sha256, kind, source_tier, primary_mod_id, role_tag, vault, size, copyright_status, meta_json, rig_family
            ) VALUES(?,?,?,?,?,?,?,?,?,?)
            """,
            asset_rows,
        )
    if ref_rows:
        conn.executemany(
            "INSERT OR IGNORE INTO asset_mod_refs(sha256, mod_id, rel_path) VALUES(?,?,?)",
            ref_rows,
        )
    conn.commit()
