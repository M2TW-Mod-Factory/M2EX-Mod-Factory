# Atomicity & Code-Quality Audit (`M2EX-Mod-Factory`)

Audit scope: `.py` modules across `packages/`, `orchestrator/`, and `shells/`, with focused review of recently added modules.

---

## 1. Summary Matrix (Priority & Core Modules)

| Module | Lines | Longest Function (lines) | Max Nesting | Severity | Primary Finding |
|---|---:|---:|---:|---|---|
| `packages/m2tw-atlas/m2tw_atlas/material_upgrade.py` | 289 | `export_upgraded_textures` (82) | 3 | `PASS` | Clean SHA-256 pipeline, shallow nesting, full docstrings |
| `packages/m2tw-core/m2tw_core/engine_limits.py` | 351 | `load_engine_limits` (<40) | <=3 | `PASS` | Clean data-driven registry with `_entry()` helper |
| `packages/m2tw-indexer/m2tw_indexer/parsers/units_text.py` | 88 | `parse_m2tw_kv_text` (<30) | <=3 | `PASS` | Thin, single-purpose wrappers over `parse_m2tw_kv_text` |
| `packages/m2tw-indexer/m2tw_indexer/parsers/projectiles.py` | 286 | `_parse_engines_common` (112) | 8 | `PASS` | Cleanly shares `_parse_engines_common`; minor split candidate |
| `packages/m2tw-indexer/m2tw_indexer/parsers/settlement_world.py` | 380 | `parse_world_bytes` (103) | 7 | `PASS` | Well-factored binary helpers; graceful error returns |
| `packages/m2tw-studio/m2tw_studio/city_assembler.py` | 412 | `assemble_tactical_city` (130) | 4 | `PASS` | Clear pipeline; duplicates `_open_readonly_db` from `building_service.py` |
| `packages/m2tw-linter/m2tw_linter/limits_audit.py` | 470 | `_audit_m2ex_limits` (103) | 5 | `PASS` | Refactored in Phase B into `_collect_m2ex_markers`, `_extract_spec_metrics`, `_audit_vanilla_limits`, `_audit_m2ex_caps_and_factions`, `_audit_m2ex_limits` |
| `packages/m2tw-indexer/m2tw_indexer/parsers/campaign_data.py` | 899 | `parse_descr_strat_text` (211) | 14 | `REFACTOR` | Deep nesting (11-14) and duplicated trigger/effect parsing |
| `packages/m2tw-studio/m2tw_studio/building_service.py` | 790 | `get_building_detail` (191) | 10 | `REFACTOR` | Oversized service functions (`list_buildings`, `get_building_detail`, `validate_building_json`) |
| `packages/m2tw-studio/m2tw_studio/composer_service.py` | 1402 | `_assemble_track_mesh` (130) | 7 | `REFACTOR` | Phase B extracted 5 bundle helpers (max depth 9→7, longest 187→130L); module-level split remains in backlog |

---

## 2. Concrete Findings by Category

### 2.1 Package Boundaries & Cross-Layer Leaks

- **`REFACTOR` — `packages/m2tw-indexer/m2tw_indexer/reconstruct.py:133`**
  - `reconstruct_mod()` performs a late import `from orchestrator.convert import apply_m2ex_normalization`.
  - Lower-level `packages/*` must not depend on `orchestrator/*`. Move the M2EX normalization hook into `orchestrator` (or inject a callback) so `m2tw_indexer` remains strictly below `orchestrator`.
- **`PASS` — `packages/m2tw-core/`**: Zero imports from sibling `m2tw_*` packages, `orchestrator/`, or `shells/`.

### 2.2 Duplicated Logic

1. **`REFACTOR` — `packages/m2tw-indexer/m2tw_indexer/parsers/campaign_data.py:650-709` vs `800-860` and `737-743` vs `879-885`**
   - `parse_character_traits_text` and `parse_ancillaries_text` duplicate the exact `WhenToTest` / `Condition` / `in_condition` state machine and `Effect <attr> <val>` parsing.
   - Extract a shared `_parse_trigger_line(...)` and `_parse_effect_line(val)` helper.
