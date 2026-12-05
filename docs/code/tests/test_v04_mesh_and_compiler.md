# `tests/test_v04_mesh_and_compiler.py` 說明文件

- **原始碼路徑**：`tests/test_v04_mesh_and_compiler.py`
- **測試版本範圍**：v0.4 `.mesh` 二進位解析、`i18n` UTF-16LE、開源字型 DB 與 `units_spec.json` 兵種編譯器

## 測試案例涵蓋
1. **`test_mesh_parser_and_grading`**：以 `_make_synthetic_mesh(4200)` 建構合法 Boost 二進位 `.mesh`，驗證 `parse_mesh_bytes` 精確讀出 `4200` 單兵三角面，並驗證 `grade_mesh_detail` 的 S/A/B/C 四段門檻。
2. **`test_i18n_native_title_and_utf16_patch`**：驗證 `zh-TW` + `title_mode="native"` 正確保留德文母語標題 `Preußische Musketiere` 並於詳情冠上 `【普魯士藍衣火槍手】`，且檔案以 `0xFF 0xFE` UTF-16LE BOM 寫出。
3. **`test_font_db_generation`**：驗證 `generate_m2ex_font_db` 產出精確 7 行 `FT_FONT` 定義。
4. **`test_end_to_end_units_spec_compiler_shared_and_per_faction`**：
   - 建立基底 Mod 與外部捐贈 Mod（含 `.mesh` 與 `modeldb`）；
   - 建立專案並寫入同時包含 `base_overrides` 與 `per_faction` 模式 `added_units`（配給 `teutonic_order` 與 `france` 兩勢力、不同母語名與不同數值）的 `units_spec.json`；
   - 執行完整 `build_project` 並驗證：產出 2 條獨立 EDU、**僅新增 1 筆 `modeldb`（0 額外 VRAM）**、自動從 CAS 複製 `.mesh`、自動注入 2 條 EDB `recruit_pool`、並產出正確 UTF-16LE `export_units.txt`。
