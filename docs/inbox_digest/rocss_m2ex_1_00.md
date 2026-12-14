# ROCSS M2EX 1.00

- **來源路徑**: `/tmp/m2ex_inbox_digest/rocss_m2ex_1_00`
- **CAS 入庫狀態**: `rocss_m2ex@1.00`（100% 可還原；100,773 檔 / 21.16 GB / 去重省 12.01 GB / 驗證 61,665 物件 / 索引 `rocss_m2ex@1.00.json`）
- **檔案識別 (`slug`)**: `rocss_m2ex_1_00`
- **規模概覽**: 勢力 **30** | 建築線 **107** | 兵種 **704** | `campaign_script` **6** 份（共 **3140** 個 `monitor_event`）

---

## 1. Script 系統

### Squirrel 腳本 (`.nut`, 共 2 支)
- `ROCSS/api.d.nut` (9135 行) — 函式: `getEffect`, `isCultureExcluded`, `isValid`, `attackArmy`, `besiegeFort`, `besiegeSettlement`, `blockadePort`, `blockadePortAt`
- `ROCSS/script/modules/raze_settlement.nut` (1727 行) — 函式: `log`, `listen`, `live_campaign`, `game_tbl`, `game_has`, `each_faction`, `faction_is_player`, `faction_name_of`

### 戰役腳本 (`campaign_script.txt`, 共 6 份)
#### `ROCSS/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **336382** | `monitor_event`: **771** | Counters: **295** | `historic_event`: **369** | `spawn_army`: **744** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (146), `CityRiots` (80), `PostBattle` (65), `GeneralCaptureSettlement` (60), `BecomesFactionLeader` (57), `PreFactionTurnStart` (52), `UnitTrained` (31), `Transgression` (31), `GiveSettlement` (30), `FactionNewCapital` (29)
- 歷史事件範例: `BARBARY_LOSE_LARGE`, `BARBARY_LOSE_SMALL`, `BARBARY_RAID_LARGE`, `BARBARY_RAID_SMALL`, `BARBARY_WIN_LARGE`, `BARBARY_WIN_SMALL`, `BUILDING_DAMAGED`, `BUILDING_DESTROYED`, `FINAL_SIEGE`, `FLOOD_IN_CAIRO`, `GUARD_RETURNS`, `HIGHLANDERS_ARRIVE`, `Mercenary_mnm`, `PEOPLE_FLEED`, `PEOPLE_FLEED_BIG`, `PEOPLE_UNHAPPY`, `Pirate_emerges`, `REEMERGING_FACTIONS`, `SLOWER_OCCUPATION`, `THEFT`, `THEFT_SMALL`, `UNITED_NORTH`, `administrative_decision`, `agent_limit`, `america_discovered` ... (+344)
- 計數器範例: `Acre_garrison_cd`, `Adrianople_garrison_cd`, `Arhus_garrison_cd`, `Cairo_garrison_cd`, `Cordoba_garrison_cd`, `Edinburgh_garrison_cd`, `Frankfurt_garrison_cd`, `Genoa_garrison_cd`, `Iconium_garrison_cd`, `Isfahan_garrison_cd`, `Kerman_garrison_cd`, `Kiev_garrison_cd`, `Krakow_garrison_cd`, `Leon_garrison_cd`, `Lisbon_garrison_cd`, `London_garrison_cd`, `Novgorod_garrison_cd`, `Oslo_garrison_cd`, `Palanga_garrison_cd`, `Palermo_garrison_cd` ... (+275)

#### `ROCSS/data/world/maps/campaign/custom/2tpy/campaign_script.txt`
- 行數: **336382** | `monitor_event`: **771** | Counters: **295** | `historic_event`: **369** | `spawn_army`: **744** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (146), `CityRiots` (80), `PostBattle` (65), `GeneralCaptureSettlement` (60), `BecomesFactionLeader` (57), `PreFactionTurnStart` (52), `UnitTrained` (31), `Transgression` (31), `GiveSettlement` (30), `FactionNewCapital` (29)
- 歷史事件範例: `BARBARY_LOSE_LARGE`, `BARBARY_LOSE_SMALL`, `BARBARY_RAID_LARGE`, `BARBARY_RAID_SMALL`, `BARBARY_WIN_LARGE`, `BARBARY_WIN_SMALL`, `BUILDING_DAMAGED`, `BUILDING_DESTROYED`, `FINAL_SIEGE`, `FLOOD_IN_CAIRO`, `GUARD_RETURNS`, `HIGHLANDERS_ARRIVE`, `Mercenary_mnm`, `PEOPLE_FLEED`, `PEOPLE_FLEED_BIG`, `PEOPLE_UNHAPPY`, `Pirate_emerges`, `REEMERGING_FACTIONS`, `SLOWER_OCCUPATION`, `THEFT`, `THEFT_SMALL`, `UNITED_NORTH`, `administrative_decision`, `agent_limit`, `america_discovered` ... (+344)
- 計數器範例: `Acre_garrison_cd`, `Adrianople_garrison_cd`, `Arhus_garrison_cd`, `Cairo_garrison_cd`, `Cordoba_garrison_cd`, `Edinburgh_garrison_cd`, `Frankfurt_garrison_cd`, `Genoa_garrison_cd`, `Iconium_garrison_cd`, `Isfahan_garrison_cd`, `Kerman_garrison_cd`, `Kiev_garrison_cd`, `Krakow_garrison_cd`, `Leon_garrison_cd`, `Lisbon_garrison_cd`, `London_garrison_cd`, `Novgorod_garrison_cd`, `Oslo_garrison_cd`, `Palanga_garrison_cd`, `Palermo_garrison_cd` ... (+275)

#### `ROCSS/data/world/maps/campaign/custom/2tpyf/campaign_script.txt`
- 行數: **238980** | `monitor_event`: **412** | Counters: **297** | `historic_event`: **284** | `spawn_army`: **676** | Parser 狀態: `OK`
- 主要監聽事件: `CityRiots` (79), `FactionTurnStart` (72), `BecomesFactionLeader` (57), `PreFactionTurnStart` (47), `GeneralCaptureSettlement` (28), `EventCounter` (21), `CrusadeCalled` (19), `CharacterTurnStart` (11), `PostBattle` (8), `BattlePlayerUnitAttacksEnemyUnit` (4)
- 歷史事件範例: `BARBARY_LOSE_LARGE`, `BARBARY_LOSE_SMALL`, `BARBARY_RAID_LARGE`, `BARBARY_RAID_SMALL`, `BARBARY_WIN_LARGE`, `BARBARY_WIN_SMALL`, `BUILDING_DAMAGED`, `BUILDING_DESTROYED`, `FLOOD_IN_CAIRO`, `GUARD_RETURNS`, `HIGHLANDERS_ARRIVE`, `PEOPLE_FLEED`, `PEOPLE_FLEED_BIG`, `PEOPLE_UNHAPPY`, `Pirate_emerges`, `REEMERGING_FACTIONS`, `THEFT`, `THEFT_SMALL`, `UNITED_NORTH`, `agent_limit`, `america_discovered`, `aragon_emerged`, `aragon_king_event`, `aragon_regent_event`, `barbary_complete` ... (+259)
- 計數器範例: `Acre_garrison_cd`, `Adrianople_garrison_cd`, `Arhus_garrison_cd`, `Cairo_garrison_cd`, `Cordoba_garrison_cd`, `Edinburgh_garrison_cd`, `Frankfurt_garrison_cd`, `Genoa_garrison_cd`, `Iconium_garrison_cd`, `Isfahan_garrison_cd`, `Kerman_garrison_cd`, `Kiev_garrison_cd`, `Krakow_garrison_cd`, `Leon_garrison_cd`, `Lisbon_garrison_cd`, `London_garrison_cd`, `Novgorod_garrison_cd`, `Oslo_garrison_cd`, `Palanga_garrison_cd`, `Palermo_garrison_cd` ... (+277)

#### `ROCSS/data/world/maps/campaign/custom/4tpyf/campaign_script.txt`
- 行數: **239000** | `monitor_event`: **415** | Counters: **298** | `historic_event`: **284** | `spawn_army`: **676** | Parser 狀態: `OK`
- 主要監聽事件: `CityRiots` (79), `FactionTurnStart` (73), `BecomesFactionLeader` (57), `PreFactionTurnStart` (48), `GeneralCaptureSettlement` (28), `EventCounter` (21), `CrusadeCalled` (19), `CharacterTurnStart` (11), `PostBattle` (8), `FactionTurnEnd` (4)
- 歷史事件範例: `BARBARY_LOSE_LARGE`, `BARBARY_LOSE_SMALL`, `BARBARY_RAID_LARGE`, `BARBARY_RAID_SMALL`, `BARBARY_WIN_LARGE`, `BARBARY_WIN_SMALL`, `BUILDING_DAMAGED`, `BUILDING_DESTROYED`, `FLOOD_IN_CAIRO`, `GUARD_RETURNS`, `HIGHLANDERS_ARRIVE`, `PEOPLE_FLEED`, `PEOPLE_FLEED_BIG`, `PEOPLE_UNHAPPY`, `Pirate_emerges`, `REEMERGING_FACTIONS`, `THEFT`, `THEFT_SMALL`, `UNITED_NORTH`, `agent_limit`, `america_discovered`, `aragon_emerged`, `aragon_king_event`, `aragon_regent_event`, `barbary_complete` ... (+259)
- 計數器範例: `Acre_garrison_cd`, `Adrianople_garrison_cd`, `Arhus_garrison_cd`, `Cairo_garrison_cd`, `Cordoba_garrison_cd`, `Edinburgh_garrison_cd`, `Frankfurt_garrison_cd`, `Genoa_garrison_cd`, `Iconium_garrison_cd`, `Isfahan_garrison_cd`, `Kerman_garrison_cd`, `Kiev_garrison_cd`, `Krakow_garrison_cd`, `Leon_garrison_cd`, `Lisbon_garrison_cd`, `London_garrison_cd`, `Novgorod_garrison_cd`, `Oslo_garrison_cd`, `Palanga_garrison_cd`, `Palermo_garrison_cd` ... (+278)

#### `ROCSS/data/world/maps/campaign/custom/tech/campaign_script.txt`
- 行數: **336382** | `monitor_event`: **771** | Counters: **295** | `historic_event`: **369** | `spawn_army`: **744** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (146), `CityRiots` (80), `PostBattle` (65), `GeneralCaptureSettlement` (60), `BecomesFactionLeader` (57), `PreFactionTurnStart` (52), `UnitTrained` (31), `Transgression` (31), `GiveSettlement` (30), `FactionNewCapital` (29)
- 歷史事件範例: `BARBARY_LOSE_LARGE`, `BARBARY_LOSE_SMALL`, `BARBARY_RAID_LARGE`, `BARBARY_RAID_SMALL`, `BARBARY_WIN_LARGE`, `BARBARY_WIN_SMALL`, `BUILDING_DAMAGED`, `BUILDING_DESTROYED`, `FINAL_SIEGE`, `FLOOD_IN_CAIRO`, `GUARD_RETURNS`, `HIGHLANDERS_ARRIVE`, `Mercenary_mnm`, `PEOPLE_FLEED`, `PEOPLE_FLEED_BIG`, `PEOPLE_UNHAPPY`, `Pirate_emerges`, `REEMERGING_FACTIONS`, `SLOWER_OCCUPATION`, `THEFT`, `THEFT_SMALL`, `UNITED_NORTH`, `administrative_decision`, `agent_limit`, `america_discovered` ... (+344)
- 計數器範例: `Acre_garrison_cd`, `Adrianople_garrison_cd`, `Arhus_garrison_cd`, `Cairo_garrison_cd`, `Cordoba_garrison_cd`, `Edinburgh_garrison_cd`, `Frankfurt_garrison_cd`, `Genoa_garrison_cd`, `Iconium_garrison_cd`, `Isfahan_garrison_cd`, `Kerman_garrison_cd`, `Kiev_garrison_cd`, `Krakow_garrison_cd`, `Leon_garrison_cd`, `Lisbon_garrison_cd`, `London_garrison_cd`, `Novgorod_garrison_cd`, `Oslo_garrison_cd`, `Palanga_garrison_cd`, `Palermo_garrison_cd` ... (+275)

#### `ROCSS/data/world/maps/campaign/custom/world_a/campaign_script.txt`
- 行數: **6** | `monitor_event`: **0** | Counters: **0** | `historic_event`: **0** | `spawn_army`: **0** | Parser 狀態: `OK`

### 其他腳本與事件檔
- `descr_events.txt` (6): `ROCSS/data/world/maps/campaign/imperial_campaign/descr_events.txt`, `ROCSS/data/world/maps/campaign/custom/2tpy/descr_events.txt`, `ROCSS/data/world/maps/campaign/custom/2tpyf/descr_events.txt`, `ROCSS/data/world/maps/campaign/custom/4tpyf/descr_events.txt`, `ROCSS/data/world/maps/campaign/custom/tech/descr_events.txt`, `ROCSS/data/world/maps/campaign/custom/world_a/descr_events.txt`
- `.lua` (62): `ROCSS/bmdbTool.lua`, `ROCSS/eopData/eopScripts/LuaDocs.lua`, `ROCSS/eopData/eopScripts/LuaImGuiDocs.lua`, `ROCSS/eopData/eopScripts/Population.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/DismountbeforeBattle.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/KorvaxHub.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/Replenishment.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/addsettlements.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/ancillarySteal.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/ancillarySteal2.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/cavalry_dismounts.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/dkjson.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/legio_rename.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/mergeArmies - Kopie.lua`, `ROCSS/eopData/eopScripts/ROCSS_VIII/mergeArmies.lua`
- `.py` (401): `ROCSS/Medieval2-GUI-Toolkit/app.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/AvifImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/BdfFontFile.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/BlpImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/BmpImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/BufrStubImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/ContainerIO.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/CurImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/DcxImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/DdsImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/EpsImagePlugin.py`, `ROCSS/Medieval2-GUI-Toolkit/runtime/Lib/site-packages/PIL/ExifTags.py` ... (+389)

---

## 2. 勢力 (Factions)

來源：`ROCSS/data/descr_sm_factions.txt`（共 **30** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `venice` | `southern_european` | `catholic` | True | True |
| `sicily` | `southern_european` | `catholic` | True | True |
| `milan` | `southern_european` | `catholic` | True | True |
| `papal_states` | `southern_european` | `catholic` | True | False |
| `denmark` | `northern_european` | `catholic` | True | True |
| `egypt` | `middle_eastern` | `islam` | True | True |
| `scotland` | `northern_european` | `catholic` | True | True |
| `cumans` | `eastern_european` | `orthodox` | True | True |
| `mongols, spawned_on_event` | `middle_eastern` | `pagan` | True | True |
| `turks` | `middle_eastern` | `islam` | True | True |
| `france` | `northern_european` | `catholic` | True | True |
| `hre` | `northern_european` | `catholic` | True | True |
| `england` | `northern_european` | `catholic` | True | True |
| `portugal` | `southern_european` | `catholic` | True | True |
| `poland` | `eastern_european` | `catholic` | True | True |
| `byzantium` | `greek` | `orthodox` | True | True |
| `moors` | `middle_eastern` | `islam` | True | True |
| `russia` | `eastern_european` | `orthodox` | True | True |
| `spain` | `southern_european` | `catholic` | True | True |
| `hungary` | `eastern_european` | `catholic` | True | True |
| `aragon` | `southern_european` | `catholic` | True | True |
| `lithuania` | `eastern_european` | `pagan` | True | True |
| `kievan_rus` | `eastern_european` | `orthodox` | True | True |
| `teutonic_order` | `northern_european` | `catholic` | True | True |
| `norway` | `northern_european` | `catholic` | True | True |
| `jerusalem` | `northern_european` | `catholic` | True | True |
| `kwarezm` | `middle_eastern` | `islam` | True | True |
| `bulgaria` | `eastern_european` | `orthodox` | True | True |
| `timurids, spawned_on_event` | `middle_eastern` | `islam` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `ROCSS/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1330 summer` | 結束: `2030 winter` | 時間比例: `1.0`
- 可玩勢力 (28): `venice`, `sicily`, `milan`, `denmark`, `egypt`, `scotland`, `cumans`, `mongols`, `turks`, `france`, `hre`, `england`, `portugal`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `aragon`, `lithuania`, `kievan_rus`, `teutonic_order`, `norway`, `jerusalem`, `kwarezm`, `bulgaria`, `timurids`
- 不可玩勢力 (2): `papal_states`, `slave`
- 初始城鎮數: `moors`:40, `egypt`:38, `slave`:37, `mongols`:35, `turks`:35, `kwarezm`:32, `france`:22, `hre`:14, `england`:14, `kievan_rus`:14, `russia`:13, `hungary`:13, `norway`:13, `poland`:11, `bulgaria`:11, `venice`:10, `sicily`:10, `aragon`:10, `milan`:9, `denmark`:9

#### `ROCSS/data/world/maps/campaign/custom/2tpy/descr_strat.txt`
- 起始: `1330 summer` | 結束: `2030 winter` | 時間比例: `0.5`
- 可玩勢力 (28): `venice`, `sicily`, `milan`, `denmark`, `egypt`, `scotland`, `cumans`, `mongols`, `turks`, `france`, `hre`, `england`, `portugal`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `aragon`, `lithuania`, `kievan_rus`, `teutonic_order`, `norway`, `jerusalem`, `kwarezm`, `bulgaria`, `timurids`
- 不可玩勢力 (2): `papal_states`, `slave`
- 初始城鎮數: `moors`:40, `egypt`:38, `slave`:37, `mongols`:35, `turks`:35, `kwarezm`:32, `france`:22, `hre`:14, `england`:14, `kievan_rus`:14, `russia`:13, `hungary`:13, `norway`:13, `poland`:11, `bulgaria`:11, `venice`:10, `sicily`:10, `aragon`:10, `milan`:9, `denmark`:9

#### `ROCSS/data/world/maps/campaign/custom/2tpyf/descr_strat.txt`
- 起始: `1330 summer` | 結束: `2030 winter` | 時間比例: `0.5`
- 可玩勢力 (28): `venice`, `sicily`, `milan`, `denmark`, `egypt`, `scotland`, `cumans`, `mongols`, `turks`, `france`, `hre`, `england`, `portugal`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `aragon`, `lithuania`, `kievan_rus`, `teutonic_order`, `norway`, `jerusalem`, `kwarezm`, `bulgaria`, `timurids`
- 不可玩勢力 (2): `papal_states`, `slave`
- 初始城鎮數: `moors`:40, `egypt`:38, `slave`:37, `mongols`:35, `turks`:35, `kwarezm`:32, `france`:22, `hre`:14, `england`:14, `kievan_rus`:14, `russia`:13, `hungary`:13, `norway`:13, `poland`:11, `bulgaria`:11, `venice`:10, `sicily`:10, `aragon`:10, `milan`:9, `denmark`:9

#### `ROCSS/data/world/maps/campaign/custom/4tpyf/descr_strat.txt`
- 起始: `1330 summer` | 結束: `2030 winter` | 時間比例: `0.25`
- 可玩勢力 (28): `venice`, `sicily`, `milan`, `denmark`, `egypt`, `scotland`, `cumans`, `mongols`, `turks`, `france`, `hre`, `england`, `portugal`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `aragon`, `lithuania`, `kievan_rus`, `teutonic_order`, `norway`, `jerusalem`, `kwarezm`, `bulgaria`, `timurids`
- 不可玩勢力 (2): `papal_states`, `slave`
- 初始城鎮數: `moors`:40, `egypt`:38, `slave`:37, `mongols`:35, `turks`:35, `kwarezm`:32, `france`:22, `hre`:14, `england`:14, `kievan_rus`:14, `russia`:13, `hungary`:13, `norway`:13, `poland`:11, `bulgaria`:11, `venice`:10, `sicily`:10, `aragon`:10, `milan`:9, `denmark`:9