2. **`REFACTOR` — `packages/m2tw-studio/m2tw_studio/building_service.py:23-30` vs `packages/m2tw-studio/m2tw_studio/city_assembler.py:28-34`**
   - `_open_db(cfg)` and `_open_readonly_db(cfg)` duplicate the same `db_path(cfg).is_file()` + `connect(config=cfg, readonly=True)` guard. Extract a shared `open_readonly_db(cfg)` helper in `m2tw_indexer.db` or a shared studio DB helper.
3. **`REFACTOR` — Scalar coercion duplicated across 4 modules**
   - `packages/m2tw-linter/m2tw_linter/limits_audit.py:39-51`
   - `packages/m2tw-indexer/m2tw_indexer/parsers/projectiles.py:17-30` (`_coerce_scalar`)
   - `packages/m2tw-indexer/m2tw_indexer/parsers/campaign_data.py:26-34` (`_to_num`)
   - `packages/m2tw-studio/m2tw_studio/building_service.py:33-44` (`_safe_num`)
   - Consider consolidating into `m2tw_core` as a single canonical scalar parser.
4. **`PASS` — `packages/m2tw-atlas/m2tw_atlas/material_upgrade.py:26-95`**
   - Minor shared RGBA split/resize/merge boilerplate between `upgrade_diffuse_image` (L35-L42, L50-L51) and `upgrade_normal_image` (L63-L70, L94-L95); acceptable as-is, though a small `_split_and_resize_rgba()` helper would trim ~15 lines.

### 2.3 Long Functions & Deep Nesting

- **`REFACTOR` — `packages/m2tw-linter/m2tw_linter/limits_audit.py:138-479` (`audit_mod_limits`, 342 lines)**
  - Handles spec normalization, M2EX marker collection, `vanilla` cap checks, and `m2ex` cap/range checks in one function.
  - Note: lines 270-286 already use a clean table-driven loop; apply the same pattern to lines 226-269 and split into `_audit_vanilla_limits(...)` and `_audit_m2ex_limits(...)`.
- **`REFACTOR` — `packages/m2tw-indexer/m2tw_indexer/parsers/campaign_data.py`**
  - `parse_descr_strat_text` (`L397-L607`, 211 lines, depth 14)
  - `parse_character_traits_text` (`L620-L765`, 146 lines, depth 12)
  - `parse_ancillaries_text` (`L778-L894`, 117 lines, depth 11)
  - `parse_descr_climates_text` (`L219-L284`, 66 lines, depth 11)
  - Split per-section dispatchers into small, flat helper functions with early `continue`/`return`.
- **`REFACTOR` — `packages/m2tw-studio/m2tw_studio/building_service.py`**
  - `get_building_detail` (`L297-L487`, 191 lines, depth 10): extract `_query_building_icons`, `_query_recruits`, `_query_prerequisites`, `_query_matching_cas`.
  - `validate_building_json` (`L621-L782`, 162 lines, depth 6): extract per-rule validation helpers.
  - `list_buildings` (`L131-L258`, 128 lines, depth 4): extract row filtering/projection helper.
- **`REFACTOR` — `packages/m2tw-studio/m2tw_studio/composer_service.py`**
  - 1,356 lines total; 10 functions exceed 40 lines (`get_mesh3d_bundle` 187L/depth 9, `_assemble_track_mesh` 130L, `get_unit_mesh3d_bundle` 113L, `list_composer_parts` 110L, `preview_composed_3d` 105L, `resolve_modeldb_skins` 101L).
  - Split into focused modules (e.g., `skeleton_service.py`, `mesh_bundle_service.py`, `composer_preview.py`).
