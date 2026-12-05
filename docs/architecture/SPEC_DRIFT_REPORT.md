# M2EX-Mod-Factory — Spec-vs-Implementation Drift Report

> **Baseline Test Run**: `python -m unittest discover -s tests -q` — **150 tests passed** (98 pre-Phase 4 + 25 Phase 4 + 11 Phase A Checkpoint 1: `test_v35` 3/3, `test_v36` 5/5, `test_v37` 3/3 + 16 Phase B Checkpoint 2: `test_v38` 5/5, `test_v39` 1/1, `test_v40` 3/3, `test_v41` 7/7).
> **Reference Specs**: `docs/01_SHARED_CORE_AND_DATA_MODEL.md` – `docs/05_GAME_MECHANICS_SPEC.md`, `ARCHITECTURE.md`, `docs/BACKLOG.md`, `docs/DEV_DIARY.md`.

---

## 1. Implemented & Verified Items

### 1.1 Architecture & Core Foundation (`Spec 01`, `ARCHITECTURE.md`)
- **Four-Layer & Microkernel Repo Consolidation**: Legacy `factory/` and `gui/` directories have been completely removed and consolidated into `packages/m2tw-*`, `orchestrator/`, `shells/{cli,web}/`, `schema/`, `docs/`, and `tests/`.
- **Strict `m2tw-core` Isolation**: `packages/m2tw-core` has zero imports from any other `m2tw_*` package (`test_v14_packages_architecture.py` verified).
- **Core Contracts & Path Resolver**: `packages/m2tw-core/m2tw_core/contracts.py` implements `DiagnosticIssue`, `DiagnosticReport`, `AssetIndexEntry`, `MeshDescriptor`, `AtlasResult`, `ModelDBPatch`, `CopyrightManifest`, `normalize_rel_path`, and `resolve_case_insensitive`.
- **Dual-Track Schema Gate**: `packages/m2tw-core/m2tw_core/schema_check.py` implements stdlib JSON Schema subset validation against `schema/base.schema.json`, `schema/core/*.schema.json`, and `schema/engines/m2ex/*.schema.json` (plus `cue_status()` and `check_dismount_pair()`).
- **CAS & Reversible Indexing**: `m2tw_core/cas.py` + `m2tw_core/config.py` + `m2tw_indexer/ingest.py` + `reconstruct.py` + `gc.py` + `diff.py` + `pack_harvest.py` implement SHA-256 object sharding (`objects/<2-char>/<sha256>`), physical `unit_cards/` isolation (`is_derived_unit_card`, `VaultKind = "unit_cards"`, `objects_dir_for_vault`), `--from-packs`, `--patch-of`, `raw` and `m2ex` reconstruction modes.
- **3-Tier SQLite Derived Cache (`m2tw_indexer/db.py` & `relations.py`)**:
  - Tier 1 (`blobs`, `atoms`, `assets`, `asset_mod_refs`), Tier 2 (`asset_relations` pure 64-char SHA-256 edges; `non_sha256_edges = 0`), Tier 3 (`config_records`, `mod_record_refs`).
  - Table-driven `CONFIG_DISPATCH_TABLE` in `db.py` (`_ingest_config_records` AST nesting depth <= 5) wiring `mount`, `skeleton`, `modeldb`, `edu`, `edb`, `cultures`, `factions`, `beliefs`, `building_battle`, `settlement_world` (`world`, `worldpkgdesc`), `campaign_data` (`descr_strat`, `region`, `resource`, `climate`, `trait`, `ancillary`), `units_text` (`unit_text`, `name_text`, `vnv_text`), `projectiles` (`projectile`, `engine`, `mounted_engine`), `m2ex_configs` (`campaign_ai_ex`, `water_ex`, `water_effects_ex`, `strategy_lighting_ex`), `sounds`, and `voice_semantics` (`test_v30_db_wiring.py`, `test_v35_db_table_dispatch.py`).
