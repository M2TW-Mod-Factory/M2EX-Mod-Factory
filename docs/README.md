🌐 **Language**: **English** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

# M2EX-Mod-Factory Documentation Hub

> Monorepo documentation center. Architectural boundaries are governed by [../ARCHITECTURE.md](../ARCHITECTURE.md).

---

## 1. Core Guides & Governance

| Document | Role | Summary |
| :--- | :--- | :--- |
| [../ARCHITECTURE.md](../ARCHITECTURE.md) | **System Architecture** | Microkernel boundaries (`packages/m2tw-*`, `orchestrator/`, `shells/`), contracts, and AI guardrails |
| [guides/M2EX_MODULAR_FEATURES.md](guides/M2EX_MODULAR_FEATURES.md) | **M2EX Modules, DB & Docker** | `m2ex_modules.py`, native dismount, independent `.db` volume, and Docker Central / Showcase modes |
| [../CONTRIBUTING.md](../CONTRIBUTING.md) | **Contributing Guide** | Dev setup, test suite, and how to add new official M2EX features & lint rules |
| [../COPYRIGHT_AND_ASSETS.md](../COPYRIGHT_AND_ASSETS.md) | **Copyright & Asset Policy** | Apache 2.0 code license, zero third-party assets policy, and isolation mechanisms |
| [planning/BACKLOG.md](planning/BACKLOG.md) | **Backlog** | Completed milestones & roadmap |
| [guides/PLAIN_GUIDE.md](guides/PLAIN_GUIDE.md) | **Plain-Language Guide** | Non-jargon overview of goals and capabilities |
| [planning/HANDOFF_2026-12-19.md](planning/HANDOFF_2026-12-19.md) | **Handoff Summary (Latest)** | Current `v0.7.2`, `b20`, `patch_01–05`, and 2026-12-19 mind-map refactor state |

---

## 2. Technical Specifications (`01` – `06`)

| Document | Scope |
| :--- | :--- |
| [specs/01_SHARED_CORE_AND_DATA_MODEL.md](specs/01_SHARED_CORE_AND_DATA_MODEL.md) | Shared core, CAS ingestion, SQLite/JSON/CUE data model |
| [specs/02_ASSET_COMPOSER_SPEC.md](specs/02_ASSET_COMPOSER_SPEC.md) | Asset Composer, `.mesh`/`.cas`/`.texture`, Paperdoll WebGL 3D & animations |
| [specs/03_MOD_GENERATOR_AND_OPS_SPEC.md](specs/03_MOD_GENERATOR_AND_OPS_SPEC.md) | Layered Mod Builder, `reconstruct`, `convert-m2ex`, `validate`/`lint`, UTF-16LE |
| [specs/04_M2EX_RUNTIME_AND_LIMITATIONS.md](specs/04_M2EX_RUNTIME_AND_LIMITATIONS.md) | M2EX x64 runtime capabilities, limits, and Quirrel 4.41 sandbox |
| [specs/05_GAME_MECHANICS_SPEC.md](specs/05_GAME_MECHANICS_SPEC.md) | Campaign logistics, diplomacy, recruitment & `.nut` AI mechanics |
| [specs/06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md](specs/06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md) | Historical blueprints and reference Mod compatibility |

---

## 3. Architecture Audits & Planning

- **Architecture Audits (`docs/architecture/`)**: [`ARCHITECTURE_CONVERGENCE.md`](architecture/ARCHITECTURE_CONVERGENCE.md), [`ATOMICITY_AUDIT.md`](architecture/ATOMICITY_AUDIT.md), [`SPEC_DRIFT_REPORT.md`](architecture/SPEC_DRIFT_REPORT.md), [`PROJECT_ROADMAP_BLUEPRINT.md`](architecture/PROJECT_ROADMAP_BLUEPRINT.md)
- **Planning & Logs (`docs/planning/`)**: [`BACKLOG.md`](planning/BACKLOG.md), [`HANDOFF_2026-12-19.md`](planning/HANDOFF_2026-12-19.md) (latest), [`DEV_DIARY.md`](planning/DEV_DIARY.md), [`UI_ARCHITECTURE_AND_MOD_CORPUS.md`](planning/UI_ARCHITECTURE_AND_MOD_CORPUS.md), [`DLV_KIWI_MASTER_PLAN.md`](planning/DLV_KIWI_MASTER_PLAN.md) (historical: [`HANDOFF_2026-12-12.md`](planning/HANDOFF_2026-12-12.md), [`HANDOFF_FOR_GEMINI_WEB.md`](planning/HANDOFF_FOR_GEMINI_WEB.md))
- **`kiwi_mod_v1_0` Mod Blueprints (`docs/kiwi_mod_v1_0/`)**: [`README.md`](kiwi_mod_v1_0/README.md) (38-faction military systems, 8-line tech/re-arm, mercenaries/naval/siege frameworks)

---

## 4. Code Index

See [`docs/code/INDEX.md`](code/INDEX.md) for the per-file technical reference.
