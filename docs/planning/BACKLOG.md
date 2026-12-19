🌐 **Language**: **English** | [繁體中文](BACKLOG.zh-TW.md) | [日本語](BACKLOG.ja.md)

# M2EX-Mod-Factory — Backlog & Implementation Status

> **Architecture**: [../ARCHITECTURE.md](../ARCHITECTURE.md) ｜ **Spec Hub**: [README.md](README.md)

---

## 0. Completed Infrastructure & Milestones (`v0.1` – `test_v61`)

- [x] **Four-Layer Decoupled Architecture & Asset Isolation** (`packages/m2tw-*` -> `orchestrator/` -> `shells/`, Apache 2.0 code license + `COPYRIGHT_AND_ASSETS.md` clarifying code, sanitized base DB + M2EX metadata, and local user binary assets)
- [x] **CAS Deduplication, Mesh Splitting & Sanitized Release DB (`test_v46`, `test_v50`, `scripts/export_release_db.py`)**
  - Reversible SHA-256 ingestion (`m2tw-indexer`), `weapon_kit` mesh splitting (`m2tw-mesh`), independent SQLite `M2EX_CATALOG_DB` volume + `resolve_db_backend()` seam, separate `runtime.db` (`test_v44`), and sanitized release DB export (`test_v57`).
- [x] **Isolated Asset Capsule, Art Pack & Recipe Self-Builder (`orchestrator/release_packager.py`, `orchestrator/recipe_builder.py`)**
  - `export_unit_capsule`, `export_art_pack` (copyright `scope` filtering), `package_mod_release`, and dual-mode `export_recipe_bundle(..., include_runner=True|False)` + `build_mod_from_recipe` (`test_v40`, `test_v59`).
- [x] **Full Config DB Parsing & Bidirectional Round-Trip Export (`test_v19` – `test_v39`, `orchestrator/mod_exporter.py`)**
  - `EDB`, `descr_strat`, `descr_regions`, `descr_sm_factions`, `strings.bin` / UTF-16LE `export_units.txt`, `battle_models.modeldb`.
- [x] **Paperdoll 3D Studio, Headless Unit Cards & Integrated Web UI (`shells/web/static/composer.html`, `index.html`, `api.py`)**
  - WebGL 1.0 Unlit / Vanilla / Enhanced (ACESFilmic + Normal), headless 3D studio bust/riding `.tga` unit cards (`test_v52`), `rig_family` filtering (`test_v37`), full-width 3D viewport + collapsible right drawer, automatic split dual infantry/cavalry viewports (`test_v23`), and interactive **Shield Emblem UV Drag-Box Preview** (`test_v60`).
  - Mounted routers: `buildings_api` (`test_v42`), `campaign_api` (`test_v33`), `emblem_api` (`test_v41`), `voice_api` (`test_v43`).
  - Trilingual UI (`en` / `zh-TW` / `ja`), `/manual`, `/copyright`, and `🐛 JSON Debugger` (`test_v51`).
- [x] **No-Code Campaign Editor, Real Vanilla Map Parser, Scoped Deltas & Block Merge (`test_v53` – `test_v61`)**
  - Parses real `vanilla@m2tw` `map_regions.tga` + `descr_regions.txt` (112/112 provinces) and supports DB-only province selection without `.tga` art (`test_v56`).
  - 4-dimension editing -> automatic AOR `hidden_resources` + building/unit derivation -> `descr_regions.txt` / `descr_strat_patch.txt` / `.nut` compilation (`test_v53`, `test_v58`).
  - Composable Block Export, Semantic Diff & Per-Conflict Merge (`test_v55`).
  - Demo mode Vanilla + 4 Kingdoms DLC selector & in-memory asset-free `.zip` download (`test_v61`).
- [x] **Official M2EX Modular Exporter, Native Dismount & 3 Docker Compose Topologies (`test_v47`, `test_v49`, `test_v54`)**
  - `orchestrator/m2ex_modules.py` (all 9 M2EX official modules), native `can_dismount` + `dismount_*` verified live in `M2EX.exe`.
  - Unified `M2EX_APP_MODE` (`single_user`, `multi_user`, `demo`) and 3 compose presets (`docker-compose.simple.yml`, `docker-compose.yml`, `docker-compose.external-traefik.yml` + `Dockerfile.remote`).
