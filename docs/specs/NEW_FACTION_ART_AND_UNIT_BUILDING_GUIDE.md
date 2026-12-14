# M2EX 全新國家美術圖檔盤點與兵種／建築修改指南

> 本文件依據 `M2EX-Mod-Factory` 現行匯出管線（`orchestrator/mod_exporter.py`）、`vanilla@m2tw` 索引與 `teutonic_prussia_exp_b18` 實測產物整理，分為兩部分：
> 1. **全新國家（零重複使用）美術圖檔與模型盤點**
> 2. **現有兵種（Units）與建築（Buildings）修改機制介紹**

---

## 一、全新國家美術圖檔與模型盤點（完全不重複使用）

在 M2EX（已移除原版 31 國家與 500 兵種上限）中，若要製作一個**完全不共用模板國家任何圖像與模型**的全新國家（假設代號 `<faction>`，對應文化 `<culture>`），需要準備以下四大類資產。

> [!TIP]
> 目前 `mod_exporter.py` 的自動化機制可透過 `template` 欄位先複製模板國家的 UI 圖示與兵牌作為佔位（確保不閃退、不出現菱形缺圖），之後只要將下列對應路徑的 `.tga` / `.dds` / `.texture` / `.mesh` / `.cas` 逐一替換成自訂美術即可。

### 1. 國家徽章、選單與戰略 UI（必要，約 15～20+ 個檔案）

由 `data/descr_sm_factions.txt` 與選單／UI 系統讀取：

| 類別 | 檔案路徑（相對於 `data/`） | 用途與備註 |
| :--- | :--- | :--- |
| **大選單按鈕 (48px)** | `menu/symbols/FE_buttons_48/symbol48_<faction>.tga`<br>`menu/symbols/FE_buttons_48/symbol48_<faction>_grey.tga`<br>`menu/symbols/FE_buttons_48/symbol48_<faction>_roll.tga`<br>`menu/symbols/FE_buttons_48/symbol48_<faction>_select.tga` | 戰役選單／勢力選擇按鈕（一般、灰階、懸停、選取四態） |
| **小選單按鈕 (24px)** | `menu/symbols/FE_buttons_24/symbol24_<faction>.tga`<br>`menu/symbols/FE_buttons_24/symbol24_<faction>_grey.tga`<br>`menu/symbols/FE_buttons_24/symbol24_<faction>_roll.tga`<br>`menu/symbols/FE_buttons_24/symbol24_<faction>_select.tga` | 外交／清單／迷你列表用 24px 勢力按鈕四態 |
| **選單大徽章 (80px)** | `menu/symbols/FE_symbols_80/<faction>.tga` | 選單勢力資訊面板徽章 |
| **勢力兵種展示徽章** | `menu/symbols/FE_faction_units/<faction>.tga` | 自訂戰役／兵種預覽背景徽章 |
| **讀取畫面徽章 (128px)** | `loading_screen/symbols/symbol128_<faction>.tga` | 對應 `descr_sm_factions.txt` 的 `loading_logo` |
| **HUD 勢力徽章** | `ui/faction_symbols/<faction>.tga` | 戰略／外交／回合結算等介面徽章 |
| **隊長／無將領旗幟卡** | `ui/captain banners/captain_card_<faction>.tga`<br>`ui/captain banners/captain_card_<faction>_rebel.tga` | 戰略地圖與部隊列表的隊長頭像／旗幟卡 |
| **選單擴充槽位** | `menu/mtw2.lnt`（文字設定，非圖檔） | 若可玩國家超過 17 個，`mod_exporter.py` 會透過 `ensure_campaign_faction_slots` 自動補齊槽位 |

> [!NOTE]
> `descr_sm_factions.txt` 中的 `logo_index`（如 `FACTION_LOGO_<FACTION>`）、`small_logo_index`（如 `SMALL_FACTION_LOGO_<FACTION>`）與 `standard_index` 指向 UI sprite registry／旗幟表；若要完全獨立不共用 `hre` 等現有索引，需同步擴充對應 UI `.sd` / sprite 定義與 `descr_banners_new.xml`。

---

### 2. 兵種卡片與詳情圖（依國家兵種數量線性增加）

每個可用兵種（包含國家自訂兵種 + 共用／僱傭／將領衛隊／船艦／事務官）都需要 **2 張 TGA**：

