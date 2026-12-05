🌐 **Language**: **English** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

# M2EX-Mod-Factory Documentation Hub

> Monorepo documentation center. Architectural boundaries are governed by [../ARCHITECTURE.md](../ARCHITECTURE.md).

---

## 1. Core Guides & Governance

| Document | Role | Summary |
| :--- | :--- | :--- |
| [../ARCHITECTURE.md](../ARCHITECTURE.md) | **System Architecture** | Microkernel boundaries (`packages/m2tw-*`, `orchestrator/`, `shells/`), contracts, and AI guardrails |
| [M2EX_MODULAR_FEATURES.md](M2EX_MODULAR_FEATURES.md) | **M2EX Modules, DB & Docker** | `m2ex_modules.py`, native dismount, independent `.db` volume, and Docker Central / Showcase modes |
| [../CONTRIBUTING.md](../CONTRIBUTING.md) | **Contributing Guide** | Dev setup, test suite, and how to add new official M2EX features & lint rules |
| [../COPYRIGHT_AND_ASSETS.md](../COPYRIGHT_AND_ASSETS.md) | **Copyright & Asset Policy** | Apache 2.0 code license, zero third-party assets policy, and isolation mechanisms |
| [BACKLOG.md](BACKLOG.md) | **Backlog** | Completed milestones & roadmap |
| [PLAIN_GUIDE.md](PLAIN_GUIDE.md) | **Plain-Language Guide** | Non-jargon overview of goals and capabilities |
| [HANDOFF_FOR_GEMINI_WEB.md](HANDOFF_FOR_GEMINI_WEB.md) | **Handoff Summary** | Database scale, module inventory, and studio integration summary |

---

## 2. Technical Specifications (`01` – `06`)

| Document | Scope |
| :--- | :--- |
| [01_SHARED_CORE_AND_DATA_MODEL.md](01_SHARED_CORE_AND_DATA_MODEL.md) | Shared core, CAS ingestion, SQLite/JSON/CUE data model |
| [02_ASSET_COMPOSER_SPEC.md](02_ASSET_COMPOSER_SPEC.md) | Asset Composer, `.mesh`/`.cas`/`.texture`, Paperdoll WebGL 3D & animations |
| [03_MOD_GENERATOR_AND_OPS_SPEC.md](03_MOD_GENERATOR_AND_OPS_SPEC.md) | Layered Mod Builder, `reconstruct`, `convert-m2ex`, `validate`/`lint`, UTF-16LE |
| [04_M2EX_RUNTIME_AND_LIMITATIONS.md](04_M2EX_RUNTIME_AND_LIMITATIONS.md) | M2EX x64 runtime capabilities, limits, and Quirrel 4.41 sandbox |
| [05_GAME_MECHANICS_SPEC.md](05_GAME_MECHANICS_SPEC.md) | Campaign logistics, diplomacy, recruitment & `.nut` AI mechanics |
| [06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md](06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md) | Historical blueprints and reference Mod compatibility |

---

## 3. Code Index

See [`docs/code/INDEX.md`](code/INDEX.md) for the per-file technical reference.