- [x] **ROCSS / Belotool Deep Audit, 8-Line Cumulative Tech & Re-Arm Runtime (`v0.7.2`, `tests/unit` 100 passed)**
  - Integrated `rocss_audit.py` + `rocss_audit_rules.cue` + `/api/rocss/*` automated audit and repair endpoints.
  - Added `orchestrator/squirrel_tech.py` (`m2ex_tech.nut` per-turn 8-line tech accumulation, building/resource yields, and invention/doctrine unlocks) wired into `squirrel_campaigns.py` / `squirrel_logistics.py`.
- [x] **30-Mod Visual Codex (`codex.kiwireich.com`) & Deduplicated Mesh Cross-Reference**
  - Published deduplicated visual catalog across 30 M2TW mods (**10,704** unique meshes, **24,542** faction skin combinations) with `SK-STR` stratmap skinned `.cas`, T-pose mounts/siege props, head/helmet variant dedup, and `SK-01` female curation filters.
  - Implemented `enrich_roles.py`, `mesh_crossref.py`, `/api/catalog/meshes`, Web UI mesh detail modal, and `tree_blueprint.html` 2D unit matrix generator.
- [x] **`kiwi_mod_v1_0` Military Matrix, Faction Mechanics & Naval/Siege Blueprints ([`docs/kiwi_mod_v1_0/`](../kiwi_mod_v1_0/README.md))**
  - Completed `UNIT_MATRIX_AND_TECH_BIAS.md`, `TECH_GOODS_AND_REARM_SPEC.md`, 38-faction `military_systems/*.md`, `FACTION_UNIQUE_MECHANICS.md`, `ETHNICITIES.md`, `MERCENARIES_FRAMEWORK.md`, `NAVAL_FRAMEWORK.md`, `SIEGE_FRAMEWORK.md`, `KING_HERO_MESHES.md`, and `UI_ARCHITECTURE_AND_MOD_CORPUS.md`.
- [x] **`teutonic_prussia_exp_b20` Re-Arm Core Mechanics Verified Live (2026-12-16)**
  - After fixing `sett.tileX`/`sett.tileY` and `sett.character(sci)` royalty checks in `m2ex_rearm_ui.nut`, in-place `UNIT::retype`, per-turn lock, greyed-out gating, general promotion, and `UnitInfoScroll` attachment all passed live playtesting.
- [x] **Mind-Map Blueprint Workbench Refactor (`shells/web/static/tree_blueprint.html`, 2026-12-19)**
  - Switched to per-faction independent snapshots (`Project ▸ Faction`) with a **Clone Faction…** dialog (scope, keep/clear art links, ID prefix), cascade delete on building branches, split unit trees into **unidirectional tier upgrades (`→`)** + **lateral weapon-swap groups (`⇄`)**, and moved art packs/asset links into a dedicated single-item detail modal (`node --check` passed).

---

## 1. Remaining Active Backlog (True Open Items)

- [ ] **`m2ex_rearm_ui.nut` Visual Polish & Full Unit Transition Matrix**
  - Core `b20` mechanics work live; remaining tasks are `::UI.pushStyle` parchment/dark-gold styling, gold/goods cost & stock display, and populating full transition lines.
- [ ] **Browser Verification of Refactored `tree_blueprint.html`**
  - Exercise project/faction switching, clone-faction dialog, building branch cascade delete, lateral weapon add/delete, detail modal edits, and Project DB save/reload in a live browser.
- [ ] **`kiwi_mod_v1_0` (`patch_05`) Live Verification & `E1`–`E8` Benchmarks**
  - Record live `system.log` campaign/battle test findings for `kiwi_mod_v1_0_patch_01–05.zip`.
- [ ] **Multi-User Approval & Rollback Persistence**
  - Wire composable `campaign_block.json` merge history into persistent `multi_user` review/approval & rollback logs in `runtime.db` (optional future team workflow).
- [ ] **Layer 4 Historical Mod Content Curation**
  - Ingest and layer historical Mod packs (*1648*, *Tsardoms*, *Italian Wars*, *Bulat Steel*, Chinese historical Mods) on the user's local vault.
