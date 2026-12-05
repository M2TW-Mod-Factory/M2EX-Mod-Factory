# M2EX-Mod-Factory Test Plan

## 1. Objectives & Cross-Platform Rules
- **OS Parity**: Every test MUST pass identically on **Windows** and **Linux** without hardcoded drive letters (`D:\`, `E:\`) or external game installations.
- **Zero Third-Party Assets**: All tests operate on synthetic fixtures inside `tempfile.TemporaryDirectory()` or repository-local schemas/UI files.
- **Isolated Runtime**: Tests must not mutate `m2ex-data-vault/`, `asset-vault/`, or `factory.config.local.json`.

## 2. Directory Structure
```text
tests/
├── TEST_PLAN.md                        # This test plan
├── TEST_REPORT.md                      # Latest generated test execution report
├── run_tests.py                        # Unified test runner & report generator
└── unit/                               # Domain-organized cross-platform test suites
    ├── test_core_config_and_cas.py     # m2tw-core: FactoryConfig, CAS, paths, i18n, RuntimeDB
    ├── test_indexer_db_and_parsers.py  # m2tw-indexer: SQLite schema, SHA-256 edges, EDU/mount/script parsers
    ├── test_mesh_modeldb_and_atlas.py  # m2tw-modeldb, m2tw-mesh, m2tw-atlas, m2tw-studio (unit cards)
    ├── test_linter_and_orchestrator.py # m2tw-linter, unit_compiler, mod_exporter, recipe_builder, sims
    └── test_web_api_and_deployment.py  # FastAPI endpoints, Demo/App modes, Voice API, CLI, Docker files
```

## 3. How to Run
```bash
# Run full suite via unittest
python -m unittest discover -s tests/unit -v

# Run via unified runner & generate tests/TEST_REPORT.md + tests/test_report.json
python tests/run_tests.py --report
```
