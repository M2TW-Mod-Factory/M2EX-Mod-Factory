# Changelog

## [0.7.2] - 2026-12-17

### Added
- **8-Line Cumulative Tech & Re-Arm Runtime (`orchestrator/squirrel_tech.py`)**:
  - Added `render_tech_runtime_nut()` generating `script/modules/m2ex_tech.nut` for per-turn cumulative 8-line tech points (`melee_short`, `polearm`, `ranged`, `firearm`, `cavalry`, `metallurgy`, `engineering`, `doctrine`), building/resource yields, and invention/doctrine unlocks.
  - Updated `orchestrator/squirrel_campaigns.py`, `orchestrator/squirrel_logistics.py`, and `orchestrator/mod_exporter.py` with tech/re-arm integration and `tests/unit/test_tech_and_rearm.py`.
- **Indexer & Mesh Cross-Reference (`packages/m2tw-indexer`, `packages/m2tw-mesh`)**:
  - Added `m2tw_indexer/enrich_roles.py` (+ `tests/unit/test_enrich_roles.py`) for incremental DB enrichment of EDU `officer`/`engine` roles and `descr_character` `battle_model` references.
  - Added `m2tw_indexer/mesh_crossref.py` (+ `tests/unit/test_mesh_crossref.py`) for cross-mod `.mesh` deduplication, LOD grouping, and path-keyword extraction.
  - Extended `m2tw_mesh/cas_anim.py` (`parse_descr_skeleton_text`), `m2tw_mesh/cas_mesh.py` (`parse_cas_skinned_bytes`), and added `m2tw_mesh/curation_rules.json` (SK-01 female curation rules).
- **Web Catalog API & Mind-Map 2D Matrix (`shells/web`)**:
  - Added `/api/catalog/meshes`, `/api/catalog/mesh/{sha256}/usages`, and `/api/catalog/meshes/export` in `shells/web/catalog_vault_api.py`, plus `showMeshDetail()` in `shells/web/static/index.html` and `generate2DUnitMatrix()` in `shells/web/static/tree_blueprint.html`.
- **`kiwi_mod_v1_0` Design Specs & 38-Faction Military Blueprints**:
  - Added `docs/planning/UI_ARCHITECTURE_AND_MOD_CORPUS.md` (PIM 3-column UI architecture & 30-mod `factory.db` corpus stats).
  - Added `docs/kiwi_mod_v1_0/UNIT_MATRIX_AND_TECH_BIAS.md`, `TECH_GOODS_AND_REARM_SPEC.md`, `FACTION_UNIQUE_MECHANICS.md`, `ETHNICITIES.md`, `KING_HERO_MESHES.md`, `MERCENARIES_FRAMEWORK.md`, `NAVAL_FRAMEWORK.md`, `SIEGE_FRAMEWORK.md`, `SHIPS_AND_SIEGE_CATALOG.md`, and 38 faction files under `docs/kiwi_mod_v1_0/military_systems/`.
- **Visual Codex (`unit_model_catalog` / `codex.kiwireich.com`)**:
  - Completed 30-mod deduplicated visual catalog (**10,704** unique meshes, **24,542** faction skin combinations) with `SK-STR` stratmap skinned `.cas` + mount pairing, T-pose mounts & siege props, head/helmet variant dedup, and `SK-01` female curation filter pills.

### Verified
- Unit test suite (`pytest tests/unit`): **100 passed**.

## [0.7.1] - 2026-12-15

### Added
- **ROCSS & Belotool Integration (`m2tw-linter`)**:
  - Integrated `Medieval2-GUI-Toolkit/unittransfer` (131 files from `rocss_m2ex@1.00`) as `packages/m2tw-linter/m2tw_linter/rocss_toolkit/` with `ATTRIBUTION.md`.
  - Integrated `belotool` (18 files from `roc_lma_ix@1.0`) as `packages/m2tw-linter/m2tw_linter/belotool/` with `ATTRIBUTION.md`.
  - Added unified audit & repair adapter `packages/m2tw-linter/m2tw_linter/rocss_audit.py` (`audit_mod_with_rocss`, `fix_edu_armory`, `check_descr_ex_factions`, `check_campaign_ai_db`, `check_modeldb_asset_files`, `check_settlement_coordinates`, `scan_eop_lua`, `parse_api_d_nut_catalog`).