- **`REFACTOR` — Pre-existing large modules (for backlog tracking)**
  - `packages/m2tw-indexer/m2tw_indexer/db.py`: `rebuild_db` (`L341-L637`, 297L, depth 7), `_ingest_config_records` (`L729-L836`, 108L, depth 12).
  - `packages/m2tw-indexer/m2tw_indexer/ingest.py`: `ingest_mod` (`L315-L562`, 248L, depth 6).
  - `packages/m2tw-indexer/m2tw_indexer/catalog.py`: `enrich_units_catalog_from_cas` (`L67-L311`, 245L, depth 7).
  - `orchestrator/unit_compiler.py`: `compile_unit_specs` (`L246-L504`, 259L, depth 5).
  - `shells/web/api.py`: `create_app` (`L130-L834`, 705L) registers all route handlers inline; split into `APIRouter` modules (following `shells/web/buildings_api.py` pattern).
  - `shells/cli/main.py`: `main` (`L451-L771`, 321L, depth 6) uses a large `if/elif` command dispatch chain; convert to a handler table.

### 2.4 Docstring Coverage

- **`PASS`** on all 10 priority modules (`material_upgrade.py`, `engine_limits.py`, `limits_audit.py`, `settlement_world.py`, `city_assembler.py`, `campaign_data.py`, `units_text.py`, `projectiles.py`, `building_service.py`, `composer_service.py`) — every public function has a concise docstring.
- **`REFACTOR` (minor)** on older/shell modules with missing public docstrings:
  - `shells/web/api.py` (58 undocumented request models/route handlers)
  - `shells/web/buildings_api.py` (15 undocumented route handlers/models, e.g. `L36`, `L78-L171`)
  - `packages/m2tw-core/m2tw_core/config.py` (`L37-L140`, 9 methods)
  - `packages/m2tw-indexer/m2tw_indexer/db.py` (`db_path`, `connect`, `init_schema`, `log_validation`, `unit_id_of`, `stats`)
  - `packages/m2tw-modeldb/m2tw_modeldb/modeldb.py` (`skip_ws`, `read_token`, `read_int`, `peek_two_zeros`, `read_len_str` at `L51-L80`)

---

## 3. Incoming Worker Modules

### `city-checker-dev` — `PASS`
- `packages/m2tw-mesh/m2tw_mesh/navmesh_math.py` (348 lines): `PASS` — Clean single-purpose math helpers (`_triangle_normal_and_area`, `_ray_up_intersects_triangle`, `_quantized_edge_keys`, `_connected_components`), shallow nesting, full public docstrings, zero cross-layer imports.
- `packages/m2tw-studio/m2tw_studio/building_checker.py` (331 lines): `PASS` — Well-factored AABB/footprint/ground-Y/overlap pipeline (`compute_cas_bounds`, `parse_slot_footprint`, `transform_bounds_to_world`, `check_building_slot_placement`, `check_city_placements`), full public docstrings, clean boundary (`m2tw_mesh.cas_mesh` only).

### `ex-sounds-parser-dev` — `PASS`
- `packages/m2tw-indexer/m2tw_indexer/parsers/m2ex_configs.py` (400 lines): `PASS` — Clean atomic parsers for `descr_campaign_ai_db_ex.xml`, `descr_water_ex.txt`, `descr_water_effects_ex.txt`, and `descr_strategy_lighting_ex.txt` with shallow nesting and full public docstrings.
- `packages/m2tw-indexer/m2tw_indexer/parsers/sounds.py` (289 lines): `PASS` — Clean single-pass state machine with extracted helpers (`_parse_modifiers`, `_parse_sample_line`, `_parse_event_header`), full public docstrings. (Minor: `_strip_comment`, `_normalize_asset_path`, `_coerce_scalar` mirror `m2ex_configs.py` and `projectiles.py`.)

### `mod-assembly-ui-dev` — `PASS`
- `packages/m2tw-studio/m2tw_studio/campaign_service.py` (452 lines): `PASS` — Clean single-purpose query/assembly functions (`_query_campaign_kind`, `build_mod_spec_from_db`, `audit_and_assemble_mod` with staged temp dir), shallow nesting, full public docstrings. (Note: `_open_db` at L25-L32 mirrors `building_service.py` / `city_assembler.py`; imports `orchestrator.mod_exporter` at L22 per brief.)
- `shells/web/campaign_api.py` (189 lines): `PASS` — Thin `APIRouter` delegating cleanly to `campaign_service`, full docstrings on all route handlers.

