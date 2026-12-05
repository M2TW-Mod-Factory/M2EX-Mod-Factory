# Python 程式碼逐檔技術文件總索引（`docs/code/`）

本目錄為 `M2EX-Mod-Factory` 公開倉庫內 **全部 37 個 `.py` 檔案** 提供一對一的詳細設計原理、資料結構、函式介面與維護指南（21 核心引擎 + 6 解析器 + 3 GUI + 7 測試檔 = 37 檔）。

---

## 1. 核心引擎（`factory/` — 21 檔）

| 原始碼檔案 | 對應技術文件 | 一句話職責 |
| :--- | :--- | :--- |
| `factory/__init__.py` | [factory/__init__.md](factory/__init__.md) | 套件初始化與版本號（`__version__`）宣告 |
| `factory/__main__.py` | [factory/__main__.md](factory/__main__.md) | `python -m factory` 執行入口點 |
| `factory/config.py` | [factory/config.md](factory/config.md) | 跨倉路徑解析、優先序載入與本機設定檔讀寫 |
| `factory/convert.py` | [factory/convert.md](factory/convert.md) | 老 Mod / 亂目錄壓縮包 / CAS 索引一鍵重組轉換成 M2EX x64 版本 |
| `factory/cas.py` | [factory/cas.md](factory/cas.md) | SHA-256 串流雜湊、雙倉分流與原子性物件讀寫校驗 |
| `factory/archive.py` | [factory/archive.md](factory/archive.md) | 靜態解壓 `.zip/.7z/.rar/.exe`（不執行安裝檔）與自動 Mod 根目錄對齊 |
| `factory/ingest.py` | [factory/ingest.md](factory/ingest.md) | 可逆 CAS 支解入庫、Patch 血統鏈合併、`.pack` 串流索引與安全清空 |
| `factory/reconstruct.py` | [factory/reconstruct.md](factory/reconstruct.md) | 從可逆索引逐位元增量還原（`raw`）或套用 M2EX 標準化重組（`m2ex`） |
| `factory/diff.py` | [factory/diff.md](factory/diff.md) | 兩個 Mod 索引版本之間的精確檔案級差異比對 |
| `factory/catalog.py` | [factory/catalog.md](factory/catalog.md) | 直接從 CAS 補齊兵種完整數值、原名說明、TGA 圖卡與雙維度 `Mesh×Skin` 重算 |
| `factory/project.py` | [factory/project.md](factory/project.md) | 私人專案腳手架（`init`）與分層增量組裝管線（`build`） |
| `factory/unit_compiler.py` | [factory/unit_compiler.md](factory/unit_compiler.md) | `units_spec.json` 宣告式兵種編譯器（EDU / modeldb / EDB / UTF-16 / CAS 資產） |
| `factory/i18n.py` | [factory/i18n.md](factory/i18n.md) | `zh-TW / en / ja` 多語系字串合成（母語短標題＋詳情冠譯名）與 UTF-16LE BOM 寫入 |
| `factory/fonts.py` | [factory/fonts.md](factory/fonts.md) | 開源 `Noto Serif/Sans TC & JP` 字型自動下載與 M2EX `FT_FONT` 產生器 |
| `factory/gc.py` | [factory/gc.md](factory/gc.md) | 安全移除不要的 Mod 索引（含專案引用保護）與 CAS 孤兒垃圾回收 |
| `factory/reskin.py` | [factory/reskin.md](factory/reskin.md) | `.texture`↔`.png` 轉換、`ug0/ug1/ug2` 升甲換皮、盾徽 UV 貼合與 TGA 兵種卡製作 |
| `factory/validate.py` | [factory/validate.md](factory/validate.md) | 啟動前 6 大靜態防呆校驗（含官方 `.pack` 回退與 Squirrel 大括號檢查） |
| `factory/backup.py` | [factory/backup.md](factory/backup.md) | 排除官方包的增量分卷 7z 雲端備份（`factory pack`）與 `M2EX.exe` 快照 |
| `factory/fetch_url.py` | [factory/fetch_url.md](factory/fetch_url.md) | 遠端直連網址下載與背景自動消化任務（含反人機驗證安全阻斷） |
| `factory/doctor.py` | [factory/doctor.md](factory/doctor.md) | 9 項開發環境與依賴套件開工體檢（`factory doctor [--fix]`） |
| `factory/cli.py` | [factory/cli.md](factory/cli.md) | 完整 CLI 17 大子指令群組解析與 JSON / 人類可讀輸出格式化 |