#### `ROCSS/data/world/maps/campaign/custom/tech/descr_strat.txt`
- 起始: `1330 summer` | 結束: `2030 winter` | 時間比例: `1.0`
- 可玩勢力 (28): `venice`, `sicily`, `milan`, `denmark`, `egypt`, `scotland`, `cumans`, `mongols`, `turks`, `france`, `hre`, `england`, `portugal`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `aragon`, `lithuania`, `kievan_rus`, `teutonic_order`, `norway`, `jerusalem`, `kwarezm`, `bulgaria`, `timurids`
- 不可玩勢力 (2): `papal_states`, `slave`
- 初始城鎮數: `moors`:40, `egypt`:38, `slave`:37, `mongols`:35, `turks`:35, `kwarezm`:32, `france`:22, `hre`:14, `england`:14, `kievan_rus`:14, `russia`:13, `hungary`:13, `norway`:13, `poland`:11, `bulgaria`:11, `venice`:10, `sicily`:10, `aragon`:10, `milan`:9, `denmark`:9

#### `ROCSS/data/world/maps/campaign/custom/world_a/descr_strat.txt`
- 起始: `1330 summer` | 結束: `2030 winter` | 時間比例: `1.0`
- 可玩勢力 (11): `england`, `france`, `venice`, `sicily`, `milan`, `denmark`, `egypt`, `scotland`, `papal_states`, `portugal`, `cumans`
- 不可玩勢力 (19): `mongols`, `turks`, `hre`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `aragon`, `lithuania`, `kievan_rus`, `teutonic_order`, `norway`, `jerusalem`, `kwarezm`, `bulgaria`, `timurids`, `slave`
- 初始城鎮數: `slave`:232, `kwarezm`:121, `mongols`:80, `hre`:80, `egypt`:64, `turks`:46, `france`:36, `england`:34, `byzantium`:32, `spain`:31, `hungary`:29, `moors`:25, `venice`:18, `aragon`:18, `norway`:16, `sicily`:13, `bulgaria`:12, `scotland`:10, `russia`:10, `milan`:9

---

## 3. 建築樹 (Building Tree)

來源：`ROCSS/data/export_descr_buildings.txt`（共 **107** 條建築線，隱藏資源 **75** 個）

- `hidden_resources`: `river silk_road crusader crusade jihad horde_target no_pirates no_brigands wonder1 wonder3 wonder5 wonder6 wonder7 wonder8 venice scotland england france portugal spain aragon moors milan sicily hre norway denmark poland russia lithuania cumans kwarezm turks prussia egypt` ...

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 367 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 215 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `castle` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 97 |
| `barracks` | `city` | 8 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks → army_barracks → royal_armoury → imperial_barracks | 122 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 143 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 61 |
| `missiles` | `castle` | 4 | bowyer → practice_range → archery_range → marksmans_range | 64 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 8 |
| `castle_siege` | `castle` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 8 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 11 |
| `castle_cannon` | `castle` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 11 |
| `urban_equestrian` | `city` | 2 | racing_track → sultans_racing_track | 0 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 17 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 17 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 0 |
| `barbary_port_castle` | `castle` | 3 | barbary_port_castle → barbary_harbour_castle → barbary_palace_castle | 0 |
| `admiralty` | `city` | 2 | naval_academy → admiralty | 0 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 3 |
| `trade_centre` | `castle` | 1 | trade_centre | 0 |
| `hinterland_roads` | `city` | 3 | roads → paved_roads → highways | 0 |
| `hinterland_castle_roads` | `castle` | 3 | c_roads → c_paved_roads → c_highways | 0 |
| `hinterland_farms` | `city` | 5 | farms → farms+1 → farms+2 → farms+3 → farms+4 | 0 |
| `yurt_herds` | `city` | 3 | yurt_herd → yurt_herd2 → yurt_herd3 | 12 |
| `hinterland_mines` | `city` | 2 | mines → mines+1 | 0 |
| `hinterland_castle_mines` | `castle` | 2 | c_mines → c_mines+1 | 0 |
| `health` | `city` | 2 | public_baths → aqueduct | 0 |
| `hospital` | `city` | 2 | bimaristan → great_bimaristan | 0 |
| `academic` | `city` | 2 | alchemists_lab → alchemy_school | 2 |
| `skull_tower` | `city` | 1 | skull_tower | 0 |
| `temple_dievas` | `city` | 3 | dievas_altar → dievas_sanctuary → dievas_temple | 3 |
| `temple_dievas_castle` | `castle` | 1 | c_dievas_altar | 0 |
| `temple_perkunas` | `city` | 3 | perkunas_altar → perkunas_sanctuary → perkunas_temple | 2 |
| `temple_perkunas_castle` | `castle` | 1 | c_perkunas_altar | 0 |
| `temple_giltine` | `city` | 3 | giltine_altar → giltine_sanctuary → giltine_temple | 2 |
| `temple_norse` | `city` | 3 | norse_altar → norse_shrine → norse_circle | 2 |
| `temple_giltine_castle` | `castle` | 1 | c_giltine_altar | 0 |
| `temple_tengir` | `city` | 3 | tengir_altar → tengir_sanctuary → tengir_temple | 0 |
| `temple_tengir_castle` | `castle` | 1 | c_tengir_altar | 0 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 5 |
| `temple_catholic_castle` | `castle` | 2 | small_chapel → chapel | 0 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 0 |
| `temple_orthodox_castle` | `castle` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 3 |
| `temple_muslim_castle` | `castle` | 2 | c_small_masjid → c_masjid | 0 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 1 |
| `castle_taverns` | `castle` | 1 | c_brothel | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 16 |
| `byzantine_mercenary_barracks` | `castle` | 3 | mercenary_barracks → mercenary_barracks2 → mercenary_barracks3 | 22 |
| `mercenary_camp` | `castle` | 3 | mercenary_camp → mercenary_recruiter → mercenary_fair | 12 |
| `mercenary_camp_v` | `city` | 3 | mercenary_camp → mercenary_recruiter → mercenary_fair | 7 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 0 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 2 | printing_press → printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `tourney` | `castle` | 2 | jousting_lists → tourney_fields | 0 |
| `castle_academic` | `castle` | 2 | castle_library → academy | 0 |
| `caravan` | `city` | 3 | caravan_stop → caravanersary → silk_road_stop | 11 |
| `amphitheatres` | `city` | 3 | stone_amphitheatre → urban_amphitheatre → great_amphitheatre | 0 |
| `castle_caravan` | `castle` | 2 | c_caravan_stop → c_caravanersary | 7 |
| `templars_chapter_house` | `city` | 5 | templars_minor_ch → templars_major_ch → templars_hq → templars_palace → solomons_temple | 2 |
| `gnostic_temple` | `city` | 3 | small_gnostic_temple → medium_gnostic_temple → large_gnostic_temple | 2 |
| `st_johns_chapter_house` | `city` | 3 | st_johns_minor_ch → st_johns_major_ch → st_johns_hq | 2 |
| `teutonic_knights_chapter_house` | `city` | 3 | teutonic_knights_minor_ch → teutonic_knights_major_ch → teutonic_knights_hq | 2 |
| `knights_of_santiago_chapter_house` | `city` | 3 | knights_of_santiago_minor_ch → knights_of_santiago_major_ch → knights_of_santiago_hq | 2 |
| `dragon_chapter_house` | `city` | 3 | dragon_minor_ch → dragon_major_ch → dragon_hq | 0 |
| `montesa_chapter_house` | `city` | 3 | montesa_minor_ch → montesa_major_ch → montesa_hq | 2 |
| `education_libraries` | `city` | 2 | library → great_library | 0 |
| `education_university` | `city` | 3 | school → university → great_university | 0 |
| `bakery` | `city` | 2 | bakery → pastry_shop | 0 |
| `castle_bakery` | `castle` | 1 | c_bakery | 0 |
| `stonemason` | `city` | 1 | stonemason | 0 |
| `logging_camp` | `city` | 1 | logging_camp | 0 |
| `castle_gallows` | `castle` | 1 | c_gallows | 2 |
| `hinterland_river_access` | `city` | 1 | river_port | 0 |
| `wonders1` | `city` | 1 | wonder_aqueduct | 0 |
| `wonders2` | `city` | 1 | wonder_hagia_sophia | 0 |
| `wonders3` | `city` | 1 | wonder_holy_sepulchre | 2 |
| `wonders4` | `city` | 1 | wonder_dome_rock | 0 |
| `wonders5` | `city` | 1 | wonder_kaaba | 0 |
| `wonders6` | `city` | 1 | wonder_st_marks_basilica | 0 |
| `wonders7` | `city` | 1 | wonder_notre_dame | 0 |
| `wonders8` | `city` | 1 | wonder_cordoba_mosque | 0 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 0 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 0 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 5 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_swordsmiths_guild` | `city` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_woodsmens_guild` | `castle` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 1 |
| `guild_horse_breeders_guild` | `castle` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `guild_hanseatic_guild` | `city` | 1 | hanseatic_guild | 4 |
| `guild_jewish_commune_guild` | `city` | 3 | jewish_commune → jewish_synagogue → jewish_grand_synagogue | 0 |
| `ros_temp_buildings` | `city` | 2 | ros_po_bonus → ros_target | 0 |
| `muslim_trade` | `city` | 3 | muslim_street → muslim_neighbourhood → muslim_quarter | 4 |
| `orthodox_trade` | `city` | 3 | orthodox_street → orthodox_neighbourhood → orthodox_quarter | 2 |
| `catholic_trade` | `city` | 3 | catholic_street → catholic_neighbourhood → catholic_quarter | 2 |
| `hinterland_fcb_capital` | `city` | 1 | fcb_capital | 3 |
| `convert_to_castle` | `city` | 3 | village_to_wooden_castle → small_town_to_stone_keep → large_town_to_castle | 0 |
| `convert_to_city` | `castle` | 5 | wooden_castle_to_village → stone_keep_to_small_town → castle_to_large_town → large_castle_to_city → fortress_to_city | 0 |
| `fountain` | `city` | 1 | fountain | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`ROCSS/data/export_descr_unit.txt`（共 **704** 支兵種）

- 兵種分類統計: `infantry/heavy` (172), `cavalry/heavy` (146), `infantry/missile` (90), `infantry/spearmen` (80), `infantry/skirmish` (59), `infantry/light` (45), `cavalry/skirmish` (28), `cavalry/light` (22), `cavalry/missile` (22), `ship/light` (19), `siege/missile` (16), `siege/light` (3), `cavalry/spearmen` (1), `handler/light` (1)

### 各勢力兵種表

<details><summary><code>all</code>（30 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Swiss Pikemen` | `infantry/spearmen` | 80/1 | 5/5/8/8/0 | 16 | 850/850 |
| `Elephants` | `cavalry/heavy` | 18/1 | 20/1/5/3/0 | 18 | 2400/1200 |
| `Elephant Rocketeer` | `cavalry/heavy` | 12/1 | 63/3/16/3/0 | 11 | 3200/1600 |
| `Elephant Artillery Mercs` | `cavalry/heavy` | 12/1 | 45/3/5/3/0 | 18 | 3200/1600 |
| `Armenian Cavalry` | `cavalry/heavy` | 24/1 | 8/12/8/6/4 | 13 | 750/750 |
| `Turkish Archers` | `infantry/missile` | 60/1 | 4/1/4/5/2 | 7 | 500/160 |
| `Black Band Arquebusiers` | `infantry/skirmish` | 60/1 | 15/2/8/9/2 | 15 | 850/850 |
| `ME Monster Bombard` | `siege/missile` | 16/1 | 1/1/3/3/0 | 11 | 2500/400 |
| `Siphonatores` | `infantry/missile` | 24/1 | 9/3/7/6/3 | 12 | 700/200 |
| `Cossack Mercenaries` | `infantry/skirmish` | 60/1 | 28/3/1/6/0 | 11 | 800/800 |
| `carrohus crew1` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 17 | 1500/1500 |
| `Aldari Druzhina` | `cavalry/skirmish` | 24/1 | 6/5/5/2/3 | 14 | 585/455 |
| `Balkan Archers` | `infantry/skirmish` | 48/1 | 2/1/0/0/0 | 3 | 180/180 |
| `Bohemian Flailmen` | `infantry/light` | 60/1 | 3/4/2/4/0 | 3 | 180/180 |
| `Breton Light Cavalry` | `cavalry/missile` | 24/1 | 11/6/4/1/0 | 8 | 265/265 |
| `Bulgarian Brigands` | `infantry/skirmish` | 48/1 | 4/2/2/6/2 | 6 | 265/265 |
| `Croat Axemen` | `infantry/light` | 48/1 | 7/4/2/5/0 | 9 | 265/265 |
| `Steppe Alans` | `infantry/skirmish` | 48/1 | 4/2/0/4/3 | 7 | 285/285 |
| `Elephant Fire Mercs` | `cavalry/heavy` | 12/1 | 9/3/5/3/0 | 18 | 3200/1600 |
| `Granadine CB Cav` | `cavalry/skirmish` | 24/1 | 11/6/4/2/0 | 8 | 735/225 |
| `Gwent Raiders` | `infantry/light` | 48/1 | 5/3/2/7/0 | 8 | 455/275 |
| `Hashishim Mercenaries` | `infantry/heavy` | 24/1 | 9/4/6/11/3 | 14 | 320/320 |
| `Highland Pikemen Mercs` | `infantry/spearmen` | 80/1 | 2/3/1/5/0 | 11 | 425/425 |
| `Pilgrims` | `infantry/light` | 60/1 | 1/1/0/2/0 | 7 | 30/30 |
| `Saracen Archers` | `infantry/skirmish` | 60/1 | 4/1/4/2/0 | 7 | 470/300 |
| `Sherwood Archers` | `infantry/skirmish` | 24/2 | 6/3/0/8/0 | 15 | 460/180 |
| `Steppe Kazaks` | `cavalry/skirmish` | 32/1 | 5/5/2/2/0 | 9 | 450/450 |
| `Sudanese Javelinmen` | `infantry/skirmish` | 60/1 | 10/1/0/6/2 | 8 | 195/195 |
| `Swabian Swordsmen` | `infantry/heavy` | 48/1 | 8/6/4/8/0 | 8 | 680/680 |
| `Turkish Horse Archers` | `cavalry/skirmish` | 32/1 | 4/5/0/1/0 | 8 | 540/350 |

</details>

<details><summary><code>aragon</code>（95 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 14 | 890/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 14 | 1940/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `SE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/0/7/2 | 8 | 240/100 |
| `Almughavars` | `infantry/skirmish` | 60/1 | 15/3/3/9/3 | 14 | 550/200 |
| `Sword and Buckler Men` | `infantry/heavy` | 60/1 | 9/4/9/9/4 | 13 | 850/220 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 5/3/5/7/3 | 9 | 400/150 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Tercio Pikemen` | `infantry/spearmen` | 80/1 | 4/5/8/7/0 | 14 | 850/300 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Christian Guard` | `cavalry/heavy` | 24/1 | 7/14/9/8/4 | 16 | 1200/600 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Dismounted Christian Guard` | `infantry/heavy` | 48/1 | 9/4/9/7/4 | 15 | 750/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Spanish Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/8/6/0 | 11 | 700/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Basque Archers` | `infantry/missile` | 60/1 | 5/2/5/6/0 | 10 | 600/180 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Alforrats` | `cavalry/light` | 32/1 | 7/10/4/5/4 | 11 | 400/180 |
| `Light Men at Arms` | `infantry/light` | 60/1 | 6/3/5/6/5 | 11 | 400/160 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 3/3/4/3/7 | 8 | 350/350 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Conto Crossbowmen` | `infantry/missile` | 60/1 | 13/3/8/7/0 | 13 | 850/250 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Spanish Knights` | `cavalry/heavy` | 32/1 | 8/14/11/5/3 | 16 | 1100/550 |
| `Dismounted Spanish Knights` | `infantry/heavy` | 48/1 | 10/5/10/8/3 | 15 | 800/400 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Catalan Knights` | `cavalry/heavy` | 24/1 | 5/16/16/6/4 | 14 | 1500/300 |
| `Almogavar Long Spearmen` | `infantry/spearmen` | 80/1 | 3/3/4/6/0 | 11 | 750/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `andalusia elite` | `infantry/heavy` | 60/1 | 9/4/12/8/0 | 15 | 850/250 |
| `Andalusia Guardsmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 8/14/11/7/3 | 16 | 1400/350 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Late Tercio Pikemen` | `infantry/spearmen` | 100/1 | 5/5/10/7/0 | 14 | 1820/375 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `andalusian greatswords` | `infantry/heavy` | 80/1 | 17/7/2/4/5 | 11 | 595/180 |
| `andalusian halberdier` | `infantry/heavy` | 80/1 | 14/6/11/7/0 | 8 | 350/350 |
| `andalusian swordsmen` | `infantry/heavy` | 80/1 | 7/4/2/4/5 | 11 | 595/180 |

</details>

