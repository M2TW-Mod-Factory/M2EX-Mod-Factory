# `factory/reconstruct.py` 說明文件

- **原始碼路徑**：`factory/reconstruct.py`
- **所屬層級**：Layer 1 逐位元可逆還原引擎（`factory reconstruct`）
- **相依模組**：`cas`, `config`

## 1. 設計原理
驗證「所有被支解的 Mod 皆 100% 可逆」的關鍵引擎，同時也是 `factory build` 組裝基底層的基礎：
1. **預檢完備性**：複製前先檢查索引中所有 `data` 與 `media` SHA-256 物件是否皆存在於本機 CAS；只要缺任何 1 個物件即提前中止並回報 `missing_objects`，不留下半成品目錄。
2. **增量跳過（Incremental Skip）**：若目標路徑已存在且「檔案大小相等 **且** SHA-256 一致」，直接跳過不重複寫入，讓上萬檔的大型 Mod 二次組裝僅需數秒。
3. **多執行緒複製**：透過 `ThreadPoolExecutor(max_workers=workers)` 平行複製，最大化 SSD 吞吐。
4. **選用雜檔清除（`clean_stray=True`）**：掃描目標目錄，刪除任何不在該索引檔案清單中的多餘殘留檔案（以小寫路徑比對確保 Windows 大小寫一致）。

## 2. 兩種重組模式（`raw` vs `m2ex`）
- **`mode="raw"`（預設，原始逐位元重組）**：100% Bit-for-Bit 還原回原 Mod 一模一樣的檔案狀態（驗收可逆性、原版備份）。
- **`mode="m2ex"`（M2EX 標準化重組）**：完成逐位元還原後，直接原地執行 `convert.apply_m2ex_normalization()` 套用 7 步 M2EX 標準化檢查與修補（隔離 32-bit EOP 衝突檔、修 `configuration.cfg`、修正 UTF-16LE、選配 FreeType 字型、產出 `Launch_M2EX.bat` / `Build_Sound_Cache.bat` 與遷移報告）。

## 3. 資料結構與函式 API
- `ReconstructReport`：`mod_id`, `output_dir`, `total_files`, `written_files`, `skipped_unchanged`, `removed_stray_files`, `missing_objects`, `verified_files`, `mode`, `m2ex_report`。
- `load_mod_index(mod_id, config) -> dict`：讀取 `m2ex-data-vault/indexes/<mod_id>.json`。
- `reconstruct_mod(mod_id, output_dir, config, *, clean_stray=False, verify=False, workers=8, mode="raw", ui_lang=None) -> ReconstructReport`。
