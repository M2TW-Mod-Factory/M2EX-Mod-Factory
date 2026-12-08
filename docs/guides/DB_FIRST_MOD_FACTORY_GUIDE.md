# M2EX-Mod-Factory: DB-First Architecture & User Guide

## 1. Core Architecture Overview

M2EX-Mod-Factory follows a **DB-First + CAS Vault + BOM (Bill of Materials)** architecture:

```text
Local M2TW / DLC / Mod (Folder or ZIP)
   │  (Browser Chunked Upload or Local Path Ingest)
   ▼
CAS Vault (data_vault/ + media_vault/ + indexes/*.json)
   │  (SHA256 content-addressed deduplication)
   ▼
Per-Project SQLite DB (projects/<mod_id>/project.db)
   ├── project_meta        (mod_id, base_mod_id, schema_version)
   ├── project_sections    (custom_units, hoi_events, rearm_chains, ui_art_overrides, ...)
   ├── bom_items           (deterministic sha256 Part Number per semi-finished item)
   ├── merge_changelog     (auditable diff history per JSON/UI merge)
   └── tree_state          (DB-hydrated mind-map nodes, coordinates, links)
   │
   ├──► CUE Feature Bundle Gate (schema/engines/m2ex/features_bundle.cue)
   ├──► Mod Compiler / Exporter (.zip / M2EX Squirrel .nut + EDU + UI TGA)
   └──► Acceptance Test Plan & Log Trace (orchestrator/acceptance_trace.py)
```

---

## 2. Browser Local Data Import (No Server Path Required)

When running M2EX-Mod-Factory in Docker or remotely over LAN, users can import local game files directly from the browser:

- **UI Entry Points** (`shells/web/static/index.html`):
  - **Dashboard (`🌐 瀏覽器選取本機 M2TW 目錄`)**: Uses `webkitdirectory` to upload a local Medieval II: Total War installation directory and auto-detect `vanilla@m2tw` + `mods/*` (Kingdoms DLCs and local mods).
  - **Vault Import (`🌐 瀏覽器選取資料夾/ZIP`)**: Uploads a local mod folder or `.zip` archive under a specified `mod_id` and `source_tier`.
- **Backend Endpoints** (`shells/web/api.py`):
  - `POST /api/factory/upload-chunk`: Accepts batches of `{ rel_path, b64 }` JSON chunks into `cfg.inbox_dir / "_browser_upload" / session_id` with path-traversal protection.
  - `POST /api/factory/upload-commit`: Unwraps `webkitdirectory` root folders (or extracts `.zip`), runs `ingest_mod(..., commit=True)` into the CAS Vault, and cleans up staging files.

---

## 3. Per-Project DB, BOM `sha256` PN & Mind-Map Studio

- **Module**: `orchestrator/project_db.py`
- **BOM Part Numbers**: Every semi-finished record (unit, building, event, mesh synthesis, re-arm chain) receives a deterministic `sha256` PN (`compute_bom_pn()`). Identical content shares the same PN; modifying an item updates its PN and records an entry in `merge_changelog`.
- **Identity-Aware Merge**: `_deep_merge()` matches items by stable identity keys (`type`/`dictionary`, `id`, `model_name`, etc.) via `_item_identity()`, preventing duplicate entries on re-import.
- **DB-Driven Mind-Map** (`shells/web/static/tree_blueprint.html`):
  - `GET /api/project-db/tree` auto-hydrates nodes from DB sections if no manual layout is saved yet, or loads the persisted `tree_state`.
  - `POST /api/project-db/tree` saves layout coordinates and links.
  - **Configurable Auto-Save**: Toggleable in the Mind-Map toolbar with `5m`, `15m`, `30m`, and `1h` intervals.

---

## 4. In-Game UI Visual Previewer & Vault `.tga` Swapper

Because M2EX Squirrel scripts fix the button logic (`Accept` / `Decline`), modders customize **text**, **background/scroll frame `.tga`**, and **event illustration `.tga`** visually:

- **Vault TGA Discovery**: `GET /api/ui-art?mod_id=vanilla@m2tw` lists indexed `.tga` assets from the Vault.
- **Live PNG Rendering**: `GET /api/vault/preview-tga?rel_path=...&mod_id=...` locates the `.tga` in `cfg.indexes_dir` (or `factory.db`), reads the CAS blob from `media_vault` / `data_vault`, and renders it to PNG.
- **Swapping Background & Illustration**: In `tab-uipreview`, select any Vault `.tga` for the **background frame (`bg_tga`)** or **event picture (`picture`)**, or upload custom local images to preview live before clicking `💾 寫入目前專案 DB`.

---

## 5. CUE Feature Bundle Contracts & Export Gates

- **CUE Schema**: `schema/engines/m2ex/features_bundle.cue`
  - Validates integrated feature bundles (`rearm_upgrade_ui`, `aor_ethnicity`, `hoi_logistics_refit`, `diplomacy_tag_switch`) so partial/broken combinations (e.g. `aor_ethnicity` enabled without `settlement_ethnicity` rules, or unknown goods keys) are rejected before export.
- **Acceptance Test Plan & Log Trace** (`orchestrator/acceptance_trace.py`):
  - `POST /api/acceptance/test-plan`: Generates a project-specific `TEST_PLAN.md` checklist.
  - `POST /api/acceptance/trace-log`: Parses a post-playtest `system.log.txt` to verify Squirrel script execution, event triggers, and flag/error absence.

---

## 6. Docker CI/CD & Hot-Update Check

- **CI Workflow**: `.github/workflows/docker-ci.yml` automatically builds and pushes multi-arch Docker images to GHCR (`ghcr.io/kiwi4522/m2ex-mod-factory`) on every push to `main`.
- **Runtime Update Status**: `orchestrator/updater.py` + `GET /api/system/update-status` + `POST /api/system/apply-update` detect whether the server is running inside Docker or a raw git checkout and report available updates in the UI.