<details><summary><code>bulgaria</code>（67 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `EE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/19/7/6 | 18 | 800/0 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/8/9/8/3 | 18 | 530/0 |
| `Serbian Knights` | `cavalry/heavy` | 24/1 | 9/14/11/3/5 | 13 | 750/750 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Serbian Hussars` | `cavalry/light` | 24/1 | 7/12/7/5/4 | 13 | 650/650 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/7/9/0 | 12 | 850/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Slav Militia` | `infantry/light` | 80/1 | 2/3/4/5/0 | 10 | 600/180 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Papal Guard` | `infantry/spearmen` | 80/1 | 8/4/7/5/7 | 15 | 850/250 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Swiss Guard` | `infantry/heavy` | 60/1 | 20/7/10/11/0 | 17 | 900/350 |
| `Ottoman Infantry` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 15 | 850/250 |
| `Janissary Archers` | `infantry/missile` | 60/1 | 7/2/6/8/3 | 15 | 800/220 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Templar Axemen` | `infantry/heavy` | 15/1 | 19/7/9/8/0 | 18 | 750/120 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 19/3/3/5/0 | 12 | 750/250 |
| `Templar Crossbowmen` | `infantry/missile` | 60/1 | 10/3/5/5/7 | 13 | 800/250 |
| `iqta'dar` | `cavalry/missile` | 32/1 | 7/4/11/6/3 | 14 | 1200/600 |
| `Boyars` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/450 |
| `Heavy Boyars` | `cavalry/heavy` | 24/1 | 9/12/18/5/5 | 16 | 2200/500 |
| `Dismounted Boyars` | `infantry/heavy` | 48/1 | 10/5/11/7/4 | 15 | 850/400 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/4/7/3 | 10 | 500/150 |
| `Bulgarian Heavy Archers` | `infantry/missile` | 60/1 | 5/3/7/6/4 | 12 | 850/220 |
| `Bulgarian Spearmen` | `infantry/spearmen` | 80/1 | 4/3/5/4/6 | 10 | 650/180 |
| `Bulgarian Heavy Infantry` | `infantry/heavy` | 60/1 | 9/4/8/6/5 | 14 | 850/250 |
| `Bulgarian Cavalry` | `cavalry/heavy` | 32/1 | 8/12/7/5/4 | 13 | 750/250 |
| `Seljuk Archers` | `cavalry/missile` | 32/1 | 5/4/6/6/4 | 14 | 1000/500 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/3 | 8 | 700/700 |
| `Bulgarian Guard` | `infantry/heavy` | 60/1 | 9/4/8/6/5 | 14 | 850/220 |
| `EE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/7/6/4 | 13 | 700/220 |
| `Dismounted Spanish Knights` | `infantry/heavy` | 48/1 | 10/5/10/8/3 | 15 | 800/400 |
| `Bulgarian Axemen` | `infantry/heavy` | 60/1 | 6/4/6/5/4 | 9 | 600/160 |
| `Tzangratores` | `infantry/missile` | 60/1 | 8/1/3/3/0 | 5 | 400/140 |
| `Bulgarian Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 400/160 |
| `Bulgarian Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/3/5 | 9 | 550/180 |
| `Bulgarian Light Lancers` | `cavalry/light` | 32/1 | 3/8/2/3/5 | 9 | 350/140 |
| `Bulgarian Guards` | `infantry/heavy` | 60/1 | 17/6/11/7/0 | 15 | 850/250 |
| `Catalan Knights` | `cavalry/heavy` | 24/1 | 5/16/16/6/4 | 14 | 1500/300 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Knights of St Olga` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/600 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>byzantium</code>（93 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 15 | 640/150 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 15 | 740/200 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Serbian Knights` | `cavalry/heavy` | 24/1 | 9/14/11/3/5 | 13 | 750/750 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Albanian Cavalry` | `cavalry/light` | 24/1 | 5/9/5/3/3 | 9 | 400/400 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/7 | 8 | 700/700 |
| `Free Company Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/2 | 8 | 700/700 |
| `Catalans` | `infantry/skirmish` | 60/1 | 5/2/7/5/3 | 12 | 550/550 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Papal Guard` | `infantry/spearmen` | 80/1 | 8/4/7/5/7 | 15 | 850/250 |
| `Mercenary Spearmen` | `infantry/spearmen` | 80/1 | 4/4/7/2/8 | 8 | 600/600 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Swiss Guard` | `infantry/heavy` | 60/1 | 20/7/10/11/0 | 17 | 900/350 |
| `Free Company Men at Arms` | `infantry/heavy` | 60/1 | 15/7/11/6/0 | 10 | 700/700 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 48/1 | 8/3/11/7/3 | 12 | 600/600 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/0/3/2 | 10 | 450/180 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/3 | 9 | 450/450 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/2/7/2 | 8 | 500/150 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Armenian Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 6 | 350/350 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Swiss Halberdiers` | `infantry/heavy` | 60/1 | 19/6/10/10/0 | 16 | 950/950 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Templar Axemen` | `infantry/heavy` | 15/1 | 19/7/9/8/0 | 18 | 750/120 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/4/4/7 | 10 | 450/450 |
| `Sergeant Swordsmen` | `infantry/heavy` | 60/1 | 5/4/6/6/4 | 8 | 300/300 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 3/3/4/3/7 | 8 | 350/350 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 10/4/9/9/3 | 14 | 700/700 |
| `Armenian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/7/3 | 11 | 750/750 |
| `Templar Crossbowmen` | `infantry/missile` | 60/1 | 10/3/5/5/7 | 13 | 800/250 |
| `Acontistae` | `infantry/skirmish` | 48/1 | 9/1/0/4/2 | 5 | 200/100 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/4/7/3 | 10 | 500/150 |
| `Greek Bodyguard` | `cavalry/heavy` | 12/1 | 6/12/18/8/6 | 18 | 1100/0 |
| `Castrophilakae` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 11 | 750/200 |
| `Cavalarii` | `cavalry/heavy` | 24/1 | 4/12/9/4/5 | 12 | 800/220 |
| `Contaratoi` | `infantry/spearmen` | 80/1 | 3/2/3/2/6 | 8 | 450/160 |
| `Italian Crossbowmen` | `infantry/missile` | 60/1 | 9/2/4/3/0 | 8 | 600/180 |
| `Latin Handgunners` | `infantry/skirmish` | 60/1 | 11/2/7/7/0 | 8 | 650/650 |
| `Mourtatoi` | `infantry/missile` | 60/1 | 6/2/8/6/4 | 14 | 850/250 |
| `Pronoiarii` | `cavalry/heavy` | 24/1 | 8/12/18/6/4 | 16 | 1400/800 |
| `Scholarii` | `cavalry/heavy` | 32/1 | 8/14/18/8/4 | 17 | 1600/350 |
| `Scoutatoi` | `infantry/spearmen` | 80/1 | 4/4/8/3/6 | 14 | 750/200 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 800/220 |
| `Skythikoi` | `cavalry/skirmish` | 24/1 | 5/3/5/3/3 | 9 | 450/450 |
| `Spartharii tou Vasileos` | `infantry/heavy` | 60/1 | 11/4/12/9/4 | 16 | 900/300 |
| `Stratiotae` | `cavalry/light` | 24/1 | 4/9/4/3/5 | 13 | 700/200 |
| `Toxotae` | `infantry/missile` | 60/1 | 4/2/5/4/3 | 7 | 550/160 |
| `Menaulatoi` | `infantry/spearmen` | 80/1 | 5/3/9/7/0 | 12 | 850/220 |
| `Pronoia Infantry` | `infantry/heavy` | 60/1 | 9/4/10/6/4 | 14 | 850/400 |
| `Elite Varangian Axemen` | `infantry/heavy` | 60/1 | 23/7/12/10/4 | 17 | 900/350 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/3 | 8 | 700/700 |
| `Georgian Noble Archers` | `cavalry/missile` | 32/1 | 5/5/8/6/4 | 14 | 1200/600 |
| `Dismounted Georgian Noble Archers` | `infantry/missile` | 60/1 | 5/2/8/6/4 | 12 | 850/250 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Tzangratores` | `infantry/missile` | 60/1 | 8/1/3/3/0 | 5 | 400/140 |
| `Bulgarian Guards` | `infantry/heavy` | 60/1 | 17/6/11/7/0 | 15 | 850/250 |
| `Frankish Knights` | `cavalry/heavy` | 24/1 | 10/16/15/5/4 | 15 | 850/850 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `Scoutatoig` | `infantry/spearmen` | 80/1 | 4/4/8/3/6 | 14 | 0/0 |
| `Scoutatoi Swordsmeng` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 0/0 |
| `Archontopoulai` | `cavalry/heavy` | 24/1 | 4/8/14/1/3 | 12 | 935/115 |
| `Archontopoulai Halberd` | `cavalry/heavy` | 24/1 | 19/5/13/4/3 | 12 | 1000/180 |
| `Byzantine Hoplite` | `infantry/spearmen` | 60/1 | 7/2/10/9/5 | 16 | 850/250 |
| `Byzantine Legion Cavalry` | `cavalry/heavy` | 32/1 | 8/14/18/8/4 | 17 | 1600/350 |
| `Byzantine Legionnaire` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 800/220 |
| `Byzantine Praetorian Guard` | `infantry/spearmen` | 60/1 | 13/2/10/9/5 | 16 | 850/250 |
| `Byzantium Royal Guards Axe` | `infantry/heavy` | 60/1 | 23/7/13/10/3 | 17 | 900/350 |
| `Byzantium Royal Swordsmen` | `infantry/heavy` | 60/1 | 23/7/13/10/3 | 17 | 900/350 |
| `Greek Knights` | `cavalry/heavy` | 24/1 | 8/12/12/6/4 | 16 | 1200/600 |
| `Latinikon` | `cavalry/heavy` | 24/1 | 5/12/10/2/5 | 12 | 785/785 |
| `Mounted Acritae` | `cavalry/skirmish` | 24/1 | 11/6/2/3/3 | 11 | 310/190 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Knights of St Olga` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/600 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |

</details>

<details><summary><code>cumans</code>（76 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/7/9/0 | 12 | 850/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Papal Guard` | `infantry/spearmen` | 80/1 | 8/4/7/5/7 | 15 | 850/250 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/3/3/7 | 8 | 350/180 |
| `Swiss Guard` | `infantry/heavy` | 60/1 | 20/7/10/11/0 | 17 | 900/350 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/0/3/2 | 10 | 450/180 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/2/7/2 | 8 | 500/150 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `Janissary Heavy Inf` | `infantry/heavy` | 60/1 | 19/7/9/8/3 | 15 | 800/250 |
| `Dismounted Khagan Druzhina` | `infantry/spearmen` | 80/1 | 5/4/7/4/5 | 12 | 650/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Templar Axemen` | `infantry/heavy` | 15/1 | 19/7/9/8/0 | 18 | 750/120 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 19/3/3/5/0 | 12 | 750/250 |
| `Junior Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/4 | 11 | 850/220 |
| `Templar Crossbowmen` | `infantry/missile` | 60/1 | 10/3/5/5/7 | 13 | 800/250 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/9/8/3/4 | 10 | 600/200 |
| `Cuman Bodyguard` | `cavalry/heavy` | 12/1 | 6/12/16/6/4 | 16 | 530/0 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/3 | 8 | 500/140 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/4/7/3 | 10 | 500/150 |
| `Menaulatoi` | `infantry/spearmen` | 80/1 | 5/3/9/7/0 | 12 | 850/220 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/3 | 8 | 700/700 |
| `Dismounted Georgian Nobles` | `infantry/heavy` | 48/1 | 10/4/10/8/4 | 15 | 800/400 |
| `Georgian Noble Archers` | `cavalry/missile` | 32/1 | 5/5/8/6/4 | 14 | 1200/600 |
| `Georgian Nobles` | `cavalry/heavy` | 24/1 | 10/14/10/7/5 | 18 | 1200/600 |
| `Dismounted Georgian Noble Archers` | `infantry/missile` | 60/1 | 5/2/8/6/4 | 12 | 850/250 |
| `Georgian Archers` | `infantry/missile` | 60/1 | 4/2/7/6/3 | 9 | 650/200 |
| `Georgian Heavy Spearmen` | `infantry/spearmen` | 80/1 | 4/4/8/4/6 | 12 | 800/200 |
| `Georgian Heavy Infantry` | `infantry/heavy` | 60/1 | 9/4/8/6/5 | 13 | 850/250 |
| `Georgian Cavalry` | `cavalry/heavy` | 32/1 | 4/4/7/5/5 | 13 | 800/220 |
| `Georgian Aznaur` | `infantry/heavy` | 60/1 | 16/5/11/6/0 | 12 | 850/220 |
| `Georgian Lancers` | `cavalry/heavy` | 24/1 | 8/12/8/5/5 | 13 | 800/220 |
| `EE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/7/6/4 | 13 | 700/220 |
| `Dismounted Spanish Knights` | `infantry/heavy` | 48/1 | 10/5/10/8/3 | 15 | 800/400 |
| `Catalan Knights` | `cavalry/heavy` | 24/1 | 5/16/16/6/4 | 14 | 1500/300 |
| `Georgian Infantry` | `infantry/light` | 60/1 | 7/3/5/6/5 | 11 | 400/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `Aldari` | `cavalry/light` | 32/1 | 7/8/5/4/3 | 12 | 595/265 |
| `Dismounted Bekh Druzhina` | `infantry/missile` | 48/1 | 6/3/4/9/3 | 15 | 820/400 |
| `Behk Druzhina` | `cavalry/missile` | 32/1 | 6/5/4/4/3 | 16 | 1375/665 |
| `Khagan Druzhina` | `cavalry/heavy` | 32/1 | 9/8/7/5/3 | 16 | 775/480 |
| `Kasogi` | `infantry/light` | 60/1 | 2/1/2/3/3 | 5 | 165/115 |
| `Dismounted Cuman Militia` | `infantry/skirmish` | 48/1 | 3/1/0/6/3 | 9 | 290/120 |
| `Cuman Horse Militia` | `cavalry/skirmish` | 32/1 | 2/5/0/1/3 | 7 | 515/150 |
| `G Royal Guard` | `cavalry/heavy` | 32/1 | 8/14/16/8/4 | 17 | 1600/350 |
| `Kasogi Senior Militia` | `infantry/spearmen` | 80/1 | 2/2/5/2/5 | 8 | 320/180 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Knights of St Olga` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/600 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>denmark</code>（95 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 15 | 710/150 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 7/4/5/1/5 | 15 | 700/400 |
| `Armored Clergy` | `cavalry/heavy` | 32/1 | 9/3/15/2/3 | 15 | 850/150 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Border Horse` | `cavalry/light` | 24/1 | 4/9/2/2/0 | 10 | 250/100 |
| `Hobilars` | `cavalry/light` | 24/1 | 4/8/2/3/0 | 10 | 240/110 |
| `Scouts` | `cavalry/light` | 24/1 | 3/7/2/1/3 | 8 | 250/120 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Highland Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 11 | 250/100 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/7/5/7 | 11 | 800/220 |
| `Norse Archers` | `infantry/missile` | 60/1 | 3/2/5/4/4 | 10 | 400/180 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/7 | 8 | 700/700 |
| `Mercenary Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/6/0 | 7 | 400/400 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/2/5/5 | 12 | 600/160 |
| `Highland Pikemen` | `infantry/spearmen` | 80/1 | 3/3/2/6/0 | 11 | 500/180 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Swordstaff Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/0 | 9 | 500/160 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 7/4/5/7/5 | 13 | 600/220 |
| `Norse Axemen` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `Obudshaer` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 48/1 | 11/6/11/8/3 | 17 | 800/400 |
| `Dismounted Huscarls` | `infantry/heavy` | 60/1 | 8/3/5/5/5 | 16 | 750/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted Armored Clergy` | `infantry/heavy` | 48/1 | 17/6/11/5/5 | 14 | 700/140 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/3 | 11 | 700/700 |
| `Noble Hirdsmen` | `infantry/heavy` | 60/1 | 21/8/10/10/4 | 16 | 900/300 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Prussian Auxillia` | `cavalry/missile` | 24/1 | 11/5/4/1/3 | 9 | 500/180 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Axemen` | `infantry/heavy` | 48/1 | 7/4/4/6/0 | 8 | 255/255 |
| `Danish Royal Knights` | `cavalry/heavy` | 24/1 | 7/15/22/6/4 | 16 | 2500/450 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Norse Beserker` | `infantry/heavy` | 10/2 | 20/9/7/10/0 | 16 | 900/300 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Shield Maidens` | `infantry/skirmish` | 80/1 | 9/2/6/3/8 | 11 | 650/220 |
| `Wolf Legion` | `infantry/spearmen` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |

</details>

<details><summary><code>eastern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |

</details>

<details><summary><code>egypt</code>（74 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Desert Cavalry` | `cavalry/skirmish` | 24/1 | 10/5/0/2/2 | 5 | 320/120 |
| `Bedouin Cavalry` | `cavalry/light` | 24/1 | 7/9/3/3/4 | 9 | 500/500 |
| `Bedouin Camel Riders` | `cavalry/skirmish` | 24/1 | 11/6/3/4/0 | 9 | 350/350 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 6/9/4/5/3 | 12 | 600/180 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 9/9/9/9/0 | 16 | 900/450 |
| `Royal Mamluks` | `cavalry/heavy` | 32/1 | 6/12/16/6/4 | 18 | 1300/650 |
| `Camel Gunners` | `cavalry/skirmish` | 32/1 | 22/4/3/3/0 | 10 | 750/250 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/13/12/5/4 | 12 | 800/800 |
| `ME Bodyguard` | `cavalry/heavy` | 12/1 | 8/12/15/8/4 | 18 | 520/0 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/3 | 9 | 450/450 |
| `Ottoman Infantry` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 15 | 850/250 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Desert Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 7 | 450/150 |
| `ME Hand Gunners2` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 670/225 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/4/4 | 7 | 450/140 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 400/160 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Nubian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/1/5/4 | 11 | 350/120 |
| `Sudanese Tribesmen` | `infantry/light` | 60/1 | 10/3/1/7/2 | 8 | 400/400 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/7/3 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 4/3/7/4/4 | 11 | 600/300 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/6/3/6 | 9 | 500/160 |
| `Arab Swordsmen` | `infantry/heavy` | 60/1 | 6/4/5/7/3 | 11 | 550/180 |
| `Arab Spearmen` | `infantry/spearmen` | 80/1 | 4/3/5/6/5 | 11 | 750/220 |
| `Tabardariyya` | `infantry/heavy` | 60/1 | 21/7/9/9/0 | 15 | 850/280 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Templar Halberdiers` | `infantry/heavy` | 60/1 | 15/6/11/6/0 | 13 | 850/250 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Dismounted Hasham` | `infantry/heavy` | 60/1 | 9/4/8/9/3 | 15 | 800/220 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `Sudanese Gunners` | `infantry/skirmish` | 60/1 | 20/1/0/5/0 | 9 | 750/200 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Desert Raiders` | `infantry/light` | 60/1 | 4/3/2/6/2 | 10 | 500/150 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 10/4/9/9/3 | 14 | 700/700 |
| `Armenian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/7/3 | 11 | 750/750 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/3 | 14 | 700/350 |
| `Khassaki` | `cavalry/heavy` | 32/1 | 7/12/16/6/4 | 18 | 2400/400 |
| `Al Haqa Infantry` | `infantry/heavy` | 60/1 | 8/4/8/6/3 | 13 | 750/200 |
| `Armored Horsearchers` | `cavalry/missile` | 32/1 | 6/6/18/7/0 | 12 | 1200/300 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 32/1 | 10/8/14/6/4 | 16 | 1200/600 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/4/7/3 | 10 | 500/150 |
| `Mamluk Foot Archers` | `infantry/missile` | 60/1 | 5/1/8/6/4 | 15 | 850/250 |
| `Iraq Heavy Archers` | `infantry/missile` | 60/1 | 5/1/8/6/3 | 13 | 850/250 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/3 | 8 | 700/700 |
| `Sudanese Mercenaries` | `infantry/heavy` | 60/1 | 16/7/8/7/0 | 12 | 750/750 |
| `Ayyubid Infantry` | `infantry/heavy` | 60/1 | 8/4/10/5/4 | 14 | 800/220 |
| `ME Caravan Guard` | `infantry/missile` | 60/1 | 3/3/6/5/4 | 13 | 700/220 |
| `Berber Arquebusiers` | `infantry/skirmish` | 60/1 | 22/4/4/9/0 | 15 | 750/250 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `ME Hand Gunners2g` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 80/1 | 5/4/4/4/5 | 13 | 495/180 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 4/3/5/7/2 | 18 | 600/200 |
| `great knights arab` | `cavalry/heavy` | 32/1 | 7/14/13/6/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `ME Archer Militia` | `infantry/skirmish` | 48/1 | 1/1/0/0/0 | 3 | 320/130 |
| `Muslim Horse Archers Guild` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 6/1/0/6/2 | 9 | 365/225 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `African Mandekalu Scouts` | `cavalry/light` | 32/1 | 1/5/0/4/5 | 5 | 380/130 |

</details>

<details><summary><code>england</code>（113 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `English Knights` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Gendarmes` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Border Horse` | `cavalry/light` | 24/1 | 4/9/2/2/0 | 10 | 250/100 |
| `Hobilars` | `cavalry/light` | 24/1 | 4/8/2/3/0 | 10 | 240/110 |
| `Scouts` | `cavalry/light` | 24/1 | 3/7/2/1/3 | 8 | 250/120 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Longbowmen` | `infantry/missile` | 60/1 | 5/2/2/6/2 | 11 | 700/220 |
| `Yeoman Archers` | `infantry/missile` | 60/1 | 7/2/2/8/2 | 13 | 800/280 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Dismounted Longbowmen` | `infantry/missile` | 60/1 | 8/3/6/8/2 | 15 | 850/300 |
| `Welsh Longbowmen` | `infantry/missile` | 60/1 | 5/1/0/2/2 | 8 | 500/500 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/2/5/5 | 12 | 600/160 |
| `Highland Pikemen` | `infantry/spearmen` | 80/1 | 3/3/2/6/0 | 11 | 500/180 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Mercenary Spearmen` | `infantry/spearmen` | 80/1 | 4/4/7/2/8 | 8 | 600/600 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Noble Pikemen` | `infantry/spearmen` | 80/1 | 7/5/12/8/0 | 16 | 850/400 |
| `Armored Swordsmen` | `infantry/heavy` | 60/1 | 11/4/11/8/3 | 15 | 850/250 |
| `Billmen` | `infantry/heavy` | 60/1 | 12/6/6/7/0 | 11 | 550/180 |
| `Heavy Billmen` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `Highland Nobles` | `infantry/heavy` | 15/1 | 22/7/8/9/0 | 16 | 850/250 |
| `Militia Serjeants` | `infantry/heavy` | 60/1 | 9/5/4/5/0 | 8 | 400/160 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted English Knights` | `infantry/heavy` | 48/1 | 22/7/11/7/0 | 16 | 800/400 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Macemen` | `infantry/light` | 60/1 | 5/3/5/6/5 | 12 | 550/180 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Archer Militia` | `infantry/missile` | 60/1 | 2/1/0/0/0 | 5 | 310/125 |
| `Heavy Burgundian Crossbowmen` | `infantry/missile` | 60/1 | 13/2/7/4/7 | 11 | 850/250 |
| `Burgundian Knights` | `cavalry/heavy` | 32/1 | 10/14/15/5/3 | 18 | 1500/750 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 8/14/11/7/3 | 16 | 1400/350 |
| `Coustillier` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Norman Cavalry` | `infantry/heavy` | 48/1 | 7/4/6/6/5 | 14 | 505/360 |
| `Ducal Cavalryy` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `Ducal Longbowmen` | `infantry/missile` | 60/1 | 8/3/6/8/2 | 13 | 850/300 |
| `Euro Ducal Cavalry` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Foot Coustillier` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `Knights of the Garter` | `cavalry/heavy` | 24/1 | 7/3/21/5/5 | 16 | 1400/200 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Horseboys` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Irish Footmen` | `infantry/heavy` | 60/1 | 11/4/11/8/3 | 15 | 850/250 |
| `Lords Retinue` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Morgannwg Spearmen` | `infantry/spearmen` | 80/1 | 4/4/6/5/7 | 11 | 650/160 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Norman Cavalry` | `cavalry/heavy` | 24/1 | 5/12/6/2/5 | 15 | 790/450 |
| `Norman Serjeants` | `infantry/spearmen` | 60/1 | 3/3/4/3/7 | 12 | 280/205 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Rhyfelwyr` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Royal Guards of England` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Royal Scottish Pikemen` | `infantry/spearmen` | 80/1 | 7/5/12/8/0 | 16 | 850/400 |
| `Saethwyr` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 13 | 850/300 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `The Black Prince Entourage` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Ulster Swordsmen` | `infantry/heavy` | 15/1 | 22/7/8/9/0 | 16 | 850/250 |
| `Teulu` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Wynguard Footmen` | `infantry/heavy` | 60/1 | 8/3/5/5/5 | 16 | 750/350 |
| `Wynguard Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 13 | 850/300 |

