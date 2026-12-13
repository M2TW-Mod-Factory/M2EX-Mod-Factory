# Changelog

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
