# `factory/gc.py` 說明文件

- **原始碼路徑**：`factory/gc.py`
- **所屬層級**：Layer 1 Mod 索引移除與 CAS 孤兒垃圾回收（`factory remove-mod` / `factory gc`）
- **相依模組**：`config.FactoryConfig`

## 1. 設計原理
為了防止長期消化新 Mod 導致 `asset-vault` 與 `m2ex-data-vault` 無限膨脹，本模組提供安全可控的空間回收機制：
1. **專案引用保護（`find_projects_using_base`）**：若要移除的 Mod 索引仍被任何私人專案設為 `base_index`，預設拒絕刪除（拋出 `ValueError`，網頁回傳 HTTP 409），避免破壞進行中的魔改專案；除非明確傳入 `--force`。
2. **跨 Mod 共享零誤刪（`collect_live_cas_references`）**：刪除物件前先彙整所有剩餘索引的 `(vault, sha256)` 聯集，僅清理「完全無任何索引參考」的孤兒物件，絕不影響其他 Mod 的共享模型或貼圖。
3. **Windows 唯讀屬性安全處理**：刪除前先呼叫 `os.chmod(obj, stat.S_IWRITE)` 清除從舊 Mod 繼承的唯讀屬性，避免 Windows `WinError 5` 中斷清理，並自動清理空的分片子資料夾（保留 `.gitkeep`）。
4. **預設安全 Dry-Run**：CLI 與程式介面預設 `dry_run=True`，先精確計算將釋放多少物件與 MB，確認 `--commit` 後才實際刪檔。

## 2. 資料結構與公開函式
- `GcReport`：`mode`, `live_data_objects`, `live_media_objects`, `orphan_data_objects`, `orphan_data_bytes`, `orphan_media_objects`, `orphan_media_bytes`, `total_reclaimed_bytes`。
- `RemoveModReport`：`mod_id`, `mode`, `index_removed`, `catalog_units_removed`, `blocking_projects`, `child_indexes`, `gc_report`。
- `gc_orphaned_objects(config, *, dry_run=True, exclude_mod_id=None) -> GcReport`
- `remove_mod_index(mod_id, config, *, dry_run=True, force=False, run_gc=True) -> RemoveModReport`
