# `factory/ingest.py` 說明文件

- **原始碼路徑**：`factory/ingest.py`
- **所屬層級**：Layer 1 可逆 CAS 支解與入庫引擎（`factory ingest`）
- **相依模組**：`archive`, `cas`, `config`, `reconstruct`, `parsers.edu`, `parsers.modeldb`, `parsers.packfile`, `parsers.quality`

## 1. 設計原理與四種輸入模式
`ingest.py` 是將外部 Mod 轉化為「**可去重、可追朔、可 100% 逐位元還原**」CAS 資產的核心管線，支援 4 種輸入：
1. **鬆散 Mod 資料夾**（如 `mods/ROCSS`、`inbox/1648/`）
2. **壓縮檔與 `.exe` 安裝包**（透過 `archive.extract_archive` 靜態解至暫存區再消化）
3. **官方 `.pack` 目錄（`ingest_packs_dir`）**：支援 `--index-only` 極速僅索引路徑（0.1–1.3 秒完成官方原版回退名單），或串流解壓入庫。
4. **增量補丁鏈（`--patch-of <parent_mod_id>`）**：讀取母版本索引作為底稿，以不區分大小寫路徑覆蓋修改檔、新增檔案，並支援 `--delete` 移除補丁廢棄檔；產出的新版本索引仍保有**獨立完整還原能力**，同時在 `parent_mod_id` 與 `patch_info` 保留血統紀錄。

### 安全防呆機制
- 預設為 **Dry-Run**（除非明確傳入 `commit=True`），絕不更動任何倉庫檔案。
- `--purge`（入庫後刪除原始檔）強制要求 `commit=True`，且必須先通過 `verify_object()` **100% 物件重新雜湊校驗**才允許刪除來源檔。

## 2. 資料結構
- `ScannedFile`：`rel_posix`, `abs_path`, `size`, `vault`, `sha256`
- `IngestReport`：包含 `mod_id`, `mode`, `tier`, `parent_mod_id`, `total_scanned`, `ignored_files`, `data_files`, `media_files`, `total_bytes`, `new_objects`, `dedup_objects`, `dedup_saved_bytes`, `units_total`, `units_grade_a/b/c`, `index_path`, `verified_objects`, `purged_source`, `patch_added/overwritten/deleted`。

## 3. 主要函式 API
| 函式 | 說明 |
| :--- | :--- |
| `_scan_directory(source_dir)` | 遞迴掃描並過濾垃圾檔，依 `classify_vault()` 預分類為 `data` 或 `media` |
| `_hash_files_parallel(files, workers=8)` | 使用 `ThreadPoolExecutor` 多執行緒平行計算全檔 SHA-256 |
| `_extract_unit_catalog(source_dir, mod_id, file_map)` | 解析 `EDU` + `modeldb` + `descr_skeleton.txt`，透過 `evaluate_unit_quality` 產出語意兵種目錄條目與相依雜湊表 |
| `ingest_packs_dir(packs_dir, mod_name, version, config, ...)` | 針對官方 `.pack` 封裝的專屬入口，預設標記 `tier="official_base"`（雲端備份時自動排除） |
| `ingest_mod(source_dir, mod_name, version, config, ...)` | 完整支解流程：解壓/對齊 → 掃描 → 平行雜湊 → 平行原子寫入 CAS → Patch 合併 → 兵種質檢 → 平行回讀校驗 → 寫入 `indexes/<mod_id>.json`、`catalog/units_catalog.json` 與 `catalog/sources_history.json` → 選用安全清空 |

## 4. 維護注意事項
- 對 Steam 既有安裝目錄（如 `E:\...\mods\ROCSS`）執行支解時，永遠不可開啟 `purge=True`。
- 新 Mod 支解完成後，建議搭配 `factory catalog enrich`（GUI 入庫會自動呼叫）補齊 UTF-16 原名說明、TGA 兵種卡與 `.mesh` 3D 素體精細度。
