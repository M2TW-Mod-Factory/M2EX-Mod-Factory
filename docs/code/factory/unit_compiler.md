# `factory/unit_compiler.py` 說明文件

- **原始碼路徑**：`factory/unit_compiler.py`
- **所屬層級**：Layer 1 `units_spec.json` 宣告式兵種編譯器
- **相依模組**：`cas`, `config`, `i18n`, `reconstruct`, `parsers.edu`, `parsers.modeldb`

## 1. 設計原理
將 GUI Unit Studio 與 AI Agent 共用的宣告式 JSON（`layers/*/units_spec.json`）編譯為合法、零缺檔、低顯存開銷的 M2EX 遊戲檔案：
1. **基底既有兵種微調（`base_overrides`）**：在基底 `export_descr_unit.txt` 原位修改指定兵種的 `stat_pri`、`stat_sec`、`stat_pri_armour`、`stat_mental`、`stat_cost`、`soldier` 人數、`mount`、`ownership` 與 `armour_ug_models`，不破壞該兵種原本未更動的任何屬性與註解。
2. **追加新兵種（`added_units`）**：
   - **`shared` 模式**：產出 **1 條** EDU，將所有勾選勢力寫入 `ownership`。
   - **`per_faction` 模式**：為每個勾選勢力複製獨立 EDU（可各自不同母語名、繁中/英/日詳情與不同數值），但**共用同一個 3D `battle_models.modeldb` 模型鍵，額外 VRAM 為 0**。
3. **跨 Mod 資產自動提取**：透過 `_get_source_mod()` 讀取來源 Mod 的 CAS 索引，自動把該兵種引用的 `.mesh`、`.texture`、法線圖、`.spr`、`#<dict>.tga` 與 `<dict>_info.tga` 複製進目標 Mod，並將缺漏的模型區塊追加進 `battle_models.modeldb`（同時自動遞增檔案頂部的 Boost 模型計數器！）。
4. **兵營招募注入（`export_descr_buildings.txt`）**：若指定 `recruit` 欄位，自動於對應 `building <chain>` 的 `capability {` 區塊注入 `recruit_pool`。
5. **UTF-16LE 多語系生成**：呼叫 `i18n.resolve_unit_strings()` 與 `patch_m2tw_text_file()` 寫入 `data/text/export_units.txt`。

## 2. 資料結構與核心函式
- `UnitCompileReport`：`specs_processed`, `base_overrides_applied`, `added_edu_entries`, `modeldb_entries_added`, `assets_copied`, `edb_pools_added`, `text_keys_written`, `warnings`。
- `_replace_csv_fields(line, updates)`：針對 EDU 逗號分隔欄位（如 `stat_pri`）精準替換指定欄位索引，保留行尾 `;` 註解。
- `_apply_edu_overrides(raw_block, ...)`：對單一 EDU 區塊套用名稱、字典鍵、歸屬、數值、坐騎（空字串代表下馬移除 `mount` 行）與 `armour_ug_models` 修改。
- `_append_modeldb_entries(mdb_path, new_blocks)`：僅追加基底缺少的模型並自動修正 Boost 頂部整數計數。
- `_inject_edb_recruit_pools(edb_path, entries)`：防重複插入招募池。
- `compile_unit_specs(spec_paths, out_dir, config, *, i18n_cfg=None) -> UnitCompileReport`。

## 3. 維護注意事項
- EDU `type` 欄位強制維持純 ASCII 安全識別名，所有繁體中文／日文／德文變音符號（如 `ß`）一律放進 UTF-16LE `data/text/export_units.txt`，避免 M2TW 引擎讀取 `EDU` 時發生 Latin-1 亂碼或招募池字串不匹配。
