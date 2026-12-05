🌐 **Language**: **English** | [繁體中文](ARCHITECTURE.zh-TW.md) | [日本語](ARCHITECTURE.ja.md)

# M2EX-Mod-Factory Architecture Specification

## 1. Core Architectural Principles
- **Pattern:** Microkernel / Orchestrator with Data-Oriented Contracts.
- **Strict Decoupling:** All sub-modules in `packages/` must be stateless, pure-I/O Python packages. Modules MUST NOT import each other directly; they communicate exclusively through shared data structures defined in `m2tw-core` or via JSON/SQLite catalogs.
- **Pure SHA-256 Internal Linking:** All internal asset references, relations, recipes, and DB joins MUST link strictly by `sha256` (no internal filename or relative-path linking). Virtual M2TW file paths (e.g. `unit_models/_Units/...`) are **export/output metadata only**.
- **3-Tier M2TW Data Model:**
  1. **Tier 1 — Atomic Assets (`sha256`):** Irreducible binary/text atoms (`.mesh`, `.texture`, `.cas`, `.spr` billboard sprites, audio, parameterizable script templates) indexed by content `sha256`.
  2. **Tier 2 — Relational & Assembly Graphs (`sha256 <-> sha256`):** Reusable relation/assembly records linking atomic assets (e.g. `modeldb` faction/body/attachment/skeleton bindings, `uses`, `compatible_with`, `derived_from`, `variant_of`), compiled into engine files.
  3. **Tier 3 — Structured Tunables & Config Parameters:** Normalized JSON `config_records` (EDU stats, `descr_mount` offsets, `descr_skeleton`, EDB/campaign tunables, and separated script parameters) stored independently from raw files and script templates.
