# Wars of Beleriand (Full Release 1)

- **來源**: `/tmp/m2ex_inbox_digest/wars_of_beleriand_full_release_1`
- **CAS 入庫狀態**: `wars_of_beleriand@1.0`（100% 可還原；31,004 檔 / 28.34 GB / 去重省 9.74 GB / 驗證 23,914 物件 / 索引 `wars_of_beleriand@1.0.json`）
- **檔案識別**: `wars_of_beleriand_full_release_1`

---

## 1. Script 系統

### Squirrel 腳本 (`.nut`, 共 54 支)
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/ammo_tracker.nut` (353 行) — 函式: `opt`, `update`, `cardsArea`, `hudShown`, `hdBattleHud`, `menuOpen`, `watchHideKey`, `findHideKeys`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/example.nut` (2357 行) — 函式: `update`, `layout`, `render`, `drawMenu`, `apply`, `onAreaClicked`, `hit`, `isSelected`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/legacy_battle_buttons.nut` (475 行) — 函式: `update`, `findKings`, `probe`, `dressHud`, `hud`, `commandRing`, `layout`, `render`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/legacy_menu_vanilla.nut` (2621 行) — 函式: `style`, `loadArt`, `update`, `takeOverScroll`, `closeNative`, `layout`, `render`, `E`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/legacy_quests_data.nut` (2884 行)
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/legacy_rewards.nut` (662 行) — 函式: `update`, `giveBodyguard`, `offerInCapital`, `unitType`, `giveUnit`, `giveAncillary`, `giveTrait`, `abilityOf`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/menu_fx.nut` (510 行) — 函式: `step`, `opt`, `inGame`, `theme`, `sweepAt`, `pulse`, `flicker`, `ease`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/menu_style.nut` (665 行) — 函式: `bottomPanel`, `panelHeight`, `cardsTop`, `area`, `fit`, `hasTint`, `art`, `texture`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/onod_voice.nut` (24 行)
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/options_menu.nut` (560 行) — 函式: `store`, `settings`, `copy`, `get`, `set`, `section`, `value`, `blocked`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/silm_intro.nut` (655 行) — 函式: `factionName`, `has`, `seen`, `markSeen`, `start`, `update`, `pressed`, `begin`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/silm_intro_data.nut` (1505 行)
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/top_bar.nut` (399 行) — 函式: `opt`, `update`, `menuOpen`, `moveHud`, `render`, `texts`, `buttons`, `measure`
- `Medieval II Total War/mods/Silmarillion_Total_War/script/modules/trade_routes.nut` (898 行) — 函式: `opt`, `update`, `toggle`, `gather`, `collect`, `collectTech`, `arc`, `sitesOf`
- `Medieval II Total War/script/core/fonts.nut` (11 行)
- `Medieval II Total War/script/core/images.nut` (17 行)
- `Medieval II Total War/script/core/scale.nut` (12 行)
- `Medieval II Total War/script/core/styles.nut` (16 行)
- `Medieval II Total War/script/core/theme.nut` (44 行) — 函式: `open`
- `Medieval II Total War/script/main.nut` (132 行) — 函式: `loadMods`, `loadSections`
- `Medieval II Total War/script/manifest.nut` (6 行)
- `Medieval II Total War/script/modules/ammo_tracker.nut` (314 行) — 函式: `opt`, `update`, `hudShown`, `hdBattleHud`, `menuOpen`, `watchHideKey`, `findHideKeys`, `norm`
- `Medieval II Total War/script/modules/army_sort.nut` (518 行) — 函式: `opt`, `update`, `pass`, `groupOf`, `isGeneral`, `desired`, `begin`, `nextWay`
- `Medieval II Total War/script/modules/example.nut` (2290 行) — 函式: `update`, `layout`, `render`, `drawMenu`, `apply`, `onAreaClicked`, `hit`, `isSelected`
- `Medieval II Total War/script/modules/friendly_vision.nut` (290 行) — 函式: `update`, `check`, `apply`, `grant`, `areaOf`, `diplomats`, `kindOf`, `diplomatNear`
- `Medieval II Total War/script/modules/legacy_battle_buttons.nut` (385 行) — 函式: `update`, `findKings`, `layout`, `render`, `drawButton`, `tooltip`, `pie`, `arc`
- `Medieval II Total War/script/modules/legacy_battle_ui.nut` (119 行) — 函式: `update`, `factionKey`, `dress`, `metal`, `lighten`
- `Medieval II Total War/script/modules/legacy_menu_vanilla.nut` (1595 行) — 函式: `loadArt`, `update`, `layout`, `render`, `E`, `key`, `drawMenu`, `drawSidebar`
- `Medieval II Total War/script/modules/legacy_quests_data.nut` (1044 行)
- `Medieval II Total War/script/modules/legacy_rewards.nut` (551 行) — 函式: `update`, `giveBodyguard`, `unitType`, `giveUnit`, `giveAncillary`, `giveTrait`, `mayTry`, `refused`
- `Medieval II Total War/script/modules/m2ex_toggles.nut` (141 行) — 函式: `home`, `has`, `hdUiOn`, `hdFeature`, `hdRow`, `prefRow`, `saved`, `push`
- `Medieval II Total War/script/modules/maedhros_moves.nut` (95 行) — 函式: `stomp`, `roll`, `stompMove`, `leap`
- `Medieval II Total War/script/modules/options_menu.nut` (507 行) — 函式: `store`, `settings`, `copy`, `get`, `set`, `section`, `value`, `blocked`
- `Medieval II Total War/script/modules/replenishment.nut` (186 行) — 函式: `onFactionTurnStart`, `placeOf`, `friendly`, `replenishArmy`, `read`, `turn`
- `Medieval II Total War/script/modules/top_bar.nut` (399 行) — 函式: `opt`, `update`, `menuOpen`, `moveHud`, `render`, `texts`, `buttons`, `measure`
- `Medieval II Total War/script/ui/battle/hud/battle_hud.nut` (1036 行) — 函式: `open`, `commandLive`, `commandLit`, `runCommand`, `stepSpeed`, `refreshFactionSymbol`, `timeText`, `strengthText`
- `Medieval II Total War/script/ui/battle/hud/radar.nut` (512 行) — 函式: `open`, `adopt`, `worldToPx`, `pxToWorld`, `update`, `alignment`, `blipInk`, `blipSize`
- `Medieval II Total War/script/ui/battle/hud/shortcuts.nut` (179 行) — 函式: `open`, `claim`, `active`, `verify`, `fire`, `formation`
- `Medieval II Total War/script/ui/battle/hud/ui_cards.nut` (670 行) — 函式: `open`, `update`, `rackCount`, `rackUnit`, `cardRect`, `cardPicked`, `cardAt`, `renderCard`
- `Medieval II Total War/script/ui/battle/tooltips/battle_tooltips.nut` (282 行) — 函式: `open`, `buildingText`, `supportArmyText`, `update`, `unitText`, `verify`, `render`
- ... 其餘 14 支 `.nut` 省略

### Lua / EOP 腳本 (`.lua`, 總計 33 支，核心自訂腳本 13 支)
- `Medieval II Total War/mods/Silmarillion_Total_War/eopData/eopScripts/helpers/dkjson.lua` (748 行) — 函式: `isarray`, `escapeutf8`, `fsub`, `quotestring`, `replace`, `updatedecpoint`, `num2str`, `str2num`
- `Medieval II Total War/mods/Silmarillion_Total_War/eopData/eopScripts/helpers/f-strings.lua` (64 行) — 函式: `scan_using`, `snd`, `format`
- `Medieval II Total War/mods/Silmarillion_Total_War/eopData/eopScripts/helpers/inspect.lua` (2639 行) — 函式: `prequire`, `findenv`, `q`, `s`, `gensym`, `safestr`, `comment`, `globerr`
- `Medieval II Total War/mods/Silmarillion_Total_War/eopData/eopScripts/helpers/mobdebug.lua` (2639 行) — 函式: `prequire`, `findenv`, `q`, `s`, `gensym`, `safestr`, `comment`, `globerr`
- `Medieval II Total War/mods/Silmarillion_Total_War/eopData/eopScripts/helpers/profiler.lua` (194 行) — 函式: `profile.hooker`, `profile.setclock`, `profile.start`, `profile.stop`, `profile.reset`, `profile.comp`, `profile.query`, `profile.report`
- `Medieval II Total War/mods/Silmarillion_Total_War/eopData/eopScripts/helpers/tableSave.lua` (170 行)
- `Medieval II Total War/mods/Silmarillion_Total_War/eopData/eopScripts/luaPluginScript.lua` (48 行) — 函式: `onPluginLoad`, `draw`, `onCampaignMapLoaded`
- `Medieval II Total War/mods/Silmarillion_Total_War/youneuoy_Data/plugins/lua/helpers/EopLuaHelpers.lua` (1384 行) — 函式: `randomNumber`, `randomPercent`, `getRandomAgentType`, `getRandomSettlementByFaction`, `getRandomRebelSettlement`, `getRandomFaction`, `getRandomResourceBySettlement`, `getRandomFactionByDiplomaticStance`
- `Medieval II Total War/mods/Silmarillion_Total_War/youneuoy_Data/plugins/lua/helpers/inspect.lua` (334 行) — 函式: `rawpairs`, `smartQuote`, `escape`, `isIdentifier`, `isSequenceKey`, `sortKeys`, `getSequenceLength`, `getNonSequentialKeys`
- `Medieval II Total War/mods/Silmarillion_Total_War/youneuoy_Data/plugins/lua/helpers/mobdebug.lua` (1659 行) — 函式: `findenv`, `q`, `s`, `gensym`, `safestr`, `comment`, `globerr`, `safename`
- `Medieval II Total War/mods/Silmarillion_Total_War/youneuoy_Data/plugins/lua/helpers/tableSave.lua` (169 行)
- `Medieval II Total War/mods/Silmarillion_Total_War/youneuoy_Data/plugins/lua/luaPluginScript.lua` (49 行) — 函式: `onLoadSaveFile`, `onCreateSaveFile`, `onPluginLoad`
- `Medieval II Total War/mods/Silmarillion_Total_War/youneuoy_Data/plugins/lua/myconfigs.lua` (5 行)

### 戰役腳本 (`campaign_script.txt`, 共 6 份)
#### `Medieval II Total War/data/world/maps/campaign/norman_prologue/campaign_script.txt`
- 行數: **2443** | `monitor_event`: **123** | Counters: **59** | `historic_event`: **0** | `spawn_army`: **0**
- 主要監聽事件: `ScrollOpened` (17), `ScrollClosed` (17), `ShortcutTriggered` (6), `GeneralCaptureSettlement` (3), `BattleDeploymentPhaseCommenced` (2), `SiegeEquipmentCompleted` (2), `PostBattle` (2), `AddedToTrainingQueue` (2)
- 計數器範例: `AssassinKilled`, `AssassinationFailed`, `AssassinationSucceeded`, `Checkpoint`, `ChurchAdded`, `Completed_Camera_Moves`, `LondonCaptured`, `LondonNotCaptured`, `LondonUnderSiege`, `MESSAGE_CLOSED`, `MESSAGE_OPENED`, `MonitorCamera`, `NottinghamCaptured`, `NottinghamNotCaptured`, `NottinghamUnderSiege`, `OpenedSummaryScroll`, `Opened_Assassination_Scroll`, `Opened_Building_Browser_Scroll`, `Opened_Character_Scroll`, `Opened_Diplomatic_Standing_Scroll` ... (+39)

#### `Medieval II Total War/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **3545** | `monitor_event`: **34** | Counters: **8** | `historic_event`: **3** | `spawn_army`: **19**
- 主要監聽事件: `EventCounter` (6), `ScrollOpened` (2), `ScrollClosed` (2), `TileSeen` (1), `ObjSeen` (1)
- 歷史事件範例: `america_discovered`, `aztecs_contacted`, `player_first_huge_cathedral`
- 計數器範例: `Opened_Faction_Overview_Scroll`, `Opened_Settlement_Scroll`, `mongols_baghdad`, `mongols_sarkel`, `mongols_yerevan`, `timurids_baghdad`, `timurids_sarkel`, `timurids_yerevan`