</details>

<details><summary><code>france</code>（123 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `French Feudal Knights` | `cavalry/heavy` | 24/1 | 9/12/8/4/5 | 18 | 1300/600 |
| `English Knights` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `French Chivalric Knights` | `cavalry/heavy` | 32/1 | 10/14/14/5/3 | 18 | 1400/700 |
| `Gendarmes` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Longbowmen` | `infantry/missile` | 60/1 | 5/2/2/6/2 | 11 | 700/220 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Scots Guard` | `infantry/missile` | 60/1 | 7/3/11/6/2 | 14 | 850/300 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Lancers` | `cavalry/heavy` | 32/1 | 8/16/26/6/0 | 16 | 2400/500 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Dismounted Longbowmen` | `infantry/missile` | 60/1 | 8/3/6/8/2 | 15 | 850/300 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Armored Sergeants` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Aventuros` | `infantry/spearmen` | 80/1 | 6/6/9/5/2 | 15 | 850/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Highland Nobles` | `infantry/heavy` | 15/1 | 22/7/8/9/0 | 16 | 850/250 |
| `Voulgier` | `infantry/heavy` | 60/1 | 15/5/8/6/2 | 11 | 800/220 |
| `Partisan Militia` | `infantry/heavy` | 60/1 | 8/4/4/6/2 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted English Knights` | `infantry/heavy` | 48/1 | 22/7/11/7/0 | 16 | 800/400 |
| `Dismounted Noble Knights` | `infantry/heavy` | 48/1 | 13/7/11/7/4 | 16 | 800/400 |
| `Free Company Men at Arms` | `infantry/heavy` | 60/1 | 15/7/11/6/0 | 10 | 700/700 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `Noble Knights` | `cavalry/heavy` | 32/1 | 10/14/15/5/3 | 18 | 1500/750 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Swiss Halberdiers` | `infantry/heavy` | 60/1 | 19/6/10/10/0 | 16 | 950/950 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Flemish Pikemen` | `infantry/spearmen` | 80/1 | 3/4/5/6/0 | 11 | 600/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Arbalesters` | `infantry/missile` | 60/1 | 10/1/3/3/0 | 8 | 600/600 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Conto Crossbowmen` | `infantry/missile` | 60/1 | 13/3/8/7/0 | 13 | 850/250 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `French Arbalesters` | `infantry/missile` | 60/1 | 14/3/9/6/0 | 13 | 850/300 |
| `French Arquebusiers` | `infantry/skirmish` | 60/1 | 17/1/8/4/0 | 9 | 600/200 |
| `French Pikemen` | `infantry/spearmen` | 80/1 | 3/4/8/6/0 | 11 | 800/250 |
| `Berrovieri_Raider Infantry` | `infantry/light` | 60/1 | 4/3/5/5/4 | 9 | 500/180 |
| `Frankish Knights` | `cavalry/heavy` | 24/1 | 10/16/15/5/4 | 15 | 850/850 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Brabant Arquebusiers` | `infantry/skirmish` | 60/1 | 17/1/8/4/0 | 9 | 600/200 |
| `Brabant Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Brabant Pikemen` | `infantry/spearmen` | 80/1 | 4/5/8/6/0 | 16 | 850/400 |
| `Breton Spearmen` | `infantry/spearmen` | 80/1 | 11/1/8/2/7 | 11 | 700/220 |
| `Heavy Burgundian Crossbowmen` | `infantry/missile` | 60/1 | 13/2/7/4/7 | 11 | 850/250 |
| `Burgundian Knights` | `cavalry/heavy` | 32/1 | 10/14/15/5/3 | 18 | 1500/750 |
| `Burgundian Men at Arms` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `Burgundian Militia` | `infantry/light` | 60/1 | 6/3/5/6/5 | 11 | 400/150 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 8/14/11/7/3 | 16 | 1400/350 |
| `Coustillier` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted French Archers` | `infantry/missile` | 60/1 | 4/2/6/4/0 | 9 | 765/125 |
| `Dismounted French Chivalric Knights` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `Dismounted French Royal Knights` | `infantry/heavy` | 48/1 | 20/7/11/6/0 | 16 | 800/400 |
| `Ducal Cavalryy` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `Ducal Longbowmen` | `infantry/missile` | 60/1 | 8/3/6/8/2 | 13 | 850/300 |
| `Ducal Voulgier` | `infantry/heavy` | 60/1 | 15/5/8/6/2 | 11 | 800/220 |
| `Euro Ducal Cavalry` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Foot Coustillier` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `French Comte Halberdiers` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `French Royal Knights` | `cavalry/heavy` | 32/1 | 8/16/26/6/0 | 16 | 2400/500 |
| `French Royal Musketeer` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Knights of the Garter` | `cavalry/heavy` | 24/1 | 7/3/21/5/5 | 16 | 1400/200 |
| `Gascony Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/6/0 | 7 | 400/400 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Maidens of Orleans` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `Jean Fler De Louis Infante` | `infantry/light` | 60/1 | 6/3/5/6/5 | 11 | 400/150 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Royal Guards of England` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Toulouse Crossbowmen` | `infantry/missile` | 60/1 | 13/2/7/4/7 | 11 | 850/250 |
| `Toulouse Knights` | `cavalry/heavy` | 32/1 | 10/14/15/5/3 | 18 | 1500/750 |
| `Ulster Swordsmen` | `infantry/heavy` | 15/1 | 22/7/8/9/0 | 16 | 850/250 |
| `Teulu` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |

</details>

<details><summary><code>hre</code>（120 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Imperial Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Gothic Knights` | `cavalry/heavy` | 24/1 | 9/16/24/6/4 | 14 | 2400/400 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Early Reiters` | `cavalry/skirmish` | 24/1 | 18/4/25/4/0 | 14 | 1100/300 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Doppelsoldner` | `infantry/heavy` | 60/1 | 22/7/9/9/0 | 14 | 900/300 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/1/5/3/7 | 9 | 650/200 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/7/5/7 | 11 | 800/220 |
| `Free Company Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/2 | 8 | 700/700 |
| `Armored Sergeants` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/3/6/3/8 | 11 | 650/220 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Zweihander` | `infantry/heavy` | 60/1 | 17/7/8/9/0 | 13 | 750/220 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 48/1 | 9/3/12/7/3 | 15 | 800/400 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 48/1 | 8/3/11/7/3 | 12 | 600/600 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Swiss Halberdiers` | `infantry/heavy` | 60/1 | 19/6/10/10/0 | 16 | 950/950 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/4/4/7 | 10 | 450/450 |
| `Sergeant Swordsmen` | `infantry/heavy` | 60/1 | 5/4/6/6/4 | 8 | 300/300 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Dismounted Gothic Knights` | `infantry/heavy` | 48/1 | 22/7/17/8/0 | 15 | 850/400 |
| `Prussian Auxillia` | `cavalry/missile` | 24/1 | 11/5/4/1/3 | 9 | 500/180 |
| `Landsknecht` | `infantry/spearmen` | 80/1 | 5/4/9/6/0 | 14 | 850/300 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Saxon Halberdiers` | `infantry/heavy` | 60/1 | 9/5/6/7/0 | 11 | 400/160 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Archontopoulai Halberd` | `cavalry/heavy` | 24/1 | 19/5/13/4/3 | 12 | 1000/180 |
| `Austrian Guard Halberdiers` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Austrian Royal Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Austrian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Brabant Arquebusiers` | `infantry/skirmish` | 60/1 | 17/1/8/4/0 | 9 | 600/200 |
| `Brabant Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Brabant Pikemen` | `infantry/spearmen` | 80/1 | 4/5/8/6/0 | 16 | 850/400 |
| `Bavarian Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Duke Schwarzenbergs Korps` | `cavalry/heavy` | 32/1 | 10/14/15/5/3 | 19 | 1500/750 |
| `Heavy Burgundian Crossbowmen` | `infantry/missile` | 60/1 | 13/2/7/4/7 | 11 | 850/250 |
| `Burgundian Knights` | `cavalry/heavy` | 32/1 | 10/14/15/5/3 | 18 | 1500/750 |
| `Burgundian Men at Arms` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `Coustillier` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Austrian Royal Knights` | `infantry/heavy` | 48/1 | 15/6/11/8/3 | 17 | 800/400 |
| `Dismounted Teutonic Knights` | `infantry/heavy` | 48/1 | 9/3/12/7/3 | 15 | 800/400 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Foot Coustillier` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `Forlorn Hope` | `infantry/heavy` | 24/1 | 9/5/9/4/0 | 8 | 190/40 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Greek Knights` | `cavalry/heavy` | 24/1 | 8/12/12/6/4 | 16 | 1200/600 |
| `Griffin Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | 60/1 | 30/3/2/10/0 | 15 | 800/220 |
| `Landsknecht Halberdiers` | `infantry/heavy` | 60/1 | 19/7/12/9/0 | 13 | 900/300 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Lorraine Longbowmen` | `infantry/missile` | 60/1 | 6/2/8/4/4 | 22 | 1200/420 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Maximilian Knights` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Saxon Axemen` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `Saxon Ritters` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Swiss Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Swiss Men at Arms` | `infantry/heavy` | 60/1 | 22/7/10/8/0 | 13 | 850/220 |
| `Teuton Zweihander` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `Trier Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Trier Guards` | `infantry/heavy` | 48/1 | 13/7/11/7/4 | 16 | 800/400 |

</details>