- **M2EX Configs, Sounds & Voice Semantics (`Spec 04`, `DEV_DIARY`)**:
  - `m2tw_indexer/parsers/m2ex_configs.py` (`descr_campaign_ai_db_ex.xml`, `descr_water_ex.txt`, `descr_water_effects_ex.txt`, `descr_strategy_lighting_ex.txt`) & `m2tw_indexer/parsers/sounds.py` (`descr_sounds*.txt`, `export_descr_sounds*.txt`, `audio_refs`) (`test_v31_ex_and_sounds.py`).
  - `m2tw_indexer/voice_semantics.py` + `m2ex-data-vault/manifests/voice_semantics.json` (all 136 vanilla `vocal` keys with EN + zh-TW templates, `test_v34_voice_semantics.py` 3/3).
- **M2EX Version Isolation & Engine Limits**: `m2tw_indexer/m2ex_ingest.py`, `m2tw_core/engine_limits.py`, `m2tw_core/target_profile.py` (`TargetProfile`, `load_target_profile("vanilla_1.5" | "m2ex_1.5.3.0")`, `list_target_profiles()`), and `m2tw_linter/limits_audit.py` isolate `m2ex@1.5.3.0` (`source_tier = "m2ex_ext"`) and audit `vanilla` vs `m2ex` limits (`test_v20_m2ex_ingest.py`, `test_v21_engine_limits.py`, `test_v38_phase_b_refactor.py`).
- **L1/L2 Reconstruct Decoupling**: `m2tw_indexer/reconstruct.py` no longer imports `orchestrator.convert`; M2EX normalization is injected via `post_normalize_fn` / `register_m2ex_normalizer` (`test_v38_phase_b_refactor.py`).

### 1.2 Asset Composer & Studio (`Spec 02`)
- **Binary Parsers**: `.pack` v3 (`packfile.py`), `.mesh` SoA + weapon/attachment submesh split & BoneIndices rig check (`m2tw_mesh/mesh.py`), `.cas` skeleton/animation (`cas_anim.py`) + static building `.cas` (`cas_mesh.py`), `battle_models.modeldb` (`m2tw_modeldb/modeldb.py`), `descr_mount.txt` (`mount.py`).
- **Dual-Layer Textures, `ug0/1/2`, Shield Emblem UV, & Material Upgrade**: `m2tw_atlas/reskin.py` (`.texture` <-> `.png`, `make-ug`, `make-card`), `m2tw_atlas/emblem_uv.py` (`detect_uv_overlaps` AABB+SAT triangle overlap check, `fit_emblem_to_texture` 48-byte header + DXT5 compositing) + `shells/web/emblem_api.py` (`APIRouter(prefix="/api/emblem")`, `test_v41_shield_emblem_uv.py`), `m2tw_atlas/atlas.py` (bin-packing + UV remap), `m2tw_atlas/material_upgrade.py` (`upgrade-textures` CLI).
- **Settlement World, City Assembler & NavMesh/Bounds Checker (`Spec 02`, `DEV_DIARY §3`)**:
  - `m2tw_indexer/parsers/settlement_world.py` + `m2tw_studio/city_assembler.py` (`test_v27_settlement_world.py`).
  - `m2tw_mesh/navmesh_math.py` (walkable/wall/ceiling/steep classification, Möller–Trumbore headroom clearance, connected triangle graph) + `m2tw_studio/building_checker.py` (`.cas` AABB vs `TechTreeSlot`, ground `y` float/sink, overlap collision, poly budget) (`test_v32_city_checker_nav.py`).
- **Campaign/Faction Editor & One-Click Assembly + Runtime Audit (`Spec 03`, `Spec 04`)**:
  - `m2tw_studio/campaign_service.py` (`audit_and_assemble_mod` gating `audit_mod_limits` + `compile_mod_from_spec_json`, CAS fallback queries), `shells/web/campaign_api.py` (`APIRouter(prefix="/api/campaign")`), `shells/web/static/campaign.html` (`test_v33_campaign_assembly_ui.py`).