### `db-wiring-dev` — `PASS` (new `relations.py` helpers) / `REFACTOR` (`db.py:_ingest_config_records`)
- `packages/m2tw-indexer/m2tw_indexer/relations.py` (694 lines): `PASS` — Newly added `_emit_settlement_world_relations`, `_emit_campaign_relations`, `_emit_unit_text_relations`, and `_emit_projectile_and_engine_relations` are focused, shallow (depth 4–5), and emit pure `sha256 <-> sha256` edges.
- `packages/m2tw-indexer/m2tw_indexer/db.py` (1107 lines): `REFACTOR` (backlog) — Extending `_ingest_config_records` (`L749-L948`, 200 lines) with 14 more `elif` branches increased AST nesting depth from 12 to 26 (`L792-L839`, `L872-L928`). Replace the `if/elif` chain with a table-driven `(suffix_pattern, kind, parser_fn)` registry.

### `voice-semantic-dev` — `PASS`
- `packages/m2tw-indexer/m2tw_indexer/voice_semantics.py` (881 lines): `PASS` — Clean table-driven `VOICE_SEMANTIC_TABLE` with `_entry()` / `_toggle_pair()` helpers, shallow nesting (max depth <=3), full public docstrings, and clean `.parsers.sounds` import.

---

## 4. Phase A (Checkpoint 1) Workers

### `db-sound-wiring-dev` — `PASS`
- `packages/m2tw-indexer/m2tw_indexer/db.py` (1165 lines): `PASS` — Replaced the 23-branch `if/elif` chain in `_ingest_config_records` with table-driven `CONFIG_DISPATCH_TABLE` (`_ConfigDispatchSpec`, `_match_config_spec`, `_read_blob_bytes`, and focused parser adapters), reducing module max AST nesting depth from 26 to 7 (and `<=5` inside `_ingest_config_records`). Cleanly wired `m2ex_configs`, `sounds`, and `voice_semantics`. (Pre-existing `rebuild_db` 297L remains in backlog.)
- `packages/m2tw-indexer/m2tw_indexer/relations.py` (794 lines): `PASS` — Added `_emit_m2ex_config_relations` and `_emit_sound_and_voice_relations` with pure SHA-256 edges and shallow nesting (module max depth 8).

### `copyright-cas-dev` — `PASS`
- `packages/m2tw-core/m2tw_core/contracts.py` (153 lines) & `cas.py` (146 lines) & `config.py` (162 lines): `PASS` — Added `CopyrightManifest` (`to_dict`, `to_markdown`), `is_derived_unit_card`, `VaultKind = Literal["data", "media", "unit_cards"]`, and `unit_cards_dir` / `objects_dir_for_vault` with shallow nesting (max depth <=3) and zero cross-layer imports.
- `packages/m2tw-indexer/m2tw_indexer/fetch_url.py` (264 lines): `PASS` — Replaced module-level `_JOBS` / `_JOBS_LOCK` globals with encapsulated `FetchJobManager` (attached to `app.state.fetch_jobs` in `shells/web/api.py`), preserving public function signatures.
- `packages/m2tw-indexer/m2tw_indexer/{ingest.py,reconstruct.py,gc.py}`: `PASS` — Isolated `unit_cards/` via `config.objects_dir_for_vault(vault)` without duplicating storage/GC logic.
- `packages/m2tw-linter/m2tw_linter/validate.py` (189 lines) & `orchestrator/convert.py` (375 lines): `PASS` — Reused `m2tw_core.contracts.resolve_case_insensitive` uniformly.
- `orchestrator/mod_exporter.py` (426 lines) & `orchestrator/unit_compiler.py` (579 lines): `PASS` — `unit_compiler.py` reuses `build_copyright_entry`, `infer_source_tier`, and `write_copyright_manifest` from `orchestrator.mod_exporter` without duplicating manifest serialization.