<details><summary><code>hungary</code>（101 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 6/14/13/4/5 | 16 | 1200/600 |
| `Royal Banderium` | `cavalry/heavy` | 24/1 | 7/14/20/5/5 | 18 | 2400/400 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Hussars` | `cavalry/light` | 32/1 | 7/14/7/5/4 | 16 | 700/280 |
| `Albanian Cavalry` | `cavalry/light` | 24/1 | 5/9/5/3/3 | 9 | 400/400 |
| `Magyar Cavalry` | `cavalry/skirmish` | 32/1 | 5/6/4/3/2 | 10 | 500/210 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/4/2/7 | 6 | 550/190 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Bosnian Archers` | `infantry/missile` | 60/1 | 4/3/5/5/3 | 8 | 550/180 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/4/1/9 | 8 | 340/180 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 48/1 | 9/4/11/7/5 | 15 | 800/400 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `Hungarian Nobles` | `cavalry/missile` | 24/1 | 6/5/5/6/3 | 14 | 950/500 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/4/4/7 | 10 | 450/450 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Boyars` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/450 |
| `Heavy Boyars` | `cavalry/heavy` | 24/1 | 9/12/18/5/5 | 16 | 2200/500 |
| `Dismounted Boyars` | `infantry/heavy` | 48/1 | 10/5/11/7/4 | 15 | 850/400 |
| `Skythikoi` | `cavalry/skirmish` | 24/1 | 5/3/5/3/3 | 9 | 450/450 |
| `Toxotae` | `infantry/missile` | 60/1 | 4/2/5/4/3 | 7 | 550/160 |
| `Landsknecht` | `infantry/spearmen` | 80/1 | 5/4/9/6/0 | 14 | 850/300 |
| `Foot Condottieri` | `infantry/heavy` | 60/1 | 17/6/12/7/0 | 13 | 850/250 |
| `Hungarian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `H Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/4/9/3/8 | 11 | 850/220 |
| `H Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/1/5/2/7 | 9 | 700/220 |
| `Bosnian Macemen` | `infantry/light` | 60/1 | 3/3/4/5/4 | 9 | 500/150 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Hungarian Hook Gunners` | `infantry/skirmish` | 60/1 | 18/1/9/5/0 | 9 | 600/200 |
| `Armati Halberdiers` | `infantry/heavy` | 60/1 | 16/6/13/7/0 | 15 | 850/250 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Austrian Guard Halberdiers` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Austrian Royal Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Austrian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Battlefield Assassins` | `infantry/light` | 24/1 | 10/4/2/11/3 | 17 | 550/150 |
| `Bavarian Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Austrian Royal Knights` | `infantry/heavy` | 48/1 | 15/6/11/8/3 | 17 | 800/400 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Hussite Halberdiers` | `infantry/heavy` | 60/1 | 10/6/7/10/0 | 13 | 450/450 |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | 60/1 | 11/1/5/5/8 | 12 | 400/400 |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | 60/1 | 21/2/5/5/8 | 12 | 400/400 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Slav Levies` | `infantry/light` | 60/1 | 1/1/0/1/7 | 5 | 185/85 |

</details>

<details><summary><code>jerusalem</code>（90 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Frankish Swordsmen` | `infantry/light` | 60/1 | 8/5/6/7/0 | 11 | 500/160 |
| `Armored Sergeants` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/0/3/2 | 10 | 450/180 |
| `Turkopoles` | `cavalry/skirmish` | 24/1 | 4/4/3/3/2 | 7 | 500/180 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/2/7/2 | 8 | 500/150 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Templar Halberdiers` | `infantry/heavy` | 60/1 | 15/6/11/6/0 | 13 | 850/250 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Templar Guard` | `infantry/heavy` | 60/1 | 22/8/13/8/0 | 18 | 850/180 |
| `Templar Squires` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 14 | 700/140 |
| `Templar Axemen` | `infantry/heavy` | 15/1 | 19/7/9/8/0 | 18 | 750/120 |
| `Noble Spearmen` | `infantry/spearmen` | 80/1 | 4/4/7/3/7 | 14 | 700/120 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Knights of Jerusalem` | `cavalry/heavy` | 32/1 | 10/12/11/5/4 | 17 | 1400/220 |
| `Templar Confrere Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Constable of Jerusalem` | `cavalry/heavy` | 32/1 | 12/14/18/6/4 | 17 | 2500/450 |
| `Dismounted Knights Of Jerusalem` | `infantry/heavy` | 60/1 | 10/4/11/5/4 | 16 | 800/150 |
| `Templar Sergeant` | `infantry/spearmen` | 80/1 | 4/3/4/3/7 | 12 | 400/100 |
| `Templar Crossbowmen` | `infantry/missile` | 60/1 | 10/3/5/5/7 | 13 | 800/250 |
| `Edessan Guard` | `infantry/heavy` | 60/1 | 9/5/8/7/3 | 13 | 800/220 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 24/7/10/9/0 | 18 | 900/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Syrian Auxilliaries` | `infantry/light` | 60/1 | 3/2/1/6/3 | 8 | 200/100 |
| `Templar Longbowmen` | `infantry/missile` | 60/1 | 7/2/6/6/2 | 11 | 850/250 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted French Archers` | `infantry/missile` | 60/1 | 4/2/6/4/0 | 9 | 765/125 |
| `Dismounted Knights of Antioch` | `infantry/heavy` | 48/1 | 11/5/7/8/0 | 16 | 760/180 |
| `Dismounted Norman Cavalry` | `infantry/heavy` | 48/1 | 7/4/6/6/5 | 14 | 505/360 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Flagellants` | `infantry/light` | 48/1 | 1/1/0/5/2 | 14 | 130/130 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of Antioch` | `cavalry/heavy` | 24/1 | 8/12/8/3/3 | 17 | 1115/200 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Norman Cavalry` | `cavalry/heavy` | 24/1 | 5/12/6/2/5 | 15 | 790/450 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Pisan and Geonese sailors` | `infantry/light` | 60/1 | 4/3/0/4/0 | 8 | 145/145 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |

</details>

<details><summary><code>kievan_rus</code>（56 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `Druzhina` | `cavalry/heavy` | 24/1 | 5/12/8/5/4 | 14 | 750/200 |
| `EE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/19/7/6 | 18 | 800/0 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/8/9/8/3 | 18 | 530/0 |
| `Chude Militia` | `infantry/skirmish` | 60/1 | 11/1/4/4/3 | 8 | 300/120 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/7/9/0 | 12 | 850/250 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/3/3/7 | 8 | 350/180 |
| `Dismounted Druzhina` | `infantry/heavy` | 60/1 | 8/4/8/4/5 | 13 | 700/200 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `Luchniki` | `infantry/missile` | 60/1 | 5/2/7/6/4 | 13 | 850/250 |
| `Scandinavian Guard` | `infantry/heavy` | 60/1 | 22/7/9/8/0 | 15 | 850/300 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 19/3/3/5/0 | 12 | 750/250 |
| `Junior Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/4 | 11 | 850/220 |
| `Slavic Javelinmen` | `infantry/heavy` | 60/1 | 12/3/8/6/3 | 12 | 850/250 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/3 | 11 | 700/700 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/3 | 8 | 500/140 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `Boyars` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/450 |
| `Heavy Boyars` | `cavalry/heavy` | 24/1 | 9/12/18/5/5 | 16 | 2200/500 |
| `Polotsk Boyar Druzhina` | `cavalry/skirmish` | 24/1 | 12/6/7/4/5 | 15 | 650/250 |
| `Dismounted Boyars` | `infantry/heavy` | 48/1 | 10/5/11/7/4 | 15 | 850/400 |
| `Dismounted Junior Druzhina` | `infantry/missile` | 60/1 | 4/3/6/5/4 | 13 | 650/200 |
| `Junior Druzhina` | `cavalry/missile` | 24/1 | 4/6/6/5/4 | 12 | 650/220 |
| `Kievan Palace Guard` | `infantry/spearmen` | 60/1 | 17/6/13/9/0 | 15 | 850/250 |
| `Luchniki Horsemen` | `cavalry/missile` | 32/1 | 6/6/7/6/4 | 12 | 900/250 |
| `Repeater Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/4/3 | 10 | 850/250 |
| `Mercenary Rus Cavalry` | `cavalry/heavy` | 24/1 | 7/8/5/6/4 | 14 | 650/650 |
| `Mercenary Rus Swordsmen` | `infantry/heavy` | 60/1 | 8/4/7/8/5 | 15 | 750/750 |
| `EE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/7/6/4 | 13 | 700/220 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `Axemen` | `infantry/heavy` | 48/1 | 7/4/4/6/0 | 8 | 255/255 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Knights of St Olga` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/600 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Senior Mounted Militia` | `cavalry/heavy` | 24/1 | 2/8/5/1/5 | 8 | 325/170 |

</details>

<details><summary><code>kwarezm</code>（60 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Dismounted Druzhina` | `infantry/heavy` | 60/1 | 8/4/8/4/5 | 13 | 700/200 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/0/3/2 | 10 | 450/180 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/13/12/5/4 | 12 | 800/800 |
| `ME Bodyguard` | `cavalry/heavy` | 12/1 | 8/12/15/8/4 | 18 | 520/0 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/2/7/2 | 8 | 500/150 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `ME Hand Gunners` | `infantry/skirmish` | 60/1 | 20/4/4/8/0 | 13 | 750/200 |
| `ME Hand Gunners2` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 670/225 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/4/4 | 7 | 450/140 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/7/3 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 4/3/7/4/4 | 11 | 600/300 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/6/3/6 | 9 | 500/160 |
| `Tabardariyya` | `infantry/heavy` | 60/1 | 21/7/9/9/0 | 15 | 850/280 |
| `Dismounted Khorchi Archers` | `infantry/missile` | 48/1 | 7/2/7/6/3 | 13 | 850/250 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Dismounted Hasham` | `infantry/heavy` | 60/1 | 9/4/8/9/3 | 15 | 800/220 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `Sudanese Gunners` | `infantry/skirmish` | 60/1 | 20/1/0/5/0 | 9 | 750/200 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 10/4/9/9/3 | 14 | 700/700 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/3 | 14 | 700/350 |
| `Persian Lancers` | `cavalry/heavy` | 32/1 | 8/9/5/5/4 | 10 | 650/220 |
| `Sibyan al Khass` | `cavalry/missile` | 32/1 | 6/6/6/6/4 | 14 | 800/250 |
| `Persian Archers` | `infantry/missile` | 60/1 | 5/2/6/6/0 | 11 | 450/180 |
| `Armored Horsearchers` | `cavalry/missile` | 32/1 | 6/6/18/7/0 | 12 | 1200/300 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 32/1 | 10/8/14/6/4 | 16 | 1200/600 |
| `Persian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/5/6/4 | 11 | 320/180 |
| `Imperial Guard` | `cavalry/heavy` | 32/1 | 8/12/17/8/4 | 16 | 1400/700 |
| `Dismounted Imperial Guard` | `infantry/spearmen` | 80/1 | 7/5/11/6/5 | 15 | 800/400 |
| `Persian Swordsmen` | `infantry/heavy` | 60/1 | 7/3/7/6/3 | 11 | 600/180 |
| `Polotsk Boyar Druzhina` | `cavalry/skirmish` | 24/1 | 12/6/7/4/5 | 15 | 650/250 |
| `Daylami Light Infantry` | `infantry/skirmish` | 60/1 | 12/3/2/8/3 | 10 | 500/180 |
| `Daylami Axemen` | `infantry/heavy` | 60/1 | 15/7/8/8/0 | 11 | 800/220 |
| `Daylami Infantry` | `infantry/skirmish` | 60/1 | 12/3/6/9/3 | 12 | 800/250 |
| `Iraq Heavy Archers` | `infantry/missile` | 60/1 | 5/1/8/6/3 | 13 | 850/250 |
| `ME Caravan Guard` | `infantry/missile` | 60/1 | 3/3/6/5/4 | 13 | 700/220 |
| `Tarkhan Heroes` | `cavalry/heavy` | 32/1 | 8/14/18/6/4 | 18 | 1400/700 |
| `Armati Halberdiers` | `infantry/heavy` | 60/1 | 16/6/13/7/0 | 15 | 850/250 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `ME Hand Gunners2g` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 0/0 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 4/3/5/7/2 | 18 | 600/200 |
| `great knights arab` | `cavalry/heavy` | 32/1 | 7/14/13/6/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `ME Archer Militia` | `infantry/skirmish` | 48/1 | 1/1/0/0/0 | 3 | 320/130 |
| `Muslim Horse Archers Guild` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Timurid Guardsmen` | `cavalry/heavy` | 32/1 | 10/16/18/6/4 | 18 | 1400/700 |
| `Timurid Halberdier` | `infantry/heavy` | 60/1 | 16/6/12/8/0 | 15 | 850/250 |
| `timurid royal foot` | `infantry/heavy` | 60/1 | 9/4/12/8/0 | 15 | 850/250 |

</details>

<details><summary><code>lithuania</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Polish Guard` | `cavalry/heavy` | 24/1 | 7/15/22/6/4 | 16 | 2500/450 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Lith Bodyguard` | `cavalry/heavy` | 12/1 | 7/8/11/8/5 | 18 | 530/0 |
| `Lithuanian Cavalry` | `cavalry/missile` | 24/1 | 4/6/5/4/0 | 10 | 300/140 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/1/5/3/7 | 9 | 650/200 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Lithuanian Archers` | `infantry/missile` | 60/1 | 4/3/5/4/4 | 8 | 500/160 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Followers of Perkunas` | `infantry/light` | 15/1 | 15/4/1/5/0 | 10 | 500/100 |
| `Giltines Chosen` | `infantry/heavy` | 60/1 | 20/7/9/7/0 | 14 | 800/180 |
| `Ducal Axe` | `infantry/heavy` | 60/1 | 13/5/5/6/0 | 13 | 600/220 |
| `Ruthenian Archers` | `infantry/missile` | 60/1 | 5/2/4/6/4 | 9 | 700/200 |
| `Lettish Crossbowmen` | `infantry/missile` | 60/1 | 8/2/7/3/5 | 9 | 500/180 |
| `Noble Sons Cavalry` | `cavalry/heavy` | 32/1 | 12/4/7/4/4 | 14 | 800/400 |
| `Dievas Guard` | `cavalry/heavy` | 24/1 | 12/8/13/3/5 | 15 | 1000/200 |
| `Noble Cavalry` | `cavalry/heavy` | 24/1 | 9/8/8/4/5 | 16 | 900/450 |
| `Ducal Cavalry` | `cavalry/light` | 32/1 | 7/8/3/4/4 | 14 | 500/200 |
| `Lithuanian Noble Infantry` | `infantry/heavy` | 48/1 | 9/4/7/6/5 | 16 | 750/350 |
| `Baltic Spearmen` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 250/120 |
| `Ducal Spearmen` | `infantry/spearmen` | 80/1 | 3/3/5/2/7 | 11 | 450/150 |
| `L Regular Infantry` | `infantry/heavy` | 60/1 | 8/4/9/7/5 | 13 | 800/250 |
| `Late Lithuanian Spearman` | `infantry/spearmen` | 80/1 | 4/4/7/3/7 | 13 | 800/250 |
| `L Regular Cavalry` | `cavalry/heavy` | 32/1 | 7/12/9/4/6 | 16 | 1200/300 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `EE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/7/6/4 | 13 | 700/220 |
| `L Catholic Infantry` | `infantry/heavy` | 60/1 | 7/3/8/5/4 | 12 | 750/220 |
| `Lithuanian Knights` | `cavalry/heavy` | 32/1 | 8/14/11/6/4 | 18 | 1400/700 |
| `Dismounted L Knights` | `infantry/heavy` | 60/1 | 9/5/10/7/4 | 17 | 900/450 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Iron Wolves` | `infantry/heavy` | 60/1 | 19/5/10/10/4 | 16 | 900/300 |
| `L Catholic Guard` | `infantry/heavy` | 60/1 | 17/7/11/8/0 | 16 | 850/250 |
| `L Cavalry Militia` | `cavalry/missile` | 24/1 | 10/6/2/1/0 | 8 | 255/165 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Lithuanian Hammers` | `infantry/heavy` | 60/1 | 15/4/12/5/5 | 15 | 850/250 |
| `Lithuanian Noble Sons` | `infantry/heavy` | 48/1 | 12/3/5/4/5 | 13 | 470/360 |
| `Lithuanian Pagan Archers` | `cavalry/skirmish` | 32/1 | 6/6/8/4/2 | 10 | 500/210 |
| `Lithuanian Pagan Crossbow` | `infantry/missile` | 60/1 | 13/2/7/4/7 | 11 | 850/250 |
| `Lithuanian Skirmishers` | `infantry/skirmish` | 48/1 | 10/2/0/5/0 | 6 | 135/100 |
| `Lithuanian zombie` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 15 | 550/200 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>middle_eastern</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dhow` | `ship/light` | 18/1 | 5/0/0/6/0 | 15 | 510/150 |

</details>

<details><summary><code>milan</code>（93 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 5/16/22/6/4 | 14 | 2400/350 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/3 | 9 | 350/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/4/2/7 | 6 | 550/190 |
| `Genoese Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Sicilian Muslim Archers` | `infantry/missile` | 60/1 | 5/2/6/7/3 | 11 | 850/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/4/1/9 | 8 | 340/180 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 60/1 | 10/4/9/5/5 | 13 | 850/250 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Monster Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1350/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Arbalesters` | `infantry/missile` | 60/1 | 10/1/3/3/0 | 8 | 600/600 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Genoese Mariners` | `infantry/heavy` | 60/1 | 14/6/7/6/2 | 11 | 750/200 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Spadacini` | `infantry/light` | 60/1 | 4/3/4/5/7 | 11 | 400/150 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Genoese Ducal Guard` | `infantry/heavy` | 60/1 | 16/6/9/6/3 | 11 | 800/220 |
| `Genoese Arbalesters` | `infantry/missile` | 60/1 | 16/3/9/6/2 | 13 | 850/300 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 8/5/2/7/2 | 8 | 400/160 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 2/3/2/4/3 | 7 | 420/180 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 32/1 | 7/12/14/5/3 | 16 | 1100/550 |
| `Serragente Officers` | `infantry/heavy` | 60/1 | 17/6/11/6/0 | 14 | 850/400 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Carroccio Standard M` | `siege/light` | 48/1 | 5/4/4/5/7 | 16 | 375/80 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 7/4/13/7/3 | 13 | 1295/225 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Famiglia Ducale` | `cavalry/heavy` | 24/1 | 8/16/21/6/0 | 18 | 1785/750 |
| `Genoese Crossbow Militia` | `infantry/missile` | 60/1 | 13/1/5/3/7 | 9 | 650/250 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Swiss Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Swiss Men at Arms` | `infantry/heavy` | 60/1 | 22/7/10/8/0 | 13 | 850/220 |

</details>

<details><summary><code>mongols</code>（61 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `Polish Shooters` | `cavalry/light` | 32/1 | 10/12/5/5/3 | 16 | 700/220 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/13/12/5/4 | 12 | 800/800 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `Ottoman Infantry` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 15 | 850/250 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `ME Hand Gunners` | `infantry/skirmish` | 60/1 | 20/4/4/8/0 | 13 | 750/200 |
| `ME Hand Gunners2` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 670/225 |
| `Kashtim Thralls` | `infantry/light` | 60/1 | 2/1/0/6/3 | 6 | 150/100 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Hoshiga Horse Archers` | `cavalry/missile` | 40/1 | 4/5/1/2/3 | 12 | 600/240 |
| `Hoschuchi Lancers` | `cavalry/light` | 40/1 | 8/9/4/3/3 | 14 | 600/220 |
| `Khorchi Horse Archers` | `cavalry/missile` | 40/1 | 7/4/9/4/4 | 14 | 1000/350 |
| `Turhagut Lancers` | `cavalry/heavy` | 40/1 | 9/9/10/4/4 | 14 | 1100/350 |
| `Khabutu Archers` | `infantry/missile` | 60/1 | 5/1/1/7/3 | 11 | 450/180 |
| `Keshikten Bodyguard` | `cavalry/heavy` | 12/1 | 6/4/13/7/5 | 16 | 510/0 |
| `Dismounted Khagan Druzhina` | `infantry/spearmen` | 80/1 | 5/4/7/4/5 | 12 | 650/200 |
| `Dismounted Khorchi Archers` | `infantry/missile` | 48/1 | 7/2/7/6/3 | 13 | 850/250 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Luchniki` | `infantry/missile` | 60/1 | 5/2/7/6/4 | 13 | 850/250 |
| `iqta'dar` | `cavalry/missile` | 32/1 | 7/4/11/6/3 | 14 | 1200/600 |
| `Sibyan al Khass` | `cavalry/missile` | 32/1 | 6/6/6/6/4 | 14 | 800/250 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/9/8/3/4 | 10 | 600/200 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 80/1 | 4/3/6/4/0 | 9 | 320/150 |
| `Cuman Heavy Infantry` | `infantry/heavy` | 60/1 | 8/4/6/6/5 | 13 | 750/200 |
| `Cuman Heavy Archer` | `infantry/missile` | 60/1 | 5/2/6/5/5 | 12 | 800/400 |
| `Kipchak Cavalry` | `cavalry/missile` | 32/1 | 6/5/7/5/4 | 14 | 1200/600 |
| `Bolghar Nobles` | `cavalry/heavy` | 32/1 | 10/14/17/7/5 | 18 | 1400/700 |
| `Cuman Heavy Spearmen` | `infantry/spearmen` | 80/1 | 6/4/10/5/4 | 14 | 850/250 |
| `Luchniki Horsemen` | `cavalry/missile` | 32/1 | 6/6/7/6/4 | 12 | 900/250 |
| `Repeater Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/4/3 | 10 | 850/250 |
| `Eastern Spearmen` | `infantry/spearmen` | 80/1 | 2/2/0/7/2 | 9 | 200/100 |
| `Disamounted Turhagut` | `infantry/heavy` | 80/1 | 4/4/8/3/7 | 13 | 750/200 |
| `ME Caravan Guard` | `infantry/missile` | 60/1 | 3/3/6/5/4 | 13 | 700/220 |
| `Naffatun Cav` | `cavalry/missile` | 24/1 | 34/2/0/12/0 | 9 | 810/380 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `Aldari` | `cavalry/light` | 32/1 | 7/8/5/4/3 | 12 | 595/265 |
| `Chinese Dragon Guards` | `cavalry/heavy` | 32/1 | 9/3/17/4/4 | 15 | 850/150 |
| `Fire Lancers` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `great knights arab` | `cavalry/heavy` | 32/1 | 7/14/13/6/3 | 14 | 1200/600 |
| `Jet Black Lancers` | `cavalry/heavy` | 40/1 | 9/9/10/4/4 | 14 | 1100/350 |
| `Khans Guard` | `cavalry/heavy` | 40/1 | 9/9/10/4/4 | 14 | 1100/350 |
| `Muslim Horse Archers Guild` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Sibiryaki Junior Militia` | `infantry/skirmish` | 48/1 | 2/2/0/5/0 | 6 | 290/120 |
| `timurid guard horsearcher` | `cavalry/heavy` | 40/1 | 9/4/13/7/5 | 16 | 510/0 |
| `Yuan Crossbowmen` | `infantry/missile` | 60/1 | 9/1/6/4/7 | 14 | 750/200 |
| `Yuan Heavy Cavalrymen` | `cavalry/heavy` | 40/1 | 9/9/12/4/4 | 14 | 1100/350 |
| `Yuan Heavy Infantry` | `infantry/spearmen` | 60/1 | 10/4/9/4/7 | 14 | 750/200 |
| `Yuan Heavy Spearmen` | `infantry/spearmen` | 60/1 | 7/4/9/4/7 | 14 | 750/200 |
| `Yuan Shock Infantry` | `infantry/heavy` | 60/1 | 17/7/13/9/0 | 13 | 750/220 |

</details>

