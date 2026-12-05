# `factory/project.py` 說明文件

- **原始碼路徑**：`factory/project.py`
- **所屬層級**：Layer 1 私人專案腳手架與分層組裝管線（`factory init` / `factory build`）
- **相依模組**：`cas`, `config`, `fonts`, `reconstruct`, `unit_compiler`

## 1. 設計原理（Photoshop 圖層式增量建置）
本模組實現 Layer 4（私人專案倉）到實際可玩 Mod 目錄的編譯組裝，**完全不使用脆弱的 NTFS Symlink/Hardlink**，改採純 Python 大小＋SHA-256 增量複製：
1. **Step 1（基底層）**：呼叫 `reconstruct_mod()` 將 `base_index` 增量還原至目標 `output_dir`。
2. **Step 2（有序疊加圖層）**：依 `profiles/<profile>.json` 中 `layers` 的順序走訪所有 `enabled: true` 圖層；一般檔案以增量複製覆蓋基底，遇到 **`units_spec.json`** 則收集起來不直接原樣複製。
3. **Step 2.5（宣告式兵種編譯）**：呼叫 `unit_compiler.compile_unit_specs()` 將所有啟用圖層中的 `units_spec.json` 編譯寫入目標 Mod 的 `EDU`、`EDB`、`battle_models.modeldb`、CAS 3D/貼圖資產與 UTF-16LE `export_units.txt`。
4. **Step 2.6（多語系開源字型安裝）**：若 `i18n.ui_lang` 為 `zh-TW` 或 `ja` 且 `asset-vault/fonts/` 已快取 Noto 字型，自動呼叫 `install_locale_fonts_to_mod()` 複製字型並產出 `data/descr_font_db.txt`。
5. **Step 3（雜檔清理與建置紀錄）**：視 `clean_stray` 清除多餘檔案，最後寫出 `.factory_build_state.json` 記錄本次建置時間、套用圖層、語系與編譯統計。

## 2. 資料結構與公開函式
- `BuildReport`：`project_dir`, `profile_name`, `base_index`, `output_dir`, `base_written`, `base_skipped`, `layers_applied`, `layer_files_written`, `layer_files_skipped`, `removed_stray_files`, `unit_compile`, `fonts_installed`。
- `init_project(project_dir, base_mod_id, config, *, profile_name="dev", git_init=True)`：
  - 驗證 `base_mod_id` 索引存在；
  - 建立 `docs/`, `profiles/`, `layers/01_core_tuning/`, `project.json`, `profiles/<profile>.json`（預載 `i18n` 預設繁中＋母語標題）、`.gitignore`, `README.md`；
  - 選用執行 `git init -b main`。
- `build_project(project_dir, profile_name, config, *, output_override=None, workers=None) -> BuildReport`。

## 3. 維護注意事項
- 當專案啟用 `units_spec.json` 時，因編譯器會動態從他 Mod CAS 寫入新 `.mesh`/`.texture`/`.tga`，`Step 3` 會自動跳過僅比對 `base_index` 的 `clean_stray`，避免誤刪剛編譯進去的自訂兵種資產。