| 類別 | 檔案路徑（相對於 `data/`） | 數量估算 |
| :--- | :--- | :--- |
| **兵牌小圖 (Unit Card)** | `ui/units/<faction>/#<unit_dict>.tga` | 每兵種 1 張（含事務官、船艦） |
| **兵種詳情大圖 (Unit Info)** | `ui/unit_info/<faction>/<unit_dict>_info.tga` | 每兵種 1 張 |

以 `teutonic_prussia_exp_b18` 為例，單一新國家（如 `prussia`）除了新增的自訂兵種外，若也包含文化共用的中世紀兵種／船艦／事務官，通常會對應 **30～60+ 組**（即 **60～120+ 張** `.tga`）。

---

### 3. 3D 戰場模型、貼圖與戰略地圖模型（工作量最大）

若要求「完全不重複使用任何現有國家模型與貼圖」：

| 類別 | 檔案路徑（相對於 `data/`） | 內容說明 |
| :--- | :--- | :--- |
| **戰場旗幟貼圖** | `banners/textures/faction_banner_<faction>.texture`<br>`banners/textures/faction_banner_<faction>_trans.texture`<br>`banners/textures/royal_banner_<faction>.texture` | 戰場部隊旗幟、半透明遮罩與皇室／將領旗幟（亦可自訂 `banners/*.mesh` 與 `descr_banners_new.xml`） |
| **戰略地圖旗幟模型與貼圖** | `models_strat/symbol_<faction>.cas`<br>`models_strat/textures/#banner_symbol_<faction>.tga.dds` | 對應 `descr_sm_factions.txt` 的 `symbol`，顯示於大地圖軍隊與城市上方 |
| **戰略地圖人物／軍隊模型** | `models_strat/*.cas`<br>`models_strat/textures/*.dds` | 將領、隊長、外交官、間諜、刺客、教士、商人、公主、海軍等戰略地圖模型（若不沿用文化通用模型，需逐一製作） |
| **將領與隊長戰場模型** | `unit_models/_generals_and_captains/<faction>_captain/*.mesh` + `textures/*.texture`<br>`unit_models/_generals_and_captains/<faction>_general/*.mesh` + `textures/*.texture` | 戰場將領／隊長模型與法線／漫反射貼圖 |
| **兵種 3D 模型與貼圖** | `unit_models/_units/<unit_model_dir>/*.mesh`（含 `lod0`/`lod1`/`lod2`）<br>`unit_models/_units/<unit_model_dir>/textures/*.texture` | 每個獨立兵種（及不同盔甲升級階段 `armour_ug_models`）的網格與貼圖；另可搭配 `shields_library/`、`weapons_library/`、`mounts/`、`attachmentsets/`、`equipment_library/` |
| **模型註冊檔** | `unit_models/battle_models.modeldb` | 所有戰場模型與國家貼圖對應的總表（可由工廠 `modeldb` 或 `patch_modeldb_for_added_factions` 自動處理） |

---

### 4. 文化層級美術（僅在「建立全新文化 `<culture>`」時需要；若沿用 `northern_european` 等可跳過）

若連 `culture` 都完全不沿用既有文化（如 `northern_european`），還需補齊整套文化 UI（以原版 `northern_european` / `southern_european` 規模計，工作量極大）：

| 類別 | 檔案路徑（相對於 `data/ui/<culture>/`） | 原版規模參考 |
| :--- | :--- | :--- |
| **建築圖示** | `buildings/#<culture>_<building>.tga`<br>`buildings/#<culture>_<building>_constructed.tga` | 每個建築等級各 2 張（未建造／已建造） |
| **事件插圖 (Eventpics)** | `eventpics/*.tga` | 原版 `northern_european/eventpics/` 共 **177 張** |
| **將領／家族樹／事務官肖像** | `portraits/general_card.tga`、`portraits/general_portrait.tga`<br>`portraits/family/{son,daughter,wife}.tga` 及 `dead/`<br>`portraits/portraits/{young,old,dead}/.../*.tga` | 原版 `southern_european/portraits/portraits/young/` 單一年齡段即達 **841 張** |
| **戰略設施與顧問頭像** | `#fort.tga`、`#watchtower.tga`、`advisor battlemap.tga`、`advisor stratmap.tga` | 4 張 |

---

## 二、現有兵種（Units）與建築（Buildings）修改機制介紹

`M2EX-Mod-Factory` 目前已將兵種與建築的修改管線模組化，在 `m2ex_squirrel` 模式下主要透過 **Squirrel 動態註冊** 與 **EDB 合併編譯** 運作，無需手動覆寫整份原版 `export_descr_unit.txt`。

