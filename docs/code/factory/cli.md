# `factory/cli.py` 說明文件

- **原始碼路徑**：`factory/cli.py`
- **所屬層級**：Layer 1 統一命令列介面（`factory` / `python -m factory`）
- **外部依賴**：無（標準庫 `argparse`, `json`, `sys`）

## 1. 設計原理
CLI 是整套工廠的**單一事實入口**：所有功能皆提供人類可讀輸出與 `--json` 機器可讀格式（方便 AI Agent、自動化腳本或前端工具整合），並且對 `gui` 模組採**延遲匯入（Lazy Import）**，確保在未安裝 FastAPI / pywebview 的純 Python 環境中所有 CLI 指令依然能正常執行。

## 2. 完整子指令表（17 大指令群組）
| 指令 | 對應處理函式 / 模組 | 功能摘要 |
| :--- | :--- | :--- |
| `factory config show \| set <k> <v>` | `_cmd_config` / `config.py` | 檢視或寫入 `factory.config.local.json` 路徑設定 |
| `factory ingest <src> --name --ver [...]` | `_cmd_ingest` / `ingest.py` | 支解資料夾、壓縮包、`.pack` 或 Patch 進 CAS（預設 Dry-Run，加 `--commit` 寫入） |
| `factory reconstruct <mod_id> --out <dir> [--mode raw\|m2ex]` | `_cmd_reconstruct` / `reconstruct.py` | 從可逆索引還原 Mod：`raw` 逐位元原樣；`m2ex` 還原後原地套用 7 步 M2EX 標準化 |
| `factory convert-m2ex <src> --name <mod> [--lang]` | `convert.py` | 將外部未入庫的老 Mod 資料夾、壓縮包或索引一鍵轉換成 M2EX x64 可玩版本 |
| `factory remove-mod <mod_id> [--commit] [--force] [--no-gc]` | `gc.py` | 安全移除不要的 Mod 索引與目錄條目（具專案引用保護）並自動回收孤兒 CAS |
| `factory gc [--commit]` | `gc.py` | 掃描並刪除跨所有剩餘索引均無參考的孤兒 CAS 物件（預設安全 Dry-Run） |
| `factory init <dir> --base <mod_id>` | `_cmd_init` / `project.py` | 建立私人 Mod 專案腳手架與預設 Profile / 圖層 |
| `factory build <dir> [--profile dev]` | `_cmd_build` / `project.py` | 分層增量組裝、編譯 `units_spec.json` 與安裝字型 |
| `factory validate <mod_dir>` | `_cmd_validate` / `validate.py` | 執行啟動前 6 大靜態防呆校驗 |
| `factory diff <mod_a> <mod_b>` | `_cmd_diff` / `diff.py` | 比對兩版 Mod 索引差異 |
| `factory list` | `_cmd_list_indexes` | 列出 `m2ex-data-vault/indexes/` 所有已索引版本 |
| `factory doctor [--fix] [--strict]` | `_cmd_doctor` / `doctor.py` | 執行 9 項環境與依賴體檢 |
| `factory catalog enrich` | `catalog.py` | 從 CAS 補全兵種數值、圖卡與雙維度 `Mesh×Skin` 評分 |
| `factory setup-fonts [--force]` | `fonts.py` | 下載 SIL OFL 1.1 Noto TC/JP 字型至 `asset-vault/fonts/` |
| `factory fetch-url <url> --name --ver` | `fetch_url.py` | 下載直連 Mod 壓縮包並選用自動支解入庫 |
| `factory pack [--dry-run] [--volume-mb] [--include-m2ex]` | `backup.py` | 增量分卷打包非官方素材庫至 `cloud_backups/` |
| `factory reskin extract\|pack\|make-ug\|make-card` | `reskin.py` | `.texture`↔`.png`、`ug0/ug1/ug2` 升甲換皮與 32-bit RGBA TGA 圖卡製作 |
| `factory gui [--browser] [--web] [--host] [--port]` | `gui/app.py` | 啟動 Windows 視窗、本機瀏覽器或區網／Linux 網頁伺服器 |

## 3. 全域旗標
- `--config <path>`：覆寫設定檔位置
- `--json`：強制以 UTF-8 美化 JSON 輸出至 `stdout`