- **Paperdoll 3D WebGL & Building Workshop UI**:
  - `shells/web/static/composer.html` + `m2tw_studio/composer_service.py`: 4-layer funnel, dual infantry/cavalry tracks, `rider_offset` alignment, `.cas` animation playback, 3-way Studio Render Mode (`Unlit (純 Diffuse 無光影)` `uStudioMode=2.0`, `Vanilla` `uStudioMode=0.0`, `Enhanced` `uStudioMode=1.0`), and `rig_family` auto-filtering (`chkRigAutoFilter`, comma-separated `rig_family` in `list_composer_parts`) (`test_v26_studio_normal_toggle.py`, `test_v37_unlit_and_rig_filter.py`).
  - `shells/web/buildings_api.py` + `shells/web/static/buildings.html` + `m2tw_studio/building_service.py`: EDB tree, building icons, `.cas` 3D preview, city assembly endpoint (`test_v24_building_editor.py`).
- **Unit Card TGA & Eligibility**: `m2tw_studio/studio.py` (`UnitCardSpec`, `classify_card_eligibility`, `render_tga_from_rgba_png`, `write_unit_card_tga`).

### 1.3 Mod Generator, Compiler & Ops (`Spec 03`)
- **Project Scaffolding, Full Roundtrip & Release Packager**: `orchestrator/project.py` (`init`, `layers`, `build`), `orchestrator/unit_compiler.py` (`units_spec.json` -> EDU + `modeldb` + EDB `recruit_pool` + UTF-16LE `export_units.txt` + `copyright_manifest.json`/`COPYRIGHT_MANIFEST.md`), `orchestrator/mod_exporter.py` (`export_vanilla_spec_json`, `export_full_mod_spec`, `compile_full_mod_spec` with `schema_version`/`revision`/`etag`, short-hash `t_<12hex>.texture`/`m_<12hex>.mesh` rewriting, `build_sourcemap.json`, and `copyright_manifest.json`/`COPYRIGHT_MANIFEST.md` backed by `m2tw_indexer/parsers/campaign_serializer.py`, `test_v39_full_roundtrip_idempotency.py`), and `orchestrator/release_packager.py` (`export_unit_capsule`, `export_art_pack`, `package_mod_release`, `test_v40_capsule_artpack_release.py`).
- **Parameterized Script Templates**: `m2tw_indexer/parsers/script_parser.py` (`parse_m2tw_script`, `compile_m2tw_script` with `{{param}}` extraction/injection, `test_v16_script_parser.py`).
- **M2EX Conversion, i18n, Fonts, Linter, Doctor, Backup**:
  - `orchestrator/convert.py` (7-step M2EX normalization using `resolve_case_insensitive`), `m2tw_core/i18n.py` (UTF-16LE + BOM + CRLF), `m2tw_core/fonts.py` (`setup-fonts`), `m2tw_core/doctor.py`, `m2tw_core/backup.py` (`pack` 2GB `.7z` splits).
  - `m2tw_linter/linter.py` (zero-SQLite static checks + `lint_utf16le_crlf` for `data/text/export_units.txt`) & `m2tw_linter/validate.py` (`validate` using `resolve_case_insensitive`).
  - `shells/cli/main.py` (`factory` CLI) & `shells/web/api.py` (FastAPI + LAN `--web` + `FetchJobManager` on `app.state.fetch_jobs`).

### 1.4 Game Mechanics & Simulators (`Spec 04` & `Spec 05`)
- **Schemas & CUE Contracts**: `schema/engines/m2ex/{logistics,mongol_and_ai,refit_dismount}.{schema.json,cue}`.
- **Python Simulators**: `orchestrator/logistics_sim.py` (provincial `CAP` overflow, royal stockpile, royal character transfer, king death penalty, `test_v10_logistics_sim.py`) and `orchestrator/mongol_ai_sim.py` (strict/relaxed/custom AI policy, westernization vs vassalization + rebellion, `test_v11_mongol_ai_sim.py`).
- **Campaign, Text & Projectiles Parsers**: `m2tw_indexer/parsers/campaign_data.py` (`test_v28_campaign_parsers.py`), `units_text.py` & `projectiles.py` (`test_v29_text_and_projectiles.py`).

