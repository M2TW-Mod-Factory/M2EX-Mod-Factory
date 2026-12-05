# 03 — 子專案 2：Mod 產生器、編譯與維運規格

> **定位**：對應 Monorepo **Sub-project 2（Mod Generator）**。吃進戰役設定、素材庫與子專案 1 資產包，編譯出 M2EX 可遊玩的 Mod 目錄、提供圖層增量組裝、原樣／M2EX 雙模式重組、靜態校驗、多語系字型與區網／Linux 部署。

---

## 1. 專案腳手架與圖層增量組裝（`init` / `build`）

- **`factory init <project_dir> --base <mod_id>`**：建立 Layer 4 專案結構（`project.yaml`、`profiles/`、`layers/`）。
- **圖層堆疊**：依 Profile 清單由底層往上覆蓋，棄用跨槽 NTFS Link，改採 **Python 增量複製（Incremental Copy & Patch）**——僅比對大小與雜湊更新變動檔案（數秒完成）。
- **`units_spec.json` 兵種編譯器（`factory/unit_compiler.py`）**：
  - 基底預設繼承＋微調數值、主副武器與坐騎設定；**內部引用一律以 `sha256` 連結**，僅於編譯輸出時映射為 M2TW 虛擬路徑；
  - 支援共用命名與各勢力獨立命名、自動注入 `export_descr_unit.txt`、`battle_models.modeldb` 與 `EDB`（若非隱藏轉換目標）。
- **可參數化腳本模板（SHA-256）與分離參數**：
  - 無論是新建的 `.nut`（Quirrel）模組，或是解析自原版／第三方 Mod 的既有腳本，皆須拆分為**「採 `{{param}}` 佔位符的可注入參數純邏輯腳本模板（`sha256` 存檔於 `m2ex-data-vault`）」**與**「分離的結構化參數（Tier 3 `config_records`）」**。
  - **拆分粒度原則**：腳本拆分粒度（整檔模板 vs `monitor_event` 區塊級模板）以 **Python 逆向解析與重新合成後之正確率最高、錯誤率最低**為唯一選型準則。
  - 編譯器於 `build` / `reconstruct` 時將參數注入 `{{param}}` 模板，確保能完美重新合成原始 Mod 腳本或產生客製化變體。
- **大小兵牌處理與版權清單匯出**：
  - **大小兵牌**：合成新 Mod 時預設剔除入庫之原始 `#unit.tga` / `_info.tga`（僅 `reconstruct --mode raw` 保留還原），改由 `m2tw-studio` 無頭 3D 拍攝產出統一規格兵牌。
  - **可匯出版權申明**：每次合成 Mod 時自動匯出 `copyright_manifest.json`（含可讀摘要），依 **`vanilla` > `official_dlc` > `third_party_mod`** 列出所有引用 `sha256` 資產的版權認證狀態、來源模組引用紀錄、`generated_at`（生成／mtime 日期）、`mod_declared_credits`（原模組授權／致謝聲明）與 `imported_mod_filename`（匯入 Mod 檔名）。

---

## 2. 雙模式重組與老 Mod 一鍵轉化（`reconstruct` / `convert-m2ex`）

- **`factory reconstruct <mod_id> --out <dir> --mode raw | m2ex`**：
  - **`raw`**：100% 逐位元原樣還原（SHA-256 校驗）。
  - **`m2ex`**：原地套用 **7 步 M2EX x64 標準化管線**（隔離 32-bit EOP、修正 `configuration.cfg`、處理 `mods/<name>` 根目錄對齊、UTF-16LE BOM 修正、產生雙啟動 `.bat`、靜態驗證與遷移報告）。
- **`factory convert-m2ex <src> --name <mod> [--lang zh-TW|en|ja]`**：支援外部未入庫資料夾／壓縮包一鍵轉為 M2EX x64 可玩版本。

---

## 3. 多語系（UTF-16LE）與開源字型（`i18n` / `setup-fonts`）

- **編碼紅線**：M2TW/M2EX 文字檔一律輸出 **UTF-16LE + BOM + CRLF**。
- **命名策略**：兵種短標題保留母語／歷史稱謂，詳情介紹冠上目標語系譯名（支援 `zh-TW` / `en` / `ja`），兼顧防爆框與沉浸感。
- **字型管理**：`factory setup-fonts` 自動下載 SIL OFL 1.1 開源 `Noto Serif/Sans TC & JP` 至 `asset-vault/fonts/`（不塞進 Public Git Repo），由 `build` 自動配置給 M2EX FreeType 使用。

---

## 4. 靜態防呆校驗、環境體檢與備份（`validate` / `doctor` / `pack`）

- **`factory validate <mod_dir>`（6 大啟動前靜態檢查）**：`modeldb` 計數與括號配對、缺貼圖／模型檢查（支援回退查驗 5 套官方 `.pack` 索引）、UTF-16LE BOM 檢查、宗教／勢力索引、Squirrel 語法檢查。
- **`factory doctor [--fix] [--strict]`**：執行 9 項執行環境、Python 依賴、7-Zip 與四層路徑體檢。
- **`factory pack`**：排除官方 `.pack` 後的增量 **≤ 2 GB `.7z` 雲端分卷備份**。
- **跨平台與區網（`--web`）**：`setup_env.bat/sh` 分層安裝（`requirements*.txt`）；`factory gui` 支援 Windows `pywebview` 桌面視窗、本機瀏覽器與區網／Linux 無頭模式（`--web --host 0.0.0.0 --port 8765`），含遠端 `fetch-url` 下載消化。
