# `factory/validate.py` 說明文件

- **原始碼路徑**：`factory/validate.py`
- **所屬層級**：Layer 1 啟動前靜態防呆校驗器（`factory validate`）
- **相依模組**：`config`, `parsers.edu`, `parsers.modeldb`, `parsers.packfile`

## 1. 設計原理
在開啟 `M2EX.exe` 前先用數百毫秒完成 6 大高頻 CTD（閃退）靜態檢查，省去進遊戲反覆試錯的時間。同時透過 `_load_official_fallback_paths()` 載入所有官方 `.pack` 索引（或即時掃描 `game_root/packs/*.pack` 標頭），確保引用原版內建圖示／模型的 Mod 不會被誤報缺檔。

## 2. 六大檢查項目
1. **`configuration.cfg` 檢查**：警告 M2EX 不支援的 `disable_file_cache` 選項，及會大幅拖慢啟動的 `level = * info/trace`。
2. **音效快取檢查**：偵測 `data/sounds/` 存在但缺少 `events.dat` 時，提示以 `--debug.snd_save_events=1` 預建快取（解決開機卡頓）。
3. **宗教圖示檢查**：解析 `data/descr_religions.txt` 內全部 `pip_path`，確認檔案存在於 Mod 或官方回退包中（缺失則報 `error`）。
4. **`EDU` ↔ `modeldb` & `descr_sm_factions` 交叉驗證**：
   - 兵種引用的 `armour_models` 不存在於 `battle_models.modeldb` → `error`；
   - `ownership` 出現未知勢力／文化名 → `warning`。
5. **`data/text/*.txt` UTF-16LE BOM 檢查**：非 `0xFF 0xFE` 開頭者發出亂碼警告。
6. **M2EX Squirrel 腳本檢查（`script/modules/*.nut`）**：
   - 含 UTF-8 BOM (`0xEF 0xBB 0xBF`) → `error`；
   - **剝離 `//` 單行註解、`/* */` 區塊註解與單雙引號字串後**檢查 `{` 與 `}` 數量是否平衡，避免註解內括號造成誤報。

## 3. 資料結構與公開函式
- `ValidationIssue(severity, category, message)`
- `ValidateReport(mod_dir, errors, warnings, official_fallback_entries, ok)`（`ok` 為 `len(errors) == 0`）
- `validate_mod_dir(mod_dir, config) -> ValidateReport`