---

## 2. Spec Drift / Mismatches / Partial Implementations

1. **Copyright Manifest Export (`Spec 01 §2.3`, `Spec 03 §1`, `ARCHITECTURE.md §1 & §4`) — RESOLVED (Phase A)**:
   - `CopyrightManifest` dataclass (`to_dict`, `to_markdown`) added to `m2tw_core/contracts.py`; `copyright_manifest.json` + `COPYRIGHT_MANIFEST.md` generated in `orchestrator/mod_exporter.py` (`compile_mod_from_spec_json`) and `orchestrator/unit_compiler.py` (`compile_unit_specs`) (`test_v36_copyright_and_isolation.py`).

2. **Unit Card Physical Isolation vs DB Tagging (`Spec 01 §2.1 & §3.4`, `Spec 02 §2`, `Spec 03 §1`) — PARTIALLY RESOLVED (Phase A)**:
   - **Resolved**: `m2tw_core/cas.py` (`is_derived_unit_card`, `VaultKind = "unit_cards"`), `m2tw_core/config.py` (`unit_cards_dir`, `objects_dir_for_vault`), and `m2tw_indexer/{ingest,reconstruct,gc}.py` now isolate `#unit.tga` / `_info.tga` physically under `asset-vault/unit_cards/` (`test_v36_copyright_and_isolation.py`).
   - **Remaining**: `orchestrator/unit_compiler.py` (`_install_unit_cards`) still copies source `.tga` cards when `source_unit_card_sha256` is explicitly provided rather than headless 3D auto-rendering (tracked under §3 Capsule Export).

3. **Unlit Render Mode in WebGL Paperdoll (`Spec 02 §3`) — RESOLVED (Phase A)**:
   - `shells/web/static/composer.html` now exposes a 3-way Studio Render Mode switch (`Unlit (純 Diffuse 無光影)` `uStudioMode=2.0`, `原版遊戲畫面 (Vanilla)` `uStudioMode=0.0`, `棚拍強化 Normal (Enhanced)` `uStudioMode=1.0`) (`test_v37_unlit_and_rig_filter.py`).

4. **Global Mutable State in `fetch_url.py` (`ARCHITECTURE.md §6`, `BACKLOG.md P0`) — RESOLVED (Phase A)**:
   - Module-level `_JOBS` / `_JOBS_LOCK` removed from `packages/m2tw-indexer/m2tw_indexer/fetch_url.py` and replaced with instance-scoped `FetchJobManager` (attached to `app.state.fetch_jobs` in `shells/web/api.py`) (`test_v36_copyright_and_isolation.py`).

5. **Direct Path Joining Instead of `resolve_case_insensitive` (`ARCHITECTURE.md §1`, `BACKLOG.md P0`) — RESOLVED (Phase A)**:
   - `m2tw_linter/validate.py` and `orchestrator/convert.py` now route file/directory lookups through `m2tw_core.contracts.resolve_case_insensitive` (`test_v36_copyright_and_isolation.py`).

6. **Package Boundary: `m2tw-linter` Imports `m2tw-modeldb` & `m2tw-indexer.parsers` (`ARCHITECTURE.md §1`, `BACKLOG.md P0`)**:
   - **Spec**: `packages/` modules must not import each other directly; `m2tw-linter` is a zero-SQLite standalone checker.
   - **Actual**: `m2tw_linter/linter.py` imports `m2tw_modeldb.modeldb.parse_modeldb_text`; `m2tw_linter/validate.py` imports `m2tw_indexer.parsers.edu` and `m2tw_indexer.parsers.packfile` (no SQLite used, but cross-package imports remain).

