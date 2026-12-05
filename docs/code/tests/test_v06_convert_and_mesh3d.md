# `tests/test_v06_convert_and_mesh3d.py` 說明文件

- **原始碼路徑**：`tests/test_v06_convert_and_mesh3d.py`
- **測試版本範圍**：v0.6 老 Mod 轉 M2EX 轉換器、統一 `reconstruct raw|m2ex`、安全索引移除/GC 與 `.mesh` SoA 3D 幾何解碼

## 測試案例涵蓋（共 3 項）
1. **`test_extract_mesh_geometry_bytes_positions_uvs_normals`**：建構含 Submesh 索引與檔尾 SoA `UV(2f) + Weights(2f) + Positions(3f)` 的小網格合成 `.mesh`（`vcount=8`），驗證 `extract_mesh_geometry_bytes` 正確還原全部頂點、UV、平滑法線、群組與包圍球。
2. **`test_convert_messy_legacy_mod_to_m2ex`**：
   - 建立含多層套娃目錄、`map.rwm`、`d3d9.dll`、`youneuoy_Data/plugins/lua/eop_campaign.lua`、UTF-8 `export_units.txt`、舊 `oldmod.cfg`（含 `disable_file_cache` 與 `level = * info`）與缺少 `events.dat` 的混亂老 Mod，驗證 `convert_mod_to_m2ex` 全數自動修復、隔離、產出雙啟動 `.bat` 與 `M2EX_MIGRATION_REPORT.md` 且靜態驗證通過；
   - 接著將同份混亂 Mod 消化入 CAS，驗證統一 `reconstruct_mod(..., mode="raw")` 保留原始 `d3d9.dll`、而 `reconstruct_mod(..., mode="m2ex")` 原地完成隔離與 UTF-16LE / `.bat` 標準化。
3. **`test_remove_mod_index_project_guard_and_gc`**：
   - 建立共享 1 個檔案且各自擁有 1 個獨有檔案的 `ModA@1.0` 與 `ModB@1.0`（並將 `ModB` 獨有檔設為 Windows 唯讀屬性）；
   - 驗證被私人專案引用的 `ModB@1.0` 在非 `--force` 下會被 `remove_mod_index` 拒絕刪除；
   - 驗證 `dry_run=True` 精確計算 1 個孤兒物件而不刪檔、`dry_run=False, force=True` 成功解除唯讀並清理 `ModB` 孤兒，同時完整保留 `ModA` 的共享與獨有物件，且二次 GC 歸零。