- **Declarative CUE Audit Rules & API Reference**:
  - Added `schema/engines/m2ex/rocss_audit_rules.cue` (`#RocssAuditSnapshot`, `#CrashRuleInvariants`, `#ArmoryUnitCheck`, `#FactionAuditCheck`, `#SquirrelApiCheck`, `#DescrExCheck`, `#CampaignAiDbCheck`).
  - Added `schema/engines/m2ex/reference/api.d.nut` and `events_conditions_commands.txt` (from `rocss_m2ex@1.00`, with `ATTRIBUTION.md`).
- **Web API & UI**:
  - Added `shells/web/rocss_api.py` (`/api/rocss/audit`, `/api/rocss/armory-fix`, `/api/rocss/faction-repair-plan`, `/api/rocss/lua-scan`, `/api/rocss/map-check`, `/api/rocss/squirrel-api-symbols`).
  - Added mobile-friendly collapsible sidebar drawer and `🛠️ 深度健檢與修復工具` tab in `shells/web/static/index.html`.
- **Mod Digestion & `kiwi_mod_v1_0` Docs**:
  - Added `docs/inbox_digest/` (20-mod inventory, merged events, `1086+` `PURE_NEWS_EVENTS_TIMELINE.md`).
  - Split `docs/planning/DLV_KIWI_MASTER_PLAN.md` (`v1.1+`) and `docs/kiwi_mod_v1_0/` (`README.md`, `KIWI_MOD_V1_0_SPEC.md`, `NAMING_AND_TAXONOMY.md`, `FACTIONS_MAPPING.md`, `BUILDING_TREES.md`, `UNIT_TREES.md`, 38 `factions/*.md`).

### Fixed
- **`orchestrator/legacy/convert.py`**: `Launch_M2EX.bat` now clears `data\text\*.strings.bin` and campaign `map.rwm` caches on startup so updated `.txt` tables are never shadowed by stale binaries.
- **`shells/web/static/index.html`**: Fixed `loadIndexes()` and `onProjectSelected()` DB/index loading.
- **`kiwi_mod_v1_0` Live Playtest Fixes** (captured in `patch_01`–`patch_05`):
  - `data/descr_ex.txt`: raised `max_factions` from `31` to `38` (`FACTION_MASK` dynamic limit in M2EX).
  - `data/descr_campaign_ai_db.xml` & `descr_campaign_ai_db_ex.xml`, `descr_faction_standing.txt`, `export_descr_character_traits.txt` (`Combat_V_Faction_*`), `export_descr_ancillaries.txt`, and `descr_sounds_accents.txt` / `descr_sounds_music_types.txt`: remapped all faction references to 4-char codes while keeping accent names (`Jerusalem`) and settlement names (`Venice`, `Milan`, `Genoa`, `Jerusalem`) intact.
  - `data/menu/mtw2.lnt`: restored full `confirm_yes_no` Quit dialog (`782 KB`) and all 38 faction `fe_buttons_48/24` shields (including `gen0` and `geo0`).
  - `data/text/expanded.txt` & `imperial_campaign_regions_and_settlement_names.txt`: added `_STRENGTH`/`_WEAKNESS`/`_SPECIAL_UNIT` keys and `world_a` region/settlement stringtables.
  - `descr_win_conditions.txt` & `descr_strat.txt`: fixed `hold_regions`/`take_regions` syntax and added `heir` characters for all 37 playable factions.

### Changed
- Disabled `.github/workflows/docker-ci.yml` (`docker-ci.yml.disabled`).

## [Unreleased] - 2026-12-13

