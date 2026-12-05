# M2EX Modding Technical Rules

本規則檔記錄 Medieval II: Total War（M2EX 64-bit 引擎）不可踩雷的技術格式規範。

## 1. 檔案編碼規範
- **`data/text/*.txt`（本地化文字檔）**：必須輸出為 **UTF-16LE with BOM (`utf-16`)**，換行使用 CRLF（`\r\n`），每個鍵值格式為 `{KEY}\tValue`。寫成 UTF-8 會導致遊戲內文字亂碼或讀不到字串。
- **`data/*.txt`（規則檔如 `EDU`/`EDB`/`descr_strat`/`descr_sm_factions`）**：使用 ASCII / Windows-1252 / UTF-8 without BOM（禁止加入 UTF-8 BOM）。
- **`script/modules/*.nut`（M2EX Squirrel 腳本）**：使用 UTF-8 without BOM。

## 2. `battle_models.modeldb` 嚴格計數規則
- `battle_models.modeldb` 是帶顯式字串長度前綴與區塊元素計數的敏感格式（例如 `12 knight_heavy`、`3` 個子陣營貼圖條目）。
- **嚴禁手動用純文字搜尋取代硬插兵種**；必須使用 `factory/parsers/modeldb.py` 解析為結構化 AST，增刪條目後由程式重新計算所有字串長度前綴與計數並驗證回合一致性（Round-trip safe）。

## 3. M2EX 配置與日誌行為
- 主日誌檔案路徑在 M2EX 中硬編碼於遊戲根目錄的 `system.log.txt`（`configuration.cfg` 內的 `log.to` 會被忽略）。
- 開發與遊玩建議配置：
  ```ini
  [log]
  level = * warning
  level = sound info
  ```
  切勿在大量散裝音效未打包時使用 `level = * info` 或 `trace`，否則會產生數萬行刷屏日誌拖慢啟動。
- **重建音效緩存**：M2EX 預設不自動覆寫 `events.dat` / `events.idx`。當新增或修改音效定義時，需透過命令列帶參數 `--debug.snd_save_events=1`（必須有 `=1`）啟動一次產生緩存，完成後恢復一般啟動。
- `io.disable_file_cache` 在 M2EX 中為無效選項，請勿寫入。

## 4. M2EX Squirrel (`script/modules/*.nut`) 規範
- M2EX 會自動載入 `script/modules/` 下的所有 `.nut` 模組。
- 所有動態轉國（改名 `displayName`、改教 `religionId`、換旗 `setBannerFrom`、換色 `setColour`/`setSecondaryColour`）皆受支援；凡會寫入存檔的狀態務必記錄清楚並提供冪等檢查（重讀存檔不重複觸發）。
- 教皇選舉/十字軍核心綁定 `catholic`，聖戰綁定 `islam`；自訂新宗教（如 `lutheran`/`calvinist`/`hussite`）的互動機制應以 Squirrel 模組＋原生 UI 按鈕（`UiElement`）實作。

## 5. 美術與硬體資源紅線（RTX 2060 6GB VRAM 基線）
- 新導入的兵種主貼圖建議 ≥ `512×512`（優先 `1024×1024`），並檢查法線貼圖與 `descr_skeleton.txt` 骨骼相容性。
- 宗教圖示 `ui/pips/pip_<religion>.tga`、事件配圖 `ui/<culture>/eventpics/*.tga`、兵種卡 `ui/units/<faction>/*.tga` 均須為未壓縮或 RLE 32-bit TGA（含正確 Alpha 通道）並匹配目標解析度。
- 戰略地圖 `map_heights` / `map_ground_types` / `map_climates` 尺寸必須嚴格等於 `(map_regions 寬 * 2 + 1) × (map_regions 高 * 2 + 1)`。