### `paperdoll-unlit-dev` — `PASS`
- `packages/m2tw-studio/m2tw_studio/composer_service.py` (1358 lines): `PASS` (incremental diff) — Added comma-separated `rig_family` filtering and `rig_family` response field in `list_composer_parts` with 3 concise lines; no new duplication or nesting added (pre-existing module size remains tracked in §1/§2.3).

---

## 5. Phase B (Checkpoint 2) Workers

### `phase-b-refactor-dev` — `PASS`
- `packages/m2tw-core/m2tw_core/target_profile.py` (146 lines): `PASS` — Declarative `TargetProfile` dataclass + `load_target_profile` / `list_target_profiles`, strictly L0 (imports only `m2tw_core.engine_limits`), max AST nesting 2, longest function `_build_profile` (33L), full public docstrings.
- `packages/m2tw-linter/m2tw_linter/limits_audit.py` (470 lines): `PASS` — Split 342L `audit_mod_limits` into `_collect_m2ex_markers`, `_extract_spec_metrics`, `_audit_vanilla_limits`, `_audit_m2ex_caps_and_factions`, and `_audit_m2ex_limits` (max depth 5, longest `_audit_m2ex_limits` 103L, full public docstrings).
- `packages/m2tw-linter/m2tw_linter/linter.py` (280 lines): `PASS` — Added focused `lint_utf16le_crlf` helper (max depth 6, full public docstrings).
- `packages/m2tw-indexer/m2tw_indexer/reconstruct.py` (168 lines): `PASS` — Eliminated cross-layer `orchestrator.convert` late import via `post_normalize_fn` + `register_m2ex_normalizer` (wired in `orchestrator/convert.py`); max depth 4, full public docstrings.
- `packages/m2tw-studio/m2tw_studio/composer_service.py` (1402 lines): `PASS` (refactor) — Extracted `_normalize_modeldb_rel_path`, `_resolve_sha256_bundle_relations`, `_resolve_mount_bundle_info`, `_collect_unit_texture_list`, and `_build_unit_lod0_bundle` (max depth 9→7, longest function 187L→130L, full public docstrings; module-level split remains in §1/§2.3 backlog).

### `campaign-roundtrip-dev` — `PASS`
- `packages/m2tw-indexer/m2tw_indexer/parsers/campaign_serializer.py` (543 lines): `PASS` — Focused roundtrip serializers for all campaign/world/trait/ancillary/mount/unit-text files, reuses `serialize_m2tw_kv_text`, max depth 5, longest `serialize_descr_strat_text` (125L), full public docstrings.
- `orchestrator/mod_exporter.py` (788 lines): `PASS` — Added `export_full_mod_spec`, `_rewrite_modeldb_for_short_hashes`, and `compile_full_mod_spec` with table-driven `text_serializers` dispatch and `compile_mod_from_spec_json` reuse; full public docstrings.

### `capsule-release-dev` — `PASS`
- `orchestrator/release_packager.py` (609 lines): `PASS` — Clean 3-workflow packager (`export_unit_capsule`, `export_art_pack`, `package_mod_release`) reusing `make_tga_unit_card`, `lint_mod_dir`, `audit_mod_limits`, `build_copyright_entry`, `infer_source_tier`, and `write_copyright_manifest`; max depth 5, longest `export_unit_capsule` (143L), full public docstrings.

### `shield-uv-dev` — `PASS`
- `packages/m2tw-atlas/m2tw_atlas/emblem_uv.py` (260 lines): `PASS` — Clean AABB + 2D SAT triangle UV overlap helpers (`_tri_area2`, `_triangles_overlap_2d`, `_extract_group_uv_triangles`, `_bbox_overlap_ratio`) and DXT5 `.texture` compositing (`detect_uv_overlaps`, `fit_emblem_to_texture`); max depth 4, longest `detect_uv_overlaps` (101L), full public docstrings.
- `shells/web/emblem_api.py` (131 lines): `PASS` — Thin `APIRouter(prefix="/api/emblem")` delegating to `m2tw_atlas.emblem_uv`, max depth 2, longest `api_fit_emblem` (41L). (Minor: 3 route handlers `api_uv_check_get`, `api_uv_check_post`, `api_fit_emblem` lack docstrings.)