7. **Partial `GameAdapter` / `UnitIR` / `RuleSpec` Abstraction (`Spec 01 §4`)**:
   - **Spec**: Reserve `GameAdapter` interface (`engine_id`, `capabilities`, `format_id` registry, neutral `UnitIR`, `RuleSpec`).
   - **Actual**: JSON schemas exist in `schema/core/`, but no `GameAdapter` protocol or `UnitIR`/`RuleSpec` Python dataclasses exist in `m2tw_core/contracts.py`.

8. **Stale `docs/BACKLOG.md` Status**:
   - **Actual**: `docs/BACKLOG.md` header still reports "v0.1 – v0.7 · 43/43 單元測試通過" and lists `factory/` paths and unimplemented EDB/campaign parsers that have since been implemented (`test_v19_edb_full.py` through `test_v29_text_and_projectiles.py`, 98 tests passing).

9. **Newly Added Phase 4 Parsers Wired Into `db.py` — RESOLVED (Phase A)**:
   - `settlement_world`, `campaign_data`, `units_text`, `projectiles`, `m2ex_configs`, `sounds`, and `voice_semantics` are all wired into `db.py` (`CONFIG_DISPATCH_TABLE`) and `relations.py` (`non_sha256_edges = 0`, `test_v30_db_wiring.py`, `test_v35_db_table_dispatch.py`).
10. **`m2tw-studio` Service Cross-Layer Imports (`ARCHITECTURE.md §1`)**:
    - `m2tw_studio/campaign_service.py` (like `building_service.py` / `composer_service.py`) imports `m2tw_indexer.db`, `m2tw_linter.limits_audit`, and `orchestrator.mod_exporter` directly inside `packages/m2tw-studio/`, which is a pragmatic service-layer convenience but drifts from strict `packages/` isolation. Also `shells/web/campaign_api.py` and `shells/web/emblem_api.py` are awaiting router mount in `shells/web/api.py`.

---

## 3. Remaining Unimplemented Items

