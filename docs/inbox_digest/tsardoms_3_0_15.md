# Tsardoms 3.0.15

- **來源**: `/tmp/m2ex_inbox_digest/tsardoms_3_0_15`
- **CAS 入庫狀態**: `tsardoms@3.0.15`（100% 可還原；34,108 檔 / 11.89 GB / 去重省 10.11 GB / 驗證 21,349 物件 / 索引 `tsardoms@3.0.15.json`）
- **檔案識別**: `tsardoms_3_0_15`

---

## 1. Script 系統

### Lua / EOP 腳本 (`.lua`, 總計 60 支，核心自訂腳本 50 支)
- `Tsardoms-3.0/eopData/eopScripts/AIArtilleryAssistance.lua` (85 行) — 函式: `AIArtilleryAssistance:hasArtillery`, `AIArtilleryAssistance:isPlayerControlled`, `AIArtilleryAssistance:grantEquipmentToArtilleryAI`, `quickf`
- `Tsardoms-3.0/eopData/eopScripts/Anims.lua` (82 行) — 函式: `CreateAnimation`, `anim:Play`, `anim:Pause`, `anim:Stop`, `anim:Draw`, `loadAnimFrames`
- `Tsardoms-3.0/eopData/eopScripts/BodyguardRanks/BodyguardRanks.lua` (369 行) — 函式: `toNamedChar`, `BGswitch`, `BodyguardRank:applyBodyguardRankFaction`, `BodyguardRank:applyBodyguardRankChar`
- `Tsardoms-3.0/eopData/eopScripts/Decisions/Decision.lua` (536 行) — 函式: `decision:new`, `decision:newMerchantFavour`, `decision:newVassalState`, `decision:newLeaseArmyDecision`
- `Tsardoms-3.0/eopData/eopScripts/Decisions/DecisionList.lua` (1349 行)
- `Tsardoms-3.0/eopData/eopScripts/Decisions/FactionDecisionLists.lua` (511 行)
- `Tsardoms-3.0/eopData/eopScripts/Decisions/Factions/byzantium.lua` (1039 行)
- `Tsardoms-3.0/eopData/eopScripts/Decisions/Factions/generic.lua` (966 行)
- `Tsardoms-3.0/eopData/eopScripts/Decisions/Factions/kantakouzenos.lua` (1060 行)
- `Tsardoms-3.0/eopData/eopScripts/Decisions/Factions/merchant_republics.lua` (876 行)
- `Tsardoms-3.0/eopData/eopScripts/Decisions/Factions/turkish.lua` (879 行)
- `Tsardoms-3.0/eopData/eopScripts/Draw - Copy.lua` (1024 行) — 函式: `Draw:getResMod`, `Draw:pushTransparentButtonStyle`, `Draw:popTransparentButtonStyle`, `Draw:tsCustomButton`, `Draw:tsCustomSmallRingedButton`, `Draw:tsCustomSeparator`, `Draw:TsScrollButtons`, `Draw:DecisionScroll`
- `Tsardoms-3.0/eopData/eopScripts/Draw.lua` (1064 行) — 函式: `Draw:getResMod`, `Draw:pushTransparentButtonStyle`, `Draw:popTransparentButtonStyle`, `Draw:tsCustomButton`, `Draw:tsCustomSmallRingedButton`, `Draw:tsTextRemoveUnderscore`, `Draw:tsCustomSeparator`, `Draw:TsScrollButtons`
- `Tsardoms-3.0/eopData/eopScripts/EOPunits.lua` (53 行) — 函式: `addEOPUnits`
- `Tsardoms-3.0/eopData/eopScripts/EopCampaignScript/ScriptedEvents.lua` (1709 行) — 函式: `achaiaBailifAppointmentEvent`, `civilWarDiploAction`, `scriptedEvents:playPreTurnStartEvents`, `scriptedEvents:playTurnStartEvents`, `scriptedEvents:playCampaignStartEvents`
- `Tsardoms-3.0/eopData/eopScripts/FactionCatalogueTables.lua` (141 行) — 函式: `FactionCatalogueTable:getFactionTable`
- `Tsardoms-3.0/eopData/eopScripts/Factional_Titles/AIControlled.lua` (1580 行) — 函式: `AIControlled_FactionNames.kantakouzenos:determineTitle`, `AIControlled_FactionNames.byzantium:determineTitle`, `AIControlled_FactionNames.aydin:determineTitle`, `AIControlled_FactionNames.ottoman:determineTitle`, `AIControlled_FactionNames.karaman:determineTitle`, `AIControlled_FactionNames.tatars:determineTitle`, `AIControlled_FactionNames.serbia:determineTitle`, `AIControlled_FactionNames.bulgaria:determineTitle`
- `Tsardoms-3.0/eopData/eopScripts/Factional_Titles/FactionalTitles.lua` (2171 行) — 函式: `factional_Titles.kantakouzenos:determineTitle`, `factional_Titles.byzantium:determineTitle`, `factional_Titles.aydin:determineTitle`, `factional_Titles.ottoman:determineTitle`, `factional_Titles.karaman:determineTitle`, `factional_Titles.tatars:determineTitle`, `factional_Titles.serbia:determineTitle`, `factional_Titles.bulgaria:determineTitle`
- `Tsardoms-3.0/eopData/eopScripts/Factional_Titles/PlayerControlled.lua` (1580 行) — 函式: `PlayerControlled_FactionNames.kantakouzenos:determineTitle`, `PlayerControlled_FactionNames.byzantium:determineTitle`, `PlayerControlled_FactionNames.aydin:determineTitle`, `PlayerControlled_FactionNames.ottoman:determineTitle`, `PlayerControlled_FactionNames.karaman:determineTitle`, `PlayerControlled_FactionNames.tatars:determineTitle`, `PlayerControlled_FactionNames.serbia:determineTitle`, `PlayerControlled_FactionNames.bulgaria:determineTitle`
- `Tsardoms-3.0/eopData/eopScripts/Fonts.lua` (19 行) — 函式: `fonts:loadFonts`
- `Tsardoms-3.0/eopData/eopScripts/GameContext.lua` (167 行) — 函式: `Context:reset`, `Context:updatePlayerFactionInfo`, `Context:setYear`, `Context:getLeader`, `Context:getPlayerFaction`, `Context:getYear`, `Context:getAvailableDecisionsList`, `Context:insertDCtoEnactedList`
- `Tsardoms-3.0/eopData/eopScripts/Garrisons/FactionGarrisons.lua` (1548 行)
- `Tsardoms-3.0/eopData/eopScripts/Garrisons/GarrisonManager.lua` (303 行) — 函式: `getUnitScale`, `getGarrisonTier`, `getGarrisonEntries`, `GarrisonManager.spawnGarrisonUnits`, `GarrisonManager.deleteGarrisonUnits`, `GarrisonManager.updateRecoveringUnits`, `GarrisonManager.healRecoveringUnits`, `GarrisonManager.spawnAllGarrisonUnits`
- `Tsardoms-3.0/eopData/eopScripts/Rebel_Factions/Banners.lua` (885 行) — 函式: `ApplyRebelFactionBanners`
- `Tsardoms-3.0/eopData/eopScripts/ReinforcementsControl/test_otstup.lua` (644 行) — 函式: `unitRouting`, `battleMenuGUIloadTexture`, `testOtstup`, `resetTable`, `unit_order`, `create_group`, `checkRN`, `battleButton`
- `Tsardoms-3.0/eopData/eopScripts/ShieldBearersAIEnhancement.lua` (418 行) — 函式: `charName`, `AIEnhancement:apply`, `AIEnhancement:isCharacterAvailable`, `AIEnhancement:findTargetRegions`, `AIEnhancement:trimGarrisons`, `AIEnhancement:getAvailableGenerals`, `AIEnhancement:mergeUnderstrength`, `AIEnhancement:assignToRegions`
- `Tsardoms-3.0/eopData/eopScripts/StratAIConfig.lua` (264 行) — 函式: `StratAIConfig:init`, `StratAIConfig:ConfigBaseAI`, `StratAIConfig:ApplyHistoricGoals`, `StratAIConfig:ApplyPlayerVassalGoals`
- `Tsardoms-3.0/eopData/eopScripts/TextureSets/TextureSet.lua` (41 行) — 函式: `TextureSet:new`
- `Tsardoms-3.0/eopData/eopScripts/TextureSets/TextureSetsTable.lua` (58 行)
- `Tsardoms-3.0/eopData/eopScripts/Textures.lua` (357 行) — 函式: `Textures:getTexture`, `Textures:loadTextures`, `Textures:loadCrucialScrollTextures`, `Textures:loadDecisionScrollTextures`, `Textures:loadRoyalCourtTextures`
- `Tsardoms-3.0/eopData/eopScripts/Tsardoms_Expanded_Diplomacy/ExpandedDiplomacy.lua` (177 行) — 函式: `ExpandedDiplomacy:applyDiplomacyActions`, `ExpandedDiplomacy:addDiplomacyActionToFaction`, `ExpandedDiplomacy:removeDiplomacyActionFromFaction`, `ExpandedDiplomacy:removeExpiredDiplomacyActions`, `ExpandedDiplomacy:findActionByName`
- `Tsardoms-3.0/eopData/eopScripts/Tsardoms_Expanded_Diplomacy/ExpandedDiplomacyAction.lua` (57 行) — 函式: `ExpDiploAction:new`, `ExpDiploAction:newRequestArmyLease`
- `Tsardoms-3.0/eopData/eopScripts/Tsardoms_Expanded_Economy/ExpandedEconomy.lua` (455 行) — 函式: `MerchantFavour`, `florentineMajorLoanFavourable`, `florentineMinorLoanFavourable`, `florentineMajorLoan`, `florentineMinorLoan`, `stats:getGameStats`, `stats:update`, `draw`
- `Tsardoms-3.0/eopData/eopScripts/ancmap2.lua` (932 行) — 函式: `ancMap:getResMod`, `CenteredWrappedText`, `contains`, `passesRequirements`, `loadFacIcon`, `Title:new`, `Title:isAvailableFor`, `mapDraw`
- `Tsardoms-3.0/eopData/eopScripts/helpers/dkjson.lua` (748 行) — 函式: `isarray`, `escapeutf8`, `fsub`, `quotestring`, `replace`, `updatedecpoint`, `num2str`, `str2num`
- `Tsardoms-3.0/eopData/eopScripts/helpers/f-strings.lua` (64 行) — 函式: `scan_using`, `snd`, `format`
- `Tsardoms-3.0/eopData/eopScripts/helpers/inspect.lua` (2639 行) — 函式: `prequire`, `findenv`, `q`, `s`, `gensym`, `safestr`, `comment`, `globerr`
- `Tsardoms-3.0/eopData/eopScripts/helpers/mobdebug.lua` (2639 行) — 函式: `prequire`, `findenv`, `q`, `s`, `gensym`, `safestr`, `comment`, `globerr`
- `Tsardoms-3.0/eopData/eopScripts/helpers/profiler.lua` (194 行) — 函式: `profile.hooker`, `profile.setclock`, `profile.start`, `profile.stop`, `profile.reset`, `profile.comp`, `profile.query`, `profile.report`
- `Tsardoms-3.0/eopData/eopScripts/helpers/tableSave.lua` (170 行)
- ... 其餘 10 支 `.lua` 省略

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `Tsardoms-3.0/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **37470** | `monitor_event`: **857** | Counters: **72** | `historic_event`: **314** | `spawn_army`: **444**
- 主要監聽事件: `FactionTurnStart` (370), `Transgression` (84), `PreFactionTurnStart` (77), `GeneralCaptureSettlement` (33), `BecomesFactionLeader` (32), `CityRebels` (32), `GovernorCityRebels` (32), `CharacterTurnStart` (31)
- 歷史事件範例: `ACCEPT_HUNGARIAN_SUZERAINTY`, `ALBERT_HABSBURG_RISING`, `ALBERT_WITTELSBACH_RISING`, `ALBRECHT_HABSBURG_RISING`, `ALEXANDER_THE_GOOD_RISING`, `ALVISE_MOCENIGO_RISING`, `ALVISE_VENIER_RISING`, `ANDREA_DANDOLO_RISING`, `ANDREA_MOCENIGO2_RISING`, `ANDREA_MOCENIGO_RISING`, `ANDRE_ANJOU_ASSASSINATED`, `ANTI_HUSSITE_CRUSADE_DECLARED`, `ANTONIOTTO_ADORNO2_RISING`, `ANTONIOTTO_ADORNO_RISING`, `ANTONIO_DANDOLO2_RISING`, `ANTONIO_DANDOLO_RISING`, `ANTONIO_FLUVIAN_RISING`, `ANTONIO_MOROSINI_RISING`, `AQUILA_REBELLION`, `Austrian_Archduke_coronation`, `BARBIANO_MERCENARIES_OFFER`, `BARBU_CRAIOVESCU_RISING`, `BARNABA_ADORNO_RISING`, `BARTOLOMEO_COLLEONI_RISING`, `BATTLE_OF_BLUE_WATERS` ... (+289)
- 計數器範例: `Aquila`, `IC_diplomacy`, `accepted_james_le_baux`, `achaia_killed`, `active_avignon_papacy`, `bosnian_priest_count`, `constantinople_lost`, `didymoteichon_captured`, `dusan_coronation`, `emperor_ludwig_dies`, `faction_ID_achaia`, `faction_ID_albania`, `faction_ID_bohemia`, `faction_ID_bosnia`, `faction_ID_bulgaria`, `faction_ID_byzantium`, `faction_ID_germany`, `faction_ID_hungary`, `faction_ID_islamic`, `faction_ID_italy` ... (+52)

- 其他腳本/事件：`py`=2, `descr_events`=1

---

## 2. 勢力 (Factions)

來源：`Tsardoms-3.0/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `hungary` | `northern_european` | `catholic` | True | True |
| `croatia` | `northern_european` | `catholic` | True | True |
| `bosnia` | `slavic` | `krstjani` | True | True |
| `ragusa` | `southern_european` | `catholic` | True | False |
| `serbia, shadowed_by shadow_serbia` | `slavic` | `sorthodox` | True | True |
| `shadow_serbia, shadowing serbia` | `slavic` | `sorthodox` | False | True |
| `albania` | `slavic` | `orthodox` | True | True |
| `bulgaria` | `slavic` | `borthodox` | True | True |
| `wallachia` | `eastern_european` | `orthodox` | True | True |
| `moldova` | `eastern_european` | `orthodox` | True | True |
| `byzantium` | `greek` | `orthodox` | True | True |
| `kantakouzenos` | `greek` | `orthodox` | False | True |
| `achaia` | `mediterranean` | `catholic` | True | True |
| `rhodes` | `mediterranean` | `catholic` | True | False |
| `ottoman` | `middle_eastern` | `islam` | True | True |
| `aydin` | `middle_eastern` | `islam` | True | True |
| `karaman` | `middle_eastern` | `islam` | True | True |
| `tatars` | `middle_eastern` | `islam` | True | True |
| `venice` | `southern_european` | `catholic` | True | False |
| `milan` | `southern_european` | `catholic` | True | True |
| `genoa` | `southern_european` | `catholic` | True | False |
| `florence` | `southern_european` | `catholic` | True | False |
| `papal_states` | `southern_european` | `catholic` | True | False |
| `naples` | `mediterranean` | `catholic` | True | True |
| `trinacria` | `mediterranean` | `catholic` | True | True |
| `bohemia` | `northern_european` | `catholic` | True | True |
| `austria` | `northern_european` | `catholic` | True | True |
| `bavaria` | `northern_european` | `catholic` | True | True |
| `switzerland` | `northern_european` | `catholic` | True | False |
| `timurids, spawned_on_event` | `middle_eastern` | `islam` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Tsardoms-3.0/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (27): `hungary`, `croatia`, `bosnia`, `ragusa`, `bulgaria`, `serbia`, `albania`, `wallachia`, `moldova`, `tatars`, `byzantium`, `kantakouzenos`, `achaia`, `rhodes`, `ottoman`, `aydin`, `karaman`, `venice`, `milan`, `genoa`, `florence`, `naples`, `trinacria`, `bohemia`, `austria`, `bavaria`, `switzerland`
- 不可玩勢力 (4): `papal_states`, `timurids`, `shadow_serbia`, `slave`
- 初始城鎮數: `slave`:45, `hungary`:16, `serbia`:14, `naples`:11, `bulgaria`:9, `kantakouzenos`:9, `ottoman`:8, `austria`:8, `venice`:7, `wallachia`:6, `byzantium`:6, `genoa`:6, `bosnia`:5, `trinacria`:5, `moldova`:4

