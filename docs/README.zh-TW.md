🌐 **語言**: [English](README.md) | **繁體中文** | [日本語](README.ja.md)

# M2EX-Mod-Factory 文件中心（Monorepo Spec Hub）

> 本專案採 **Monorepo 單倉開發**，由根目錄架構規範 [../ARCHITECTURE.md](../ARCHITECTURE.md) 鎖定 `packages/`、`orchestrator/`、`shells/` 邊界與資料契約。

---

## 一、核心指南與治理文件

| 文件 | 定位 | 核心內容 |
| :--- | :--- | :--- |
| [../ARCHITECTURE.md](../ARCHITECTURE.md) | **系統架構規範（最高約束）** | Microkernel 邊界、`packages/m2tw-*` / `orchestrator/` / `shells/` 目錄、資料契約、AI 開發護欄 |
| [guides/M2EX_MODULAR_FEATURES.zh-TW.md](guides/M2EX_MODULAR_FEATURES.zh-TW.md) | **M2EX 模組化輸出與 DB/Docker** | `m2ex_modules.py`、原生上下馬、獨立 `.db` Volume 與 Docker 中央/唯讀模式 |
| [../CONTRIBUTING.zh-TW.md](../CONTRIBUTING.zh-TW.md) | **貢獻指南** | 環境建置、測試指令與新增 M2EX 官方特性／Lint 規則流程 |
| [../COPYRIGHT_AND_ASSETS.zh-TW.md](../COPYRIGHT_AND_ASSETS.zh-TW.md) | **版權與素材立場聲明** | Apache 2.0 授權、零第三方資產聲明與隔離保護機制 |
| [planning/BACKLOG.zh-TW.md](planning/BACKLOG.zh-TW.md) | **待辦清單** | 已完成基建清單與執行項目 |
| [guides/PLAIN_GUIDE.zh-TW.md](guides/PLAIN_GUIDE.zh-TW.md) | **白話版總覽指南** | 非技術用語的目標與能力總覽 |
| [planning/HANDOFF_2026-12-19.md](planning/HANDOFF_2026-12-19.md) | **現況交接總覽（最新）** | `v0.7.2`、`b20`、`patch_01–05` 與 2026-12-19 心智圖重構現況 |

---

## 二、核心規格書（`01` – `06`）

- [specs/01_SHARED_CORE_AND_DATA_MODEL.md](specs/01_SHARED_CORE_AND_DATA_MODEL.md)
- [specs/02_ASSET_COMPOSER_SPEC.md](specs/02_ASSET_COMPOSER_SPEC.md)
- [specs/03_MOD_GENERATOR_AND_OPS_SPEC.md](specs/03_MOD_GENERATOR_AND_OPS_SPEC.md)
- [specs/04_M2EX_RUNTIME_AND_LIMITATIONS.md](specs/04_M2EX_RUNTIME_AND_LIMITATIONS.md)
- [specs/05_GAME_MECHANICS_SPEC.md](specs/05_GAME_MECHANICS_SPEC.md)
- [specs/06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md](specs/06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md)

---

## 三、架構稽核與開發規劃

- **架構稽核（`docs/architecture/`）**：[`ARCHITECTURE_CONVERGENCE.md`](architecture/ARCHITECTURE_CONVERGENCE.md)、[`ATOMICITY_AUDIT.md`](architecture/ATOMICITY_AUDIT.md)、[`SPEC_DRIFT_REPORT.md`](architecture/SPEC_DRIFT_REPORT.md)、[`PROJECT_ROADMAP_BLUEPRINT.md`](architecture/PROJECT_ROADMAP_BLUEPRINT.md)
- **開發規劃（`docs/planning/`）**：[`BACKLOG.zh-TW.md`](planning/BACKLOG.zh-TW.md)、[`HANDOFF_2026-12-19.md`](planning/HANDOFF_2026-12-19.md)（最新）、[`DEV_DIARY.md`](planning/DEV_DIARY.md)、[`UI_ARCHITECTURE_AND_MOD_CORPUS.md`](planning/UI_ARCHITECTURE_AND_MOD_CORPUS.md)、[`DLV_KIWI_MASTER_PLAN.md`](planning/DLV_KIWI_MASTER_PLAN.md)（歷史快照：[`HANDOFF_2026-12-12.md`](planning/HANDOFF_2026-12-12.md)、[`HANDOFF_FOR_GEMINI_WEB.md`](planning/HANDOFF_FOR_GEMINI_WEB.md)）
- **`kiwi_mod_v1_0` 專案規格（`docs/kiwi_mod_v1_0/`）**：[`README.md`](kiwi_mod_v1_0/README.md)（含 38 勢力軍制、8 線科技／Re-arm、傭兵／海軍／攻城框架）

---

## 四、逐檔程式碼手冊

請見 [`docs/code/INDEX.md`](code/INDEX.md)。