- **P0 — Isolated Asset Capsule, Art Pack & Release Packager (`BACKLOG.md P0`, `ARCHITECTURE.md §1`) — RESOLVED (Phase B, Backend/CLI)**: `orchestrator/release_packager.py` now provides `export_unit_capsule` (self-contained `layers/02_custom_units/` `.mesh` + `.texture` + 32-bit RGBA `.tga` unit card + `ModelDBPatch` + `EDU` + `copyright_manifest.json` + `lint_mod_dir` gate), `export_art_pack` (standalone `.zip`/dir decoupled from campaign stats), and `package_mod_release` (`lint_mod_dir` + `audit_mod_limits` 0-error gate, excludes `build_sourcemap.json`/`.factory_build_state.json`, generates `RELEASE_NOTES.md` + `copyright_manifest.json`, outputs `.zip`/`.7z`) (`test_v40_capsule_artpack_release.py` 3/3 OK). Headless 3D WebGL auto-render hookup from Paperdoll UI remains a frontend wiring item.
- **P0 — Frontend Auto-Filter by `rig_family` (`BACKLOG.md P0`) — RESOLVED (Phase A)**: `composer.html` (`chkRigAutoFilter`, `getActiveRigFamilyFilter`, `rigFilterBadge`) and `composer_service.py` (`list_composer_parts` comma-separated `rig_family` filter) now auto-filter body/weapon walls when a skeleton track is active (`test_v37_unlit_and_rig_filter.py`).
- **P0 — Shield Emblem UV Fitting (`Spec 02 §2`, `BACKLOG.md P2`) — RESOLVED (Phase B, Backend/API)**: `m2tw_atlas/emblem_uv.py` (`detect_uv_overlaps` AABB+SAT triangle check, `fit_emblem_to_texture` 48-byte M2TW `.texture` + DXT5 compositing) and `shells/web/emblem_api.py` (`APIRouter(prefix="/api/emblem")` `/uv-check` & `/fit`) are implemented (`test_v41_shield_emblem_uv.py` 7/7 OK). Router mount in `shells/web/api.py` and interactive frontend drag-box preview remain to be wired.
- **P1 — Full Mod JSON -> `.txt` Roundtrip for Campaign/Text Files (`BACKLOG.md P1`, `ARCHITECTURE_CONVERGENCE.md §2.4`) — RESOLVED (Phase B)**: `m2tw_indexer/parsers/campaign_serializer.py` + `orchestrator/mod_exporter.py` (`export_full_mod_spec`, `compile_full_mod_spec`) now roundtrip `descr_regions.txt`, `descr_sm_resources.txt`, `descr_climates.txt`, `descr_cultures.txt`, `descr_sm_factions.txt`, `descr_strat.txt`, `export_descr_character_traits.txt`, `export_descr_ancillaries.txt`, `descr_mount.txt`, and UTF-16LE BOM+CRLF `export_units.txt` with double round-trip idempotency, `schema_version`/`revision`/`etag`, short-hash media rewriting (`t_<12hex>.texture`, `m_<12hex>.mesh`), and `build_sourcemap.json` (`test_v39_full_roundtrip_idempotency.py` 1/1 OK; `strings.bin` binary pack remains optional).
- **P1 — M2EX Runtime Experiments & `.nut` Production Modules (`Spec 04 §3–4`, `Spec 05`, `BACKLOG.md P1`)**:
  - Live `M2EX.exe` verification of `E1–E8` (fort 3D levels, 449-region turn time, multi-culture tags, Teutonic faction conversion, Squirrel save persistence, building level detection) and final `D1–D3` numeric tuning.
  - Production `.nut` runtime scripts for `logistics_spec.json`, `mongol_and_ai_spec.json`, and `RuleSpec` event engine (currently only Python simulators exist).
  - `T1` UI bridge (lightweight Lua ImGui bridge calling `.nut` until `daRg` is exposed to `modules/`).
  - `P1-MD` general-unit Mount/Dismount (`Pending` per `Spec 04 §3` while evaluating REX/M2EX HD native dismounting).
- **P2 — Ops & UI Polish (`BACKLOG.md P2`)**: `--export-7z` project packager, Web GUI i18n switcher (`zh-TW` / `en` / `ja`), Linux headless deployment verification, GitHub Actions CI.

---

## 4. Phase 4 Verification Summary

All 4 Phase 4 tracks have been verified against specs:
- `db-wiring-dev`: **VERIFIED** (`db.py` + `relations.py` + `test_v30_db_wiring.py` 2/2 OK; `non_sha256_edges = 0`).
- `ex-sounds-parser-dev`: **VERIFIED (with minor follow-up)** (`m2ex_configs.py` + `sounds.py` + `test_v31_ex_and_sounds.py` 8/8 OK; not yet wired into `db.py` `rebuild()`).
- `city-checker-dev`: **VERIFIED** (`navmesh_math.py` + `building_checker.py` + `test_v32_city_checker_nav.py` 7/7 OK).
- `mod-assembly-ui-dev`: **VERIFIED (with minor follow-up)** (`campaign_service.py` + `campaign_api.py` + `campaign.html` + `test_v33_campaign_assembly_ui.py` 5/5 OK; `campaign_api.router` awaiting mount in `shells/web/api.py`, and `compile_mod_from_spec_json` still lacks `copyright_manifest.json`).
- `voice-semantic-dev`: **VERIFIED (with minor note)** (`voice_semantics.py` + `voice_semantics.json` + `test_v34_voice_semantics.py` 3/3 OK; all 136 vanilla `vocal` keys covered. Minor note: `DEFAULT_FACTORY_DB` / `DEFAULT_VAULT_OBJECTS` / `DEFAULT_MANIFEST_PATH` use hardcoded Windows fallback paths instead of `FactoryConfig`).