#### `Medieval II Total War/mods/Silmarillion_Total_War/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **6952** | `monitor_event`: **201** | Counters: **79** | `historic_event`: **22** | `spawn_army`: **200**
- 主要監聽事件: `FactionTurnStart` (71), `GeneralAssaultsResidence` (53), `PreFactionTurnStart` (2), `FactionTurnEnd` (2), `ButtonPressed` (1)
- 歷史事件範例: `dagor_bragollach`, `faction_info_feanor`, `fingolfin_reinforcements`, `himring_reinforcements`, `key`, `nargo_fallen`, `nargo_outcome_hidden`, `nargo_outcome_pride`, `nargo_warning_angband`, `nargo_warning_finarfin`, `nargo_warning_glaurung`, `nargo_warning_other`, `ulfang_oath_angband`, `ulfang_oath_feanor`, `ulfang_oath_other`, `ulfang_oath_ulfang`, `ulfang_outcome_betrayal`, `ulfang_outcome_betrayal_angband`, `ulfang_outcome_betrayal_feanor`, `ulfang_outcome_loyal`, `ulfang_outcome_loyal_angband`, `ulfang_outcome_loyal_feanor`
- 計數器範例: `brag_dragon_now`, `brag_fired`, `brag_spawned`, `faction_ID_sicily`, `fingolfin_reinforce_timer`, `garr_adurant_bridge`, `garr_amon_darthir`, `garr_amon_ereb`, `garr_angalaur_hurin`, `garr_ardhon_nin_apadron`, `garr_athrad_teiglin`, `garr_balar`, `garr_bar_beora`, `garr_barad_eithel`, `garr_belegost_gate`, `garr_brithombar`, `garr_caras_rhunedain`, `garr_caves_of_androth`, `garr_dor_dungol`, `garr_dor_lomin` ... (+59)

