# `factory/convert.py` 說明文件

- **原始碼路徑**：`factory/convert.py`
- **所屬層級**：Layer 1 老 Mod 一鍵轉 M2EX x64 轉換器（`factory convert-m2ex`）
- **相依模組**：`archive`, `cas`, `config`, `fonts`, `i18n`, `reconstruct`, `validate`

## 1. 設計原理
在「檢查後重組」的過程中強制套用 7 項標準化 M2EX 相容轉換（詳見 [11_m2ex_converter_and_webgl3d_spec.md](../../11_m2ex_converter_and_webgl3d_spec.md)），支援三種來源：鬆散資料夾、`.zip/.7z/.rar/.exe` 壓縮檔，以及已索引之 CAS `mod_id`。

## 2. 常數與資料結構
- `INCOMPATIBLE_32BIT_NAMES`：`d3d9.dll`, `m2tweoplibrary.dll`, `m2tweop gui.exe`, `m2tweoplauncher.exe`, `kingdoms.exe`, `medieval2.exe`, `youneuoy_data`, `eopdata`（隔離至 `_legacy_backup/`，絕不粗暴刪除）。
- `ConvertReport`：`source`, `mod_name`, `output_dir`, `files_copied`, `junk_skipped`, `quarantined_32bit`, `eop_lua_scripts`, `cfg_actions`, `text_files_fixed`, `fonts_installed`, `generated_scripts`, `needs_sound_cache`, `validation`, `report_path`。

## 3. 主要函式 API
| 函式 | 說明 |
| :--- | :--- |
| `_patch_or_create_cfg(out_dir, mod_name)` | 承接既有舊 `.cfg` 或新建標準 `configuration.cfg`，修正 `mod =`、註解 `disable_file_cache`、降級 `level = * info/trace` |
| `_fix_text_encodings(out_dir)` | 將所有非 UTF-16LE BOM 的 `data/text/*.txt` 轉為標準 `0xFF 0xFE` + CRLF |
| `_generate_launch_bats(out_dir, mod_name, needs_sound_cache)` | 產出 `Launch_M2EX.bat` 與選用 `Build_Sound_Cache.bat` |
| `apply_m2ex_normalization(out_dir, mod_name, config, *, source_label="", ui_lang=None, fix_text_encoding=True)` | 原地對任何已重組或已解壓的 Mod 目錄執行 7 步 M2EX 標準化修補（由 `reconstruct --mode m2ex` 與 `convert-m2ex` 共用） |
| `convert_mod_to_m2ex(source, mod_name, config, *, output_dir=None, ui_lang=None, fix_text_encoding=True)` | 針對外部尚未入庫的資料夾／壓縮包（或 CAS 索引）一鍵解包對齊並呼叫 `apply_m2ex_normalization()` |