### Fixed (from live playtests b15-b18)
- `main.nut` (`squirrel_modules.py`): use `::units.at(ui)` instead of `::units.get(ui)` (integer index vs string name), and move ownership cloning (`hasOwnership`/`setOwnership`/`hasEraOwnership`/`setEraOwnership`) from `unitDbParsed` to `gameInit` so `UnitRegistry::finalizeAll()` has already built the ownership bitmasks.
- `expanded.txt` (`mod_exporter.py`): emit `EMT_<FACTION>_FACTION_LEADER_TITLE`, `EMT_<FACTION>_FORMER_FACTION_LEADER_TITLE`, and `EMT_<FACTION>_FACTION_HEIR_TITLE` for all added/reserve factions (fixes null-pointer crash when hovering leader in family tree).
- `descr_sounds_accents.txt` (`mod_exporter.py`): patch added/reserve factions into their template faction's accent group (fixes `24 vs 26` faction count mismatch).
- `descr_strat.txt` (`mod_exporter.py`): sanitize invalid vanilla resource coordinate `(199, 57)` and strip disallowed `castle_port`/`port` on `Ragusa_Province`.
- `m2ex_logistics_runtime.nut` (`squirrel_logistics.py`, `mod_exporter.py`): export `UNIT_MAX_ARMOUR` from EDU `armour_ug_levels`/`armour_models` and check `unit.armourLevel < maxArmour` & `unit.weaponLevel < 1` before deducting stockpile (fixes `unit.armourLVL: refused` spam).
- `m2ex_reincarnation.nut` & `m2ex_ai_refit_rotation.nut` (`squirrel_campaigns.py`): pass `changeOwner(fac, false)` and guard `if (army.unitCount >= 2) army.mergeUnits()`.

### Added
- CUE schema updates: `mod_output_format.cue` (`expanded_txt_leader_titles`, `sounds_accents_all_factions`, `descr_strat_valid_resources`, `descr_strat_valid_ports`), `squirrel_mod.cue` (`#SquirrelGameInitOwnership`), and `logistics.cue` (`unit_max_armour`).
- Export gates & unit tests (`test_export_gates.py`, 93 passed).

## [Unreleased] - 2026-12-12

### Fixed (from live playtests b11-b14)
- `main.nut`: no longer calls out-of-phase `factionRecordCount()` in `unitDbParsed`; `faction_id/template_id` are pre-resolved at export time.
- `main.nut`: `::units.count` -> `::units.count()` (was `comparison between integer and function`).
- `m2ex_reincarnation.nut`: `spawnArmy` subFaction `0`, `createCharacter` fallback, `[M2EX-Rebirth]` spawn logging. (Hover-jump / missing troops still **unverified/unresolved**, see HANDOFF.)

### Added
- `verify_squirrel_phase_safety()` export gate + 2 regression tests (91 passed).
- `docs/planning/HANDOFF_2026-12-12.md` (status, open issues, plan).

### Changed
- `api.py` split into single-responsibility routers (see HANDOFF section 1).

All notable changes to **M2EX-Mod-Factory** are documented in this file.

## [Unreleased] - 2026-12-08

### Added
- **Browser Local Folder & ZIP Upload Ingest** (`shells/web/api.py`, `shells/web/static/index.html`):
  - `POST /api/factory/upload-chunk` and `POST /api/factory/upload-commit` for base64 chunked browser uploads (`webkitdirectory` / `.zip`) into the CAS Vault (`vanilla@m2tw`, Kingdoms DLCs, or custom mods) without requiring `python-multipart` or server-side filesystem paths.
  - Added browser picker buttons (`🌐 瀏覽器選取本機 M2TW 目錄`, `🌐 瀏覽器選取資料夾/ZIP`) in the Dashboard & Vault Import tabs.