<details><summary><code>moors</code>（82 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Aventuros` | `infantry/spearmen` | 80/1 | 6/6/9/5/2 | 15 | 850/250 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Portuguese Knights` | `infantry/heavy` | 48/1 | 19/7/11/7/0 | 15 | 800/400 |
| `Sipahis` | `cavalry/missile` | 32/1 | 6/6/12/6/4 | 14 | 1100/400 |
| `Desert Cavalry` | `cavalry/skirmish` | 24/1 | 10/5/0/2/2 | 5 | 320/120 |
| `Granadine Jinetes` | `cavalry/skirmish` | 24/1 | 11/5/4/3/3 | 9 | 450/180 |
| `Granadine Lancers` | `cavalry/heavy` | 32/1 | 8/12/5/7/4 | 12 | 700/220 |
| `Christian Guard` | `cavalry/heavy` | 24/1 | 7/14/9/8/4 | 16 | 1200/600 |
| `Tuareg Camel Archers` | `cavalry/skirmish` | 32/1 | 5/4/7/5/0 | 9 | 600/200 |
| `Camel Gunners` | `cavalry/skirmish` | 32/1 | 22/4/3/3/0 | 10 | 750/250 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 8/9/7/4/4 | 10 | 600/200 |
| `ME Bodyguard` | `cavalry/heavy` | 12/1 | 8/12/15/8/4 | 18 | 520/0 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/3 | 9 | 450/450 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `ME Hand Gunners2` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 670/225 |
| `Christian Crossbowmen` | `infantry/missile` | 60/1 | 9/1/4/6/0 | 8 | 500/180 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/4/4 | 7 | 450/140 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 400/160 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Nubian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/1/5/4 | 11 | 350/120 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 80/1 | 6/4/7/5/4 | 12 | 750/220 |
| `Sudanese Tribesmen` | `infantry/light` | 60/1 | 10/3/1/7/2 | 8 | 400/400 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/7/3 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 4/3/7/4/4 | 11 | 600/300 |
| `Urban Militia` | `infantry/heavy` | 60/1 | 6/4/7/6/3 | 10 | 500/200 |
| `Dismounted Christian Guard` | `infantry/heavy` | 48/1 | 9/4/9/7/4 | 15 | 750/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `Berber Footmen` | `infantry/heavy` | 60/1 | 8/3/8/5/4 | 13 | 750/220 |
| `Sudanese Gunners` | `infantry/skirmish` | 60/1 | 20/1/0/5/0 | 9 | 750/200 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Berber Heavy Archers` | `infantry/missile` | 60/1 | 5/2/6/7/3 | 11 | 800/250 |
| `Moorish Auxiliaries` | `infantry/light` | 60/1 | 4/3/5/6/3 | 11 | 400/180 |
| `Desert Raiders` | `infantry/light` | 60/1 | 4/3/2/6/2 | 10 | 500/150 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 3/3/4/3/7 | 8 | 350/350 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 10/4/9/9/3 | 14 | 700/700 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/3 | 14 | 700/350 |
| `Numidian Cavalry` | `cavalry/skirmish` | 24/1 | 11/6/2/3/2 | 8 | 400/400 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/4/7/3 | 10 | 500/150 |
| `Tribal Warrior` | `infantry/light` | 60/1 | 5/3/0/6/5 | 8 | 255/255 |
| `Granadine Infantry` | `infantry/skirmish` | 60/1 | 13/3/7/7/4 | 14 | 750/220 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/3 | 8 | 700/700 |
| `Sudanese Mercenaries` | `infantry/heavy` | 60/1 | 16/7/8/7/0 | 12 | 750/750 |
| `ME Caravan Guard` | `infantry/missile` | 60/1 | 3/3/6/5/4 | 13 | 700/220 |
| `Berber Arquebusiers` | `infantry/skirmish` | 60/1 | 22/4/4/9/0 | 15 | 750/250 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `ME Hand Gunners2g` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `andalusia elite` | `infantry/heavy` | 60/1 | 9/4/12/8/0 | 15 | 850/250 |
| `Andalusia Guardsmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 80/1 | 5/4/4/4/5 | 13 | 495/180 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 4/3/5/7/2 | 18 | 600/200 |
| `great knights arab` | `cavalry/heavy` | 32/1 | 7/14/13/6/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Mali Knights` | `cavalry/heavy` | 24/1 | 3/10/7/4/5 | 8 | 1020/300 |
| `Muslim Horse Archers Guild` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `African Duukunasi` | `infantry/light` | 56/1 | 8/1/7/8/0 | 8 | 860/260 |
| `African Farari` | `cavalry/heavy` | 32/1 | 2/8/6/5/5 | 7 | 940/240 |
| `African Horon` | `infantry/spearmen` | 56/1 | 8/1/6/5/6 | 8 | 800/260 |
| `African Jonow Spearmen` | `infantry/spearmen` | 72/1 | 6/1/4/5/6 | 6 | 500/150 |
| `African Mandekalu Scouts` | `cavalry/light` | 32/1 | 1/5/0/4/5 | 5 | 380/130 |
| `African Sosso Infantry` | `infantry/heavy` | 72/1 | 5/1/3/5/5 | 6 | 540/155 |
| `African Ton Tigui` | `cavalry/missile` | 40/1 | 7/4/3/5/4 | 14 | 750/300 |
| `African Wagadou Marksmen` | `infantry/missile` | 56/1 | 5/1/5/4/5 | 7 | 840/190 |
| `andalusian greatswords` | `infantry/heavy` | 80/1 | 17/7/2/4/5 | 11 | 595/180 |
| `andalusian halberdier` | `infantry/heavy` | 80/1 | 14/6/11/7/0 | 8 | 350/350 |
| `andalusian swordsmen` | `infantry/heavy` | 80/1 | 7/4/2/4/5 | 11 | 595/180 |

</details>

<details><summary><code>northern_european</code>（2 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |

</details>

<details><summary><code>norway</code>（110 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 15 | 710/150 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Gothic Knights` | `cavalry/heavy` | 24/1 | 9/16/24/6/4 | 14 | 2400/400 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 7/4/5/1/5 | 15 | 700/400 |
| `Armored Clergy` | `cavalry/heavy` | 32/1 | 9/3/15/2/3 | 15 | 850/150 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Border Horse` | `cavalry/light` | 24/1 | 4/9/2/2/0 | 10 | 250/100 |
| `Hobilars` | `cavalry/light` | 24/1 | 4/8/2/3/0 | 10 | 240/110 |
| `Scouts` | `cavalry/light` | 24/1 | 3/7/2/1/3 | 8 | 250/120 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Highland Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 11 | 250/100 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/7/5/7 | 11 | 800/220 |
| `Norse Archers` | `infantry/missile` | 60/1 | 3/2/5/4/4 | 10 | 400/180 |
| `Dismounted Longbowmen` | `infantry/missile` | 60/1 | 8/3/6/8/2 | 15 | 850/300 |
| `Welsh Longbowmen` | `infantry/missile` | 60/1 | 5/1/0/2/2 | 8 | 500/500 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/7 | 8 | 700/700 |
| `Mercenary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/4/5/0 | 8 | 600/600 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/2/5/5 | 12 | 600/160 |
| `Highland Pikemen` | `infantry/spearmen` | 80/1 | 3/3/2/6/0 | 11 | 500/180 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Mercenary Spearmen` | `infantry/spearmen` | 80/1 | 4/4/7/2/8 | 8 | 600/600 |
| `Swordstaff Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/0 | 9 | 500/160 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 7/4/5/7/5 | 13 | 600/220 |
| `Norse Axemen` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `Obudshaer` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 48/1 | 11/6/11/8/3 | 17 | 800/400 |
| `Dismounted Huscarls` | `infantry/heavy` | 60/1 | 8/3/5/5/5 | 16 | 750/350 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 48/1 | 8/3/11/7/3 | 12 | 600/600 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `Flemish Pikemen` | `infantry/spearmen` | 80/1 | 3/4/5/6/0 | 11 | 600/600 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted Armored Clergy` | `infantry/heavy` | 48/1 | 17/6/11/5/5 | 14 | 700/140 |
| `Drengjar` | `infantry/light` | 60/1 | 5/3/5/4/5 | 9 | 500/130 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/3 | 11 | 700/700 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/4/4/7 | 10 | 450/450 |
| `Noble Hirdsmen` | `infantry/heavy` | 60/1 | 21/8/10/10/4 | 16 | 900/300 |
| `Svenner` | `cavalry/heavy` | 24/1 | 5/10/7/4/5 | 12 | 750/220 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Dismounted Gothic Knights` | `infantry/heavy` | 48/1 | 22/7/17/8/0 | 15 | 850/400 |
| `Mercenary Rus Cavalry` | `cavalry/heavy` | 24/1 | 7/8/5/6/4 | 14 | 650/650 |
| `Mercenary Rus Swordsmen` | `infantry/heavy` | 60/1 | 8/4/7/8/5 | 15 | 750/750 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Norse Spearmen` | `infantry/spearmen` | 80/1 | 4/3/6/4/5 | 10 | 500/160 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Danish Royal Knights` | `cavalry/heavy` | 24/1 | 7/15/22/6/4 | 16 | 2500/450 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Ducal Longbowmen` | `infantry/missile` | 60/1 | 8/3/6/8/2 | 13 | 850/300 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Gotland Footmen` | `infantry/heavy` | 60/1 | 19/7/8/8/0 | 14 | 800/250 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Maximilian Knights` | `cavalry/heavy` | 24/1 | 7/16/28/6/0 | 16 | 2400/450 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Norse Beserker` | `infantry/heavy` | 10/2 | 20/9/7/10/0 | 16 | 900/300 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Shield Maidens` | `infantry/skirmish` | 80/1 | 9/2/6/3/8 | 11 | 650/220 |
| `Ulster Swordsmen` | `infantry/heavy` | 15/1 | 22/7/8/9/0 | 16 | 850/250 |
| `Wolf Legion` | `infantry/spearmen` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |

</details>

<details><summary><code>papal_states</code>（84 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 5/16/22/6/4 | 14 | 2400/350 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/3 | 9 | 350/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/4/2/7 | 6 | 550/190 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/7 | 8 | 700/700 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/4/1/9 | 8 | 340/180 |
| `Papal Guard` | `infantry/spearmen` | 80/1 | 8/4/7/5/7 | 15 | 850/250 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Swiss Guard` | `infantry/heavy` | 60/1 | 20/7/10/11/0 | 17 | 900/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Spadacini` | `infantry/light` | 60/1 | 4/3/4/5/7 | 11 | 400/150 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 8/5/2/7/2 | 8 | 400/160 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 2/3/2/4/3 | 7 | 420/180 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 32/1 | 7/12/14/5/3 | 16 | 1100/550 |
| `Serragente Officers` | `infantry/heavy` | 60/1 | 17/6/11/6/0 | 14 | 850/400 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 7/4/13/7/3 | 13 | 1295/225 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |

</details>

<details><summary><code>poland</code>（92 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 9/14/12/4/5 | 16 | 1300/650 |
| `Polish Guard` | `cavalry/heavy` | 24/1 | 7/15/22/6/4 | 16 | 2500/450 |
| `Polish Retainers` | `cavalry/heavy` | 32/1 | 6/14/7/4/5 | 12 | 700/220 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Hussars` | `cavalry/light` | 32/1 | 7/14/7/5/4 | 16 | 700/280 |
| `Lithuanian Cavalry` | `cavalry/missile` | 24/1 | 4/6/5/4/0 | 10 | 300/140 |
| `Polish Shooters` | `cavalry/light` | 32/1 | 10/12/5/5/3 | 16 | 700/220 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/1/5/3/7 | 9 | 650/200 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/4/2/7 | 6 | 550/190 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Lithuanian Archers` | `infantry/missile` | 60/1 | 4/3/5/4/4 | 8 | 500/160 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/7/5/7 | 11 | 800/220 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/3/6/3/8 | 11 | 650/220 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/4/1/9 | 8 | 340/180 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Polish Knights` | `infantry/heavy` | 48/1 | 9/4/10/7/4 | 15 | 800/400 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/4/4/7 | 10 | 450/450 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Ducal Axe` | `infantry/heavy` | 60/1 | 13/5/5/6/0 | 13 | 600/220 |
| `Ruthenian Archers` | `infantry/missile` | 60/1 | 5/2/4/6/4 | 9 | 700/200 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `Heavy Hussars` | `cavalry/heavy` | 32/1 | 8/14/11/7/3 | 16 | 1400/350 |
| `Prussian Auxillia` | `cavalry/missile` | 24/1 | 11/5/4/1/3 | 9 | 500/180 |
| `Armored Axemen` | `infantry/heavy` | 60/1 | 7/3/8/6/4 | 12 | 750/200 |
| `EE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/7/6/4 | 13 | 700/220 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Berrovieri_Raider Infantry` | `infantry/light` | 60/1 | 4/3/5/5/4 | 9 | 500/180 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Polish Nobles` | `infantry/heavy` | 48/1 | 8/3/4/5/5 | 15 | 715/480 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Griffin Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Hussite Halberdiers` | `infantry/heavy` | 60/1 | 10/6/7/10/0 | 13 | 450/450 |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | 60/1 | 11/1/5/5/8 | 12 | 400/400 |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | 60/1 | 21/2/5/5/8 | 12 | 400/400 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Polish Nobles` | `cavalry/heavy` | 24/1 | 6/12/6/3/5 | 16 | 1070/600 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |

</details>

<details><summary><code>portugal</code>（100 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 14 | 890/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 14 | 1940/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Portuguese Knights` | `cavalry/heavy` | 24/1 | 6/14/13/5/3 | 16 | 1100/550 |
| `SE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/0/7/2 | 8 | 240/100 |
| `Lusitanian Javelinmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 5/3/5/7/3 | 9 | 400/150 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Aventuros` | `infantry/spearmen` | 80/1 | 6/6/9/5/2 | 15 | 850/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted Portuguese Knights` | `infantry/heavy` | 48/1 | 19/7/11/7/0 | 15 | 800/400 |
| `Camel Gunners` | `cavalry/skirmish` | 32/1 | 22/4/3/3/0 | 10 | 750/250 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Spanish Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/8/6/0 | 11 | 700/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Alforrats` | `cavalry/light` | 32/1 | 7/10/4/5/4 | 11 | 400/180 |
| `Light Men at Arms` | `infantry/light` | 60/1 | 6/3/5/6/5 | 11 | 400/160 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 3/3/4/3/7 | 8 | 350/350 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Conto Crossbowmen` | `infantry/missile` | 60/1 | 13/3/8/7/0 | 13 | 850/250 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Dismounted Spanish Knights` | `infantry/heavy` | 48/1 | 10/5/10/8/3 | 15 | 800/400 |
| `Berber Arquebusiers` | `infantry/skirmish` | 60/1 | 22/4/4/9/0 | 15 | 750/250 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Catalan Knights` | `cavalry/heavy` | 24/1 | 5/16/16/6/4 | 14 | 1500/300 |
| `Provisionati Swordsmen` | `infantry/heavy` | 60/1 | 5/3/6/6/5 | 11 | 400/150 |
| `Ronconieri Milanesi` | `infantry/heavy` | 60/1 | 13/6/9/7/3 | 11 | 800/220 |
| `Navarrese Infantry` | `infantry/heavy` | 60/1 | 16/6/9/6/0 | 11 | 800/220 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `andalusia elite` | `infantry/heavy` | 60/1 | 9/4/12/8/0 | 15 | 850/250 |
| `Andalusia Guardsmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 8/14/11/7/3 | 16 | 1400/350 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `andalusian greatswords` | `infantry/heavy` | 80/1 | 17/7/2/4/5 | 11 | 595/180 |
| `andalusian halberdier` | `infantry/heavy` | 80/1 | 14/6/11/7/0 | 8 | 350/350 |
| `andalusian swordsmen` | `infantry/heavy` | 80/1 | 7/4/2/4/5 | 11 | 595/180 |

</details>

<details><summary><code>russia</code>（56 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `Druzhina` | `cavalry/heavy` | 24/1 | 5/12/8/5/4 | 14 | 750/200 |
| `EE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/19/7/6 | 18 | 800/0 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/8/9/8/3 | 18 | 530/0 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/7/9/0 | 12 | 850/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Berdiche Axemen` | `infantry/heavy` | 60/1 | 18/6/7/8/0 | 13 | 800/220 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/3/3/7 | 8 | 350/180 |
| `Dismounted Druzhina` | `infantry/heavy` | 60/1 | 8/4/8/4/5 | 13 | 700/200 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `Luchniki` | `infantry/missile` | 60/1 | 5/2/7/6/4 | 13 | 850/250 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 19/3/3/5/0 | 12 | 750/250 |
| `Junior Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/4 | 11 | 850/220 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/3 | 11 | 700/700 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/3 | 8 | 500/140 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `Boyars` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/450 |
| `Heavy Boyars` | `cavalry/heavy` | 24/1 | 9/12/18/5/5 | 16 | 2200/500 |
| `Polotsk Boyar Druzhina` | `cavalry/skirmish` | 24/1 | 12/6/7/4/5 | 15 | 650/250 |
| `Novgorod Home Guard` | `infantry/spearmen` | 80/1 | 7/4/8/4/7 | 13 | 850/250 |
| `Dismounted Boyars` | `infantry/heavy` | 48/1 | 10/5/11/7/4 | 15 | 850/400 |
| `Dismounted Junior Druzhina` | `infantry/missile` | 60/1 | 4/3/6/5/4 | 13 | 650/200 |
| `Junior Druzhina` | `cavalry/missile` | 24/1 | 4/6/6/5/4 | 12 | 650/220 |
| `Luchniki Horsemen` | `cavalry/missile` | 32/1 | 6/6/7/6/4 | 12 | 900/250 |
| `Repeater Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/4/3 | 10 | 850/250 |
| `Mercenary Rus Cavalry` | `cavalry/heavy` | 24/1 | 7/8/5/6/4 | 14 | 650/650 |
| `Mercenary Rus Swordsmen` | `infantry/heavy` | 60/1 | 8/4/7/8/5 | 15 | 750/750 |
| `EE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/7/6/4 | 13 | 700/220 |
| `Dismounted Dvor` | `infantry/missile` | 60/1 | 4/2/6/5/4 | 11 | 750/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `Axemen` | `infantry/heavy` | 48/1 | 7/4/4/6/0 | 8 | 255/255 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Knights of St Olga` | `cavalry/heavy` | 32/1 | 9/10/11/6/5 | 16 | 1200/600 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Senior Mounted Militia` | `cavalry/heavy` | 24/1 | 2/8/5/1/5 | 8 | 325/170 |

</details>

<details><summary><code>scotland</code>（95 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Border Horse` | `cavalry/light` | 24/1 | 4/9/2/2/0 | 10 | 250/100 |
| `Hobilars` | `cavalry/light` | 24/1 | 4/8/2/3/0 | 10 | 240/110 |
| `Scouts` | `cavalry/light` | 24/1 | 3/7/2/1/3 | 8 | 250/120 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Longbowmen` | `infantry/missile` | 60/1 | 5/2/2/6/2 | 11 | 700/220 |
| `Highland Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 11 | 250/100 |
| `Noble Highland Archers` | `infantry/missile` | 60/1 | 4/3/8/6/3 | 14 | 850/250 |
| `Scots Guard` | `infantry/missile` | 60/1 | 7/3/11/6/2 | 14 | 850/300 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Norse Archers` | `infantry/missile` | 60/1 | 3/2/5/4/4 | 10 | 400/180 |
| `Welsh Longbowmen` | `infantry/missile` | 60/1 | 5/1/0/2/2 | 8 | 500/500 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/2/5/5 | 12 | 600/160 |
| `Highland Pikemen` | `infantry/spearmen` | 80/1 | 3/3/2/6/0 | 11 | 500/180 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Scots Pike Militia` | `infantry/spearmen` | 80/1 | 3/3/2/4/0 | 7 | 320/180 |
| `Heavy Pike Militia` | `infantry/spearmen` | 80/1 | 4/3/11/5/0 | 10 | 700/220 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Noble Pikemen` | `infantry/spearmen` | 80/1 | 7/5/12/8/0 | 16 | 850/400 |
| `Highland Nobles` | `infantry/heavy` | 15/1 | 22/7/8/9/0 | 16 | 850/250 |
| `Noble Swordsmen` | `infantry/heavy` | 48/1 | 12/5/11/8/3 | 16 | 800/400 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 18/5/7/8/0 | 11 | 800/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Mounted Calivermen` | `cavalry/skirmish` | 24/1 | 19/6/4/4/0 | 12 | 600/220 |
| `Calivermen` | `infantry/skirmish` | 60/1 | 24/3/4/5/0 | 11 | 750/220 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Scots Home Guard` | `infantry/heavy` | 60/1 | 7/4/9/5/3 | 12 | 750/220 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Knights of the Garter` | `cavalry/heavy` | 24/1 | 7/3/21/5/5 | 16 | 1400/200 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Highland Rabble` | `infantry/light` | 80/1 | 1/1/0/0/0 | 5 | 180/85 |
| `Horseboys` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Irish Footmen` | `infantry/heavy` | 60/1 | 11/4/11/8/3 | 15 | 850/250 |
| `Lords Retinue` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Morgannwg Spearmen` | `infantry/spearmen` | 80/1 | 4/4/6/5/7 | 11 | 650/160 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Rhyfelwyr` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Royal Guards of England` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Royal Scottish Pikemen` | `infantry/spearmen` | 80/1 | 7/5/12/8/0 | 16 | 850/400 |
| `Saethwyr` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 13 | 850/300 |
| `Scottish Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Ulster Swordsmen` | `infantry/heavy` | 15/1 | 22/7/8/9/0 | 16 | 850/250 |
| `Teulu` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Wynguard Footmen` | `infantry/heavy` | 60/1 | 8/3/5/5/5 | 16 | 750/350 |
| `Wynguard Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 13 | 850/300 |

</details>