---

## 3. 建築樹 (Building Tree)

來源：`Tsardoms-3.0/data/export_descr_buildings.txt`（共 **125** 條建築線，隱藏資源 **48** 個）

- `hidden_resources`: `non-existent regional_capital unique_city core_hungary core_croatia core_bosnia core_ragusa core_serbia core_albania core_bulgaria core_romania core_tatar core_byzantine core_achaia core_rhodes core_turkish core_venice core_milan core_genoa core_florence core_papal core_naples core_trinacria core_swiss core_austria core_bavaria core_bohemia aor_albania aor_transylvania aor_steppe` ...

| 建築線 (`building`) | 分類 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `` | 0 |  | 0 |
| `core_castle_building` | `` | 0 |  | 0 |
| `tower` | `` | 0 |  | 0 |
| `castle_tower` | `` | 0 |  | 0 |
| `hungary_settlement_policy` | `` | 0 |  | 0 |
| `croatia_settlement_policy` | `` | 0 |  | 0 |
| `bosnia_settlement_policy` | `` | 0 |  | 0 |
| `ragusa_settlement_policy` | `` | 0 |  | 0 |
| `serbia_settlement_policy` | `` | 0 |  | 0 |
| `albania_settlement_policy` | `` | 0 |  | 0 |
| `bulgaria_settlement_policy` | `` | 0 |  | 0 |
| `romania_settlement_policy` | `` | 0 |  | 0 |
| `tatars_settlement_policy` | `` | 0 |  | 0 |
| `byzantine_settlement_policy` | `` | 0 |  | 0 |
| `achaia_settlement_policy` | `` | 0 |  | 0 |
| `rhodes_settlement_policy` | `` | 0 |  | 0 |
| `turkish_settlement_policy` | `` | 0 |  | 0 |
| `venice_settlement_policy` | `` | 0 |  | 0 |
| `milan_settlement_policy` | `` | 0 |  | 0 |
| `genoa_settlement_policy` | `` | 0 |  | 0 |
| `florence_settlement_policy` | `` | 0 |  | 0 |
| `papal_settlement_policy` | `` | 0 |  | 0 |
| `naples_settlement_policy` | `` | 0 |  | 0 |
| `trinacria_settlement_policy` | `` | 0 |  | 0 |
| `bohemia_settlement_policy` | `` | 0 |  | 0 |
| `austria_settlement_policy` | `` | 0 |  | 0 |
| `bavaria_settlement_policy` | `` | 0 |  | 0 |
| `swiss_settlement_policy` | `` | 0 |  | 0 |
| `timurids_settlement_policy` | `` | 0 |  | 0 |
| `hinterland_landmarks_royal_palace` | `` | 0 |  | 0 |
| `hinterland_landmarks_royal_palace2` | `` | 0 |  | 0 |
| `hinterland_landmarks_public_order` | `` | 0 |  | 0 |
| `hinterland_landmarks_religion` | `` | 0 |  | 0 |
| `hinterland_landmarks_economy` | `` | 0 |  | 0 |
| `barracks` | `` | 0 |  | 0 |
| `castle_barracks` | `` | 0 |  | 0 |
| `missiles` | `` | 0 |  | 0 |
| `feudal_economy` | `` | 0 |  | 0 |
| `feudal_barracks` | `` | 0 |  | 0 |
| `mercenary_barracks` | `` | 0 |  | 0 |
| `siege` | `` | 0 |  | 0 |
| `cannon` | `` | 0 |  | 0 |
| `castle_cannon` | `` | 0 |  | 0 |
| `urban_equestrian` | `` | 0 |  | 0 |
| `smith` | `` | 0 |  | 0 |
| `castle_smith` | `` | 0 |  | 0 |
| `port` | `` | 0 |  | 0 |
| `castle_port` | `` | 0 |  | 0 |
| `sea_trade` | `` | 0 |  | 0 |
| `castle_sea_trade` | `` | 0 |  | 0 |
| `market` | `` | 0 |  | 0 |
| `hinterland_roads` | `` | 0 |  | 0 |
| `hinterland_castle_roads` | `` | 0 |  | 0 |
| `hinterland_farms` | `` | 0 |  | 0 |
| `hinterland_farm_system` | `` | 0 |  | 0 |
| `mills` | `` | 0 |  | 0 |
| `hinterland_mines` | `` | 0 |  | 0 |
| `salt_mines` | `` | 0 |  | 0 |
| `health` | `` | 0 |  | 0 |
| `hospital` | `` | 0 |  | 0 |
| `hospitals` | `` | 0 |  | 0 |
| `academic` | `` | 0 |  | 0 |
| `temple_catholic` | `` | 0 |  | 0 |
| `temple_catholic_castle` | `` | 0 |  | 0 |
| `temple_catholic_a` | `` | 0 |  | 0 |
| `temple_catholic_castle_a` | `` | 0 |  | 0 |
| `temple_krstjani` | `` | 0 |  | 0 |
| `temple_krstjani_castle` | `` | 0 |  | 0 |
| `temple_orthodox` | `` | 0 |  | 0 |
| `temple_orthodox_castle` | `` | 0 |  | 0 |
| `temple_orthodox_s` | `` | 0 |  | 0 |
| `temple_orthodox_castle_s` | `` | 0 |  | 0 |
| `temple_orthodox_b` | `` | 0 |  | 0 |
| `temple_orthodox_castle_b` | `` | 0 |  | 0 |
| `temple_muslim` | `` | 0 |  | 0 |
| `temple_muslim_castle` | `` | 0 |  | 0 |
| `church_franciscans` | `` | 0 |  | 0 |
| `church_dominicans` | `` | 0 |  | 0 |
| `church_hesychast` | `` | 0 |  | 0 |
| `church_cenobit` | `` | 0 |  | 0 |
| `taverns` | `` | 0 |  | 0 |
| `city_hall` | `` | 0 |  | 0 |
| `law` | `` | 0 |  | 0 |
| `art` | `` | 0 |  | 0 |
| `bank` | `` | 0 |  | 0 |
| `paper` | `` | 0 |  | 0 |
| `icon_art` | `` | 0 |  | 0 |
| `mosaic_art` | `` | 0 |  | 0 |
| `music` | `` | 0 |  | 0 |
| `tourney` | `` | 0 |  | 0 |
| `castle_academic` | `` | 0 |  | 0 |
| `guild_assassins_guild` | `` | 0 |  | 0 |
| `guild_assassins_muslim_guild` | `` | 0 |  | 0 |
| `guild_masons_guild` | `` | 0 |  | 0 |
| `guild_theologians_guild` | `` | 0 |  | 0 |
| `guild_merchants_guild` | `` | 0 |  | 0 |
| `guild_alchemists_guild` | `` | 0 |  | 0 |
| `guild_thiefs_guild` | `` | 0 |  | 0 |
| `guild_explorers_guild` | `` | 0 |  | 0 |
| `guild_swordsmiths_guild` | `` | 0 |  | 0 |
| `ahi_brotherhod` | `` | 0 |  | 0 |
| `st_johns_chapter_house` | `` | 0 |  | 0 |
| `teutonic_knights_chapter_house` | `` | 0 |  | 0 |
| `education_libraries` | `` | 0 |  | 0 |
| `education_university` | `` | 0 |  | 0 |
| `guild_woodsmens_guild` | `` | 0 |  | 0 |
| `guild_horse_breeders_guild` | `` | 0 |  | 0 |
| `convert_to_castle` | `` | 0 |  | 0 |
| `convert_to_city` | `` | 0 |  | 0 |
| `ros_temp_buildings` | `` | 0 |  | 0 |
| `madrassa` | `` | 0 |  | 0 |
| `c_madrassa` | `` | 0 |  | 0 |
| `silkroad` | `` | 0 |  | 0 |
| `slavemarket` | `` | 0 |  | 0 |
| `venetian_trade` | `` | 0 |  | 0 |
| `genoese_trade` | `` | 0 |  | 0 |
| `ragusan_trade` | `` | 0 |  | 0 |
| `jewish_trade` | `` | 0 |  | 0 |
| `armenian_trade` | `` | 0 |  | 0 |
| `frankish_trade` | `` | 0 |  | 0 |
| `saxon_trade` | `` | 0 |  | 0 |
| `arvanite_settlement` | `` | 0 |  | 0 |
| `genoese_colony` | `` | 0 |  | 0 |
| `venetian_colony` | `` | 0 |  | 0 |
| `ragusan_colony` | `` | 0 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Tsardoms-3.0/data/export_descr_unit.txt`（共 **533** 支兵種）

- 兵種分類統計: `infantry/skirmish` (98), `cavalry/heavy` (86), `infantry/heavy` (78), `infantry/spearmen` (73), `infantry/light` (42), `cavalry/light` (37), `infantry/missile` (27), `siege/missile` (25), `cavalry/skirmish` (24), `ship/light` (23), `cavalry/missile` (18), `cavalry/spearmen` (2)

### 各勢力兵種表

<details><summary><code>achaia</code>（99 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Frankish Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arbaletriers de Provence` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Colunela Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Achaian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Frankish Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Achaian Sergeants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Household Footguards` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>albania</code>（86 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Albanian Nobles Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bastinik Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Toxotai` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tosk Heavy Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Albanian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>all</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sagetasi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkmen Tribal Horsemen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Galeotti Oarsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Venetian Colonial Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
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
| `Ragusan Cakoni` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>austria</code>（102 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Ritters Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Cuirassiers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kosezi Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Ritter` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>aydin</code>（87 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Askari Horse Archers Bodyguards` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Martolos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Turkmen Tribal Horsemen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Retainers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ghazi Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Port Guard Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aydinid Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tirpanlu Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gonullu Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deniz Azabu Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkoman Medium Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `galiot` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>bavaria</code>（97 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Ritters Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doppelsoldner Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>bohemia</code>（99 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Ritters Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Polish Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bohemian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>bosnia</code>（81 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Bosnian Vlastella Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bosnian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bosnian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Croatian Men-at-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Royal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bosnian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bosnian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bosnian Vlastella` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>bulgaria</code>（88 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Bolyars Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bulgarian Voulge Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bulgarian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bulgarian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bulgarian Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bulgarian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bulgarian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Streltsi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Pronoiars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bulgaria Tatar Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bolyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tsars Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Fustasi Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>byzantium</code>（94 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Frankish Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spathatoi Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tsakones Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tzakones Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Paramonai Pezoi Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Englinovarangoi Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Akontistai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Toxotai` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tzangratores` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Murtatoi Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Siphonatores` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Viglai Hippeis` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kavallairoi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dynatoi Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Paramonai Hippeis Guards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oikeioi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Menaulatoi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>croatia</code>（87 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Croatian Banderium Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hungarian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Familiares` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Cuirassiers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Men-at-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ragusa Levy Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dalmatian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Sailors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>eastern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>florence</code>（111 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serragente Officers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Pisan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `English Men at Arms` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `English Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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

<details><summary><code>genoa</code>（104 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Dismounted Armigeri Bodyguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serragente Officers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Genoese Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Ducal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Arbalesters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Genoese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Giavellottieri Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pisan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `galea grosa` | `ship/light` | -/-/-/- | -/- | `` |
| `galea bastarda` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>greek</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Dynatoi Nobles Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `dromon` | `ship/light` | -/-/-/- | -/- | `` |
| `ousiakon` | `ship/light` | -/-/-/- | -/- | `` |
| `pamphilon` | `ship/light` | -/-/-/- | -/- | `` |
| `fire ship` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hungary</code>（119 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Baronial Banderium Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Banderium Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Town Guard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Clipeati Pavisers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armati Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Magyar Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Hand Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Hook Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Militia Portalis` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hungarian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Baronial Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Familiares` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Men-at-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Gusars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Lesser Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lanze Spezzate Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landsknecht Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `English Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Polish Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hungary Vlach Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `Royal Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>kantakouzenos</code>（93 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Frankish Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spathatoi Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tsakones Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tzakones Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Paramonai Pezoi Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Englinovarangoi Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Akontistai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Toxotai` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tzangratores` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Murtatoi Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Siphonatores` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Viglai Hippeis` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kavallairoi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dynatoi Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Paramonai Hippeis Guards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oikeioi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Menaulatoi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>karaman</code>（89 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Askari Horse Archers Bodyguards` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kul Horse Archers Bodyguards` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkmen Tribal Horsemen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Retainers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ghazi Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gonullu Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Chagrachi Azab Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tufengchi Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musellem Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Karavul Javelin Raiders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hashem Retainers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Askari Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Beglik Nokeri Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Igdish Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Foot Askari` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fityan Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Syrian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kul Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fityan Braves` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kul Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkoman Medium Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mamluk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kul Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kul Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Karamanid Candar` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mediterranean</code>（11 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Brothers-in-Arms` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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

<details><summary><code>milan</code>（100 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serragente Officers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Provisionati Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Targeteers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ronconieri Milanesi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Milanese Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Famiglia Ducale` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Famiglia Ducale` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Doppisoldi Longswordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Flemish Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Provisionati Ronconieri` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moldova</code>（97 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Boieri Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Gusars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Fustasi Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lancieri Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mosneni Warband` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sulitasi Skirmishers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arbaletier Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Lefegii Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Boieri` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garda Domneasca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Maciucari Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Voinici Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Slujitori Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Portar Guardsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hunters of Neamt` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Razesi Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `moldova Curteni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `moldova Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hansari` | `cavalry/light` | -/-/-/- | -/- | `` |
| `moldova Curteni Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Nemesi Medium Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `carrohus crew1` | `cavalry/spearmen` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cossack Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Polish Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>naples</code>（104 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Sforzeschi Targonieri Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sienese Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sforzeschi Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `Huissiers dArmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Arbaletriers de Provence` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Scutiferi Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Navarrese Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>northern_european</code>（15 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Brothers-in-Arms` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ottoman</code>（93 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Akinji Horse Archers Bodyguards` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Sipahi Lancers Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Turkmen Tribal Horsemen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Akinji Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Retainers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cebelu Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Deli Frontier Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Sipahi Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Sipahi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kapikulu Sipahis` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silahdar Corps` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Chagrachi Azab Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Musellem Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Kapikulu Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（95 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serragente Officers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cohorta Pontifica Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pontifical Swiss Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `English Men at Arms` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ragusa</code>（100 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Ragusan Patricians Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Familiares` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ragusa Levy Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ragusan City Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Soldati Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Barabant Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Council Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dalmatian Sailors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Barabant Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ragusan Patricians` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ragusan Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `galiot` | `ship/light` | -/-/-/- | -/- | `` |
| `galea grosa` | `ship/light` | -/-/-/- | -/- | `` |
| `galea bastarda` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>rhodes</code>（94 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hospitaller Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Peltastai Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Stratioti Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Rhodian Marinarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Brothers-in-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of the Grand Cross` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rhodian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Hospitaller Brothers-in-Arms` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights of the Grand Cross` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Knights of the Grand Cross` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `French Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `French Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `French Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Frankish Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>serbia</code>（92 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Serbian Vlastella Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Krajisnici` | `infantry/light` | -/-/-/- | -/- | `` |
| `Serbian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serbian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bastinik Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Serbian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Serbian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Heavy Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Gusars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Vlastella` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Albanian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>shadow_serbia</code>（83 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Serbian Vlastella Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Krajisnici` | `infantry/light` | -/-/-/- | -/- | `` |
| `Serbian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serbian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bastinik Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Serbian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Serbian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Gunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Pronijar Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Heavy Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Gusars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Serbian Vlastella` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Catalan Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（457 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Akinji Horse Archers Bodyguards` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Nobles Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Askari Horse Archers Bodyguards` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Baronial Banderium Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boieri Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bolyars Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bosnian Vlastella Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Catalan Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Banderium Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri Bodyguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dynatoi Nobles Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Frankish Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fussstreithammer Infantry Bodyguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kul Horse Archers Bodyguards` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ragusan Patricians Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ritters Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Vlastella Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sipahi Lancers Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Baronial Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Royal Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Croatian Light Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Castle Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Croatian Familiares` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Cuirassiers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Croatian Banderium` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Ragusan Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Bulgarian Voulge Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bulgarian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bulgarian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bulgarian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bulgarian Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Streltsi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Pronoiars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bulgaria Tatar Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bolyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tsars Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Kontaratoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kontaratoi Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spathatoi Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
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
| `Rhodian Marinarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Brothers-in-Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Hospitaller Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of the Grand Cross` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Turcopoles` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Knights of the Grand Cross` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Kapikulu Sipahis` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silahdar Corps` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Ruthenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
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
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mirza Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khans Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Timurid Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Timurid Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sarbadar Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Chagatai Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Timurid Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Timurid Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Jalayirid Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tarkhan Heroes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Timurid Elephant Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Amir Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berrovieri Raider Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serragente Officers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Fanti da Mar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Excusati Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arsenalotti Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arsenalotti Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Zaffones Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Provisionati Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Provisionati Targeteers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ronconieri Milanesi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Milanese Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Famiglia Ducale` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Famiglia Ducale` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Ducal Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Arbalesters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Genoese Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Florentine Citizen Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doppisoldi Longswordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bargello Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giavellottieri Skirmishers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pisan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Italian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cohorta Pontifica Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `Huissiers dArmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Arbaletriers de Provence` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Scutiferi Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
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
| `Aragonese Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Aragonese Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hussite Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hussite Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hussite Pavise Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Kosezi Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Fussknechte Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dienstleute Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Ritter` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Austrian Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Heavy Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Pavise Hookgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ritters` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Austrian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Merc Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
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
| `Polish Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Vlach Warriors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hungary Vlach Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Szekely Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vlach Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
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
| `ousiakon` | `ship/light` | -/-/-/- | -/- | `` |
| `pamphilon` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `pirate ship` | `ship/light` | -/-/-/- | -/- | `` |
| `merc galley` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `galiot` | `ship/light` | -/-/-/- | -/- | `` |
| `galea grosa` | `ship/light` | -/-/-/- | -/- | `` |
| `galea bastarda` | `ship/light` | -/-/-/- | -/- | `` |
| `Achaian Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Frankish Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Achaian Sergeants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Household Footguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Royal Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Menaulatoi Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Provisionati Ronconieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kapikulu Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Provvisionati Demaniali` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Macemen` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slavic</code>（5 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>southern_european</code>（9 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hospitaller Sergeants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Brothers-in-Arms` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hospitaller Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>switzerland</code>（85 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Fussstreithammer Infantry Bodyguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mounted Arquebusiers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Neapolitan Voulgier Levy` | `infantry/light` | -/-/-/- | -/- | `` |
| `Arbaletriers de Provence` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bohemian Flailmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Polearm Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `German Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Bavarian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bidenhander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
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
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burgundian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Saint George Banner` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>tatars</code>（82 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Noker Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Armenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kishtim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tatar Light Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ruthenian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kapi Kula Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mongol Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tribal Skirmishers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Nuker Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tatar Heavy Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tatar Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Russian Vityaz Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mirza Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khans Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Timurid Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lithuanian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cossack Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>timurids</code>（73 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkmen Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ahi Brotherhood Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Chagrachi Azab Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Foot Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mongol Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Timurid Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Timurid Assault Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sarbadar Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Chagatai Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Timurid Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Timurid Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Jalayirid Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tarkhan Heroes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Timurid Elephant Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Amir Guard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Kurdish Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>trinacria</code>（101 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Catalan Knights Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arvanite Heavy Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Armigeri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Condotta Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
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
| `Aragonese Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Late Aragonese Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gendarmes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Almogavars` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Alforrats` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `grande carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Provvisionati Demaniali` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>venice</code>（107 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Dismounted Armigeri Bodyguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Signori Noble Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Condottieri Heavy Cavalry Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Sailors` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Petardiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Stradiots` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arab Auxiliaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spadacini Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronconieri Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lanzelonghe Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Serragente Officers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rotulari` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Pavise Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Schiopettieri Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Mounted Crossbowmen` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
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
| `Fanti da Mar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Excusati Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Colonial Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arsenalotti Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Arsenalotti Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Zaffones Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `German Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burg Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burg Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landsturm Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Landsturm Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Burg Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Waldstaaten Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Landwehr Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landwehr Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swiss Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Latin Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Cretan Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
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
| `galea grosa` | `ship/light` | -/-/-/- | -/- | `` |
| `galea bastarda` | `ship/light` | -/-/-/- | -/- | `` |
| `Provisionati Ronconieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>wallachia</code>（85 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Boieri Bodyguards` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hungarian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hungarian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dinaric Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Croatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Hajduks` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Uskok Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Bosnian Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ragusan Guild Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dalmatian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Meropsi` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Serbian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Serbian Gusars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulgarian Town Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Granichari` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Vecini Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Fustasi Long Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Slujitori Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lancieri Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mosneni Warband` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boieri` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armas Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sagetasi Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Sulitasi Skirmishers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Voievods Hunters` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mosneni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arbaletier Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Curteni Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lefegii Handgunners` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `wallachia Calarasi Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Viteji Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wallachia Curteni Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boieri Mici Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boieri` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garda Domneasca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Strajeri Watchmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Maciucari Macemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Voinici Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Plaiesi Border Riders` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Viglai Pezoi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Psiloi Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Oikonomiai Javelin Cavalry` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Albanian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Albanian Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Yaya Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Yaya Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Turkoman Bowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Ruthenian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kipchak Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Italian Peasant Archers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Italian Crossbow Militia` | `infantry/skirmish` | -/-/-/- | -/- | `` |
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
| `Hungarian Mercenary Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hungarian Mercenary Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Tatar Horse Archers Mercs` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Balkan Peasant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Halberdiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Balkan Javelinmen` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `chaika` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |

</details>
