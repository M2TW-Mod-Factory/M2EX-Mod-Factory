🌐 **語言**: [English](README.md) | **繁體中文** | [日本語](README.ja.md)

# M2EX-Mod-Factory 文件中心（Monorepo Spec Hub）

> 本專案採 **Monorepo 單倉開發**，由根目錄架構規範 [../ARCHITECTURE.md](../ARCHITECTURE.md) 鎖定 `packages/`、`orchestrator/`、`shells/` 邊界與資料契約。

---

## 一、核心指南與治理文件

| 文件 | 定位 | 核心內容 |
| :--- | :--- | :--- |
| [../ARCHITECTURE.md](../ARCHITECTURE.md) | **系統架構規範（最高約束）** | Microkernel 邊界、`packages/m2tw-*` / `orchestrator/` / `shells/` 目錄、資料契約、AI 開發護欄 |
| [M2EX_MODULAR_FEATURES.zh-TW.md](M2EX_MODULAR_FEATURES.zh-TW.md) | **M2EX 模組化輸出與 DB/Docker** | `m2ex_modules.py`、原生上下馬、獨立 `.db` Volume 與 Docker 中央/唯讀模式 |
| [../CONTRIBUTING.zh-TW.md](../CONTRIBUTING.zh-TW.md) | **貢獻指南** | 環境建置、測試指令與新增 M2EX 官方特性／Lint 規則流程 |
| [../COPYRIGHT_AND_ASSETS.zh-TW.md](../COPYRIGHT_AND_ASSETS.zh-TW.md) | **版權與素材立場聲明** | Apache 2.0 授權、零第三方資產聲明與隔離保護機制 |
| [BACKLOG.md](BACKLOG.md) | **待辦清單** | 已完成基建清單與執行項目 |
| [PLAIN_GUIDE.md](PLAIN_GUIDE.md) | **白話版總覽指南** | 非技術用語的目標與能力總覽 |
| [HANDOFF_FOR_GEMINI_WEB.md](HANDOFF_FOR_GEMINI_WEB.md) | **現況交接總覽** | 資料庫規模與模組整合摘要 |

---

## 二、核心規格書（`01` – `06`）

- [01_SHARED_CORE_AND_DATA_MODEL.md](01_SHARED_CORE_AND_DATA_MODEL.md)
- [02_ASSET_COMPOSER_SPEC.md](02_ASSET_COMPOSER_SPEC.md)
- [03_MOD_GENERATOR_AND_OPS_SPEC.md](03_MOD_GENERATOR_AND_OPS_SPEC.md)
- [04_M2EX_RUNTIME_AND_LIMITATIONS.md](04_M2EX_RUNTIME_AND_LIMITATIONS.md)
- [05_GAME_MECHANICS_SPEC.md](05_GAME_MECHANICS_SPEC.md)
- [06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md](06_HISTORICAL_BLUEPRINTS_AND_SOURCES.md)

---

## 三、逐檔程式碼手冊

請見 [`docs/code/INDEX.md`](code/INDEX.md)。
