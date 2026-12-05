🌐 **Language**: **English** | [繁體中文](CONTRIBUTING.zh-TW.md) | [日本語](CONTRIBUTING.ja.md)

# Contributing to M2EX-Mod-Factory

Welcome! `M2EX-Mod-Factory` is designed as an ecosystem-friendly modding toolchain for **Medieval II: Total War** and the **M2EX x64** engine (and future OpenM2-style extensions).

---

## Architecture Boundaries

Please respect the 3-layer separation documented in [ARCHITECTURE.md](ARCHITECTURE.md):

1. **`packages/m2tw-*`** — Pure domain libraries (no UI, no cross-package circular imports):
   - `m2tw-core`: path resolution (`resolve_case_insensitive`), config, SQLite/CAS helpers
   - `m2tw-indexer`: `.pack` / `.txt` / `.xml` / `modeldb` / `descr_mount` / `EDB` parsers
   - `m2tw-mesh`: `.mesh` & `.cas` geometry, skeleton, and `weapon_kit` split/merge
   - `m2tw-modeldb`: `battle_models.modeldb` AST/serializer
   - `m2tw-atlas`: `.texture` <-> `.png`, `ug0/1/2` armor upscaling, 32-bit `.tga` unit cards
   - `m2tw-linter`: standalone zero-SQLite static validator
   - `m2tw-studio`: Paperdoll 3D preview service, voice/building/campaign studio helpers
2. **`orchestrator/`** — Multi-package pipelines (`mod_exporter.py`, `m2ex_modules.py`, `nut_compiler.py`, `release_packager.py`, `pipeline.py`, etc.).
3. **`shells/`** — User-facing interfaces (`shells/cli/` and `shells/web/`).

---

## Development Setup & Verification

```bash
# Windows
setup_env.bat

# Linux / macOS
bash setup_env.sh
```

Run the full test suite before opening a PR:

```bash
python -m unittest discover -s tests -q
```

---

## Adding Support for a New Official M2EX Feature

1. **Config Module (`orchestrator/m2ex_modules.py`)**: Register the module key and target relative path in `M2EX_OFFICIAL_MODULES` and add a serializer in `export_m2ex_modules()`.
2. **EDU / ModelDB Export (`orchestrator/mod_exporter.py`)**: Emit any new EDU attributes in `_serialize_edu_doc()`.
3. **Static Lint Rules (`packages/m2tw-linter/m2tw_linter/linter.py`)**: Add validation checks in `lint_mod_dir()` / `lint_standalone_mod_baseline()`.
4. **Tests (`tests/`)**: Add deterministic unit tests covering serialization, selective export, and lint cases.

---

## Asset & Copyright Rule

Never commit copyrighted game files, `.mesh`, `.texture`, `.dds`, `.tga`, or third-party Mod data into this repository. See [COPYRIGHT_AND_ASSETS.md](COPYRIGHT_AND_ASSETS.md).