#### `Medieval II Total War/__filesync_incoming/mods/Silmarillion_Total_War/data/world/maps/campaign/campaign_script.txt`
- 行數: **58** | `monitor_event`: **4** | Counters: **2** | `historic_event`: **1** | `spawn_army`: **1**
- 主要監聽事件: `PreFactionTurnStart` (2), `ButtonPressed` (1)
- 歷史事件範例: `faction_info_feanor`
- 計數器範例: `faction_ID_sicily`, `seasons_counter`

#### `Medieval II Total War/mods/Silmarillion_Total_War/data/world/maps/campaign/custom/japan/campaign_script.txt`
- 行數: **10** | `monitor_event`: **0** | Counters: **0** | `historic_event`: **0** | `spawn_army`: **0**

#### `Medieval II Total War/mods/Silmarillion_Total_War/data/world/maps/campaign/custom/india/campaign_script.txt`
- 行數: **11** | `monitor_event`: **0** | Counters: **0** | `historic_event`: **0** | `spawn_army`: **0**

- 其他腳本/事件：`py`=1, `descr_events`=6

---

## 2. 勢力 (Factions)

來源：`Medieval II Total War/mods/Silmarillion_Total_War/data/descr_sm_factions.txt`（共 **24** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `sicily` | `greek` | `orthodox` | True | teutonic |
| `hungary` | `greek` | `orthodox` | True | True |
| `mongols` | `greek` | `orthodox` | True | True |
| `denmark` | `greek` | `orthodox` | True | True |
| `milan` | `greek` | `orthodox` | True | True |
| `egypt` | `greek` | `sindar` | True | True |
| `byzantium` | `greek` | `sindar` | True | True |
| `turks` | `greek` | `sindar` | True | True |
| `aztecs` | `greek` | `nandor` | True | True |
| `scotland` | `greek` | `nandor` | True | True |
| `moors` | `southern_european` | `islam` | True | True |
| `france` | `southern_european` | `islam` | True | True |
| `timurids` | `northern_european` | `pagan` | True | True |
| `papal_states` | `northern_european` | `pagan` | True | False |
| `normans` | `northern_european` | `pagan` | True | True |
| `russia` | `northern_european` | `pagan` | True | True |
| `venice` | `middle_eastern` | `bor` | True | True |
| `poland` | `middle_eastern` | `ulfang` | True | True |
| `england` | `eastern_european` | `catholic` | True | teutonic |
| `hre` | `eastern_european` | `catholic` | True | teutonic |
| `portugal` | `eastern_european` | `catholic` | True | teutonic |
| `spain` | `eastern_european` | `catholic` | True | teutonic |
| `saxons` | `northern_european` | `catholic` | False | True |
| `slave` | `northern_european` | `heretic` | True | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Medieval II Total War/data/world/maps/campaign/norman_prologue/descr_strat.txt`
- 可玩勢力 (1): `normans`
- 不可玩勢力 (4): `slave`, `saxons`, `scotland`, `papal_states`
- 初始城鎮數: `slave`:4, `saxons`:2, `scotland`:1, `normans`:1, `papal_states`:1

#### `Medieval II Total War/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (17): `england`, `france`, `hre`, `spain`, `venice`, `sicily`, `milan`, `scotland`, `byzantium`, `russia`, `moors`, `turks`, `egypt`, `denmark`, `portugal`, `poland`, `hungary`
- 不可玩勢力 (5): `papal_states`, `aztecs`, `mongols`, `timurids`, `slave`
- 初始城鎮數: `slave`:59, `hre`:6, `france`:5, `byzantium`:5, `moors`:4, `turks`:4, `england`:3, `venice`:3, `egypt`:3, `aztecs`:3, `spain`:2, `sicily`:2, `milan`:2, `portugal`:2, `poland`:2

