🌐 **Language**: **English** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

# M2EX-Mod-Factory

> **Open-source, CAS-deduplicated modding toolchain, modular M2EX x64 compiler, and real-time WebGL 3D Paperdoll Studio for *Medieval II: Total War* (M2EX x64).**

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Engine: M2EX x64](https://img.shields.io/badge/Engine-M2EX%20x64-green.svg)](#)
[![Stack: Python 3.11 + FastAPI + WebGL](https://img.shields.io/badge/Stack-Python%203.11%20%2B%20FastAPI%20%2B%20WebGL-yellow.svg)](#)
[![Docker: Central Factory | Optional :ro](https://img.shields.io/badge/Docker-Central%20Factory%20%7C%20Optional%20%3Aro-blueviolet.svg)](docker-compose.yml)

---

## Key Capabilities

1. **Content-Addressable Storage (CAS) & Mesh Split Deduplication (`m2tw-indexer`, `m2tw-mesh`)**
   - Ingests local Mods (`.pack`, `.zip/.7z/.rar`, folders) into a SHA-256 deduplicated Data + Media Vault with reversible `<mod_name>@<version>.json` manifests.
   - Splits splittable `.mesh` files into deduplicated base bodies + individual `weapon_kit` props (`primary`, `secondary`, `shield`, `equipment`) for mix-and-match assembly.
   - Preserves pure scanned SQLite `.db` files (`factory.db`) in an independent configurable path/volume (`M2EX_CATALOG_DB` / `catalog_db`), while reserving `M2EX_DB_BACKEND` for future SQL server support (currently SQLite-only).
2. **Real-Time WebGL 3D Paperdoll Studio (`shells/web/static/composer.html`)**
   - Zero-CDN WebGL 1.0 renderer with **Unlit / Vanilla / Enhanced (ACESFilmic + Normal)** studio lighting modes and 32-bit `.tga` unit card capture.
   - **Full-width 3D viewport + collapsible right overlay drawer** (`#dollDrawer`).
   - **Automatic Split Dual-3D Viewports**: when both Infantry and Cavalry tracks are enabled, splits into two independent 3D frames (Infantry left / Cavalry + Mount right) with independent orbit & zoom; when only one track is active, expands into a single full-width viewport.
3. **Official M2EX Modular Exporter & Native Dismount (`orchestrator/m2ex_modules.py`, `mod_exporter.py`)**
   - Selective, composable export of official M2EX config modules (`caps_ex`, `toggles_ex`, `descr_ex`, `font_db_ex`, `water_ex`, `water_effects_ex`, `strategy_lighting_ex`, `campaign_ai_db_ex`, `squirrel_scripts`).
   - Native M2EX EDU dismount support (`can_dismount`, `dismount_*`) with pre-launch static lint gate (`packages/m2tw-linter`, zero SQLite dependency).
4. **No-Code Campaign Editor, Scoped Deltas & Composable Blocks (`campaign_service.py`, `campaign.html`)**
   - Parses real vanilla `map_regions.tga` + `descr_regions.txt` (112 provinces) and works in DB-only mode without redistributing `.tga` art.
   - 4-dimension province editing (ethnicity, culture, religion, resources) with automatic AOR `hidden_resources` & building/unit derivation, Scoped Incremental Deltas (`turn_gte` -> M2EX `.nut`), portable **Block Export / Semantic Diff / Per-Conflict Merge**, and **Demo asset-free `.zip` download** (Vanilla + 4 Kingdoms DLCs).
5. **Recipe + Art Pack Self-Builder (`orchestrator/recipe_builder.py`)**
   - Supports two distribution modes: **Self-Building** (`recipe.json` + incremental `art_pack/` + `build_mod.py`) and **Recipe-Only** (`include_runner=False`). Players run `build_mod.py` locally to resolve vanilla/DLC assets from their own legal copy and grow a playable mod.
6. **Three App Modes & Three Docker Compose Topologies (`M2EX_APP_MODE`)**
   - **`single_user`**, **`multi_user`**, and **`demo`** (`HTTP 403` on server-mutating APIs while allowing in-memory preview & asset-free recipe `.zip` download).
   - Compose presets: [`docker-compose.simple.yml`](docker-compose.simple.yml) (`:8765`), [`docker-compose.yml`](docker-compose.yml) (bundled Traefik v3 SSL), [`docker-compose.external-traefik.yml`](docker-compose.external-traefik.yml) (existing Traefik), plus [`Dockerfile.remote`](Dockerfile.remote) for direct `git clone` builds.
7. **Integrated Web Studio (`en` / `zh-TW` / `ja`)**
   - Includes Building Studio, Campaign Map, Shield Emblem UV Drag-Box Preview, Voice Studio, JSON Debugger, trilingual Manual (`/manual`), and Copyright & Asset Policy (`/copyright`).

---

## Architecture

```text
M2EX-Mod-Factory/          # [Public Git]  Tooling, packages, orchestrator, Web/CLI shells, schemas, docs
├── packages/m2tw-*/       # Core domain libraries (core, indexer, mesh, modeldb, atlas, linter, studio)
├── orchestrator/          # Pipelines: mod_exporter, m2ex_modules, nut_compiler, release_packager
├── shells/                # CLI (`shells.cli.main`) & FastAPI Web Studio (`shells.web.api`)
├── schema/                # JSON & CUE data contracts
└── docs/                  # Architecture specs, modular M2EX guide, backlog & code index
```

For full architectural rules, see [`ARCHITECTURE.md`](ARCHITECTURE.md).

---

## Quick Start

### Local (Windows / Linux)

```bat
:: Windows
setup_env.bat
python -m unittest discover -s tests -q
Launch_GUI.bat
```

```bash
# Linux / headless
bash setup_env.sh
python3 -m unittest discover -s tests -q
uvicorn shells.web.api:create_app --factory --host 0.0.0.0 --port 8765
```

CLI entrypoints (via `pyproject.toml`):
- `factory --help` (or `python -m shells.cli.main --help`)
- `m2tw-linter <mod_dir>`

### Docker (Simple / Bundled Traefik / External Traefik)

```bash
# 1. Simple standalone (:8765)
docker compose -f docker/docker-compose.simple.yml up -d --build

# 2. Bundled Traefik v3 SSL (HTTPS 443)
M2EX_DOMAIN=factory.example.com ACME_EMAIL=you@example.com docker compose -f docker/docker-compose.yml up -d --build

# 3. Attach to an existing Traefik network
TRAEFIK_NETWORK=traefik M2EX_DOMAIN=m2ex.example.com docker compose -f docker/docker-compose.external-traefik.yml up -d --build

# Public Read-Only Demo Showcase (add to any compose above):
M2EX_APP_MODE=demo M2EX_VAULT_MOUNT_MODE=ro docker compose -f docker/docker-compose.simple.yml up -d --build
```

---

## Documentation & Contribution

- **[`docs/README.md`](docs/README.md)** — Spec Hub & full documentation index
- **[`docs/M2EX_MODULAR_FEATURES.md`](docs/M2EX_MODULAR_FEATURES.md)** — Official M2EX modular exporter, native dismount & Docker guide
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** — Contributor & M2EX/OpenM2 ecosystem guide
- **[`AGENTS.md`](AGENTS.md)** — AI agent collaboration rules & M2EX format guardrails

---

## Copyright & Asset Policy

**Zero third-party game files or community Mod assets are included in this repository.**  
All original code and documentation in this repo are licensed under the [Apache License 2.0](LICENSE). Users must legally own *Medieval II: Total War* and obtain third-party Mods from their original authors. See [`COPYRIGHT_AND_ASSETS.md`](COPYRIGHT_AND_ASSETS.md) for the full policy.