<details><summary><code>sicily</code>（94 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 18 | 1200/600 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 5/16/22/6/4 | 14 | 2400/350 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/3 | 9 | 350/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Condottieri` | `cavalry/heavy` | 24/1 | 8/15/20/6/0 | 11 | 750/750 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/4/2/7 | 6 | 550/190 |
| `Sicilian Muslim Archers` | `infantry/missile` | 60/1 | 5/2/6/7/3 | 11 | 850/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Sword and Buckler Men` | `infantry/heavy` | 60/1 | 9/4/9/9/4 | 13 | 850/220 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/4/1/9 | 8 | 340/180 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Monster Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1350/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Arbalesters` | `infantry/missile` | 60/1 | 10/1/3/3/0 | 8 | 600/600 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/4/7/3 | 10 | 500/150 |
| `Foot Condottieri` | `infantry/heavy` | 60/1 | 17/6/12/7/0 | 13 | 850/250 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Spadacini` | `infantry/light` | 60/1 | 4/3/4/5/7 | 11 | 400/150 |
| `S Pavise Spearmen` | `infantry/spearmen` | 80/1 | 5/4/8/3/7 | 11 | 750/220 |
| `S Pavise Crossbowmen` | `infantry/missile` | 60/1 | 12/1/6/3/7 | 10 | 650/200 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 8/5/2/7/2 | 8 | 400/160 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 2/3/2/4/3 | 7 | 420/180 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 32/1 | 7/12/14/5/3 | 16 | 1100/550 |
| `Serragente Officers` | `infantry/heavy` | 60/1 | 17/6/11/6/0 | 14 | 850/400 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 7/4/13/7/3 | 13 | 1295/225 |
| `Dismounted Norman Cavalry` | `infantry/heavy` | 48/1 | 7/4/6/6/5 | 14 | 505/360 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/1 | 11/4/6/9/5 | 17 | 1035/375 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Norman Cavalry` | `cavalry/heavy` | 24/1 | 5/12/6/2/5 | 15 | 790/450 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |

</details>

<details><summary><code>slave</code>（288 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 15 | 610/0 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 565/565 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/540 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `English Knights` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Imperial Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 18 | 1200/600 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 6/14/13/4/5 | 16 | 1200/600 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 9/14/12/4/5 | 16 | 1300/650 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 7/4/5/1/5 | 15 | 700/400 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/8/9/8/3 | 18 | 530/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Condottieri` | `cavalry/heavy` | 24/1 | 8/15/20/6/0 | 11 | 750/750 |
| `Serbian Knights` | `cavalry/heavy` | 24/1 | 9/14/11/3/5 | 13 | 750/750 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Border Horse` | `cavalry/light` | 24/1 | 4/9/2/2/0 | 10 | 250/100 |
| `Hobilars` | `cavalry/light` | 24/1 | 4/8/2/3/0 | 10 | 240/110 |
| `Early Reiters` | `cavalry/skirmish` | 24/1 | 18/4/25/4/0 | 14 | 1100/300 |
| `Scouts` | `cavalry/light` | 24/1 | 3/7/2/1/3 | 8 | 250/120 |
| `Albanian Cavalry` | `cavalry/light` | 24/1 | 5/9/5/3/3 | 9 | 400/400 |
| `Serbian Hussars` | `cavalry/light` | 24/1 | 7/12/7/5/4 | 13 | 650/650 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Chude Militia` | `infantry/skirmish` | 60/1 | 11/1/4/4/3 | 8 | 300/120 |
| `Magyar Cavalry` | `cavalry/skirmish` | 32/1 | 5/6/4/3/2 | 10 | 500/210 |
| `Lithuanian Cavalry` | `cavalry/missile` | 24/1 | 4/6/5/4/0 | 10 | 300/140 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Doppelsoldner` | `infantry/heavy` | 60/1 | 22/7/9/9/0 | 14 | 900/300 |
| `Longbowmen` | `infantry/missile` | 60/1 | 5/2/2/6/2 | 11 | 700/220 |
| `Yeoman Archers` | `infantry/missile` | 60/1 | 7/2/2/8/2 | 13 | 800/280 |
| `Highland Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 11 | 250/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/1/5/3/7 | 9 | 650/200 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/4/2/7 | 6 | 550/190 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Sicilian Muslim Archers` | `infantry/missile` | 60/1 | 5/2/6/7/3 | 11 | 850/220 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Bosnian Archers` | `infantry/missile` | 60/1 | 4/3/5/5/3 | 8 | 550/180 |
| `Lithuanian Archers` | `infantry/missile` | 60/1 | 4/3/5/4/4 | 8 | 500/160 |
| `Norse Archers` | `infantry/missile` | 60/1 | 3/2/5/4/4 | 10 | 400/180 |
| `Welsh Longbowmen` | `infantry/missile` | 60/1 | 5/1/0/2/2 | 8 | 500/500 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/7 | 8 | 700/700 |
| `Mercenary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/4/5/0 | 8 | 600/600 |
| `Free Company Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/2 | 8 | 700/700 |
| `Mercenary Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/6/0 | 7 | 400/400 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/2/5/5 | 12 | 600/160 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/0/7/2 | 8 | 240/100 |
| `Lusitanian Javelinmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Catalans` | `infantry/skirmish` | 60/1 | 5/2/7/5/3 | 12 | 550/550 |
| `Highland Pikemen` | `infantry/spearmen` | 80/1 | 3/3/2/6/0 | 11 | 500/180 |
| `Armored Sergeants` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Scots Pike Militia` | `infantry/spearmen` | 80/1 | 3/3/2/4/0 | 7 | 320/180 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/3/6/3/8 | 11 | 650/220 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/4/1/9 | 8 | 340/180 |
| `Mercenary Spearmen` | `infantry/spearmen` | 80/1 | 4/4/7/2/8 | 8 | 600/600 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Armored Swordsmen` | `infantry/heavy` | 60/1 | 11/4/11/8/3 | 15 | 850/250 |
| `Billmen` | `infantry/heavy` | 60/1 | 12/6/6/7/0 | 11 | 550/180 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 7/4/5/7/5 | 13 | 600/220 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/3/3/7 | 8 | 350/180 |
| `Dismounted English Knights` | `infantry/heavy` | 48/1 | 22/7/11/7/0 | 16 | 800/400 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 48/1 | 11/6/11/8/3 | 17 | 800/400 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 48/1 | 9/3/12/7/3 | 15 | 800/400 |
| `Dismounted Huscarls` | `infantry/heavy` | 60/1 | 8/3/5/5/5 | 16 | 750/350 |
| `Dismounted Polish Knights` | `infantry/heavy` | 48/1 | 9/4/10/7/4 | 15 | 800/400 |
| `Dismounted Druzhina` | `infantry/heavy` | 60/1 | 8/4/8/4/5 | 13 | 700/200 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 48/1 | 9/4/11/7/5 | 15 | 800/400 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 18/5/7/8/0 | 11 | 800/200 |
| `Free Company Men at Arms` | `infantry/heavy` | 60/1 | 15/7/11/6/0 | 10 | 700/700 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 48/1 | 8/3/11/7/3 | 12 | 600/600 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/0/3/2 | 10 | 450/180 |
| `Desert Cavalry` | `cavalry/skirmish` | 24/1 | 10/5/0/2/2 | 5 | 320/120 |
| `Bedouin Cavalry` | `cavalry/light` | 24/1 | 7/9/3/3/4 | 9 | 500/500 |
| `Bedouin Camel Riders` | `cavalry/skirmish` | 24/1 | 11/6/3/4/0 | 9 | 350/350 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 6/9/4/5/3 | 12 | 600/180 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 9/9/9/9/0 | 16 | 900/450 |
| `Granadine Jinetes` | `cavalry/skirmish` | 24/1 | 11/5/4/3/3 | 9 | 450/180 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 8/9/7/4/4 | 10 | 600/200 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/13/12/5/4 | 12 | 800/800 |
| `Turkopoles` | `cavalry/skirmish` | 24/1 | 4/4/3/3/2 | 7 | 500/180 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/3 | 9 | 450/450 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/2/7/2 | 8 | 500/150 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Desert Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 7 | 450/150 |
| `Armenian Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 6 | 350/350 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 400/160 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Nubian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/1/5/4 | 11 | 350/120 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 80/1 | 6/4/7/5/4 | 12 | 750/220 |
| `Kashtim Thralls` | `infantry/light` | 60/1 | 2/1/0/6/3 | 6 | 150/100 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Sudanese Tribesmen` | `infantry/light` | 60/1 | 10/3/1/7/2 | 8 | 400/400 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/7/3 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 4/3/7/4/4 | 11 | 600/300 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/6/3/6 | 9 | 500/160 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Dismounted Hasham` | `infantry/heavy` | 60/1 | 9/4/8/9/3 | 15 | 800/220 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Flemish Pikemen` | `infantry/spearmen` | 80/1 | 3/4/5/6/0 | 11 | 600/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Drengjar` | `infantry/light` | 60/1 | 5/3/5/4/5 | 9 | 500/130 |
| `Basque Archers` | `infantry/missile` | 60/1 | 5/2/5/6/0 | 10 | 600/180 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `Desert Raiders` | `infantry/light` | 60/1 | 4/3/2/6/2 | 10 | 500/150 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/3 | 11 | 700/700 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/4/4/7 | 10 | 450/450 |
| `Arbalesters` | `infantry/missile` | 60/1 | 10/1/3/3/0 | 8 | 600/600 |
| `Sergeant Swordsmen` | `infantry/heavy` | 60/1 | 5/4/6/6/4 | 8 | 300/300 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 3/3/4/3/7 | 8 | 350/350 |
| `Armenian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/7/3 | 11 | 750/750 |
| `Order Spearmen` | `infantry/spearmen` | 80/1 | 4/4/6/5/7 | 11 | 650/160 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/3 | 14 | 700/350 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/9/8/3/4 | 10 | 600/200 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 80/1 | 4/3/6/4/0 | 9 | 320/150 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/3 | 8 | 500/140 |
| `Numidian Cavalry` | `cavalry/skirmish` | 24/1 | 11/6/2/3/2 | 8 | 400/400 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `Polotsk Boyar Druzhina` | `cavalry/skirmish` | 24/1 | 12/6/7/4/5 | 15 | 650/250 |
| `Prussian Auxillia` | `cavalry/missile` | 24/1 | 11/5/4/1/3 | 9 | 500/180 |
| `Acontistae` | `infantry/skirmish` | 48/1 | 9/1/0/4/2 | 5 | 200/100 |
| `Cavalarii` | `cavalry/heavy` | 24/1 | 4/12/9/4/5 | 12 | 800/220 |
| `Contaratoi` | `infantry/spearmen` | 80/1 | 3/2/3/2/6 | 8 | 450/160 |
| `Mourtatoi` | `infantry/missile` | 60/1 | 6/2/8/6/4 | 14 | 850/250 |
| `Pronoiarii` | `cavalry/heavy` | 24/1 | 8/12/18/6/4 | 16 | 1400/800 |
| `Scoutatoi` | `infantry/spearmen` | 80/1 | 4/4/8/3/6 | 14 | 750/200 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 800/220 |
| `Skythikoi` | `cavalry/skirmish` | 24/1 | 5/3/5/3/3 | 9 | 450/450 |
| `Stratiotae` | `cavalry/light` | 24/1 | 4/9/4/3/5 | 13 | 700/200 |
| `Toxotae` | `infantry/missile` | 60/1 | 4/2/5/4/3 | 7 | 550/160 |
| `Pronoia Infantry` | `infantry/heavy` | 60/1 | 9/4/10/6/4 | 14 | 850/400 |
| `Granadine Infantry` | `infantry/skirmish` | 60/1 | 13/3/7/7/4 | 14 | 750/220 |
| `Mamluk Foot Archers` | `infantry/missile` | 60/1 | 5/1/8/6/4 | 15 | 850/250 |
| `Bulgarian Spearmen` | `infantry/spearmen` | 80/1 | 4/3/5/4/6 | 10 | 650/180 |
| `Foot Condottieri` | `infantry/heavy` | 60/1 | 17/6/12/7/0 | 13 | 850/250 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/3 | 8 | 700/700 |
| `Sudanese Mercenaries` | `infantry/heavy` | 60/1 | 16/7/8/7/0 | 12 | 750/750 |
| `Hindu Swordsmen` | `infantry/heavy` | 60/1 | 9/4/7/9/4 | 11 | 750/750 |
| `Hindu Cavalry` | `cavalry/heavy` | 24/1 | 9/14/8/7/4 | 12 | 800/800 |
| `Mercenary Rus Cavalry` | `cavalry/heavy` | 24/1 | 7/8/5/6/4 | 14 | 650/650 |
| `Mercenary Rus Swordsmen` | `infantry/heavy` | 60/1 | 8/4/7/8/5 | 15 | 750/750 |
| `Spadacini` | `infantry/light` | 60/1 | 4/3/4/5/7 | 11 | 400/150 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Tzangratores` | `infantry/missile` | 60/1 | 8/1/3/3/0 | 5 | 400/140 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 8/5/2/7/2 | 8 | 400/160 |
| `Bulgarian Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 400/160 |
| `Bulgarian Light Lancers` | `cavalry/light` | 32/1 | 3/8/2/3/5 | 9 | 350/140 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 32/1 | 7/12/14/5/3 | 16 | 1100/550 |
| `Frankish Knights` | `cavalry/heavy` | 24/1 | 10/16/15/5/4 | 15 | 850/850 |
| `Naffatun Cav` | `cavalry/missile` | 24/1 | 34/2/0/12/0 | 9 | 810/380 |
| `Norse Spearmen` | `infantry/spearmen` | 80/1 | 4/3/6/4/5 | 10 | 500/160 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `Scoutatoig` | `infantry/spearmen` | 80/1 | 4/4/8/3/6 | 14 | 0/0 |
| `Scoutatoi Swordsmeng` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 0/0 |
| `Aldari` | `cavalry/light` | 32/1 | 7/8/5/4/3 | 12 | 595/265 |
| `andalusia elite` | `infantry/heavy` | 60/1 | 9/4/12/8/0 | 15 | 850/250 |
| `Andalusia Guardsmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Archer Militia` | `infantry/missile` | 60/1 | 2/1/0/0/0 | 5 | 310/125 |
| `Austrian Guard Halberdiers` | `infantry/heavy` | 60/1 | 17/6/12/8/0 | 13 | 850/300 |
| `Austrian Royal Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Austrian Spearmen` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Axemen` | `infantry/heavy` | 48/1 | 7/4/4/6/0 | 8 | 255/255 |
| `Brabant Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Bavarian Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Breton Spearmen` | `infantry/spearmen` | 80/1 | 11/1/8/2/7 | 11 | 700/220 |
| `Byzantine Hoplite` | `infantry/spearmen` | 60/1 | 7/2/10/9/5 | 16 | 850/250 |
| `Byzantine Legionnaire` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 800/220 |
| `Byzantine Praetorian Guard` | `infantry/spearmen` | 60/1 | 13/2/10/9/5 | 16 | 850/250 |
| `Coustillier` | `cavalry/light` | 32/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Kasogi` | `infantry/light` | 60/1 | 2/1/2/3/3 | 5 | 165/115 |
| `Dismounted Cuman Militia` | `infantry/skirmish` | 48/1 | 3/1/0/6/3 | 9 | 290/120 |
| `Cuman Horse Militia` | `cavalry/skirmish` | 32/1 | 2/5/0/1/3 | 7 | 515/150 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 80/1 | 5/4/4/4/5 | 13 | 495/180 |
| `Dismounted Austrian Royal Knights` | `infantry/heavy` | 48/1 | 15/6/11/8/3 | 17 | 800/400 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 4/3/5/7/2 | 18 | 600/200 |
| `Dismounted Norman Cavalry` | `infantry/heavy` | 48/1 | 7/4/6/6/5 | 14 | 505/360 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/1 | 11/4/6/9/5 | 17 | 1035/375 |
| `Dismounted Polish Nobles` | `infantry/heavy` | 48/1 | 8/3/4/5/5 | 15 | 715/480 |
| `Dismounted Teutonic Knights` | `infantry/heavy` | 48/1 | 9/3/12/7/3 | 15 | 800/400 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Famiglia Ducale` | `cavalry/heavy` | 24/1 | 8/16/21/6/0 | 18 | 1785/750 |
| `Fire Lancers` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Flagellants` | `infantry/light` | 48/1 | 1/1/0/5/2 | 14 | 130/130 |
| `Foot Coustillier` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 13 | 850/220 |
| `Forlorn Hope` | `infantry/heavy` | 24/1 | 9/5/9/4/0 | 8 | 190/40 |
| `Knights of the Garter` | `cavalry/heavy` | 24/1 | 7/3/21/5/5 | 16 | 1400/200 |
| `Gascony Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/6/0 | 7 | 400/400 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `great knights arab` | `cavalry/heavy` | 32/1 | 7/14/13/6/3 | 14 | 1200/600 |
| `Greek Knights` | `cavalry/heavy` | 24/1 | 8/12/12/6/4 | 16 | 1200/600 |
| `Griffin Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Highland Rabble` | `infantry/light` | 80/1 | 1/1/0/0/0 | 5 | 180/85 |
| `Hussite Halberdiers` | `infantry/heavy` | 60/1 | 10/6/7/10/0 | 13 | 450/450 |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | 60/1 | 11/1/5/5/8 | 12 | 400/400 |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | 60/1 | 21/2/5/5/8 | 12 | 400/400 |
| `Irish Footmen` | `infantry/heavy` | 60/1 | 11/4/11/8/3 | 15 | 850/250 |
| `Lords Retinue` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Lithuanian Pagan Archers` | `cavalry/skirmish` | 32/1 | 6/6/8/4/2 | 10 | 500/210 |
| `Lithuanian Pagan Crossbow` | `infantry/missile` | 60/1 | 13/2/7/4/7 | 11 | 850/250 |
| `Lorraine Longbowmen` | `infantry/missile` | 60/1 | 6/2/8/4/4 | 22 | 1200/420 |
| `Mali Knights` | `cavalry/heavy` | 24/1 | 3/10/7/4/5 | 8 | 1020/300 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Muslim Horse Archers Guild` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Norman Cavalry` | `cavalry/heavy` | 24/1 | 5/12/6/2/5 | 15 | 790/450 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 6/1/0/6/2 | 9 | 365/225 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Pisan and Geonese sailors` | `infantry/light` | 60/1 | 4/3/0/4/0 | 8 | 145/145 |
| `Polish Nobles` | `cavalry/heavy` | 24/1 | 6/12/6/3/5 | 16 | 1070/600 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Prussian Infantry` | `infantry/heavy` | 48/1 | 4/3/5/6/5 | 11 | 270/180 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Saxon Axemen` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `Saxon Ritters` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Scottish Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Shield Maidens` | `infantry/skirmish` | 80/1 | 9/2/6/3/8 | 11 | 650/220 |
| `Sibiryaki Junior Militia` | `infantry/skirmish` | 48/1 | 2/2/0/5/0 | 6 | 290/120 |
| `Slav Levies` | `infantry/light` | 60/1 | 1/1/0/1/7 | 5 | 185/85 |
| `Swiss Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Swiss Men at Arms` | `infantry/heavy` | 60/1 | 22/7/10/8/0 | 13 | 850/220 |
| `Teuton Zweihander` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |
| `The Black Prince Entourage` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Toulouse Crossbowmen` | `infantry/missile` | 60/1 | 13/2/7/4/7 | 11 | 850/250 |
| `Toulouse Knights` | `cavalry/heavy` | 32/1 | 10/14/15/5/3 | 18 | 1500/750 |
| `Trier Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Trier Guards` | `infantry/heavy` | 48/1 | 13/7/11/7/4 | 16 | 800/400 |
| `Teulu` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Wolf Legion` | `infantry/spearmen` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Wynguard Footmen` | `infantry/heavy` | 60/1 | 8/3/5/5/5 | 16 | 750/350 |
| `Wynguard Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 13 | 850/300 |
| `African Duukunasi` | `infantry/light` | 56/1 | 8/1/7/8/0 | 8 | 860/260 |
| `African Farari` | `cavalry/heavy` | 32/1 | 2/8/6/5/5 | 7 | 940/240 |
| `African Horon` | `infantry/spearmen` | 56/1 | 8/1/6/5/6 | 8 | 800/260 |
| `African Jonow Spearmen` | `infantry/spearmen` | 72/1 | 6/1/4/5/6 | 6 | 500/150 |
| `African Mandekalu Scouts` | `cavalry/light` | 32/1 | 1/5/0/4/5 | 5 | 380/130 |
| `African Sosso Infantry` | `infantry/heavy` | 72/1 | 5/1/3/5/5 | 6 | 540/155 |
| `African Ton Tigui` | `cavalry/missile` | 40/1 | 7/4/3/5/4 | 14 | 750/300 |
| `African Wagadou Marksmen` | `infantry/missile` | 56/1 | 5/1/5/4/5 | 7 | 840/190 |
| `andalusian greatswords` | `infantry/heavy` | 80/1 | 17/7/2/4/5 | 11 | 595/180 |
| `andalusian halberdier` | `infantry/heavy` | 80/1 | 14/6/11/7/0 | 8 | 350/350 |
| `andalusian swordsmen` | `infantry/heavy` | 80/1 | 7/4/2/4/5 | 11 | 595/180 |

</details>

<details><summary><code>southern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |

</details>

<details><summary><code>spain</code>（99 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 14 | 890/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 14 | 1940/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `SE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/1/5/3/7 | 9 | 650/200 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/0/7/2 | 8 | 240/100 |
| `Sword and Buckler Men` | `infantry/heavy` | 60/1 | 9/4/9/9/4 | 13 | 850/220 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 5/3/5/7/3 | 9 | 400/150 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Tercio Pikemen` | `infantry/spearmen` | 80/1 | 4/5/8/7/0 | 14 | 850/300 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Spanish Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/8/6/0 | 11 | 700/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `Berber Footmen` | `infantry/heavy` | 60/1 | 8/3/8/5/4 | 13 | 750/220 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Alforrats` | `cavalry/light` | 32/1 | 7/10/4/5/4 | 11 | 400/180 |
| `Light Men at Arms` | `infantry/light` | 60/1 | 6/3/5/6/5 | 11 | 400/160 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 3/3/4/3/7 | 8 | 350/350 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Granadine Infantry` | `infantry/skirmish` | 60/1 | 13/3/7/7/4 | 14 | 750/220 |
| `Castilian Infantry` | `infantry/skirmish` | 60/1 | 12/2/4/8/3 | 11 | 600/200 |
| `Monteros de Espinosa` | `infantry/heavy` | 60/1 | 20/6/13/8/0 | 16 | 900/300 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Spanish Knights` | `cavalry/heavy` | 32/1 | 8/14/11/5/3 | 16 | 1100/550 |
| `Dismounted Spanish Knights` | `infantry/heavy` | 48/1 | 10/5/10/8/3 | 15 | 800/400 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Catalan Knights` | `cavalry/heavy` | 24/1 | 5/16/16/6/4 | 14 | 1500/300 |
| `Navarrese Infantry` | `infantry/heavy` | 60/1 | 16/6/9/6/0 | 11 | 800/220 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `andalusia elite` | `infantry/heavy` | 60/1 | 9/4/12/8/0 | 15 | 850/250 |
| `Andalusia Guardsmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 8/14/11/7/3 | 16 | 1400/350 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Late Tercio Pikemen` | `infantry/spearmen` | 100/1 | 5/5/10/7/0 | 14 | 1820/375 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `andalusian greatswords` | `infantry/heavy` | 80/1 | 17/7/2/4/5 | 11 | 595/180 |
| `andalusian halberdier` | `infantry/heavy` | 80/1 | 14/6/11/7/0 | 8 | 350/350 |
| `andalusian swordsmen` | `infantry/heavy` | 80/1 | 7/4/2/4/5 | 11 | 595/180 |

</details>

<details><summary><code>teutonic_order</code>（76 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/7/5/7 | 11 | 800/220 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/1/6 | 5 | 150/100 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Burgher Pikemen` | `infantry/spearmen` | 80/1 | 2/3/5/5/0 | 8 | 500/200 |
| `Sword Brethren` | `infantry/heavy` | 60/1 | 9/4/9/7/4 | 14 | 800/120 |
| `Order Spearmen` | `infantry/spearmen` | 80/1 | 4/4/6/5/7 | 11 | 650/160 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Halbbruder` | `infantry/heavy` | 60/1 | 16/6/11/5/4 | 15 | 850/200 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 550/160 |
| `Livonian Auxiliaries` | `infantry/missile` | 60/1 | 10/2/3/3/7 | 9 | 600/180 |
| `Knechten` | `cavalry/light` | 32/1 | 4/9/4/3/5 | 13 | 500/120 |
| `Halbbruder` | `cavalry/heavy` | 32/1 | 7/14/12/4/3 | 17 | 1100/250 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `TO Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 11/2/7/5/0 | 9 | 650/200 |
| `Prussian Axemen` | `infantry/heavy` | 60/1 | 8/4/7/6/4 | 13 | 750/160 |
| `Prussian Auxillia` | `cavalry/missile` | 24/1 | 11/5/4/1/3 | 9 | 500/180 |
| `Order Militia` | `infantry/light` | 60/1 | 5/3/5/7/5 | 10 | 500/180 |
| `NE Caravan Guard` | `infantry/heavy` | 60/1 | 8/5/10/6/0 | 13 | 700/220 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Christ Knights` | `cavalry/heavy` | 24/1 | 6/12/6/4/5 | 15 | 970/600 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Teutonic Knights` | `infantry/heavy` | 48/1 | 9/3/12/7/3 | 15 | 800/400 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Grandmaster Knights` | `cavalry/heavy` | 32/1 | 9/14/20/6/4 | 17 | 2400/350 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Prussian Infantry` | `infantry/heavy` | 48/1 | 4/3/5/6/5 | 11 | 270/180 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Teuton Zweihander` | `infantry/heavy` | 60/1 | 17/5/7/8/0 | 13 | 750/240 |

</details>

<details><summary><code>timurids</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/7/9/0 | 12 | 850/250 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/13/12/5/4 | 12 | 800/800 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `Janissary Musketeers` | `infantry/skirmish` | 60/1 | 30/3/5/9/0 | 15 | 800/220 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `ME Hand Gunners` | `infantry/skirmish` | 60/1 | 20/4/4/8/0 | 13 | 750/200 |
| `ME Hand Gunners2` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 670/225 |
| `Kashtim Thralls` | `infantry/light` | 60/1 | 2/1/0/6/3 | 6 | 150/100 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/7/3 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 4/3/7/4/4 | 11 | 600/300 |
| `Hoshiga Horse Archers` | `cavalry/missile` | 40/1 | 4/5/1/2/3 | 12 | 600/240 |
| `Hoschuchi Lancers` | `cavalry/light` | 40/1 | 8/9/4/3/3 | 14 | 600/220 |
| `Khorchi Horse Archers` | `cavalry/missile` | 40/1 | 7/4/9/4/4 | 14 | 1000/350 |
| `Turhagut Lancers` | `cavalry/heavy` | 40/1 | 9/9/10/4/4 | 14 | 1100/350 |
| `Khabutu Archers` | `infantry/missile` | 60/1 | 5/1/1/7/3 | 11 | 450/180 |
| `Keshikten Bodyguard` | `cavalry/heavy` | 12/1 | 6/4/13/7/5 | 16 | 510/0 |
| `Dismounted Khorchi Archers` | `infantry/missile` | 48/1 | 7/2/7/6/3 | 13 | 850/250 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 19/3/3/5/0 | 12 | 750/250 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/3 | 14 | 700/350 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 32/1 | 10/8/14/6/4 | 16 | 1200/600 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/9/8/3/4 | 10 | 600/200 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 80/1 | 4/3/6/4/0 | 9 | 320/150 |
| `Repeater Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/4/3 | 10 | 850/250 |
| `Eastern Spearmen` | `infantry/spearmen` | 80/1 | 2/2/0/7/2 | 9 | 200/100 |
| `Rajput Heavy Infantry` | `infantry/heavy` | 60/1 | 10/5/11/7/4 | 17 | 850/250 |
| `Indian Swordsmen` | `infantry/heavy` | 60/1 | 6/4/6/8/3 | 11 | 750/200 |
| `Indian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/6/4/4 | 10 | 600/150 |
| `Hindu Axemen` | `infantry/heavy` | 60/1 | 15/7/8/8/0 | 12 | 750/200 |
| `Hindu Swordsmen` | `infantry/heavy` | 60/1 | 9/4/7/9/4 | 11 | 750/750 |
| `Hindu Cavalry` | `cavalry/heavy` | 24/1 | 9/14/8/7/4 | 12 | 800/800 |
| `Ghazni Heavy Spearmen` | `infantry/spearmen` | 80/1 | 7/4/11/6/4 | 14 | 800/400 |
| `Disamounted Turhagut` | `infantry/heavy` | 80/1 | 4/4/8/3/7 | 13 | 750/200 |
| `ME Caravan Guard` | `infantry/missile` | 60/1 | 3/3/6/5/4 | 13 | 700/220 |
| `Tarkhan Heroes` | `cavalry/heavy` | 32/1 | 8/14/18/6/4 | 18 | 1400/700 |
| `Naffatun Cav` | `cavalry/missile` | 24/1 | 34/2/0/12/0 | 9 | 810/380 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `ME Hand Gunners2g` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 0/0 |
| `Aldari` | `cavalry/light` | 32/1 | 7/8/5/4/3 | 12 | 595/265 |
| `Chinese Dragon Guards` | `cavalry/heavy` | 32/1 | 9/3/17/4/4 | 15 | 850/150 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 4/3/5/7/2 | 18 | 600/200 |
| `Fire Lancers` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `great knights arab` | `cavalry/heavy` | 32/1 | 7/14/13/6/3 | 14 | 1200/600 |
| `Jet Black Lancers` | `cavalry/heavy` | 40/1 | 9/9/10/4/4 | 14 | 1100/350 |
| `Khans Guard` | `cavalry/heavy` | 40/1 | 9/9/10/4/4 | 14 | 1100/350 |
| `Muslim Horse Archers Guild` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Sibiryaki Junior Militia` | `infantry/skirmish` | 48/1 | 2/2/0/5/0 | 6 | 290/120 |
| `timurid guard horsearcher` | `cavalry/heavy` | 40/1 | 9/4/13/7/5 | 16 | 510/0 |
| `Timurid Guardsmen` | `cavalry/heavy` | 32/1 | 10/16/18/6/4 | 18 | 1400/700 |
| `Timurid Halberdier` | `infantry/heavy` | 60/1 | 16/6/12/8/0 | 15 | 850/250 |
| `timurid royal foot` | `infantry/heavy` | 60/1 | 9/4/12/8/0 | 15 | 850/250 |
| `Yuan Crossbowmen` | `infantry/missile` | 60/1 | 9/1/6/4/7 | 14 | 750/200 |
| `Yuan Heavy Cavalrymen` | `cavalry/heavy` | 40/1 | 9/9/12/4/4 | 14 | 1100/350 |
| `Yuan Heavy Infantry` | `infantry/spearmen` | 60/1 | 10/4/9/4/7 | 14 | 750/200 |
| `Yuan Heavy Spearmen` | `infantry/spearmen` | 60/1 | 7/4/9/4/7 | 14 | 750/200 |
| `Yuan Shock Infantry` | `infantry/heavy` | 60/1 | 17/7/13/9/0 | 13 | 750/220 |