---

## 5. Phase A (Checkpoint 1) Verification Summary

All 3 Phase A tracks have been verified against specs (134/134 full test suite passing):
- `db-sound-wiring-dev` (Track 1): **VERIFIED** (`db.py` table-driven `CONFIG_DISPATCH_TABLE` + `m2ex_configs`/`sounds`/`voice_semantics` + `relations.py` pure SHA-256 edges; `test_v35_db_table_dispatch.py` 3/3 OK; `db rebuild` 0 `non_sha256_edges`).
- `copyright-cas-dev` (Track 2): **VERIFIED** (`CopyrightManifest` in `contracts.py` + `mod_exporter.py`/`unit_compiler.py`; `unit_cards/` physical vault isolation in `cas.py`/`config.py`/`ingest.py`/`reconstruct.py`/`gc.py`; `FetchJobManager` in `fetch_url.py` + `api.py`; `resolve_case_insensitive` in `validate.py`/`convert.py`; `test_v36_copyright_and_isolation.py` 5/5 OK).
- `paperdoll-unlit-dev` (Track 3): **VERIFIED** (3-way Studio Render Mode `Unlit` / `Vanilla` / `Enhanced` + `rig_family` auto-filter in `composer.html` & `composer_service.py`; `test_v37_unlit_and_rig_filter.py` 3/3 OK).

---

## 6. Phase B (Checkpoint 2) Verification Summary

All 4 Phase B tracks have been verified against `docs/ARCHITECTURE_CONVERGENCE.md` and `docs/SPEC_DRIFT_REPORT.md` (150/150 full test suite passing):
- `phase-b-refactor-dev` (Track 1): **VERIFIED** (`target_profile.py` L0 `TargetProfile` + `load_target_profile("vanilla_1.5" | "m2ex_1.5.3.0")`; `limits_audit.py` split into single-purpose helpers; `linter.py` `lint_utf16le_crlf` for `export_units.txt`; `reconstruct.py` decoupled from `orchestrator.convert` via `post_normalize_fn` + `register_m2ex_normalizer`; `composer_service.py` bundle helpers extracted; `test_v38_phase_b_refactor.py` 5/5 OK, `test_v21` + `test_v23` 6/6 OK). Resolves `ARCHITECTURE_CONVERGENCE.md §2.2` & `§2.5` (`TargetProfile`).
- `campaign-roundtrip-dev` (Track 2): **VERIFIED** (`campaign_serializer.py` + `mod_exporter.py` `export_full_mod_spec` / `compile_full_mod_spec` with `schema_version`/`revision`/`etag`, short-hash `t_<12hex>.texture`/`m_<12hex>.mesh` rewriting, `build_sourcemap.json`, and double round-trip idempotency; `test_v39_full_roundtrip_idempotency.py` + `test_v17_mod_roundtrip.py` 2/2 OK). Resolves `ARCHITECTURE_CONVERGENCE.md §2.1 & §2.4` and §3 P1 Campaign/Text Roundtrip.
- `capsule-release-dev` (Track 3): **VERIFIED** (`orchestrator/release_packager.py` `export_unit_capsule`, `export_art_pack`, `package_mod_release` with `lint_mod_dir` + `audit_mod_limits` gates, debug-file exclusion, `RELEASE_NOTES.md`, `copyright_manifest.json`, `.zip`/`.7z`; `test_v40_capsule_artpack_release.py` 3/3 OK). Resolves §3 P0 Isolated Asset Capsule backend.
- `shield-uv-dev` (Track 4): **VERIFIED** (`m2tw_atlas/emblem_uv.py` `detect_uv_overlaps` & `fit_emblem_to_texture` + `shells/web/emblem_api.py` `/api/emblem/{uv-check,fit}`; `test_v41_shield_emblem_uv.py` 7/7 OK). Resolves §3 P0 Shield Emblem UV backend/API (`emblem_api.router` awaiting mount in `shells/web/api.py`).