### 1. 兵種系統（`custom_units` + `unitDbParsed` + `gameInit`）

1. **定義與輸出（不覆寫原版 EDU）**
   - 在專案規格 `spec["custom_units"]` 中定義新兵種（欄位對應 `schema/engines/m2ex/edu_unit.cue`）。
   - `mod_exporter.py` 的 `compile_squirrel_unit_bootstrap()` 會在匯出時將每個自訂兵種寫成獨立文字檔：`data/custom_units/<序號>_<slug>.txt`，並在 `m2ex_squirrel` 模式下**不產生**整份 `export_descr_unit.txt`，保留基底遊戲／Mod 的原版兵種庫。
2. **開局動態註冊與歸屬複製（`script/main.nut`）**
   - `render_squirrel_main_nut()`（`orchestrator/squirrel_modules.py`）會在 `unitDbParsed()` 階段呼叫 `registerCustomUnits(...)` 載入 `data/custom_units/*.txt`。
   - 若有新增國家或國家轉生（`new_factions` / `reserve_factions`），會在 `gameInit()` 透過 `::units.at(ui)` 自動把模板國家（`template`，例如 `hre`）的兵種擁有權（ownership）複製給新國家，確保新國家也能招募文化／模板基礎兵種。
3. **盔甲上限同步（`UNIT_MAX_ARMOUR`）**
   - `mod_exporter.py` 會從 `custom_units` 與原版 EDU 提取每個兵種的最大盔甲等級，寫入 `script/lib/m2ex_logistics.nut` 的 `UNIT_MAX_ARMOUR` 表（對應 `schema/engines/m2ex/logistics.cue` 的 `unit_max_armour`）。
   - 後勤升級函式 `attemptEquipmentUpgrade()` 會以 `UNIT_MAX_ARMOUR` 為準，避免升級超過兵種實際定義的盔甲上限。
4. **兵種換裝／升級鏈（`rearm_chains` / `upgrade_chains`）**
   - 由 `orchestrator/squirrel_campaigns.py` 的 `render_rearm_upgrade_module_nut()` 產生 `m2ex_rearm_ui.nut`（使用 `::UI.window` 提供玩家手動換裝／升級介面），搭配 `render_ai_refit_rotation_module_nut()` 讓 AI 也能依設定輪替與換裝部隊。
5. **模型資料庫連動（`battle_models.modeldb`）**
   - 若 `spec["modeldb"]["models"]` 有定義，會直接編譯 `data/unit_models/battle_models.modeldb`；否則會透過 `patch_modeldb_for_added_factions()` 自動為新增國家補齊模板貼圖條目，避免戰場變「小綠人／無貼圖」。

---

### 2. 建築系統（`export_descr_buildings.txt` 合併編譯）

在 `orchestrator/mod_exporter.py` 中，建築系統透過以下流程編譯至 `data/export_descr_buildings.txt`：

1. **基底建築自動載入**
   - 若專案有設定 `spec["edb"]["buildings"]`，直接以該字典作為建築定義；若只設定了 `recruitment_links` 而未自訂整份 `edb`，`mod_exporter.py` 會自動從 `factory.db` 讀取 `base_mod_id`（例如 `vanilla@m2tw`）的所有 `edb` 記錄作為基底。
2. **兵種招募池自動注入（`merge_unit_recruits_into_edb`）**
   - 透過 `recruitment_links` 指定「哪個兵種在哪個建築樹／等級、以何種條件（如 `requires factions`、initial/max pool、replenish rate）招募」。
   - `merge_unit_recruits_into_edb(buildings, recruitment_links)` 會將 `recruit_pool` 語句合併進對應的建築等級中，並由 `serialize_edb_building()` 輸出。
3. **新國家建築與招募權限複製（`_clone_edb_factions_in_block`）**
   - 針對 `new_factions` 與 `reserve_factions`，匯出器會掃描所有建築區塊內的 `requires factions { ... }` 子句，凡包含模板國家（`template`）者，自動將新國家代號補入該清單，確保新國家或轉生國家能建造對應建築並招募兵種。
4. **隱藏資源自動彙整（`hidden_resources`）**
   - 匯出器會自動蒐集 `spec["hidden_resources"]`、EDB 中出現的 `hidden_resource <name>`，以及 `factory.db` 地區資料中的非貿易資源，統一輸出於 `export_descr_buildings.txt` 檔首的 `hidden_resources ...` 宣告，避免新建築條件因缺少隱藏資源宣告而報錯。