#### `Medieval II Total War/mods/Silmarillion_Total_War/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (14): `sicily`, `hungary`, `mongols`, `denmark`, `egypt`, `byzantium`, `aztecs`, `moors`, `france`, `normans`, `venice`, `poland`, `england`, `hre`
- 不可玩勢力 (7): `turks`, `papal_states`, `portugal`, `scotland`, `spain`, `timurids`, `slave`
- 初始城鎮數: `slave`:112, `byzantium`:12, `sicily`:8, `egypt`:7, `timurids`:7, `mongols`:6, `england`:6, `hungary`:5, `denmark`:4, `normans`:4, `poland`:4, `scotland`:4, `aztecs`:3, `venice`:3, `turks`:3

#### `Medieval II Total War/__filesync_incoming/mods/Silmarillion_Total_War/data/world/maps/campaign/descr_strat.txt`
- 可玩勢力 (14): `sicily`, `hungary`, `mongols`, `denmark`, `egypt`, `byzantium`, `aztecs`, `moors`, `france`, `normans`, `venice`, `poland`, `england`, `hre`
- 不可玩勢力 (6): `turks`, `papal_states`, `timurids`, `portugal`, `scotland`, `slave`
- 初始城鎮數: `slave`:103, `byzantium`:12, `sicily`:8, `egypt`:7, `mongols`:6, `england`:6, `timurids`:6, `hungary`:5, `denmark`:4, `moors`:4, `normans`:4, `poland`:4, `portugal`:4, `scotland`:4, `aztecs`:3

#### `Medieval II Total War/mods/Silmarillion_Total_War/data/world/maps/campaign/custom/japan/descr_strat.txt`
- 可玩勢力 (2): `england`, `france`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:38, `england`:1, `france`:1

#### `Medieval II Total War/mods/Silmarillion_Total_War/data/world/maps/campaign/custom/india/descr_strat.txt`
- 可玩勢力 (2): `england`, `france`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:22, `england`:1, `france`:1

---

## 3. 建築樹 (Building Tree)

來源：`Medieval II Total War/mods/Silmarillion_Total_War/data/export_descr_buildings.txt`（共 **75** 條建築線，隱藏資源 **27** 個）

- `hidden_resources`: `dorthonion recruitment_region no_recruitment crusade jihad horde_target no_pirates no_brigands hr_none capital_region arable_land iron_present horses_present boats coast mountains forest wasteland grassland hills haven_port caverns_present sirion doriath belegost nogrod hithlum`

