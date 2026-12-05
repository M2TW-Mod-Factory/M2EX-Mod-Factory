🌐 **Language**: **English** | [繁體中文](M2EX_MODULAR_FEATURES.zh-TW.md) | [日本語](M2EX_MODULAR_FEATURES.ja.md)

# M2EX Official Modular Features, Database Volumes & Docker Guide

---

## 1. Official M2EX Modular Exporter (`orchestrator/m2ex_modules.py`)

`M2EX_OFFICIAL_MODULES` provides selective, composable serialization for official M2EX extension files:

| Module Key | Output Path | Purpose |
| :--- | :--- | :--- |
| `caps_ex` | `data/descr_caps_ex.txt` | Extended engine caps & limits |
| `toggles_ex` | `data/descr_toggles_ex.txt` | Engine feature toggles |
| `descr_ex` | `data/descr_ex.txt` | Core M2EX extension settings |
| `font_db_ex` | `data/descr_font_db_ex.txt` | FreeType / Unicode font definitions |
| `water_ex` | `data/descr_water_ex.txt` | Extended water rendering settings |
| `water_effects_ex` | `data/descr_water_effects_ex.txt` | Extended water FX parameters |
| `strategy_lighting_ex` | `data/descr_strategy_lighting_ex.txt` | Campaign map lighting settings |
| `campaign_ai_db_ex` | `data/descr_campaign_ai_db_ex.xml` | Extended campaign AI XML database |
| `squirrel_scripts` | `modules/*.nut` | M2EX Quirrel/Squirrel 4.41 scripts (via `orchestrator/nut_compiler.py`) |

---

## 2. Native M2EX Dismount Support & Lint Baseline

`orchestrator/mod_exporter.py` and `packages/m2tw-linter/m2tw_linter/linter.py` natively support M2EX's EDU dismount system (`can_dismount`, `dismount_*`):

- **Pre-Launch Lint Gate (`lint_standalone_mod_baseline`)**:
  - `edu.missing_mount_for_cavalry`: ensures cavalry units declare a valid `mount`.
  - `edu.missing_required_fields`: validates mandatory EDU fields.
  - `edu.unknown_dismount_model`: verifies dismount model references exist in `battle_models.modeldb`.
  - `modeldb.mount_skeleton_on_humanoid`: catches mismatched mount skeletons on humanoid soldier entries.

---

## 3. Pure SQLite `.db` Volume Isolation & SQL Backend Seam

- **Independent DB Volume**: Scanned catalog databases (`factory.db`) are preserved as pure SQLite `.db` files and can be mounted to an independent location via `M2EX_CATALOG_DB` (e.g. `/data/db/factory.db` in `docker-compose.yml` mapped from `${M2EX_DB_DIR:-../m2ex-db}`) or `paths.catalog_db` in `factory.config.*.json`.
- **Reserved SQL Server Seam**: `resolve_db_backend()` (`M2EX_DB_BACKEND`, default `sqlite`) currently requires SQLite and raises `NotImplementedError` for external SQL servers (`postgres`, `mysql`, `mssql`), preserving a clean extension seam for future multi-node deployments.

---

## 4. Docker Central Mod Factory & Optional Read-Only Showcase

- **Default (Centralized Mod Factory)**:
  ```bash
  docker compose up -d
  ```
  Runs with full read/write vault & `/data/db` access as a centralized Mod Factory.
- **Optional Read-Only HD Showcase**:
  ```bash
  M2EX_VAULT_MOUNT_MODE=ro M2EX_SHOWCASE_READONLY=1 docker compose up -d
  ```
  Locks vaults and `/data/db` to `:ro` while keeping `runtime.db` mutable in `m2ex_runtime`, and returns `HTTP 403` on mutating endpoints while allowing 3D preview & docs.