- **Vault `.tga` Direct Preview & Background/Illustration Swapper** (`shells/web/api.py`, `shells/web/static/index.html`):
  - Upgraded `GET /api/vault/preview-tga` to resolve `.tga` assets from both mod indexes (`vanilla@m2tw` / DLCs / mods in `cfg.indexes_dir`) and `factory.db`, converting `.tga` to PNG for browser display.
  - Upgraded `tab-uipreview` to load `.tga` lists directly from `/api/ui-art?mod_id=...`, allow swapping both the **background/scroll frame (`bg_tga`)** and **event illustration (`picture`)** from the Vault or custom local image uploads, and save changes into the active Project DB (`hoi_events`).
- **Unit Test Coverage** (`tests/unit/test_project_db_and_updater.py`):
  - Added `test_browser_upload_ingest_and_tga_preview_404` using FastAPI `TestClient`.

### Fixed
- Fixed `ingest_mod()` argument mapping (`mod_name`, `version`, `config`, `commit=True`, `official_base`, `workers`) in `api_factory_upload_commit` and `api_factory_initialize`, and replaced undefined `list_indexes()` call in `api_factory_initialize` with `cfg.indexes_dir.glob("*.json")`.

---

## [v0.6.0-db-first] - 2026-12-07

### Highlights
- **Clean DB-First Web UI Refactor** (`52e1c1d`): Rewrote `shells/web/static/index.html` around a unified DB-first workflow: Dashboard & Auto-Setup, Project DB & BOM Manifest, Mind-Map Studio launcher, In-Game UI Visual Previewer, Acceptance Test Plan & Log Trace, One-Click Cook Modal, and Runtime/Docker Update status.
- **Configurable Auto-Save in Mind-Map Studio** (`eac7394`, `69bc8fc`): Added toggleable Auto-Save with minute/hour intervals (`5m`, `15m`, `30m`, `1h`) in `shells/web/static/tree_blueprint.html`.
- **Acceptance Test Plan & Log Trace Verifier** (`8fca52f`): Added `orchestrator/acceptance_trace.py` (`generate_test_plan`, `trace_system_log`) and `/api/acceptance/test-plan`, `/api/acceptance/trace-log` to generate per-mod `TEST_PLAN.md` and validate `system.log.txt` after live playtests.
- **GHCR Docker CI/CD & CUE Feature Bundle Gate** (`e7bc6fd`): Added `.github/workflows/docker-ci.yml` (auto-build/push multi-arch Docker images to GHCR on `main` push) and `schema/engines/m2ex/features_bundle.cue` (`rearm_upgrade_ui`, `aor_ethnicity`, `hoi_logistics_refit`, `diplomacy_tag_switch` cross-feature validation).
- **BOM `sha256` Part Number (PN) & Identity-Aware DB Merge** (`0e0c6fd`, `8163539`):
  - `orchestrator/project_db.py`: Added `bom_items` table with deterministic `sha256` PN per semi-finished component, identity-aware `_deep_merge`, `diff_fragment_against_db` (ignoring untouched baseline defaults), `merge_changelog`, and DB-hydrated `load_tree_state` / `save_tree_state`.
- **Dual Upgrade & Re-Arm Unit Lines + Squirrel Runtime** (`af5d36c`, `746c8b8`):
  - Added `rearm_chains` export and `m2ex_rearm_ui.nut` runtime UI integration, plus `/api/system/apply-update`.
- **Tree Blueprint Mind-Map Studio** (`1b62ced`, `48201e0`, `b9af309`):
  - Added `shells/web/static/tree_blueprint.html` with pan/zoom SVG curves, separate Unit/Building/Culture/Religion/Tech trees, swimlane integration, focus mode, edge inspector, and minimap.
- **Generic Tag-Switch & Export Gates** (`5d3fb1f`, `87697f3`):
  - Generalized `reincarnation_rules` leader fields, enforced faction/event export gates for all nations, patched `descr_event_images.txt` for choice events, and cloned template EDU ownership in `main.nut`.
- **Project DB, SHA256 Audit & Legacy Archival** (`43dea89`):
  - Introduced `orchestrator/project_db.py`, `orchestrator/updater.py`, and archived legacy modules under `orchestrator/legacy/`.
