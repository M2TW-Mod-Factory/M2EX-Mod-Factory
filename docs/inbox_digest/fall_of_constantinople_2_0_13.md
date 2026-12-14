# Fall of Constantinople 2.0.13

- **來源**: `/tmp/m2ex_inbox_digest/fall_of_constantinople_2_0_13`
- **CAS 入庫狀態**: `fall_of_constantinople@2.0.13`（100% 可還原；35,566 檔 / 13.49 GB / 去重省 3.61 GB / 驗證 22,549 物件 / 索引 `fall_of_constantinople@2.0.13.json`）
- **檔案識別**: `fall_of_constantinople_2_0_13`

---

## 1. Script 系統

### Lua / EOP 腳本 (`.lua`, 總計 44 支，核心自訂腳本 34 支)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Anims.lua` (82 行) — 函式: `CreateAnimation`, `anim:Play`, `anim:Pause`, `anim:Stop`, `anim:Draw`, `loadAnimFrames`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/BodyguardRanks/BodyguardRanks.lua` (350 行) — 函式: `toNamedChar`, `BGswitch`, `BodyguardRank:applyBodyguardRankFaction`, `BodyguardRank:applyBodyguardRankChar`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Decisions/Decision.lua` (496 行) — 函式: `decision:new`, `decision:newMerchantFavour`, `decision:newVassalState`, `decision:newLeaseArmyDecision`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Decisions/DecisionList.lua` (1157 行)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Decisions/FactionDecisionLists.lua` (359 行)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Draw.lua` (1027 行) — 函式: `Draw:getResMod`, `Draw:pushTransparentButtonStyle`, `Draw:popTransparentButtonStyle`, `Draw:tsCustomButton`, `Draw:tsCustomSmallRingedButton`, `Draw:tsCustomSeparator`, `Draw:TsScrollButtons`, `Draw:DecisionScroll`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/EOPunits.lua` (53 行) — 函式: `addEOPUnits`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/EopCampaignScript/ScriptedEvents.lua` (654 行) — 函式: `achaiaBailifAppointmentEvent`, `civilWarDiploAction`, `scriptedEvents:playEvents`, `scriptedEvents:playCampaignStartEvents`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/FactionCatalogueTables.lua` (144 行) — 函式: `FactionCatalogueTable:getFactionTable`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Factional_Titles/FactionalTitles.lua` (2073 行) — 函式: `factional_Titles.byzantium:determineTitle`, `factional_Titles.aydin:determineTitle`, `factional_Titles.ottoman:determineTitle`, `factional_Titles.karaman:determineTitle`, `factional_Titles.tatars:determineTitle`, `factional_Titles.serbia:determineTitle`, `factional_Titles.kiev:determineTitle`, `factional_Titles.wallachia:determineTitle`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Fonts.lua` (19 行) — 函式: `fonts:loadFonts`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/GameContext.lua` (166 行) — 函式: `Context:reset`, `Context:updatePlayerFactionInfo`, `Context:setYear`, `Context:getLeader`, `Context:getPlayerFaction`, `Context:getYear`, `Context:getAvailableDecisionsList`, `Context:insertDCtoEnactedList`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Garrisons/FactionGarrisons.lua` (1538 行)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Garrisons/GarrisonManager.lua` (254 行) — 函式: `getGarrisonTier`, `GarrisonManager:spawnGarrison`, `GarrisonManager:disbandGarrison`, `GarrisonManager:healRecoveringUnits`, `GarrisonManager:getGarrisonDisplayEntries`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Rebel_Factions/Banners.lua` (576 行) — 函式: `ApplyRebelFactionBanners`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/StratAIConfig.lua` (262 行) — 函式: `StratAIConfig:init`, `StratAIConfig:ConfigBaseAI`, `StratAIConfig:ApplyHistoricGoals`, `StratAIConfig:ApplyPlayerVassalGoals`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/TextureSets/TextureSet.lua` (41 行) — 函式: `TextureSet:new`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/TextureSets/TextureSetsTable.lua` (58 行)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Textures.lua` (336 行) — 函式: `Textures:getTexture`, `Textures:loadTextures`, `Textures:loadCrucialScrollTextures`, `Textures:loadDecisionScrollTextures`, `Textures:loadRoyalCourtTextures`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Tsardoms_Expanded_Diplomacy/ExpandedDiplomacy.lua` (142 行)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Tsardoms_Expanded_Diplomacy/ExpandedDiplomacyAction.lua` (47 行) — 函式: `ExpDiploAction:new`, `ExpDiploAction:newRequestArmyLease`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/Tsardoms_Expanded_Economy/ExpandedEconomy.lua` (455 行) — 函式: `MerchantFavour`, `florentineMajorLoanFavourable`, `florentineMinorLoanFavourable`, `florentineMajorLoan`, `florentineMinorLoan`, `stats:getGameStats`, `stats:update`, `draw`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/ancmap2.lua` (1010 行) — 函式: `ancMap:getResMod`, `CenteredWrappedText`, `contains`, `passesRequirements`, `loadFacIcon`, `Title:new`, `Title:isAvailableFor`, `mapDraw`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/dkjson.lua` (748 行) — 函式: `isarray`, `escapeutf8`, `fsub`, `quotestring`, `replace`, `updatedecpoint`, `num2str`, `str2num`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/f-strings.lua` (64 行) — 函式: `scan_using`, `snd`, `format`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/inspect.lua` (2639 行) — 函式: `prequire`, `findenv`, `q`, `s`, `gensym`, `safestr`, `comment`, `globerr`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/mobdebug.lua` (2639 行) — 函式: `prequire`, `findenv`, `q`, `s`, `gensym`, `safestr`, `comment`, `globerr`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/profiler.lua` (194 行) — 函式: `profile.hooker`, `profile.setclock`, `profile.start`, `profile.stop`, `profile.reset`, `profile.comp`, `profile.query`, `profile.report`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/tableSave.lua` (170 行)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/ts_scripting_helper.lua` (94 行) — 函式: `scriptingHelper:getCharacterByFullName`, `scriptingHelper:getCharacterByLabel`, `scriptingHelper:getBesiegedSettlements`, `scriptingHelper:helpStupidSiegers`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/helpers/ts_stack.lua` (27 行) — 函式: `Stack:new`, `Stack:push`, `Stack:pop`, `Stack:top`, `Stack:isEmpty`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/luaPluginScript.lua` (539 行) — 函式: `onGameInit`, `onLoadSaveFile`, `onCreateSaveFile`, `onCampaignMapLoaded`, `onLoadingFonts`, `onPluginLoad`, `onNewGameLoaded`, `onPreFactionTurnStart`
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/titlesList.lua` (611 行)
- `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/eopData/eopScripts/updateTables.lua` (87 行) — 函式: `updateCampaignDataTables`, `isBuildingPresent`, `largeAncPath`

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **90809** | `monitor_event`: **1162** | Counters: **73** | `historic_event`: **576** | `spawn_army`: **1800**
- 主要監聽事件: `FactionTurnStart` (423), `PreFactionTurnStart` (162), `FactionTurnEnd` (102), `Transgression` (87), `CharacterTurnStart` (47), `CityRiots` (31), `GeneralCaptureSettlement` (31), `CityRebels` (30)
- 歷史事件範例: `157_CRASH_WARNING`, `AGOSTINO_COMPOFREGOSO_RISING`, `AHMED_REBELLION`, `AKINJI_RAID_BOBOVAC`, `AKINJI_RAID_NIKOPOL`, `AKINJI_RAID_SKOPJE`, `AKINJI_RAID_SMEDEROVO`, `AKINJI_RAID_VIDIN`, `AKSAMIT_MERCENARIES_OFFER`, `ALBERT_OF_SAXONY_RISING`, `ALBERT_WITTELSBACH_RISING`, `ALBRECHT_Z_KOLOWRAT_RISING`, `ALEXANDER_I_RISING`, `ALFONSO_ESTE_RISING`, `ALI_HADIM_RISING`, `ALVISE_MOCENIGO_RISING`, `ANDREAS_PALAIOLOGOS_RISING`, `ANDREAS_WALDBURG_RISING`, `ANDREA_DORIA_RISING`, `ANDREA_GRITTI_RISING`, `ANDREA_MOCENIGO2_RISING`, `ANGEVIN_INVASION`, `ANTONIOTTO_ADORNO2_RISING`, `ANTONIO_DANDOLO2_RISING`, `ANTONIO_GRIMANI_RISING` ... (+551)
- 計數器範例: `AI_GRP`, `AI_HTC`, `AI_reinforcements`, `AI_reinforcements_tc`, `FaW_and_S`, `Giovanni_Giustiniani_Spawns`, `Release_Labels`, `active_avignon_papacy`, `athens_killed`, `black_army_desertion`, `capture_hoplite`, `capture_pike`, `caravaggio_battle`, `command_and_control`, `constantinople_lost`, `crete_invasion`, `crete_invasion2`, `crete_lost`, `crete_siege`, `deploy_check` ... (+53)

- 其他腳本/事件：`py`=1, `descr_events`=1

---

## 2. 勢力 (Factions)

來源：`Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `poland` | `northern_european` | `catholic` | True | True |
| `hungary` | `northern_european` | `catholic` | True | True |
| `croatia` | `northern_european` | `catholic` | True | True |
| `bosnia` | `slavic` | `catholic` | True | True |
| `ragusa` | `southern_european` | `catholic` | True | False |
| `serbia` | `slavic` | `orthodox` | True | True |
| `albania` | `slavic` | `catholic` | True | True |
| `wallachia` | `eastern_european` | `orthodox` | True | True |
| `moldova` | `eastern_european` | `orthodox` | True | True |
| `byzantium` | `greek` | `orthodox` | True | True |
| `athens` | `mediterranean` | `catholic` | True | True |
| `rhodes` | `mediterranean` | `catholic` | True | False |
| `ottoman` | `middle_eastern` | `islam` | True | True |
| `aydin` | `middle_eastern` | `islam` | True | True |
| `karaman` | `middle_eastern` | `islam` | True | True |
| `tatars` | `middle_eastern` | `islam` | True | True |
| `kiev` | `eastern_european` | `orthodox` | True | True |
| `venice` | `southern_european` | `catholic` | True | False |
| `genoa` | `southern_european` | `catholic` | True | False |
| `milan` | `southern_european` | `catholic` | True | True |
| `ferrara` | `southern_european` | `catholic` | False | True |
| `florence` | `southern_european` | `catholic` | True | True |
| `papal_states` | `southern_european` | `catholic` | True | False |
| `trinacria` | `mediterranean` | `catholic` | True | True |
| `bohemia` | `northern_european` | `hussite` | True | True |
| `austria` | `northern_european` | `catholic` | True | True |
| `bavaria` | `northern_european` | `catholic` | True | True |
| `wurttemberg` | `northern_european` | `catholic` | False | True |
| `switzerland` | `northern_european` | `catholic` | True | False |
| `france, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (28): `poland`, `hungary`, `croatia`, `bosnia`, `ragusa`, `serbia`, `albania`, `wallachia`, `moldova`, `kiev`, `tatars`, `byzantium`, `athens`, `rhodes`, `ottoman`, `aydin`, `karaman`, `venice`, `genoa`, `milan`, `ferrara`, `florence`, `trinacria`, `bohemia`, `austria`, `bavaria`, `switzerland`, `wurttemberg`
- 不可玩勢力 (3): `papal_states`, `france`, `slave`
- 初始城鎮數: `ottoman`:33, `hungary`:19, `slave`:19, `venice`:17, `trinacria`:11, `austria`:9, `genoa`:8, `serbia`:7, `byzantium`:7, `poland`:6, `wallachia`:6, `moldova`:5, `bosnia`:4, `karaman`:4, `milan`:4

---

## 3. 建築樹 (Building Tree)

來源：`Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/data/export_descr_buildings.txt`（共 **119** 條建築線，隱藏資源 **61** 個）

- `hidden_resources`: `non-existent regional_capital unique_city core_hungary core_poland core_croatia core_cilli core_bosnia core_ragusa core_serbia core_albania core_bulgaria core_romania core_tatar core_byzantine core_athens core_rhodes core_turkish core_venice core_milan core_genoa core_florence core_papal core_ferrara core_trinacria core_swiss core_austria core_bavaria core_germany core_bohemia` ...

| 建築線 (`building`) | 分類 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `` | 5 |  | 0 |
| `core_castle_building` | `` | 5 |  | 0 |
| `tower` | `` | 7 |  | 0 |
| `castle_tower` | `` | 3 |  | 0 |
| `hungary_settlement_policy` | `` | 8 |  | 0 |
| `poland_settlement_policy` | `` | 8 |  | 0 |
| `kiev_settlement_policy` | `` | 8 |  | 0 |
| `croatia_settlement_policy` | `` | 8 |  | 0 |
| `bosnia_settlement_policy` | `` | 8 |  | 0 |
| `ragusa_settlement_policy` | `` | 8 |  | 0 |
| `serbia_settlement_policy` | `` | 8 |  | 0 |
| `albania_settlement_policy` | `` | 8 |  | 0 |
| `romania_settlement_policy` | `` | 8 |  | 0 |
| `tatars_settlement_policy` | `` | 8 |  | 0 |
| `byzantine_settlement_policy` | `` | 8 |  | 0 |
| `athens_settlement_policy` | `` | 8 |  | 0 |
| `rhodes_settlement_policy` | `` | 8 |  | 0 |
| `turkish_settlement_policy` | `` | 8 |  | 0 |
| `venice_settlement_policy` | `` | 8 |  | 0 |
| `milan_settlement_policy` | `` | 8 |  | 0 |
| `ferrara_settlement_policy` | `` | 8 |  | 0 |
| `genoa_settlement_policy` | `` | 8 |  | 0 |
| `florence_settlement_policy` | `` | 8 |  | 0 |
| `papal_settlement_policy` | `` | 8 |  | 0 |
| `trinacria_settlement_policy` | `` | 8 |  | 0 |
| `bohemia_settlement_policy` | `` | 8 |  | 0 |
| `austria_settlement_policy` | `` | 8 |  | 0 |
| `bavaria_settlement_policy` | `` | 8 |  | 0 |
| `swiss_settlement_policy` | `` | 8 |  | 0 |
| `wurttemberg_settlement_policy` | `` | 8 |  | 0 |
| `hinterland_landmarks_royal_palace` | `` | 9 |  | 0 |
| `hinterland_landmarks_royal_palace2` | `` | 9 |  | 0 |
| `hinterland_landmarks_public_order` | `` | 9 |  | 0 |
| `hinterland_landmarks_religion` | `` | 9 |  | 0 |
| `hinterland_landmarks_economy` | `` | 7 |  | 0 |
| `hinterland_great_palace` | `` | 3 |  | 0 |
| `barracks` | `` | 7 |  | 0 |
| `castle_barracks` | `` | 5 |  | 0 |
| `missiles` | `` | 4 |  | 0 |
| `feudal_economy` | `` | 3 |  | 0 |
| `feudal_barracks` | `` | 3 |  | 0 |
| `mercenary_barracks` | `` | 2 |  | 0 |
| `siege` | `` | 5 |  | 0 |
| `urban_equestrian` | `` | 3 |  | 0 |
| `smith` | `` | 6 |  | 0 |
| `castle_smith` | `` | 6 |  | 0 |
| `port` | `` | 5 |  | 0 |
| `castle_port` | `` | 4 |  | 0 |
| `sea_trade` | `` | 5 |  | 0 |
| `castle_sea_trade` | `` | 5 |  | 0 |
| `market` | `` | 6 |  | 0 |
| `hinterland_roads` | `` | 4 |  | 0 |
| `hinterland_castle_roads` | `` | 4 |  | 0 |
| `hinterland_farms` | `` | 4 |  | 0 |
| `hinterland_farm_system` | `` | 3 |  | 0 |
| `mills` | `` | 3 |  | 0 |
| `hinterland_mines` | `` | 3 |  | 0 |
| `salt_mines` | `` | 3 |  | 0 |
| `water_supply` | `` | 6 |  | 0 |
| `hospital` | `` | 2 |  | 0 |
| `hospitals` | `` | 3 |  | 0 |
| `academic` | `` | 2 |  | 0 |
| `tolls` | `` | 2 |  | 0 |
| `temple_catholic` | `` | 6 |  | 0 |
| `temple_catholic_castle` | `` | 3 |  | 0 |
| `temple_catholic_a` | `` | 5 |  | 0 |
| `temple_catholic_castle_a` | `` | 3 |  | 0 |
| `krstjani_church` | `` | 2 |  | 0 |
| `krstjani_castle` | `` | 2 |  | 0 |
| `temple_orthodox` | `` | 5 |  | 0 |
| `temple_orthodox_castle` | `` | 3 |  | 0 |
| `rus_monastery` | `` | 5 |  | 0 |
| `temple_muslim` | `` | 6 |  | 0 |
| `temple_muslim_castle` | `` | 3 |  | 0 |
| `monastery_catholic` | `` | 7 |  | 0 |
| `monastery_orthodox` | `` | 7 |  | 0 |
| `taverns` | `` | 5 |  | 0 |
| `city_hall` | `` | 4 |  | 0 |
| `law` | `` | 3 |  | 0 |
| `art` | `` | 2 |  | 0 |
| `bank` | `` | 7 |  | 0 |
| `paper` | `` | 2 |  | 0 |
| `icon_art` | `` | 2 |  | 0 |
| `mosaic_art` | `` | 2 |  | 0 |
| `music` | `` | 2 |  | 0 |
| `tourney` | `` | 2 |  | 0 |
| `castle_academic` | `` | 3 |  | 0 |
| `guild_assassins_guild` | `` | 3 |  | 0 |
| `guild_assassins_muslim_guild` | `` | 3 |  | 0 |
| `guild_masons_guild` | `` | 3 |  | 0 |
| `guild_theologians_guild` | `` | 3 |  | 0 |
| `guild_merchants_guild` | `` | 3 |  | 0 |
| `guild_alchemists_guild` | `` | 3 |  | 0 |
| `guild_thiefs_guild` | `` | 3 |  | 0 |
| `guild_explorers_guild` | `` | 3 |  | 0 |
| `guild_swordsmiths_guild` | `` | 3 |  | 0 |
| `ahi_brotherhod` | `` | 3 |  | 0 |
| `mil_order` | `` | 5 |  | 0 |
| `education_libraries` | `` | 2 |  | 0 |
| `education_university` | `` | 7 |  | 0 |
| `guild_woodsmens_guild` | `` | 3 |  | 0 |
| `guild_horse_breeders_guild` | `` | 3 |  | 0 |
| `convert_to_castle` | `` | 3 |  | 0 |
| `convert_to_city` | `` | 4 |  | 0 |
| `ros_temp_buildings` | `` | 2 |  | 0 |
| `madrassa` | `` | 2 |  | 0 |
| `c_madrassa` | `` | 2 |  | 0 |
| `silkroad` | `` | 3 |  | 0 |
| `slavemarket` | `` | 2 |  | 0 |
| `venetian_trade` | `` | 3 |  | 0 |
| `genoese_trade` | `` | 3 |  | 0 |
| `ragusan_trade` | `` | 3 |  | 0 |
| `jewish_trade` | `` | 3 |  | 0 |
| `armenian_trade` | `` | 3 |  | 0 |
| `frankish_trade` | `` | 3 |  | 0 |
| `saxon_trade` | `` | 3 |  | 0 |
| `genoese_colony` | `` | 2 |  | 0 |
| `venetian_colony` | `` | 2 |  | 0 |
| `ragusan_colony` | `` | 2 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Fall_of_Constantinople_2.0.13/Fall_of_Constantinople_2.0/data/export_descr_unit.txt`（共 **499** 支兵種）

