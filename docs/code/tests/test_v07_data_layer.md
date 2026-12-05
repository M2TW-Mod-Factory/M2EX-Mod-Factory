# `tests/test_v07_data_layer.py` 說明文件

- **原始碼路徑**：`tests/test_v07_data_layer.py`
- **測試版本範圍**：v0.7 資料層（規範化 ID、Schema 閘、索引遷移、SQLite 重建、合成快取、端到端實驗）

## 測試案例（共 5 項）
1. **`test_canonical_json_is_order_and_format_independent`**：鍵順序、`1.0` 與 `1`、NFC/NFD 字串得相同雜湊；`exclude_keys` 生效；`NaN` 被拒絕。
2. **`test_schema_validator_subset`**：`core/unit.schema.json` 通過合法文件，並以 `pattern`、`required` 規則拒絕非法引擎名／動作名／缺欄位。
3. **`test_index_migration_preflight_and_rebuild`**：模擬 v1 索引 → Dry-Run 不改檔 → `--commit` 升級（`files` 不變、通過 `index.schema.json`、可重複執行）→ `preflight_cas` 通過 → `rebuild_db` 計數正確、唯讀連線拒絕寫入 → 刪除物件後 `preflight` 能偵測。
4. **`test_compose_cache_runs_composer_once_per_joint_key`**：相同聯名鍵只合成一次；前景 Hash 改變則重新合成。
5. **`test_e2e_three_units_experiment`**：執行 [`experiments/e2e_three_units.py`](../../experiments/e2e_three_units.md)，要求全部檢查通過（≥ 25 項）。