---

## 2. M2TW 專屬格式解析器（`factory/parsers/` — 6 檔）

| 原始碼檔案 | 對應技術文件 | 一句話職責 |
| :--- | :--- | :--- |
| `factory/parsers/__init__.py` | [factory/parsers/__init__.md](factory/parsers/__init__.md) | 解析器子套件宣告 |
| `factory/parsers/edu.py` | [factory/parsers/edu.md](factory/parsers/edu.md) | `export_descr_unit.txt` 完整攻防、主副武器、坐騎、造價與歸屬解析 |
| `factory/parsers/modeldb.py` | [factory/parsers/modeldb.md](factory/parsers/modeldb.md) | `battle_models.modeldb` Boost 文字檔解析（支援含空格路徑與 Body/AttachmentSet 雙貼圖槽） |
| `factory/parsers/mesh.py` | [factory/parsers/mesh.md](factory/parsers/mesh.md) | `.mesh` Boost 二進位幾何與 SoA 頂點解碼（200 點等距 UV 抽樣與 S/A/B/C 素體評級） |
| `factory/parsers/packfile.py` | [factory/parsers/packfile.md](factory/parsers/packfile.md) | 純 Python `.pack` v3 封裝讀取與 LZO1X-1 串流解壓引擎 |
| `factory/parsers/quality.py` | [factory/parsers/quality.md](factory/parsers/quality.md) | 貼圖尺寸快速讀取與雙維度 `Mesh × Skin` 質檢評分器 |

---

## 3. 桌面與區網網頁介面（`gui/` — 3 檔）

| 原始碼檔案 | 對應技術文件 | 一句話職責 |
| :--- | :--- | :--- |
| `gui/__init__.py` | [gui/__init__.md](gui/__init__.md) | GUI 套件宣告 |
| `gui/api.py` | [gui/api.md](gui/api.md) | FastAPI 本機／區網 REST API（兵種圖鑑、3D 幾何雙貼圖、重組/轉換、換皮、抓檔、GC 與備份） |
| `gui/app.py` | [gui/app.md](gui/app.md) | `pywebview` 原生視窗、本機瀏覽器與無頭區網伺服器（`--web`）啟動器 |

---

## 4. 自動化單元測試套件（`tests/` — 7 檔）

| 原始碼檔案 | 對應技術文件 | 涵蓋驗證範圍 |
| :--- | :--- | :--- |
| `tests/__init__.py` | [tests/__init__.md](tests/__init__.md) | 測試套件宣告 |
| `tests/test_cas_ingest_reconstruct.py` | [tests/test_cas_ingest_reconstruct.md](tests/test_cas_ingest_reconstruct.md) | v0.1 設定檔、CAS 支解、校驗清空、逐位元還原與 Diff 測試 |
| `tests/test_v02_pipeline.py` | [tests/test_v02_pipeline.md](tests/test_v02_pipeline.md) | v0.2 壓縮包靜態解壓、Patch 血統鏈、`init` / `build` / `validate` 端到端測試 |
| `tests/test_v03_doctor_and_gui.py` | [tests/test_v03_doctor_and_gui.md](tests/test_v03_doctor_and_gui.md) | v0.3 `factory doctor --fix`、CAS 目錄補全與 FastAPI 路由 / TGA 轉 PNG 測試 |
| `tests/test_v04_mesh_and_compiler.py` | [tests/test_v04_mesh_and_compiler.md](tests/test_v04_mesh_and_compiler.md) | v0.4 `.mesh` 面數解析、UTF-16LE 多語系、字型 DB 與 `units_spec.json` 編譯器全流程測試 |
| `tests/test_v05_reskin_backup_and_gui.py` | [tests/test_v05_reskin_backup_and_gui.md](tests/test_v05_reskin_backup_and_gui.md) | v0.5 `.texture`↔`.png` 往返、`ug0/ug1/ug2` 換皮、盾徽合成、`modeldb` 複製與 7z 增量備份測試 |
| `tests/test_v06_convert_and_mesh3d.py` | [tests/test_v06_convert_and_mesh3d.md](tests/test_v06_convert_and_mesh3d.md) | v0.6 老 Mod 轉 M2EX、統一 `reconstruct raw\|m2ex`、安全移除/GC 與 `.mesh` SoA 3D 幾何解碼測試 |
