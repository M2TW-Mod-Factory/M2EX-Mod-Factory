# `factory/fonts.py` 說明文件

- **原始碼路徑**：`factory/fonts.py`
- **所屬層級**：Layer 1 開源字型自動配置與 M2EX FreeType 字型表產生器（`factory setup-fonts`）
- **外部依賴**：無（標準庫 `urllib.request`, `pathlib`）

## 1. 設計原理
為了讓公開引擎倉庫（Layer 1）維持極輕量且無龐大二進位字型檔，本模組將 **SIL OFL 1.1 開源字型清單** 宣告於 `FONTS_MANIFEST`，由使用者執行 `factory setup-fonts`（或於網頁設定頁一鍵點擊）自動下載快取至本機 `asset-vault/fonts/`：
- `NotoSerifTC-Regular.ttf`（繁中標題／襯線）
- `NotoSansTC-Regular.ttf`（繁中內文／無襯線）
- `NotoSerifJP-Regular.ttf`（日文標題／襯線）
- `NotoSansJP-Regular.ttf`（日文內文／無襯線）

當 `factory build` 編譯 `zh-TW` 或 `ja` 專案時，若字型已快取，會自動複製到 `<mod>/data/fonts/` 並產生符合 **M2EX 原生 FreeType 引擎** 規範的 7 行 `data/descr_font_db.txt`（`FT_FONT <rel_ttf_path> <size>`）。

## 2. 公開函式 API
| 函式 | 說明 |
| :--- | :--- |
| `fonts_dir(config)` | 取得並確保 `asset-vault/fonts/` 目錄存在 |
| `list_fonts_status(config)` | 回報 4 套字型的安裝狀態、授權與檔案大小（MB），供 GUI 設定頁顯示 |
| `setup_fonts(config, *, only_ids=None, force=False)` | 從 Google Fonts 官方 GitHub 原子下載字型（透過 `.ttf.tmp` 避免半截檔），並檢查最小位元組防呆 |
| `generate_m2ex_font_db(ui_lang, *, serif_rel, sans_rel)` | 產生 7 槽位 M2EX `FT_FONT` 版 `descr_font_db.txt` 文字內容 |
| `install_locale_fonts_to_mod(config, mod_out_dir, ui_lang)` | 於 `build_project` 中自動將對應語系字型與 `descr_font_db.txt` 部署進目標 Mod |
