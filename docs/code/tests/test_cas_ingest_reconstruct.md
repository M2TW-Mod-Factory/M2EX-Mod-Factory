# `tests/test_cas_ingest_reconstruct.py` 說明文件

- **原始碼路徑**：`tests/test_cas_ingest_reconstruct.py`
- **測試版本範圍**：v0.1 核心（`config`, `cas`, `ingest`, `reconstruct`, `diff`）

## 測試案例涵蓋
1. **`test_factory_config_save_and_load`**：驗證 `FactoryConfig.save_local()` 與 `FactoryConfig.from_file()` 正確保留所有倉儲路徑與預設值。
2. **`test_ingest_purge_reconstruct_and_diff`**：
   - 建立含有效 `EDU`、`modeldb`、2048px DDS `.texture`、法線貼圖與 `map.rwm` 垃圾檔的合成 Mod；
   - 驗證 Dry-Run 零寫入、正確忽略 `map.rwm` 並將兵種評為 Grade A；
   - 驗證 `commit=True, purge=True` 在 100% CAS 校驗後安全刪除來源資料夾；
   - 驗證 `reconstruct_mod(..., verify=True)` 逐位元還原 100% 檔案且二次增量還原全部跳過；
   - 驗證修改檔案支解為 v2 後，`diff_mod_indexes` 精確回報新增、刪除與修改檔。