- **Provenance Priority & Copyright Manifest:** Ingestion and deduplication follow strict priority: **`vanilla` > `official_dlc` > `third_party_mod`**. Vanilla and Official DLC carry verified copyright status; third-party assets record `observed_in_mods` until manually verified. Every compiled Mod can export a **Copyright Manifest** listing provenance, verification status, and mod citations for all referenced SHA-256 assets.
- **Vanilla-First Debug Standard:** Until the Paperdoll dual-layer rendering baseline is verified, **only Vanilla assets** may be ingested into the clean vaults/DB.
- **Cross-Platform (Arch Linux First):** M2TW uses Windows case-insensitive paths and backslashes (`\`). All file I/O must pass through a case-insensitive path resolver utility (`resolve_case_insensitive`) in `m2tw-core`.
- **Two-Stage Output Boundary:**
  1. **Factory (Composer):** Consumes a declarative recipe (SHA-256 refs) and produces an **Isolated Asset Capsule** (assembled `.mesh`, packed `.texture`, headless-rendered `.tga` unit cards, and standalone text patches). Never modifies base game files.
  2. **Integrator (Compiler):** Safely merges capsules, static overlays, parameterized script templates, and `config_records` into a target Mod directory, exporting a **Copyright Manifest**, recalculating global counts, and running final Linter validation.

---

## 2. Asset Classification & Handling Strategy

| Tier / Category | Examples | Handling Strategy |
| :--- | :--- | :--- |
| **Tier 1: Synthetic & Binary Atoms** | `.mesh`, `.cas` (skeletons/anims), `.texture` (dual-layer diffuse + `_normal.texture`), `.spr` (billboard sprite, *not* skeleton) | **Deep Processing:** SoA binary parsing, locked standard skeleton contract, submesh extraction, bin-packing atlas, UV remapping, CAS deduplication via `sha256`. |
| **Tier 1 (Tagged): Tactical Unit Cards** | `#unit.tga`, `unit_info` (`_info.tga`) | **Separate Tag & Storage / Headless Render:** Ingested cards are tagged `derived_unit_card` and stored separately for raw reconstruction only. Generated mods **strip** ingested cards and auto-generate them via `m2tw-studio` headless 3D render (fixed camera/distance/lighting). |
| **Tier 1: Static / Opaque Atoms** | Campaign Maps, Building/Event UI, Banners, Audio/Music | **Index & Overlay:** Indexed by `sha256` with provenance and engine bindings. Copied/overlaid during build. |
| **Tier 1 + Tier 3: Parameterizable Script Templates** | `.nut` (Quirrel) modules, parsed vanilla/mod campaign & battle scripts | **Template + Params Split:** Immutable script template stored as `sha256` atom; extracted/custom tunables stored separately in Tier 3 `config_records` and injected at compile time. |
| **Tier 2: Relational & Assembly Graphs** | `battle_models.modeldb` bindings, Weapon Kits, `uses` / `compatible_with` | **Pure SHA-256 Graph:** `sha256 <-> sha256` links and reusable relation logic objects compiled into target engine text/config files. |
| **Tier 3: Structured Tunables** | EDU stats, `descr_mount.txt`, `descr_skeleton.txt`, EDB, script params | **Normalized `config_records`:** Deduplicated by canonical `record_sha256` with `mod_record_refs` provenance tracking. |

---

## 3. Target Directory Structure (Workspace & Monorepo)

```text
D:\M2TW_Dev\
├── M2EX-Mod-Factory/               # Public Git: Engine, Schemas, Docs (NO game assets)
│   ├── ARCHITECTURE.md             # This specification
│   ├── pyproject.toml              # Workspace / dependency management
│   ├── packages/
│   │   ├── m2tw-core/              # Contracts, CAS SHA-256, Pure-SHA256 Graph, resolve_case_insensitive
│   │   ├── m2tw-linter/            # Standalone static analyzer (modeldb, EDU, paths, syntax)
│   │   ├── m2tw-indexer/           # Scans assets -> Unified Asset Catalog & Provenance
│   │   ├── m2tw-modeldb/           # Strict char-count safe parser & compiler for battle_models.modeldb
│   │   ├── m2tw-mesh/              # Binary SoA .mesh/.cas parser, submesh extractor, UV remapper
│   │   ├── m2tw-atlas/             # Texture bin-packing, dual-layer diffuse+normal, UVTransform
│   │   └── m2tw-studio/            # Headless 3D studio renderer -> #unit.tga / _info.tga cards
│   ├── orchestrator/               # Pipeline Coordinator (SHA-256 Recipe -> Capsule -> Mod + Copyright Manifest)
│   ├── shells/
│   │   ├── cli/                    # Unified CLI entry point (`factory`, `m2tw-linter`)
│   │   └── web/                    # FastAPI + WebGL Dual-Layer Paperdoll Showcase
│   ├── schema/                     # Authoritative JSON Schema & CUE contracts
│   ├── docs/                       # Specifications (`01`–`06`, `BACKLOG.md`, `code/`)
│   └── tests/                      # Unit & integration tests per package
│   # Note: Legacy `factory/` and `gui/` are being consolidated NOW into `packages/` + `shells/` (no deferred shims).
├── m2ex-data-vault/                # Private Git: Text CAS, Indexes, DB, Copyright Manifests
│   ├── indexes/                    # Reversible mod indexes (`<mod>@<ver>.json`, provenance priority metadata)
│   ├── objects/                    # Pure text & script-template CAS pool (`<2-char-prefix>/<sha256>`)
│   ├── catalog/                    # Exported JSON catalogs & copyright attribution tables
│   ├── manifests/                  # Generated copyright manifests & audit records
│   └── db/                         # Derived SQLite cache (`factory.db`, .gitignored, rebuildable)
├── asset-vault/                    # Local + Cloud: Binary CAS, Tagged Unit Cards, Fonts
│   ├── objects/                    # Deduplicated binary CAS (`<2-char-prefix>/<sha256>`)
│   ├── unit_cards/                 # Separately stored/tagged `#unit.tga` & `_info.tga` (for raw reconstruct only)
│   ├── fonts/                      # Open-source Noto Serif/Sans TC & JP (SIL OFL 1.1)
│   └── cloud_backups/              # Incremental <= 2GB .7z backup volumes
├── projects/                       # Private Git: Layer 4 Mod projects (`<name>/project.yaml`, `layers/`)
└── inbox/                          # Staging area for raw mods pending SHA-256 ingest & `--purge`
```

---

## 4. Inter-Module Data Contracts (`m2tw-core`)

All modules must serialize/deserialize using these core contracts (pure Python `dataclass` / JSON-serializable, no heavy class instances). **All internal IDs and cross-references MUST be `sha256` digests**:

1. **`DiagnosticReport` (from `m2tw-linter`)**
   - `target_path: str`, `is_valid: bool`, `issues: list[DiagnosticIssue]`
   - `DiagnosticIssue`: `rule_id`, `severity` (`error|warning|info`), `source_file`, `line_number`, `message`, `suggested_fix`.
2. **`AssetIndexEntry` (from `m2tw-indexer`)**
   - `sha256: str` (primary key), `tier: int` (`1|2|3`), `category` (`geometry|surface|normal_map|sprite|skeleton|animation|script_template|derived_unit_card|static_ui|audio`), `provenance: dict` (`source_tier`: `vanilla|official_dlc|third_party_mod`, `copyright_status`, `observed_in_mods`), `export_path: str | None`, `metadata: dict`.
3. **`MeshDescriptor` (from `m2tw-mesh`)**
   - `sha256: str`, `lod_level: int`, `skeleton_family: str`, `submeshes: dict[str, dict]`.
4. **`AtlasResult` (from `m2tw-atlas`)**
   - `diffuse_sha256: str`, `normal_sha256: str | None`, `atlas_format: str`, `dimensions: tuple[int, int]`, `uv_transforms: dict[str, dict]`.
5. **`ModelDBPatch` (from `m2tw-modeldb`)**
   - `unit_name: str`, `mesh_sha256s: list[str]`, `faction_bindings: dict[str, dict]` (`diffuse_sha256`, `normal_sha256`, `sprite_sha256`), `raw_block: str` (with exact pre-calculated character length prefixes).
6. **`CopyrightManifest` (from `orchestrator`)**
   - `mod_name: str`, `generated_at: str` (file generation/mtime ISO timestamp), `entries: list[dict]` (`sha256`, `source_tier`, `copyright_status`, `observed_in_mods`, `imported_mod_filename`, `mod_declared_credits`, `generated_at`, `attribution`).

---

## 5. Phased Execution Roadmap (STRICT ORDER)

- **Phase 1: Foundation & Linter MVP**
  - `packages/m2tw-core`: core dataclasses, CAS SHA-256, canonical JSON, `resolve_case_insensitive`.
  - `packages/m2tw-linter`: standalone CLI `m2tw-linter check <mod_dir> [--json]` (Zero-SQLite).
- **Phase 2: Static Asset Indexer & ModelDB Engine**
  - `packages/m2tw-indexer`: scans `data/ui/`, `data/sounds/`, and maps into `AssetIndexEntry`.
  - `packages/m2tw-modeldb`: lossless dict <-> text conversion with automatic char-count calculation.
- **Phase 3: Synthetic Asset Pipeline**
  - `packages/m2tw-mesh` & `packages/m2tw-atlas`: SoA `.mesh`/`.cas` parsing, submesh split/reassemble, bin packing, UV remap.
  - `packages/m2tw-studio`: `.tga` unit-card generator (and planned headless 3D snapshot studio).
- **Phase 4: Orchestrator & Shells**
  - `orchestrator/`: coordinates Isolated Capsule assembly & Mod integration.
  - `shells/cli/` & `shells/web/`: unified CLI and FastAPI + WebGL Paperdoll UI.

---

## 6. Coding Guardrails for AI Agent (`agy`)

1. **No Global State:** Never use global variables or implicit working directories. Pass `Path` or `bytes` explicitly.
2. **Pure Functions Preferred:** Keep binary parsing and text formatting completely separate from disk I/O so unit tests run in-memory.
3. **Strict Typing:** Use Python type hints (`typing.Protocol`, `dataclass`, `pathlib.Path`) everywhere.
4. **Test-Driven Verification:** Every new rule, parser, or utility must include corresponding `unittest` / `pytest` cases before marking a task complete.
5. **Scope Discipline:** Respect package boundaries in `packages/` and keep `factory/` shims thin and backward-compatible.
