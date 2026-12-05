# `gui/api.py` 說明文件

- **原始碼路徑**：`gui/api.py`
- **所屬層級**：Layer 1 FastAPI 本機／區網後端服務（v0.6）
- **外部依賴**：`fastapi`, `pydantic`, `Pillow`（影像轉檔）
- **相依模組**：`factory.backup`, `cas`, `catalog`, `config`, `convert`, `doctor`, `fetch_url`, `fonts`, `gc`, `ingest`, `project`, `reconstruct`, `reskin`, `validate`, `parsers.mesh`

## 1. 設計原理
以無狀態（Stateless）REST API 包裝整個 `factory/` 核心引擎，所有重型影像轉換（TGA 兵種卡轉 PNG、2048px `.texture` 解碼與即時 `ug0/ug1/ug2` 染色預覽）皆透過 `functools.lru_cache`（分別快取 512 與 128 張）搭配 HTTP `Cache-Control` 標頭加速，讓平板瀏覽器滑動上千個兵種卡依然流暢。

> **DXT5 反光 Alpha 處理**：`/api/texture/{sha256}.png` 在輸出預覽 PNG 時會強制以不透明 **RGB** 編碼，防止 M2TW 漫反射貼圖將金屬反光強度存於 Alpha 通道而導致 3D 預覽呈現透明或黑塊。

## 2. 完整 REST API 端點清單
| 分類 | Method & Path | 功能說明 |
| :--- | :--- | :--- |
| 前端入口 | `GET /` | 回傳 `gui/static/index.html` 響應式單頁介面（含純 WebGL 3D 檢視器） |
| 系統與設定 | `GET /api/doctor` | 執行 9 項環境體檢（支援 `?fix=true`） |
| | `GET /api/status` | 彙整設定、索引清單、雙維度兵種統計、字型狀態與專案列表 |
| | `PUT /api/config` | 寫入 `factory.config.local.json` |
| | `POST /api/fonts/setup` | 下載開源 Noto TC/JP 字型至 `asset-vault/fonts/` |
| 圖鑑與基底 | `GET /api/base/{mod_id}/meta` | 讀取基底全部勢力（含譯名）與坐騎清單 |
| | `GET /api/catalog/units` | 支援搜尋、`mesh_grade`、`skin_grade`、`reskin_only`、來源 Mod、分類、排序與分頁 |
| | `POST /api/catalog/enrich` | 從 CAS 重算並補全兵種目錄 |
| | `GET /api/card/{sha256}.png` | 即時將 CAS 內 `.tga` 兵種卡轉為 PNG |
| 3D 與換皮工坊 | `GET /api/unit/{unit_id}/textures` | 查詢兵種在 CAS 中的主體漫反射、武器配件（`AttachmentSets`）與法線 `.texture` 清單 |
| | `GET /api/unit/{unit_id}/mesh3d` | 即時解碼兵種 LOD0 `.mesh` 輸出 3D WebGL 幾何（頂點、UV、法線、部位變體、`default_texture_sha256` 與 **`att_texture_sha256` 雙貼圖槽**） |
| | `GET /api/texture/{sha256}.png` | 即時解碼 `.texture`（轉不透明 RGB 避開 DXT5 反光 Alpha）並依 `?tier=orig\|ug0\|ug1\|ug2&tint=...&strength=...` 預覽 512px PNG |
| | `POST /api/reskin/generate-ug` | 一鍵輸出 `ug0/ug1/ug2` `.texture`（保留完整 RGBA）至專案圖層 |
| 重組與轉換 | `POST /api/reconstruct` | 從已入庫 CAS 索引重組 Mod（支援 `mode="raw"` 逐位元原樣或 `mode="m2ex"` 7 步標準化） |
| | `POST /api/convert-m2ex` | 一鍵將外部老 Mod 資料夾、壓縮包或 CAS 索引轉換成 M2EX x64 版本並回傳驗證報告 |
| 專案與圖層 | `POST /api/projects/init` | 建立新專案並初始化 `02_custom_units` 圖層與 `i18n` |
| | `GET/PUT /api/projects/{name}/profile/{prof}` | 讀取／儲存圖層開關、順序與 `zh-TW/en/ja` 語系 |
| | `POST /api/projects/{name}/layers` | 建立新圖層資料夾並註冊進 Profile |
| | `GET /api/projects/{name}/base-units` | 分頁查詢目前專案基底的所有既有兵種供微調 |
| | `GET/PUT /api/projects/{name}/units-spec` | 讀取／儲存 `units_spec.json`（`base_overrides` + `added_units`） |
| | `POST /api/projects/{name}/build` | 執行增量建置並連帶跑 `validate` 紅綠燈報告 |
| 啟動與日誌 | `POST /api/launch` | 以 `subprocess.Popen` 啟動 `M2EX.exe @...`（選用重建音效快取） |
| | `GET /api/logs/tail` | 讀取 `system.log.txt` 最後 N 行 |
| Inbox 與抓檔 | `GET /api/inbox` | 列出待消化檔案與遠端抓檔任務清單 |
| | `POST /api/inbox/ingest` | 執行 Dry-Run / Commit / Purge 支解 |
| | `POST /api/inbox/fetch-url` | 啟動背景遠端網址抓檔＋自動消化任務 |
| | `GET /api/inbox/jobs` / `/{job_id}` | 輪詢下載百分比與入庫狀態 |
| 雲端備份 | `GET /api/backup/status` | 檢視增量待備份統計與歷史批次 |
| | `POST /api/backup/pack` | 執行 7z 分卷增量打包（可選含 `M2EX.exe`） |
| 空間清理 | `GET /api/vault/gc` / `POST /api/vault/gc` | 預覽／執行 CAS 孤兒物件垃圾回收 |
| | `DELETE /api/indexes/{mod_id}` | 移除不要的 Mod 索引與目錄條目（支援 `?dry_run=true&gc=true&force=false`） |

## 3. 維護注意事項
- `create_app(config_path=None)` 為工廠函式，方便單元測試注入暫存設定檔而不影響真實 `D:\M2TW_Dev` 環境。
