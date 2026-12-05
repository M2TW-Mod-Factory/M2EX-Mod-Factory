# `tests/test_v03_doctor_and_gui.py` 說明文件

- **原始碼路徑**：`tests/test_v03_doctor_and_gui.py`
- **測試版本範圍**：v0.3 環境體檢（`doctor`）、CAS 目錄補全（`catalog`）與 FastAPI 路由（`gui/api.py`）

## 測試案例涵蓋
1. **`test_doctor_fix_creates_dirs_and_local_config`**：
   - 驗證初始環境缺少 `factory.config.local.json` 與 4 大目錄時，`run_doctor(..., fix=False)` 回報 `warn`；
   - 驗證執行 `run_doctor(..., fix=True)` 後自動建立本機設定檔、4 大目錄與 `asset-vault/fonts/`，且檢查轉為 `pass`。
2. **`test_catalog_enrichment_and_gui_api_routes`**：
   - 於暫存 CAS 建立 `EDU`、`descr_sm_factions.txt`、`descr_mount.txt`、UTF-16 `export_units.txt` 與真實 8×8 `.tga` 兵種卡；
   - 驗證 `enrich_units_catalog_from_cas` 正確補入原名、完整主副武器數值與 TGA 雜湊；
   - 驗證 `list_base_factions_and_mounts` 正確讀出勢力與坐騎（含無 `;;;;;;` 分隔符之容錯解析）；
   - 直接呼叫 FastAPI `/api/status`、`/api/doctor` 與 `/api/card/{sha256}.png`，驗證回傳標準 `b"\x89PNG"` 影像。