</details>

<details><summary><code>turks</code>（61 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 2/3/3/4/0 | 7 | 420/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 400/160 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/0/3/2 | 10 | 450/180 |
| `Sipahi Lancers` | `cavalry/heavy` | 32/1 | 6/12/13/6/4 | 14 | 1200/500 |
| `Quapukulu` | `cavalry/heavy` | 24/1 | 10/12/17/6/4 | 16 | 1400/500 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/13/12/5/4 | 12 | 800/800 |
| `ME Late Bodyguard` | `cavalry/heavy` | 12/1 | 6/14/16/9/4 | 18 | 795/0 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/3 | 9 | 450/450 |
| `Ottoman Infantry` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 15 | 850/250 |
| `Janissary Archers` | `infantry/missile` | 60/1 | 7/2/6/8/3 | 15 | 800/220 |
| `Janissary Musketeers` | `infantry/skirmish` | 60/1 | 30/3/5/9/0 | 15 | 800/220 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/2/7/2 | 8 | 500/150 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `ME Hand Gunners2` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 670/225 |
| `Armenian Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 6 | 350/350 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/7/3 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 4/3/7/4/4 | 11 | 600/300 |
| `Janissary Heavy Inf` | `infantry/heavy` | 60/1 | 19/7/9/8/3 | 15 | 800/250 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/6/3/6 | 9 | 500/160 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 80/1 | 3/3/3/5/6 | 9 | 600/160 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Mangonel` | `siege/missile` | 16/1 | 1/1/2/7/0 | 13 | 590/200 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Janissary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/4/6/8/0 | 15 | 750/250 |
| `Dismounted Hasham` | `infantry/heavy` | 60/1 | 9/4/8/9/3 | 15 | 800/220 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 10/4/9/9/3 | 14 | 700/700 |
| `Armenian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/7/3 | 11 | 750/750 |
| `Turkish Ghulams` | `cavalry/heavy` | 24/1 | 8/9/10/5/3 | 14 | 900/220 |
| `iqta'dar` | `cavalry/missile` | 32/1 | 7/4/11/6/3 | 14 | 1200/600 |
| `Turkish Crossbowmen` | `infantry/missile` | 60/1 | 10/1/4/5/0 | 9 | 700/180 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/3 | 14 | 700/350 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/4/7/3 | 10 | 500/150 |
| `Sipahi Macemen` | `infantry/heavy` | 60/1 | 8/4/9/6/4 | 14 | 850/220 |
| `Janissary Swordsmen` | `infantry/heavy` | 60/1 | 9/5/8/6/4 | 15 | 850/220 |
| `Seljuk Archers` | `cavalry/missile` | 32/1 | 5/4/6/6/4 | 14 | 1000/500 |
| `Turkopole Archers` | `infantry/missile` | 60/1 | 3/2/3/7/2 | 9 | 400/120 |
| `ME Caravan Guard` | `infantry/missile` | 60/1 | 3/3/6/5/4 | 13 | 700/220 |
| `Ottoman Palace Guards` | `infantry/heavy` | 60/1 | 21/7/11/9/0 | 15 | 900/450 |
| `H Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/4/9/3/8 | 11 | 850/220 |
| `Bulgarian Guards` | `infantry/heavy` | 60/1 | 17/6/11/7/0 | 15 | 850/250 |
| `Deli Frontier Cavalry` | `cavalry/light` | 32/1 | 7/12/5/6/3 | 16 | 700/280 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `ME Hand Gunners2g` | `infantry/skirmish` | 60/1 | 11/3/6/7/0 | 10 | 0/0 |
| `Berdiche Militiag` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 0/0 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 4/3/5/7/2 | 18 | 600/200 |
| `great knights arab` | `cavalry/heavy` | 32/1 | 7/14/13/6/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Muslim Horse Archers Guild` | `cavalry/missile` | 32/1 | 4/4/7/6/3 | 14 | 800/400 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>venice</code>（101 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 14 | 1190/275 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 7/12/8/4/5 | 16 | 1110/500 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 5/16/22/6/4 | 14 | 2400/350 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/3 | 9 | 350/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 12/1 | 5/15/21/9/2 | 18 | 830/0 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 5/14/8/9/3 | 18 | 555/0 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/11/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Condottieri` | `cavalry/heavy` | 24/1 | 8/15/20/6/0 | 11 | 750/750 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Stradiots` | `cavalry/light` | 32/1 | 10/9/6/5/4 | 16 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 9/6/7/3/0 | 10 | 700/200 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/6/6/0 | 9 | 650/180 |
| `Aventurier` | `infantry/missile` | 60/1 | 13/3/9/6/2 | 13 | 850/300 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/4/2/7 | 6 | 550/190 |
| `Venetian Archers` | `infantry/missile` | 60/1 | 6/3/6/7/2 | 11 | 800/200 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 22/1/4/5/2 | 9 | 650/220 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/7 | 8 | 700/700 |
| `Free Company Longbowmen` | `infantry/missile` | 60/1 | 6/2/4/6/2 | 8 | 700/700 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 3/4/7/6/0 | 11 | 800/250 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/160 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/4/1/9 | 8 | 340/180 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 4/3/4/3/7 | 12 | 450/200 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 60/1 | 10/4/9/5/5 | 13 | 850/250 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/1 | 8/4/6/9/5 | 15 | 650/300 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 48/1 | 8/3/11/7/3 | 12 | 600/600 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 18/6/4/2/2 | 10 | 700/240 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `Swiss Halberdiers` | `infantry/heavy` | 60/1 | 19/6/10/10/0 | 16 | 950/950 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Monster Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1350/400 |
| `Flemish Pikemen` | `infantry/spearmen` | 80/1 | 3/4/5/6/0 | 11 | 600/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/6/9/5 | 15 | 600/300 |
| `Dismounted Knights Templar` | `infantry/heavy` | 48/1 | 12/4/7/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 48/1 | 9/4/7/10/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 48/1 | 9/4/6/10/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 48/1 | 9/3/6/8/5 | 16 | 850/160 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/12/10/6/3 | 17 | 1200/200 |
| `Arbalesters` | `infantry/missile` | 60/1 | 10/1/3/3/0 | 8 | 600/600 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 14/6/11/7/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 48/1 | 12/4/11/6/4 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/10/6/5 | 19 | 1250/220 |
| `Foot Condottieri` | `infantry/heavy` | 60/1 | 17/6/12/7/0 | 13 | 850/250 |
| `SE Caravan Guard` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 13 | 700/220 |
| `Spadacini` | `infantry/light` | 60/1 | 4/3/4/5/7 | 11 | 400/150 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Excusati Guard` | `infantry/spearmen` | 80/1 | 5/4/7/5/7 | 11 | 750/220 |
| `Genoese Arbalesters` | `infantry/missile` | 60/1 | 16/3/9/6/2 | 13 | 850/300 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 8/5/2/7/2 | 8 | 400/160 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 2/3/2/4/3 | 7 | 420/180 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 32/1 | 7/12/14/5/3 | 16 | 1100/550 |
| `Serragente Officers` | `infantry/heavy` | 60/1 | 17/6/11/6/0 | 14 | 850/400 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Halberd Militiag` | `infantry/heavy` | 60/1 | 8/5/4/7/0 | 8 | 0/0 |
| `German Handgunnersg` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 0/0 |
| `Carroccio Standard V` | `siege/light` | 48/1 | 5/4/4/5/7 | 16 | 375/80 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 5/16/11/4/0 | 14 | 1525/300 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 7/4/13/7/3 | 13 | 1295/225 |
| `Fallen Auxillaries` | `infantry/light` | 60/1 | 5/3/0/3/0 | 11 | 130/130 |
| `Fallen Auxillary Crossbowmen` | `infantry/missile` | 60/1 | 11/2/8/5/5 | 9 | 650/200 |
| `Fallen Auxillary Outrider` | `cavalry/heavy` | 32/1 | 7/4/8/5/5 | 15 | 700/400 |
| `Fallen Auxillary Pikemen` | `infantry/spearmen` | 80/1 | 2/3/8/5/5 | 7 | 420/200 |
| `Fallen Auxillary Spearmen` | `infantry/spearmen` | 60/1 | 4/3/8/5/5 | 12 | 450/200 |
| `Fallen Auxillary Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 10 | 750/200 |
| `Fallen Inquisition Cavalry` | `cavalry/heavy` | 32/1 | 10/5/15/2/3 | 15 | 850/150 |
| `Fallen Templar Knights` | `cavalry/heavy` | 32/1 | 9/12/8/7/3 | 17 | 1100/180 |
| `Great Cross` | `siege/light` | 24/1 | 5/4/4/5/7 | 16 | 250/250 |
| `Great Knights` | `cavalry/heavy` | 32/1 | 7/14/15/4/3 | 14 | 1200/600 |
| `Knights of El Cid` | `cavalry/heavy` | 24/1 | 7/14/8/6/5 | 19 | 1320/250 |
| `Knights of the slain Dragon` | `cavalry/heavy` | 24/1 | 6/14/13/3/3 | 16 | 1200/600 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/3/4/7/5 | 11 | 280/180 |
| `Maltese Hoop Thrower` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Fire Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `Urban Militias` | `infantry/light` | 60/1 | 5/3/2/5/0 | 6 | 270/115 |
| `Paladins` | `cavalry/heavy` | 24/1 | 7/12/13/4/3 | 16 | 1100/550 |
| `Princess2` | `infantry/heavy` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |
| `Rangers` | `infantry/missile` | 60/1 | 7/3/6/8/2 | 15 | 850/300 |
| `Rangers Crossbow` | `infantry/missile` | 60/1 | 16/3/6/8/2 | 15 | 850/300 |
| `Ravenna Elite Crossbowmen` | `infantry/missile` | 60/1 | 14/2/7/4/7 | 11 | 850/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 10/5/11/4/0 | 14 | 1530/365 |
| `Knights of the Round Table` | `cavalry/heavy` | 32/3 | 10/14/15/5/3 | 19 | 1500/750 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 2/2/0/1/7 | 9 | 140/135 |
| `Swiss Knights` | `cavalry/heavy` | 24/1 | 6/15/17/3/3 | 11 | 850/850 |
| `Swiss Men at Arms` | `infantry/heavy` | 60/1 | 22/7/10/8/0 | 13 | 850/220 |

</details>
