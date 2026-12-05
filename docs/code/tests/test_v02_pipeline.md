# `tests/test_v02_pipeline.py` 說明文件

- **原始碼路徑**：`tests/test_v02_pipeline.py`
- **測試版本範圍**：v0.2 管線（`archive`, Patch 血統鏈, `init`, `build`, `validate`）

## 測試案例涵蓋
1. **`test_archive_patch_lineage_init_build_validate`**：
   - 將合成 Mod 打包進帶外層包裝目錄（`wrapper/MyMod/data/...`）的 `.zip` 檔，驗證 `ingest_mod` 透過 `archive.py` 自動靜態解壓並對齊至正確 Mod 根目錄；
   - 建立 v1.1 補丁資料夾並以 `patch_of="TestMod@1.0"` 支解，驗證新索引繼承母版全部檔案且記錄 `patch_overwritten` / `patch_added`；
   - 呼叫 `init_project` 建立專案、寫入覆蓋圖層檔案與合法 Squirrel 腳本，執行 `build_project` 增量組裝；
   - 執行 `validate_mod_dir` 確認無錯誤通過，並驗證雜檔清除與建置狀態檔 `.factory_build_state.json` 正確寫出。