- 兵種分類統計: `infantry/skirmish` (106), `infantry/spearmen` (71), `infantry/heavy` (68), `cavalry/heavy` (65), `infantry/light` (41), `cavalry/light` (35), `infantry/missile` (30), `siege/missile` (25), `cavalry/skirmish` (24), `ship/light` (18), `cavalry/missile` (13), `cavalry/spearmen` (2), `handler/light` (1)

### 各勢力兵種表

<details><summary><code>albania</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bastinik Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serbian Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Toxotai` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Albanian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Albanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>all</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Familiares` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ragusan Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sagetasi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkmen Tribal Horsemen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Galeotti Oarsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Venetian Colonial Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pisan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sicilian Javelineers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Merc Genoese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Gusars Mercs` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Saxon Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Princess` | `handler/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>athens</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spathatoi Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tsakones Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Akontistai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Toxotai` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tzangratores` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>austria</code>（53 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Cuirassiers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cillian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsche Garde` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>aydin</code>（44 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Martolos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noker Retainers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghazi Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Port Guard Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aydinid Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tirpanlu Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gonullu Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deniz Azabu Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Chagrachi Azab Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aydinid Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tufengchi Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musellem Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Karavul Javelin Raiders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hashem Retainers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Chapulchu Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Faris Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Askari Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Beglik Nokeri Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Aydinid Candar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Foot Askari` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Syrian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkoman Medium Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mamluk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `ME Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `galiot` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>bavaria</code>（47 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cillian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>bohemia</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lithuanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers Bohemia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen Bohemia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners Bohemia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>bosnia</code>（35 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bosnian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bosnian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Croatian Men-at-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Royal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bosnian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bosnian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bosnian Vlastella` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>byzantium</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Bulgarian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spathatoi Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Menaulatoi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tsakones Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tzakones Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Paramonai Pezoi Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Englinovarangoi Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Akontistai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Toxotai` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tzangratores` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Murtatoi Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Siphonatores` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Viglai Hippeis` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kavallairoi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dynatoi Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Paramonai Hippeis Guards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oikeioi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Faris Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>croatia</code>（56 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hungarian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Cuirassiers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cillian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Croatian Men-at-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Royal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `ragusa Levy Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dalmatian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Sailors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>eastern_european</code>（8 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ferrara</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Arquebusiers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guastatori Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Braccheschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Braccheschi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bracceschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Provisionati Ronconieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Targeteers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doppisoldi Longswordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giavellottieri Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balestreri Estensi` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `English Men at Arms` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `English Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>florence</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Arquebusiers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guastatori Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Braccheschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Braccheschi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bracceschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Florentine Citizen Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doppisoldi Longswordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bargello Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giavellottieri Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `English Men at Arms` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `English Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>france</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Scots Guard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `French Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>genoa</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Faris Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guastatori Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Archontopoula` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Ducal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Arbalesters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Genoese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Giavellottieri Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `dromon` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `grande carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>greek</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `dromon` | `ship/light` | -/-/-/- | -/- | `` |
| `pamphilon` | `ship/light` | -/-/-/- | -/- | `` |
| `fire ship` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hungary</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hungarian Town Guard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Clipeati Pavisers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armati Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Magyar Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hungarian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Hand Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Hook Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Militia Portalis` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hungarian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baronial Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Cillian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Croatian Men-at-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Royal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `hungary Vlach Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Szekely Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Szekely Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>karaman</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Noker Retainers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghazi Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gonullu Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Chagrachi Azab Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tufengchi Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musellem Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Karavul Javelin Raiders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hashem Retainers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Faris Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Askari Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Igdish Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Foot Askari` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fityan Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Syrian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kul Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fityan Braves` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kul Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkoman Medium Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mamluk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kul Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kul Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Karamanid Candar` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `ME Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>kiev</code>（36 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Lithuanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lithuanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cheremis Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Polish Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Rus Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rus Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ruthenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rus Guard Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ducal Guard Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rus Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Luchniki Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Rus Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boyars Sons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Rus Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Dvor Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rus Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khans Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mediterranean</code>（15 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Brothers-in-Arms` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>middle_eastern</code>（3 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `dhow` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>milan</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Arquebusiers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guastatori Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Provisionati Ronconieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Targeteers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ronconieri Milanesi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Milanese Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Late Famiglia Ducale` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Doppisoldi Longswordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moldova</code>（58 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Baronial Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lithuanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Fustasi Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mosneni Warband` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sulitasi Skirmishers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arbaletier Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Lefegii Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Boieri` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garda Domneasca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Maciucari Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Voinici Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Slujitori Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Portar Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hunters of Neamt` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Razesi Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `moldova Curteni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `moldova Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hansari` | `cavalry/light` | -/-/-/- | -/- | `` |
| `moldova Curteni Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Nemesi Medium Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rus Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Janissary Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Akinji Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Cossack Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `hungary Vlach Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Szekely Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Szekely Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>northern_european</code>（19 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Brothers-in-Arms` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ottoman</code>（53 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Bulgarian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Piyade Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Martolos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yayas` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Voynuk Auxiliaries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zihrli Nefer Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Janissary Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serdengecti Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltadji Palace Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Azap Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Janissary Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zirhli Nefer Janissary Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Solak Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Janissary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Janissary Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Humbaraji Grenadiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Akinji Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Retainers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cebelu Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Deli Frontier Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Sipahi Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Sipahi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kapikulu Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kapikulu Sipahis` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silahdar Corps` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghazi Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Chagrachi Azab Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Musellem Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Faris Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Foot Askari` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrohus crew3` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `galiot` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Arquebusiers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guastatori Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Braccheschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Braccheschi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bracceschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cohorta Pontifica Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pontifical Swiss Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `English Men at Arms` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>poland</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hungarian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lithuanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lithuanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cheremis Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Polish Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Krakow Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Cuirassiers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rus Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Luchniki Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cossack Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ragusa</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `ragusa Levy Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ragusan City Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Soldati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Barabant Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Council Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Sailors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Barabant Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ragusan Patricians` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ragusan Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `galiot` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>rhodes</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Rhodian Marinarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Brothers-in-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of the Grand Cross` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rhodian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Late Knights of the Grand Cross` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Faris Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>serbia</code>（39 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Krajisnici` | `infantry/light` | -/-/-/- | -/- | `` |
| `Serbian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serbian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bastinik Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Serbian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Serbian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Heavy Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Serbian Gusars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Vlastella` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（415 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hungarian Town Guard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Clipeati Pavisers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armati Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Magyar Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hungarian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Hand Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Hook Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Militia Portalis` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hungarian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baronial Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lithuanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cheremis Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Polish Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Cuirassiers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cillian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bosnian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bosnian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Croatian Men-at-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Royal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bosnian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bosnian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bosnian Vlastella` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ragusa Levy Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ragusan City Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Soldati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Barabant Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Council Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Sailors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Barabant Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ragusan Patricians` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ragusan Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Krajisnici` | `infantry/light` | -/-/-/- | -/- | `` |
| `Serbian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serbian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bastinik Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Serbian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Serbian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Heavy Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Serbian Gusars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Vlastella` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bulgarian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Streltsi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bolyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fustasi Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Slujitori Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lancieri Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mosneni Warband` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armas Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sulitasi Skirmishers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Voievods Hunters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mosneni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arbaletier Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Curteni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lefegii Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Viteji Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wallachia Curteni Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boieri Mici Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boieri` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garda Domneasca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Maciucari Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Voinici Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Slujitori Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Portar Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hunters of Neamt` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Razesi Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `moldova Curteni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `moldova Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hansari` | `cavalry/light` | -/-/-/- | -/- | `` |
| `moldova Curteni Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Nemesi Medium Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rus Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rus Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ruthenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rus Guard Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ducal Guard Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rus Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Luchniki Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Rus Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boyars Sons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Rus Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Dvor Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rus Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spathatoi Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Menaulatoi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tsakones Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tzakones Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Akontistai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Toxotai` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tzangratores` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Hippeis` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kavallairoi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dynatoi Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oikeioi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Albanian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Albanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Almogavar Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Mesnaderos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Colunela Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aragonese Peones` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rodeleros` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alabarderos Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Almogavar Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Catalan Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Spanish Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mesnaderos` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Aragonese Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rhodian Marinarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Brothers-in-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of the Grand Cross` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Late Knights of the Grand Cross` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Piyade Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Martolos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yayas` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Voynuk Auxiliaries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zihrli Nefer Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Janissary Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serdengecti Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltadji Palace Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Azap Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Janissary Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zirhli Nefer Janissary Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Solak Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Janissary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Janissary Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Humbaraji Grenadiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Akinji Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Retainers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cebelu Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Deli Frontier Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Sipahi Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Sipahi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kapikulu Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kapikulu Sipahis` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silahdar Corps` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghazi Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Port Guard Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aydinid Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tirpanlu Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gonullu Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deniz Azabu Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Chagrachi Azab Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aydinid Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tufengchi Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musellem Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Karavul Javelin Raiders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hashem Retainers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Chapulchu Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Faris Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Askari Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Beglik Nokeri Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Aydinid Candar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Igdish Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Foot Askari` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fityan Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Syrian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kul Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fityan Braves` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kul Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkoman Medium Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mamluk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kul Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kul Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Karamanid Candar` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kishtim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tatar Light Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kapi Kula Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mongol Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tribal Skirmishers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Nuker Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tatar Heavy Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mirza Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khans Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Timurid Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Arquebusiers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guastatori Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Braccheschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Braccheschi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bracceschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Provisionati Ronconieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fanti da Mar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Excusati Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arsenalotti Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arsenalotti Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Archontopoula` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Targeteers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ronconieri Milanesi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Milanese Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Late Famiglia Ducale` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Ducal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Arbalesters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Genoese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Florentine Citizen Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doppisoldi Longswordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bargello Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giavellottieri Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cohorta Pontifica Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `Arbaletriers de Provence` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Provvisionati Demaniali` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers Bohemia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen Bohemia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners Bohemia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsche Garde` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Auszug Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Auszug Halberdier` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fussstreithammer Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swiss Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Swiss Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Swiss Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Swiss Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bannerwacht Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Scots Guard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `French Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `English Men at Arms` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `English Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cossack Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hungary Vlach Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Szekely Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Szekely Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrohus crew3` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `dhow` | `ship/light` | -/-/-/- | -/- | `` |
| `dromon` | `ship/light` | -/-/-/- | -/- | `` |
| `pamphilon` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `galiot` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slavic</code>（12 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>southern_european</code>（13 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Brothers-in-Arms` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>switzerland</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Arquebusiers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arbaletriers de Provence` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Auszug Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Auszug Halberdier` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fussstreithammer Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swiss Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Swiss Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Swiss Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Swiss Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bannerwacht Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>tatars</code>（39 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Lithuanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lithuanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rus Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kishtim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tatar Light Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kapi Kula Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mongol Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tribal Skirmishers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Nuker Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tatar Heavy Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mirza Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khans Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Timurid Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cossack Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>trinacria</code>（48 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Almogavar Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Mesnaderos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Colunela Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aragonese Peones` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rodeleros` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alabarderos Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Almogavar Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Catalan Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Spanish Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mesnaderos` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Aragonese Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Targeteers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Provvisionati Demaniali` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `grande carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>venice</code>（61 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Dalmatian Sailors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tsakones Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guastatori Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Braccheschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Braccheschi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bracceschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Provisionati Ronconieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fanti da Mar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Excusati Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arsenalotti Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arsenalotti Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Archontopoula` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Black Band Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `grande carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>wallachia</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Baronial Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bulgarian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Fustasi Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Slujitori Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lancieri Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mosneni Warband` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armas Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Voievods Hunters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mosneni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arbaletier Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Curteni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lefegii Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Eastern Musketeer` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Viteji Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wallachia Curteni Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boieri Mici Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boieri` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garda Domneasca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Maciucari Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Voinici Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Janissary Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sipahi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `hungary Vlach Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Szekely Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Szekely Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>wurttemberg</code>（37 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cillian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>