| 建築線 (`building`) | 分類 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `` | 5 |  | 0 |
| `core_castle_building` | `` | 5 |  | 0 |
| `hinterland_roads` | `` | 3 |  | 0 |
| `hinterland_c_roads` | `` | 3 |  | 0 |
| `barracks` | `` | 3 |  | 0 |
| `ent_barracks` | `` | 3 |  | 0 |
| `huorn_barracks` | `` | 2 |  | 0 |
| `chariot_workshops` | `` | 2 |  | 0 |
| `edain_barracks` | `` | 3 |  | 0 |
| `mithrim_barracks` | `` | 3 |  | 0 |
| `hador_barracks` | `` | 3 |  | 0 |
| `artillery_barracks` | `` | 3 |  | 0 |
| `hinterland_unique_01` | `` | 9 |  | 0 |
| `hinterland_unique_02` | `` | 9 |  | 0 |
| `hinterland_unique_03` | `` | 9 |  | 0 |
| `hinterland_unique_04` | `` | 9 |  | 0 |
| `hinterland_unique_05` | `` | 9 |  | 0 |
| `hinterland_unique_06` | `` | 2 |  | 0 |
| `siege` | `` | 3 |  | 0 |
| `equestrian` | `` | 3 |  | 0 |
| `missiles` | `` | 3 |  | 0 |
| `market` | `` | 4 |  | 0 |
| `hinterland_farms` | `` | 4 |  | 0 |
| `hunters_camp` | `` | 3 |  | 0 |
| `apiaries` | `` | 3 |  | 0 |
| `ranches` | `` | 3 |  | 0 |
| `hinterland_mines` | `` | 3 |  | 0 |
| `smith` | `` | 6 |  | 0 |
| `craftsman` | `` | 3 |  | 0 |
| `port` | `` | 4 |  | 0 |
| `castle_port` | `` | 4 |  | 0 |
| `health` | `` | 2 |  | 0 |
| `city_hall` | `` | 3 |  | 0 |
| `garrisons` | `` | 3 |  | 0 |
| `temple_noldor` | `` | 3 |  | 0 |
| `shrine_aule` | `` | 1 |  | 0 |
| `shrine_irmo` | `` | 1 |  | 0 |
| `shrine_manwe` | `` | 1 |  | 0 |
| `shrine_orome` | `` | 1 |  | 0 |
| `shrine_tulkas` | `` | 1 |  | 0 |
| `shrine_ulmo` | `` | 1 |  | 0 |
| `shrine_vaire` | `` | 1 |  | 0 |
| `shrine_yavanna` | `` | 1 |  | 0 |
| `temple_sindar` | `` | 3 |  | 0 |
| `temple_nandor` | `` | 3 |  | 0 |
| `temple_avari` | `` | 3 |  | 0 |
| `temple_morgoth` | `` | 4 |  | 0 |
| `temple_dwarves` | `` | 4 |  | 0 |
| `temple_haleth` | `` | 4 |  | 0 |
| `temple_easterlings` | `` | 4 |  | 0 |
| `temple_ulfwath` | `` | 4 |  | 0 |
| `guild_assassins_guild` | `` | 3 |  | 0 |
| `guild_assassins_muslim_guild` | `` | 3 |  | 0 |
| `guild_masons_guild` | `` | 3 |  | 0 |
| `guild_theologians_guild` | `` | 3 |  | 0 |
| `guild_merchants_guild` | `` | 3 |  | 0 |
| `guild_alchemists_guild` | `` | 3 |  | 0 |
| `guild_thiefs_guild` | `` | 3 |  | 0 |
| `guild_explorers_guild` | `` | 3 |  | 0 |
| `guild_swordsmiths_guild` | `` | 3 |  | 0 |
| `guild_templars_chapter_house` | `` | 3 |  | 0 |
| `guild_st_johns_chapter_house` | `` | 3 |  | 0 |
| `guild_teutonic_knights_chapter_house` | `` | 3 |  | 0 |
| `guild_knights_of_santiago_chapter_house` | `` | 3 |  | 0 |
| `guild_woodsmens_guild` | `` | 3 |  | 0 |
| `guild_horse_breeders_guild` | `` | 3 |  | 0 |
| `convert_to_castle` | `` | 3 |  | 0 |
| `convert_to_city` | `` | 5 |  | 0 |
| `hinterland_blue_book_01` | `` | 9 |  | 0 |
| `hinterland_blue_book_02` | `` | 9 |  | 0 |
| `hinterland_blue_book_03` | `` | 9 |  | 0 |
| `hinterland_blue_book_04` | `` | 9 |  | 0 |
| `hinterland_blue_book_05` | `` | 9 |  | 0 |
| `hinterland_blue_book_06` | `` | 9 |  | 0 |
| `hinterland_blue_book_07` | `` | 9 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Medieval II Total War/mods/Silmarillion_Total_War/data/export_descr_unit.txt`（共 **520** 支兵種）

- 兵種分類統計: `infantry/heavy` (108), `infantry/missile` (104), `infantry/spearmen` (81), `infantry/light` (56), `infantry/skirmish` (51), `cavalry/heavy` (38), `siege/missile` (34), `cavalry/missile` (20), `cavalry/light` (15), `cavalry/skirmish` (9), `monster/heavy` (2), `siege/heavy` (1), `ship/light` (1)

### 各勢力兵種表

<details><summary><code>aztecs</code>（39 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Denethor Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ents` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gelion Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Gelion Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gelion Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tol Galen Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tol Galen Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Forest Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Denethor Kinsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Duilwen Lancers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Adurant Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Sarn Athrad Stonehewers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Rathloriel Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rathloriel Spears fc` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rathloriel Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Rathloriel Javelins` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Elder Council` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dwarf Slayers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noldor Honourguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Elf Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Elven Boat` | `ship/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kinsmen of Denethor` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>byzantium</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mablung Fists` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Strongbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Beleg Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mablung Halberds` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Starsworn` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Nan Elmoth Swordsmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Fallen Leaves Guard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Region Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Region Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Region Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Region Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Region Spears detach` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Region Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Region Warriors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Girdle Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Girdle Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Girdle Axemen fc` | `infantry/light` | -/-/-/- | -/- | `` |
| `Girdle Spears` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Girdle Spears detach` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Girdle Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Girdle Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Doriath BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doriath Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Doriath Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Melian` | `infantry/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Vale BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vale Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vale Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vale Axemen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vale Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Vale Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Blackhill Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Blackhill Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guards of the Thousand Caves` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>denmark</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Harp Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Harp Swordsmen fc` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Golden Flower Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fountain Champions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavenly Arch Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Swallow Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `King Retainers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Golden Flower Lords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tower Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pillar Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tree Slingers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wing Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wrath Hammer` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Steel Gateguards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Golden Gateguards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wooden Gateguards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gondolin Scorpion` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gondolin Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gondolin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gondolin Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `King_Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Thorondor` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eagles of Manwe` | `infantry/light` | -/-/-/- | -/- | `` |
| `Glorfindel` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aule Smiths` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Irmo Bowmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Manwe Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Orome Slayers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tulkas Valiants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ulmo Marines` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vaire Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yavanna Gladekeepers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Elven Boat` | `ship/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guard of the King's Tower` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>egypt</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Aran Cir Lim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cirdan BG` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dior Avengers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eglarest Marines` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Eglarest Swords` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Eglarest Swords fc` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eglarest Scouts` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Earendil Mariners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balar Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balar Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Falas Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brithombar Marines` | `infantry/light` | -/-/-/- | -/- | `` |
| `Brithombar Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Brithombar Spearmen detach` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Nimbrethil Foresters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Brithombar Maces` | `infantry/light` | -/-/-/- | -/- | `` |
| `Brithombar Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Brithombar Archers detach` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sirion Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Falas Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Falas Scorpion` | `siege/missile` | -/-/-/- | -/- | `` |
| `Falas Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Falas Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Elven Boat` | `ship/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guard of the Havens` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>england</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Angband Wretches` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Angband Thralls` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Fire Drakes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Balrogs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Irondrakes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gothmog Scourges` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ironshod Axes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Anfauglith Axes` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ironshod Legion` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironshod Legion fc` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironshod Halberds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironshod Halberds detach` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironshod Crossbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ironshod Crossbows detach` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gothmog Trollguard` | `monster/heavy` | -/-/-/- | -/- | `` |
| `Iron Crown Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Iron Crown Maces` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Iron Crown Maces detach` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Angband Boldogs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Angband BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `House Mole` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Enslaved Brawlers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Angband Wargs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Orc Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Morgoth` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gothmog` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Carcharoth` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mammoth Trolls` | `monster/heavy` | -/-/-/- | -/- | `` |
| `Risen Fiends` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orcish Patrol` | `infantry/light` | -/-/-/- | -/- | `` |
| `Orc Looters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Anfauglith Wargs` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Winterfilth Raiders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Boldogs of Thangorodrim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks Glaives` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Wolfguard Sentinel` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dreadguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blackshield Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blackshield Warband` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Blackshield Warg Riders` | `cavalry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>france</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Nogrod BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Forgesworn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vaultwardens` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Stonehewers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Wyrmslayers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nogrod LC` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Nogrod Miners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nogrod Miners fc` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Nogrod Beasthunters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Nogrod_Axethrowers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nogrod_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nogrod Light Chariot` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Nogrod Medium Chariot` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Nogrod Heavy Chariot` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dwarven Thieves` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dwarven Defenders` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Forgesworn Hearthguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dourhand Flails` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hre</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Orc Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sauron` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sauron BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ashclaw Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ashclaw Hunters detach` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ashclaw Warband` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ashclaw Howlers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ashclaw Howlers detach` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ashclaw Wargs` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ashclaw Wargs detach` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ashclaw Pyrewolves` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ashclaw Ashpriests` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bloodfolk Wargs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Bloodfolk Wargs detach` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bloodfolk Trappers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bloodfolk Skirmishers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bloodfolk Blood Drinkers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bloodfolk Longfangs` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bloodfolk Longfangs fc` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Blind Hunters` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Gaurhoth Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gaurhoth Maces` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gaurhoth Wargs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gulkala Warlords` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gulkala Chieftains` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scara_Berserker` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mammoth Trolls` | `monster/heavy` | -/-/-/- | -/- | `` |
| `Risen Fiends` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orcish Patrol` | `infantry/light` | -/-/-/- | -/- | `` |
| `Orc Looters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Anfauglith Wargs` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Winterfilth Raiders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Werewolves of Tol-in-Gaurhoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks Glaives` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Wolfguard Sentinel` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dreadguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blackshield Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blackshield Warband` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Blackshield Warg Riders` | `cavalry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hungary</code>（53 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Barad Eithel Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Barad Eithel Bladesmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Barad Eithel Blademasters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Veteran Bladesmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Veteran Blademasters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vinyamar Marines` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vinyamar Marines fc` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gelydh Lancers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Fingon Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Fingolfin BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ohtari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hurin BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dragonguard` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hithlum Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hithlum Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorlomin Fyrd` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorlomin Fyrd detach` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fingolfin Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fingolfin Scorpion` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fingolfin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fingolfin Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Androth Mattocks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mithrim Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Household Swordsmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Household Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Fingolfin High King` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Aule Smiths` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Irmo Bowmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Manwe Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Orome Slayers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tulkas Valiants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ulmo Marines` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vaire Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yavanna Gladekeepers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Elven Boat` | `ship/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guard of the High King` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>milan</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Vanyar Shield Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vanyar Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ingwe BG` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tirion Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tirion Shield Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tirion Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Grieving Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Teleri Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teleri Spears fc` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teleri Mariners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Teleri Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Teleri Horsearchers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Teleri Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Orome Hunters` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tulkas Adepts` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mandos Doomsmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Icemasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Firemasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Manwe_Herald` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eagles of Manwe` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eonwe` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aule Smiths` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Irmo Bowmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Manwe Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Orome Slayers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tulkas Valiants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ulmo Marines` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vaire Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yavanna Gladekeepers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Elven Boat` | `ship/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mongols</code>（48 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Blacksword Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Finrod Company` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Nargothrond Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nargothrond Pikes` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Nargothrond Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Nargothrond Spears detach` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sirion Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Faroth Stalkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Faroth Scouts` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gwindor Company` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gwindor Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Narog Elders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Talath Dirnen Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Talath Dirnen Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Talath Dirnen Swords` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Talath Dirnen Swords fc` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Talath Dirnen Swords detach` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nargothrond Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Nargothrond Scorpion` | `siege/missile` | -/-/-/- | -/- | `` |
| `Nargothrond Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Nargothrond Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Aule Smiths` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Irmo Bowmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Manwe Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Orome Slayers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tulkas Valiants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ulmo Marines` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vaire Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yavanna Gladekeepers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Elven Boat` | `ship/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Companions of Felagund` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moors</code>（21 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `High Thanes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dragonslayers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Emerald Wardens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Belegost Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Belegost Guardians` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sons Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silvered Hammer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Belegost Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Belegost Axemen fc` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Belegost Halberds` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Belegost Crossbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Belegost Engineers Smoke` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Belegost Engineers Flashbang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Belegost Flametower` | `siege/missile` | -/-/-/- | -/- | `` |
| `Belegost Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `Belegost Gas Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Iron Wall` | `siege/missile` | -/-/-/- | -/- | `` |
| `Dwarven Thieves` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dwarven Defenders` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dragonslayers of Azaghal` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dourhand Flails` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>normans</code>（35 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Doriath Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ephel Brandir Doorwards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Brethil BG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Haleth Shieldmaidens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Malduin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Malduin Spears` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Haladin Dragoon Chariot` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Haladin Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dismounted Haladin Dragoons` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Haladin War Chariot` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Thargelion Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Thargelion Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Thargelion Huscarls` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ulfedhinn` | `infantry/light` | -/-/-/- | -/- | `` |
| `Brethil Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Brethil Fiercemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Brethil Freemen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Easterling Outcasts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Citizen Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gaurwaith` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aspiring Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Unmarred BG` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Unmarred Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Unmarred Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Unmarred Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Unmarred 2h Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Unmarred Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Unmarred Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doorwards of Ephel Brandir` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Fingolfin BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ohtari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fingolfin Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Hador BG` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Exiled Lancers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Fingon Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fingon Swordmasters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fingon Halberds` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Household Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Household Swordsmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Household Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Household Axethrowers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Household Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Household Scouts` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dorlomin Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dorlomin Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorlomin Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Easterling Outcasts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Citizen Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gaurwaith` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aspiring Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hearthguard of Dor-lomin` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>poland</code>（25 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Ulfang Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ulfang BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Brodda Brutes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ulfang Faithless` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ulfang Despoilers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Taskmasters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ulfang Raiders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Ulfang Pillagers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ulfang Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ulfang Plunderers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ulfang Ravagers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastron Horsearchers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Eastron Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Eastron Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastron Falxmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Scouts of Lothlann` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ulfang Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ulfang Executioners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Black Hounds` | `infantry/light` | -/-/-/- | -/- | `` |
| `Easterling Outcasts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gaurwaith` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aspiring Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sons of Ulfang` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>portugal</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Carangwi Bloodgorgers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dusomanuthan_BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Devours_Children` | `infantry/light` | -/-/-/- | -/- | `` |
| `Abomination` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Carangwi_Hunters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Marred_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Marred Skullsplitter` | `infantry/light` | -/-/-/- | -/- | `` |
| `Marred_Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Marred_Axemen_fc` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Marred_Javelins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Carangwi_Goreswarm` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hunting Pack` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Broodmother` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ungoliant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungering Maw` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Carangwi Baneling` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dusomanuthan_Trollbloods` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Zaghanul_Abom` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mammoth Trolls` | `monster/heavy` | -/-/-/- | -/- | `` |
| `Risen Fiends` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orcish Patrol` | `infantry/light` | -/-/-/- | -/- | `` |
| `Orc Looters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Anfauglith Wargs` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Winterfilth Raiders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Palemen BG` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Palemen Berserkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Palemen 2h Axes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Palemen Javelins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Palemen Axes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Palemen Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Brood of Ungoliant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks Glaives` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Wolfguard Sentinel` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dreadguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blackshield Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blackshield Warband` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Blackshield Warg Riders` | `cavalry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>russia</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Old Company` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Beleg Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dread Helms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hunting Wolves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Cuarthol Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cuarthol Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cuarthol Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cuarthol Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cuarthol Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Cuarthol Spearmen fc` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Brigand Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Brigand Axemen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Brigand Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Easterling Outcasts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Citizen Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gaurwaith` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aspiring Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>scotland</code>（31 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Avari BG` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `First Refused` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Avari Hunters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Avari Stalkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Avari Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Avari Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Avari Axemen fc` | `infantry/light` | -/-/-/- | -/- | `` |
| `Avari Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Avari Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Withered Ash` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Grand Huorn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Huorns` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lesser Huorns` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `The First Refused` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>sicily</code>（60 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Alqualonde Accursed` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Maedhros Oathsworn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Maedhros Firstborn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Caranthir BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Curufin BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Helevorn Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Helevorn Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Himring Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Himring Footmen fc` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Thargelion Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Thargelion Axemen detach` | `infantry/light` | -/-/-/- | -/- | `` |
| `Himring Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Thargelion Huntsmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aglon Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Aglon Riders detach` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Twins BG` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Denethor Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Maglor Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feanor BG` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Celegorm Hunters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Aglon Defenders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Himring Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Himring Cavalry detach` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feanor Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Feanor Scorpion` | `siege/missile` | -/-/-/- | -/- | `` |
| `Feanor Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Feanor Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Lothlann Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lothlann Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lothlann Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ulfang Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastron Horsearchers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Eastron Falxmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aule Smiths` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Irmo Bowmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Manwe Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Orome Slayers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tulkas Valiants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ulmo Marines` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vaire Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yavanna Gladekeepers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Elven Boat` | `ship/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oathsworn of Himring` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Risen Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Risen Swordsmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Risen Witchers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mammoth Trolls` | `monster/heavy` | -/-/-/- | -/- | `` |
| `Risen Shamblers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Risen Fiends` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dwarven Thieves` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Easterling Outcasts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dwarven Defenders` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Citizen Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Eastern Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Orcish Patrol` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gaurwaith` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orc Looters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Anfauglith Wargs` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Aspiring Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Winterfilth Raiders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks Glaives` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Wolfguard Sentinel` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dreadguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blackshield Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blackshield Warband` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Blackshield Warg Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dourhand Flails` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>spain</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Glaurung Uruloki` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dragon Riders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Glaurung Fire Drakes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Glaurung` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Glaurung BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Glaurung LC` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Glaurung Heavy Chariot` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Glaurung Bow Chariot` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Glaurung Javelin Chariot` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Glaurung Scouts` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Glaurung Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Glaurung Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Glaurung Spearmen fc` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Glaurung Spearmen detach` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Glaurung Axemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Glaurung Berserkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Glaurung Halberds` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Glaurung Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Large DB` | `siege/heavy` | -/-/-/- | -/- | `` |
| `Mammoth Trolls` | `monster/heavy` | -/-/-/- | -/- | `` |
| `Risen Fiends` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orcish Patrol` | `infantry/light` | -/-/-/- | -/- | `` |
| `Orc Looters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Anfauglith Wargs` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Winterfilth Raiders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Uruks Glaives` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Wolfguard Sentinel` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dreadguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blackshield Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blackshield Warband` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Blackshield Warg Riders` | `cavalry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>timurids</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Iron Champions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Boromir Sons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Beor BG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Beor LC` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ladros Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ladros Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ladros Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rivil Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Ladros Halberdiers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ladros Macemen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ladros Macemen fc` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ladros Beekeepers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ladros Hammers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Skirmishers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dorthonion Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dorthonion Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dorthonion Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Beor Bomb` | `siege/missile` | -/-/-/- | -/- | `` |
| `Easterling Outcasts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Citizen Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gaurwaith` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aspiring Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Companions of Barahir` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>turks</code>（36 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Fingolfin BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ohtari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fingolfin Scorpion` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fingolfin Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fingolfin Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Androth Masons` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hearth_Elders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Androth Mattocks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Androth Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mithrim Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mithrim Swordsmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mithrim Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mithrim Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mithrim Spearmen fc` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mithrim Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mithrim Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mithrim Miners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hithlum Outlaws` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Elven Townguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Falathrim Raiders` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nandor Ambushers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noldor Sellswords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sindar Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cairn Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dishonoured` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goldseekers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lament Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Luthien Suitors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Noldor Companions` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Remorseful` | `infantry/light` | -/-/-/- | -/- | `` |
| `Archers of Androth` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>venice</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Noldor Honourguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bor BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Salamandrine BG` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Faithful LC` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Salamandrine Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Salamandrine Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lothlann Scimitars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lothlann Scimitars fc` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lothlann Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lothlann Fellers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lothlann Halberds` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lothlann Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lothlann Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lothlann Skirmishers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lothlann Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lothlann Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Easterling Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Easterling Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Easterling Outcasts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gaurwaith` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aspiring Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hearthguard of Bor` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Falathrim Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helevorn Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Beor Sons` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dorthonion Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dorthonion Militia` | `infantry/light` | -/-/-/- | -/- | `` |

</details>
