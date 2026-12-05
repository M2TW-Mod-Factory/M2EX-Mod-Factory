🌐 **語言**: [English](M2EX_MODULAR_FEATURES.md) | **繁體中文** | [日本語](M2EX_MODULAR_FEATURES.ja.md)

# M2EX 官方模組化特性、獨立 DB Volume 與 Docker 部署指南

---

## 1. 官方 M2EX 模組化輸出註冊表（`orchestrator/m2ex_modules.py`）

`M2EX_OFFICIAL_MODULES` 支援依需求選擇性匯出官方 M2EX 擴充設定檔：

| 模組鍵 | 輸出路徑 | 用途 |
| :--- | :--- | :--- |
| `caps_ex` | `data/descr_caps_ex.txt` | 擴充引擎上限設定 |
| `toggles_ex` | `data/descr_toggles_ex.txt` | 引擎特性開關 |
| `descr_ex` | `data/descr_ex.txt` | 核心 M2EX 擴充設定 |
| `font_db_ex` | `data/descr_font_db_ex.txt` | FreeType / Unicode 字型定義 |
| `water_ex` | `data/descr_water_ex.txt` | 擴充水面算繪參數 |
| `water_effects_ex` | `data/descr_water_effects_ex.txt` | 擴充水面特效參數 |
| `strategy_lighting_ex` | `data/descr_strategy_lighting_ex.txt` | 戰役地圖光照設定 |
| `campaign_ai_db_ex` | `data/descr_campaign_ai_db_ex.xml` | 擴充戰役 AI XML 資料庫 |
| `squirrel_scripts` | `modules/*.nut` | M2EX Quirrel/Squirrel 4.41 腳本（經由 `nut_compiler.py`） |

---

## 2. 原生上下馬（Dismount）輸出與 Lint 基線

`orchestrator/mod_exporter.py` 與 `packages/m2tw-linter/m2tw_linter/linter.py` 原生支援 M2EX 的 `can_dismount` / `dismount_*` 欄位，並在啟動前透過 `lint_standalone_mod_baseline` 檢查騎兵坐騎、必要欄位、下馬模型引用與人馬骨架錯配問題。

---

## 3. 純 SQLite `.db` 獨立 Volume 與未來 SQL Server 保留介面

- **獨立 DB Volume**：掃描後的 `factory.db` 純 `.db` 檔案可透過環境變數 `M2EX_CATALOG_DB`（在 `docker-compose.yml` 對應獨立掛載 `${M2EX_DB_DIR:-../m2ex-db}:/data/db`）或 `factory.config.*.json` 的 `paths.catalog_db` 獨立保存與備份。
- **保留擴充介面**：`resolve_db_backend()`（`M2EX_DB_BACKEND`，預設 `sqlite`）目前僅支援 SQLite，若指定 `postgres` / `mysql` / `mssql` 會明確回傳 `NotImplementedError`，保留未來升級介面。

---

## 4. Docker 中央 Mod 工廠與選用唯讀 Showcase

- **預設（中央控管 Mod 工廠）**：`docker compose up -d`
- **選用唯讀 Showcase 模式**：`M2EX_VAULT_MOUNT_MODE=ro M2EX_SHOWCASE_READONLY=1 docker compose up -d`
