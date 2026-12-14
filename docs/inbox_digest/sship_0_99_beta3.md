# SSHIP 0.99 Beta 3

- **來源路徑**: `/tmp/m2ex_inbox_digest/sship_0_99_beta3`
- **CAS 入庫狀態**: `sship@0.99b3`（100% 可還原；33,114 檔 / 10.20 GB / 去重省 3.17 GB / 驗證 19,685 物件 / 索引 `sship@0.99b3.json`）
- **檔案識別 (`slug`)**: `sship_0_99_beta3`
- **規模概覽**: 勢力 **31** | 建築線 **119** | 兵種 **494** | `campaign_script` **1** 份（共 **167** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `sship/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **36888** | `monitor_event`: **167** | Counters: **315** | `historic_event`: **0** | `spawn_army`: **0** | Parser 狀態: `OK`
- 主要監聽事件: `BattlePlayerUnitRouts` (21), `BattleEnemyUnitAttacksPlayerUnit` (8), `BattlePlayerUnitAttacksEnemyUnit` (7), `BattleWallsCaptured` (3), `BattleWallsBreachedByEngine` (3), `PreFactionTurnStart` (2), `GeneralAssaultsGeneral` (2), `GeneralAssaultsResidence` (2), `BattleConflictPhaseCommenced` (2), `BattleDeploymentPhaseCommenced` (2)
- 計數器範例: `a2u10_distance`, `a2u10_on_walls`, `a2u10_routed`, `a2u10_start_distance`, `a2u10_status`, `a2u10_stuck`, `a2u11_distance`, `a2u11_on_walls`, `a2u11_routed`, `a2u11_start_distance`, `a2u11_status`, `a2u11_stuck`, `a2u12_distance`, `a2u12_on_walls`, `a2u12_routed`, `a2u12_start_distance`, `a2u12_status`, `a2u12_stuck`, `a2u13_distance`, `a2u13_on_walls` ... (+295)

### 其他腳本與事件檔
- `descr_events.txt` (1): `sship/data/world/maps/campaign/imperial_campaign/descr_events.txt`
- `.lua` (64): `sship/data/world/maps/campaign/imperial_campaign/contestedProvinces.lua`, `sship/data/world/maps/campaign/imperial_campaign/invasions.lua`, `sship/data/world/maps/campaign/imperial_campaign/raidsAndRebellions.lua`, `sship/eopData/eopScripts/LuaDocs.lua`, `sship/eopData/eopScripts/LuaImGuiDocs.lua`, `sship/eopData/eopScripts/helpers/dkjson.lua`, `sship/eopData/eopScripts/helpers/f-strings.lua`, `sship/eopData/eopScripts/helpers/inspect.lua`, `sship/eopData/eopScripts/helpers/mobdebug.lua`, `sship/eopData/eopScripts/helpers/profiler.lua`, `sship/eopData/eopScripts/helpers/tableSave.lua`, `sship/eopData/eopScripts/luaPluginScript.lua`, `sship/eopData/eopScripts/myconfigs.lua`, `sship/eopData/eopScripts/redist/ltn12.lua`, `sship/eopData/eopScripts/redist/mime.lua`
- `.py` (1): `sship/data/unit_models/model_checker.py`

---

## 2. 勢力 (Factions)

來源：`sship/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `venice` | `southern_european` | `catholic` | True | True |
| `sicily` | `southern_european` | `catholic` | True | True |
| `abbasid` | `middle_eastern` | `islam` | True | True |
| `denmark` | `northern_european` | `catholic` | True | True |
| `egypt` | `middle_eastern` | `islam` | True | True |
| `scotland` | `northern_european` | `catholic` | True | True |
| `cumans` | `eastern_european` | `pagan` | True | True |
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
| `serbia` | `greek` | `orthodox` | True | True |
| `georgia` | `greek` | `orthodox` | True | True |
| `norway` | `northern_european` | `catholic` | True | True |
| `jerusalem` | `northern_european` | `catholic` | True | True |
| `zengid` | `middle_eastern` | `islam` | True | True |
| `rum` | `middle_eastern` | `islam` | True | True |
| `pisa` | `southern_european` | `catholic` | True | True |
| `papal_states` | `southern_european` | `catholic` | True | False |
| `mongols, spawned_on_event` | `middle_eastern` | `pagan` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `sship/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1132 summer` | 結束: `1560 winter` | 時間比例: `0.5`
- 可玩勢力 (29): `venice`, `sicily`, `abbasid`, `denmark`, `egypt`, `scotland`, `cumans`, `turks`, `france`, `hre`, `england`, `portugal`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `aragon`, `lithuania`, `kievan_rus`, `serbia`, `georgia`, `norway`, `jerusalem`, `zengid`, `rum`, `pisa`, `papal_states`
- 不可玩勢力 (2): `mongols`, `slave`
- 初始城鎮數: `slave`:71, `hre`:14, `byzantium`:14, `moors`:12, `turks`:8, `egypt`:7, `england`:7, `kievan_rus`:7, `jerusalem`:6, `cumans`:5, `poland`:5, `spain`:5, `hungary`:5, `france`:4, `sicily`:3, `abbasid`:3, `zengid`:3, `denmark`:2, `scotland`:2, `russia`:2

---

## 3. 建築樹 (Building Tree)

來源：`sship/data/export_descr_buildings.txt`（共 **119** 條建築線，隱藏資源 **59** 個）

- `hidden_resources`: `no_pirates no_brigands capital river horde_target crusader crusade jihad Constantinople santiago venice scotland england france portugal spain aragon moors abbasid pisa papal_states sicily hre norway denmark poland russia lithuania cumans zengid turks rum jerusalem prussia egypt` ...

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 0 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 0 |
| `hinterland_roads` | `city` | 3 | roads → paved_roads → highways | 0 |
| `hinterland_castle_roads` | `castle` | 3 | c_roads → c_paved_roads → c_highways | 0 |
| `hinterland_farms` | `city` | 7 | farms0 → farms1 → farms2 → farms3 → farms4 → farms5 → farms6 | 0 |
| `grasslands` | `city` | 3 | grasslands → nomad_encampment → nomad_headquarters | 7 |
| `builders` | `city` | 4 | builders1 → builders2 → builders3 → builders4 | 0 |
| `landowners` | `city` | 4 | landowners2 → landowners3 → landowners4 → landowners5 | 69 |
| `autonomy` | `city` | 2 | autonomy3 → autonomy4 | 0 |
| `food_supply` | `city` | 3 | foodsupport → tribute_management → forced_tribute | 0 |
| `justice_city` | `city` | 1 | justice_city_1_gallows | 0 |
| `justice_castle` | `castle` | 1 | justice_castle_1_gallows | 0 |
| `barracks` | `city` | 7 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks → army_barracks → royal_armoury | 100 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 108 |
| `equestrian` | `castle` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 78 |
| `missiles` | `castle` | 4 | bowyer → practice_range → archery_range → marksmans_range | 56 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 3 |
| `siege` | `city` | 1 | siege_works | 4 |
| `castle_siege` | `castle` | 1 | c_siege_works | 4 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 16 |
| `castle_cannon` | `castle` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 14 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 0 |
| `temple_catholic_castle` | `castle` | 2 | small_chapel → chapel | 0 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 0 |
| `temple_orthodox_castle` | `castle` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 1 |
| `temple_muslim_castle` | `castle` | 2 | c_small_masjid → c_masjid | 0 |
| `temple_dievas` | `city` | 3 | dievas_altar → dievas_sanctuary → dievas_temple | 4 |
| `temple_dievas_castle` | `castle` | 1 | c_dievas_altar | 4 |
| `temple_perkunas` | `city` | 3 | perkunas_altar → perkunas_sanctuary → perkunas_temple | 3 |
| `temple_perkunas_castle` | `castle` | 1 | c_perkunas_altar | 3 |
| `temple_giltine` | `city` | 3 | giltine_altar → giltine_sanctuary → giltine_temple | 3 |
| `temple_giltine_castle` | `castle` | 1 | c_giltine_altar | 3 |
| `temple_tengir` | `city` | 3 | tengir_altar → tengir_sanctuary → tengir_temple | 0 |
| `temple_tengir_castle` | `castle` | 1 | c_tengir_altar | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 6 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 0 |
| `castle_taverns` | `castle` | 1 | c_brothel | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 0 |
| `urban_equestrian` | `city` | 3 | racing_track → sultans_racing_track → hippodrom | 0 |
| `tourney` | `city` | 2 | jousting_lists → tourney_fields | 7 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `water_supply` | `city` | 6 | water1_wells → water2_cisterns → water3_water_conductor → water4_sewerage_system → water5_advanced_water_system → water6_aqueduct_of_valens | 0 |
| `bread_building` | `city` | 4 | bread3 → bread4a → bread4b → bread5 | 0 |
| `charity` | `city` | 3 | charity3 → charity4 → charity5 | 0 |
| `hospital` | `city` | 2 | bimaristan → great_bimaristan | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 15 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 15 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 0 |
| `castle_sea_trade` | `castle` | 1 | merchants_wharf | 0 |
| `river_access` | `city` | 4 | riverport2 → riverport3 → riverport4 → riverport5 | 0 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 0 |
| `market_castle` | `castle` | 3 | corn_exchange → market → fairground | 0 |
| `money_building` | `city` | 4 | money3 → money4 → money5 → money6 | 0 |
| `hinterland_mines` | `city` | 5 | mines1 → mines2 → mines3 → mines4 → mines5 | 1 |
| `mills` | `city` | 2 | water_mill → wind_mill | 0 |
| `education_university` | `city` | 5 | school → university → great_university → education6_house_of_wisdom → education7_al_azhar_mosque | 0 |
| `education_libraries` | `city` | 2 | library → great_library | 0 |
| `castle_academic` | `castle` | 2 | castle_library → academy | 0 |
| `paper` | `city` | 3 | paper3a_parchment → paper3b_paper → paper4_printingpress | 0 |
| `academic` | `castle` | 2 | alchemists_lab → alchemy_school | 2 |
| `admiralty` | `city` | 2 | naval_academy → admiralty | 0 |
| `military_orders_building` | `city` | 4 | military_orders1 → military_orders2 → military_orders3 → military_orders4 | 16 |
| `slavemarket` | `city` | 2 | slavemarket → slave_trading_center | 6 |
| `caravan` | `city` | 3 | caravan_stop → caravanersary → silk_road_stop | 2 |
| `castle_caravan` | `castle` | 2 | c_caravan_stop → c_caravanersary | 2 |
| `oasis_building` | `city` | 5 | oasis_1 → oasis_2 → oasis_3 → oasis_4 → oasis_5 | 4 |
| `ksar_building` | `city` | 5 | ksar_1 → ksar_2 → ksar_3 → ksar_4 → ksar_5 | 5 |
| `alcazar_building` | `city` | 9 | alcazar1_walls → alcazar2_alcazar → alcazar3_granada_alhambra_gardens → alcazar4_granada_alhambra_castle → alcazar5_toledo → alcazar6_zaragoza_aljaferia → alcazar7_lisbon → alcazar8_fes → ... | 8 |
| `holy_place_building` | `city` | 9 | holy_place_1 → holy_place_2 → holy_place_3 → holy_place_4 → holy_place_5 → holy_place_6 → holy_place_7 → holy_place_8 → ... | 0 |
| `italian_traders` | `city` | 2 | italian_trader_quarters → italian_trader_headquarters | 1 |
| `palazzo_building` | `city` | 9 | palazzo_1 → palazzo_2 → palazzo_3 → palazzo_4 → palazzo_5 → palazzo_6 → palazzo_7 → palazzo_8 → ... | 1 |
| `south_italy_building` | `city` | 6 | south_italy_building1_fundaments → south_italy_building2_stronghold → south_italy_building3_casteldelmonte → south_italy_building4_castel → south_italy_building5_palazzodeinormanii → south_italy_building6_maschioangioino | 7 |
| `hansa_building` | `city` | 9 | hansa1_baltic_trade → hansa2_faktorei → hansa3_of_merchants → hansa4_of_cities → hansa5_holsteintor → hansa6_kontor_london → hansa7_kontor_novgorod → hansa8_kontor_bergen → ... | 6 |
| `stavkirke_building` | `city` | 4 | stavkirke1 → stavkirke2 → stavkirke3 → stavkirke4 | 2 |
| `pfalz_building` | `city` | 7 | pfalz1_platz → pfalz2_turm → pfalz3_hof → pfalz4_burg → pfalz5_aachen → pfalz6_ingelheim → pfalz7_festung | 1 |
| `var_building` | `city` | 9 | var1_fundaments → var2_wood_tower → var3_wood_stronghold → var4_fortified_house → var5_stone_tower → var6_knightly_castle → var7_baronial_castle → var8_royal_castle → ... | 3 |
| `chude_building` | `city` | 3 | chude0_camp → chude1_village → chude2_town | 1 |
| `rus_monastery` | `city` | 7 | rus_monastery_1enclosure → rus_monastery_2skit → rus_monastery_3lavra → rus_monastery_4lavrasobor → rus_monastery_5kiev → rus_monastery_6novgorod → rus_monastery_7pskov | 0 |
| `wonders2` | `city` | 1 | wonder_hagia_sophia | 0 |
| `holy_sepulchre` | `city` | 3 | holy_sepulchre_1_chapel → holy_sepulchre_2_burnt → holy_sepulchre_3_church | 1 |
| `wonder_mecca_kaaba` | `city` | 2 | wonder_mecca_kaaba1 → wonder_mecca_kaaba2_masjid | 0 |
| `wonder_cordoba_mezquita` | `city` | 4 | wonder_cordoba_mezquita1_fundaments → wonder_cordoba_mezquita2_mosque → wonder_cordoba_mezquita3_cathedral → wonder_cordoba_mezquita4_cathedralmosque | 0 |
| `wonder_compostela_santiago` | `city` | 3 | wonder_compostela_santiago1_tomb → wonder_compostela_santiago2_church → wonder_compostela_santiago3_cathedral | 0 |
| `wonder_rome_castelangelo` | `city` | 4 | wonder_rome_castelangelo1_mausoleum → wonder_rome_castelangelo2_fort → wonder_rome_castelangelo3_castle → wonder_rome_castelangelo4_bastionedcastle | 2 |
| `wonders6` | `city` | 1 | wonder_st_marks_basilica | 16 |
| `wonder_pisa_campo` | `city` | 9 | wonder_pisa_campo1_chapel → wonder_pisa_campo2_nave → wonder_pisa_campo3_church → wonder_pisa_campo4_churchbaptist → wonder_pisa_campo5_churchbaptisttower → wonder_pisa_campo6_cathedral → wonder_pisa_campo7_cathedralbaptist → wonder_pisa_campo8_cathedralbaptisttower → ... | 16 |
| `wonder_rouen_montsaintmichel` | `city` | 4 | wonder_rouen_msm1_chapel → wonder_rouen_msm2_walls → wonder_rouen_msm3_nave → wonder_rouen_msm4_abbey | 1 |
| `wonder_paris_notre_dame` | `city` | 7 | wonder_paris_notre_dame_1_fundaments → wonder_paris_notre_dame_2_st_etienne → wonder_paris_notre_dame_3_nave → wonder_paris_notre_dame_4_gothic → wonder_paris_notre_dame_5_ambulatory → wonder_paris_notre_dame_6_towers → wonder_paris_notre_dame_7_glorious | 0 |
| `wonder_speyer_cathedral` | `city` | 4 | wonder_speyer_cathedral1 → wonder_speyer_cathedral2 → wonder_speyer_cathedral3 → wonder_speyer_cathedral4 | 0 |
| `wonder_wien_stephansdom` | `city` | 3 | wonder_wien_stephansdom1 → wonder_wien_stephansdom2 → wonder_wien_stephansdom3 | 0 |
| `wonder_edinburg_rock` | `city` | 4 | wonder_edinburg1_rock → wonder_edinburg2_chapel → wonder_edinburg3_walls → wonder_edinburg4_castle | 4 |
| `wonder_london_tower` | `city` | 4 | wonder_london_tower1 → wonder_london_tower2 → wonder_london_tower3 → wonder_london_tower4 | 7 |
| `wonder_krakow_marienkirche` | `city` | 4 | wonder_krakow_Marienkirche1 → wonder_krakow_Marienkirche2 → wonder_krakow_Marienkirche3 → wonder_krakow_Marienkirche4 | 0 |
| `wonder_poznan_gniezno` | `city` | 4 | wonder_poznan_gniezno1_fundaments → wonder_poznan_gniezno2_rotunda → wonder_poznan_gniezno3_romanic → wonder_poznan_gniezno4_gothic | 6 |
| `wonder_gdansk_greatcrane` | `city` | 1 | wonder_gdansk_greatcrane1 | 1 |
| `wonder_sigtuna_uppsala` | `city` | 4 | wonder_sigtuna_uppsala_0_reliquary → wonder_sigtuna_uppsala_1_nave → wonder_sigtuna_uppsala_2_cathedral → wonder_sigtuna_uppsala_3_towerscathedral | 0 |
| `wonder_pec_petrova_crkva` | `city` | 5 | wonder_pec_petrova_crkva_0 → wonder_pec_petrova_crkva_1 → wonder_pec_petrova_crkva_2 → wonder_pec_petrova_crkva_3 → wonder_pec_petrova_crkva_4 | 5 |
| `wonder_kiev_zoloti_vorota` | `city` | 4 | wonder_kiev_zoloti_vorota_0fundaments → wonder_kiev_zoloti_vorota_1small → wonder_kiev_zoloti_vorota_2middle → wonder_kiev_zoloti_vorota_3big | 9 |
| `wonder_tbilisi_narikala` | `city` | 4 | wonder_tbilisi_narikala_0hill → wonder_tbilisi_narikala_1walls → wonder_tbilisi_narikala_2tower → wonder_tbilisi_narikala_3fortress | 6 |
| `wonder_kernave_vilnius` | `city` | 4 | wonder_kernave_vilnius1_hill → wonder_kernave_vilnius2_lizdeika → wonder_kernave_vilnius3_tower → wonder_kernave_vilnius4_castle | 17 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 0 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 0 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 11 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_swordsmiths_guild` | `city` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_woodsmens_guild` | `castle` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 1 |
| `guild_horse_breeders_guild` | `castle` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `convert_to_castle` | `city` | 3 | village_to_wooden_castle → small_town_to_stone_keep → large_town_to_castle | 0 |
| `convert_to_city` | `castle` | 5 | wooden_castle_to_village → stone_keep_to_small_town → castle_to_large_town → large_castle_to_city → fortress_to_city | 0 |
| `hidden_temporary_buildings` | `city` | 2 | hidden_bonus_building → hidden_malus_building | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`sship/data/export_descr_unit.txt`（共 **494** 支兵種）

- 兵種分類統計: `infantry/heavy` (92), `cavalry/heavy` (91), `infantry/spearmen` (62), `infantry/missile` (53), `infantry/skirmish` (52), `infantry/light` (34), `cavalry/missile` (30), `cavalry/skirmish` (21), `siege/missile` (21), `cavalry/light` (19), `ship/light` (17), `siege/light` (2)

### 各勢力兵種表

<details><summary><code>abbasid</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 3640/780 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Fari Horse Archers` | `cavalry/missile` | 24/1 | 4/5/8/3/4 | 11 | 470/940 |
| `Fari Lancers` | `cavalry/heavy` | 24/1 | 5/8/9/4/4 | 11 | 453/906 |
| `Dismounted Fari Archers` | `infantry/missile` | 40/1 | 5/2/7/6/4 | 13 | 522/1044 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 4/7/1/2/3 | 4 | 642/642 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/12/3/5 | 9 | 2254/847 |
| `Dismounted Mamluk Archers` | `infantry/missile` | 48/1 | 6/2/11/6/5 | 11 | 2005/754 |
| `Mamluks` | `cavalry/heavy` | 28/1 | 7/11/12/4/5 | 10 | 2843/1015 |
| `ME Bodyguard` | `cavalry/heavy` | 13/1 | 5/9/11/7/4 | 11 | 1405/498 |
| `ME Late Bodyguard` | `cavalry/heavy` | 10/1 | 7/11/13/9/4 | 14 | 279/558 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Ottoman Infantry` | `infantry/missile` | 52/1 | 6/1/7/8/3 | 12 | 2266/852 |
| `Naffatun` | `infantry/skirmish` | 26/1 | 15/3/7/6/0 | 11 | 1236/465 |
| `ME Hand Gunners` | `infantry/skirmish` | 52/1 | 11/3/7/4/0 | 10 | 2696/855 |
| `Shurtah Militia` | `infantry/spearmen` | 60/1 | 1/2/0/1/3 | 3 | 287/287 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 60/1 | 3/3/5/3/5 | 7 | 1417/533 |
| `Ahdath Militia` | `infantry/spearmen` | 60/1 | 2/2/1/2/3 | 4 | 364/364 |
| `ME Crossbowmen` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 1387/520 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/4/6/0 | 6 | 440/440 |
| `Tabardariyya` | `infantry/heavy` | 52/1 | 10/5/10/10/0 | 12 | 3182/1142 |
| `Dismounted Fari Lancers` | `infantry/spearmen` | 40/1 | 4/4/6/7/5 | 9 | 414/828 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `ME Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/3/10/3/7 | 9 | 1689/869 |
| `Abna Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/4/8/6/7 | 11 | 2762/974 |
| `Abna Heavy Axemen` | `infantry/spearmen` | 60/1 | 8/5/8/6/7 | 11 | 2721/959 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Heavy Archers` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 8 | 2055/772 |
| `ME Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Monster Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1373/241 |
| `Turkish Ghulams` | `cavalry/heavy` | 24/1 | 6/9/12/4/5 | 10 | 3404/1222 |
| `iqta'dar` | `cavalry/missile` | 24/1 | 4/5/5/4/4 | 8 | 1704/639 |
| `Caliphs Guard` | `infantry/heavy` | 60/1 | 6/4/9/9/4 | 12 | 3311/1134 |
| `Turkish Crossbowmen` | `infantry/skirmish` | 52/1 | 10/1/3/4/0 | 9 | 1527/574 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 5/7/6/4/5 | 10 | 2654/998 |
| `Abtal Cavalry` | `cavalry/heavy` | 32/1 | 5/8/10/3/5 | 9 | 2802/1054 |
| `Amirs Guard` | `cavalry/heavy` | 26/1 | 6/9/11/6/4 | 10 | 2810/1124 |
| `Jaridah Cavalry` | `cavalry/light` | 32/1 | 7/6/7/4/3 | 9 | 1932/726 |
| `Tawashi Light Cavalry` | `cavalry/light` | 32/1 | 6/8/6/3/3 | 10 | 1600/600 |
| `Dismounted Ghulams` | `infantry/heavy` | 52/1 | 4/4/4/8/5 | 12 | 2450/807 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Sibyan al Khass` | `cavalry/missile` | 28/1 | 4/6/10/4/1 | 8 | 2234/838 |
| `Persian Spearmen` | `infantry/spearmen` | 48/1 | 3/2/11/5/5 | 8 | 2650/994 |
| `Armored Spearmen` | `infantry/spearmen` | 48/1 | 5/3/11/8/5 | 12 | 3362/1225 |

</details>

<details><summary><code>all</code>（142 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 432/144 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 1392/288 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 6/11/9/5/7 | 14 | 816/816 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 6/11/8/5/7 | 14 | 792/792 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 7/13/16/4/5 | 8 | 2744/1029 |
| `Mercenary Knights` | `cavalry/heavy` | 24/1 | 6/12/16/4/5 | 8 | 2680/1005 |
| `Condottieri` | `cavalry/heavy` | 24/1 | 6/13/15/6/0 | 9 | 2648/993 |
| `Crusader Knights` | `cavalry/heavy` | 24/1 | 6/11/9/5/5 | 14 | 741/741 |
| `Border Horse` | `cavalry/light` | 28/1 | 4/8/3/2/0 | 5 | 1374/515 |
| `Hobilars` | `cavalry/light` | 28/1 | 4/8/3/3/0 | 5 | 1379/517 |
| `Scouts` | `cavalry/light` | 32/1 | 3/6/2/1/3 | 4 | 1364/511 |
| `Albanian Cavalry` | `cavalry/light` | 24/1 | 4/9/2/2/0 | 7 | 1613/605 |
| `Serbian Hussars` | `cavalry/light` | 24/1 | 7/11/3/4/3 | 8 | 1853/695 |
| `Aldari` | `cavalry/light` | 24/1 | 5/8/8/4/3 | 8 | 2120/795 |
| `Jinetes` | `cavalry/skirmish` | 28/1 | 11/6/3/4/3 | 6 | 1613/592 |
| `Chude Militia` | `infantry/spearmen` | 52/1 | 3/2/1/1/4 | 5 | 904/339 |
| `Steppe Kazaks` | `cavalry/missile` | 40/1 | 3/5/2/2/0 | 7 | 1429/536 |
| `Yasi Archers` | `cavalry/missile` | 32/1 | 3/5/8/1/3 | 6 | 434/434 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 3/6/2/3/0 | 8 | 418/418 |
| `Longbowmen` | `infantry/missile` | 48/1 | 7/1/0/4/1 | 6 | 1219/458 |
| `aor trasc javelin` | `infantry/light` | 52/1 | 3/6/1/4/2 | 6 | 407/407 |
| `Andalusian Archers` | `infantry/skirmish` | 48/1 | 5/2/1/5/2 | 6 | 1263/473 |
| `Lithuanian Archers` | `infantry/missile` | 48/1 | 3/2/0/3/3 | 8 | 394/394 |
| `Welsh Longbowmen` | `infantry/missile` | 48/1 | 6/1/0/3/0 | 7 | 1264/474 |
| `Mercenary Pavise Crossbowmen` | `infantry/skirmish` | 52/1 | 8/1/8/3/8 | 7 | 2013/795 |
| `Mercenary Arquebusiers` | `infantry/skirmish` | 48/1 | 12/1/5/5/0 | 8 | 1840/690 |
| `Free Company Longbowmen` | `infantry/missile` | 48/1 | 7/2/7/6/0 | 9 | 2290/859 |
| `Bulgarian Brigands` | `infantry/missile` | 48/1 | 4/1/4/4/1 | 8 | 1316/494 |
| `Mercenary Crossbowmen` | `infantry/skirmish` | 52/1 | 7/1/3/4/0 | 8 | 1880/705 |
| `Balkan Archers` | `infantry/missile` | 48/1 | 2/1/1/2/0 | 4 | 776/291 |
| `Garrison spear` | `infantry/light` | 60/1 | 3/1/1/3/4 | 6 | 76/76 |
| `Garrison sword` | `infantry/light` | 60/1 | 5/2/5/3/3 | 9 | 77/77 |
| `Lusitanian Javelinmen` | `infantry/skirmish` | 52/1 | 10/2/2/5/3 | 8 | 1471/552 |
| `Woodsmen` | `infantry/light` | 40/1 | 3/6/1/4/0 | 6 | 373/373 |
| `Slav Levies` | `infantry/light` | 60/1 | 2/1/1/3/4 | 5 | 952/357 |
| `Transilvanian Peasants` | `infantry/light` | 56/1 | 3/3/2/2/3 | 6 | 387/387 |
| `Irish Kerns` | `infantry/skirmish` | 52/1 | 7/1/0/4/2 | 8 | 457/457 |
| `Catalans` | `infantry/skirmish` | 48/1 | 11/3/2/4/3 | 8 | 1592/597 |
| `Slav Mercenaries` | `infantry/light` | 60/1 | 3/2/2/3/3 | 7 | 1445/542 |
| `Religious Fanatics` | `infantry/light` | 80/1 | 2/3/0/1/2 | 9 | 353/353 |
| `Mutatawwi Warriors` | `infantry/spearmen` | 48/1 | 3/3/6/5/5 | 14 | 796/796 |
| `Flagellants` | `infantry/light` | 80/1 | 3/4/0/1/2 | 7 | 451/451 |
| `Welsh Spearmen` | `infantry/spearmen` | 60/1 | 3/3/1/4/4 | 8 | 1752/554 |
| `Swiss Pikemen` | `infantry/spearmen` | 80/1 | 5/4/6/2/0 | 7 | 2416/906 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 80/1 | 4/4/4/3/0 | 7 | 1824/684 |
| `Mercenary Spearmen` | `infantry/spearmen` | 60/1 | 4/2/6/3/6 | 7 | 1936/726 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 3/3/5/4/5 | 6 | 738/738 |
| `English Huscarls` | `infantry/heavy` | 48/1 | 7/6/6/7/0 | 9 | 2026/760 |
| `Aldari Druzhina` | `cavalry/missile` | 32/1 | 4/5/8/2/3 | 7 | 1408/528 |
| `Galloglaich Mercs` | `infantry/heavy` | 48/1 | 6/5/6/7/0 | 9 | 1990/747 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/1 | 8/7/14/6/0 | 9 | 649/1126 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 48/1 | 6/3/14/7/4 | 9 | 3248/1218 |
| `Turkish Horse Archers` | `cavalry/missile` | 32/1 | 2/5/1/1/0 | 7 | 420/420 |
| `Turkomans` | `cavalry/missile` | 32/1 | 3/5/1/3/2 | 10 | 562/562 |
| `Berber Light Cavalry` | `cavalry/skirmish` | 32/1 | 10/5/3/2/1 | 7 | 1981/743 |
| `Bedouin Cavalry` | `cavalry/light` | 28/1 | 4/8/2/3/2 | 7 | 1432/537 |
| `Bedouin Camel Riders` | `cavalry/skirmish` | 28/1 | 2/4/1/2/2 | 7 | 1192/447 |
| `Granadine Jinetes` | `cavalry/skirmish` | 32/1 | 11/5/8/4/4 | 6 | 2062/775 |
| `Granadine CB Cav` | `cavalry/skirmish` | 28/1 | 7/6/7/3/0 | 5 | 1330/500 |
| `Elephants` | `cavalry/heavy` | 24/1 | 12/1/7/3/0 | 7 | 1954/733 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/8/14/4/4 | 8 | 624/946 |
| `Armenian Cavalry` | `cavalry/heavy` | 24/1 | 5/12/10/4/4 | 8 | 2346/880 |
| `Turkopoles` | `cavalry/missile` | 32/1 | 3/4/3/2/3 | 7 | 1181/443 |
| `Akinjis` | `cavalry/missile` | 24/1 | 4/5/3/3/3 | 5 | 1110/418 |
| `Turkish Archers` | `infantry/missile` | 48/1 | 4/1/1/3/3 | 8 | 1145/430 |
| `Turkish Javelinmen` | `infantry/skirmish` | 52/1 | 10/1/0/3/3 | 6 | 968/363 |
| `Berber Archers` | `infantry/missile` | 48/1 | 3/2/2/2/1 | 8 | 1245/467 |
| `African Archers` | `infantry/missile` | 48/1 | 4/1/0/3/0 | 8 | 1045/392 |
| `Garrison archers` | `infantry/missile` | 48/1 | 4/1/2/2/0 | 6 | 78/78 |
| `Garrison crossbowmen` | `infantry/skirmish` | 52/1 | 7/1/3/2/1 | 5 | 79/79 |
| `Armenian Archers` | `infantry/missile` | 48/1 | 4/1/4/4/1 | 8 | 1402/526 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 52/1 | 11/1/0/4/2 | 8 | 1057/397 |
| `African Spearmen` | `infantry/spearmen` | 60/1 | 4/3/2/5/3 | 9 | 1804/677 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 64/1 | 4/4/2/4/3 | 9 | 2075/778 |
| `Berber Pikemen` | `infantry/spearmen` | 56/1 | 3/4/2/3/0 | 8 | 1291/484 |
| `Berber Javelinmen` | `infantry/skirmish` | 52/1 | 9/1/2/2/1 | 8 | 1034/388 |
| `Elephant archers` | `cavalry/heavy` | 24/1 | 6/1/8/4/2 | 10 | 2054/733 |
| `African Tribal Warriors` | `infantry/skirmish` | 56/1 | 10/1/1/6/3 | 9 | 1483/556 |
| `Ghazis` | `infantry/light` | 48/1 | 4/2/1/3/2 | 14 | 579/579 |
| `Black Band Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/5/9/0 | 10 | 653/871 |
| `Swiss Halberdiers` | `infantry/heavy` | 48/1 | 11/6/13/10/0 | 10 | 3224/1209 |
| `Swiss Armored Pikemen` | `infantry/spearmen` | 48/1 | 5/4/11/5/0 | 8 | 2576/966 |
| `Great Cross` | `siege/light` | 24/1 | 4/3/5/8/5 | 14 | 549/549 |
| `Flemish Pikemen` | `infantry/spearmen` | 48/1 | 3/4/6/2/0 | 7 | 393/609 |
| `Mercenary Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/419 |
| `Mercenary Monster Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1498/426 |
| `Mercenary Monster Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 749/410 |
| `Mercenary Rocket Launcher` | `siege/missile` | 6/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 40/1 | 7/4/5/8/7 | 16 | 817/817 |
| `Dismounted Templars` | `infantry/heavy` | 40/1 | 8/4/6/9/6 | 16 | 793/793 |
| `Dismounted Templar Knights` | `infantry/heavy` | 40/1 | 10/5/9/10/0 | 16 | 779/779 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 40/1 | 8/4/8/9/6 | 16 | 788/788 |
| `Drengjar` | `infantry/light` | 56/1 | 4/3/1/4/3 | 8 | 466/466 |
| `Basque Archers` | `infantry/missile` | 48/1 | 4/1/4/4/0 | 7 | 1122/422 |
| `Desert Raiders` | `infantry/light` | 56/1 | 5/3/1/6/0 | 10 | 1393/523 |
| `Cossack Gunners` | `cavalry/skirmish` | 24/1 | 12/3/0/1/0 | 4 | 1321/469 |
| `Slavic Javelinmen` | `infantry/skirmish` | 52/1 | 11/1/1/2/2 | 5 | 969/365 |
| `Alforrats` | `cavalry/light` | 24/1 | 4/9/3/3/3 | 5 | 1518/562 |
| `Hashishim Mercenaries` | `infantry/heavy` | 48/1 | 9/5/6/11/3 | 10 | 2444/917 |
| `Prussian Spearmen` | `infantry/spearmen` | 60/1 | 4/3/6/4/7 | 8 | 2299/864 |
| `Arbalesters` | `infantry/skirmish` | 48/1 | 12/1/6/3/0 | 7 | 1743/654 |
| `Hunters` | `infantry/missile` | 48/1 | 2/2/1/4/0 | 7 | 332/332 |
| `Sergeant Swordsmen` | `infantry/heavy` | 48/1 | 5/3/6/6/4 | 9 | 1987/745 |
| `Swabian Swordsmen` | `infantry/heavy` | 48/1 | 8/6/8/8/0 | 10 | 2376/891 |
| `Macemen` | `infantry/light` | 48/1 | 3/4/4/4/3 | 8 | 1780/668 |
| `Axemen` | `infantry/heavy` | 48/1 | 6/4/6/6/0 | 9 | 1912/717 |
| `Andalusian Infantry` | `infantry/spearmen` | 48/1 | 3/3/6/3/6 | 5 | 1820/562 |
| `Mercenary Saracens` | `infantry/heavy` | 48/1 | 6/4/4/5/4 | 8 | 1680/630 |
| `Armenian Infantry` | `infantry/heavy` | 48/1 | 7/3/8/6/4 | 9 | 2277/854 |
| `Norman Serjeants` | `infantry/spearmen` | 48/1 | 3/4/6/3/7 | 5 | 1555/583 |
| `Breton Light Cavalry` | `cavalry/skirmish` | 32/1 | 11/6/5/2/2 | 7 | 1674/628 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 40/1 | 6/5/9/9/5 | 16 | 692/692 |
| `Naqivchaqari Cavalry` | `cavalry/heavy` | 32/1 | 4/10/10/3/4 | 7 | 2192/822 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 6/12/11/5/5 | 14 | 773/773 |
| `Vlach Archers` | `infantry/missile` | 48/1 | 3/2/1/5/0 | 6 | 811/304 |
| `armenia light jav cav` | `cavalry/skirmish` | 30/1 | 11/4/3/3/3 | 7 | 2213/830 |
| `Armenian Aspet Cavalry` | `cavalry/skirmish` | 30/1 | 11/4/9/3/3 | 7 | 2690/1009 |
| `Pisan and Geonese sailors` | `infantry/skirmish` | 60/1 | 11/2/2/3/0 | 7 | 1299/487 |
| `Armenians of Celicia` | `infantry/skirmish` | 40/1 | 11/3/8/6/3 | 9 | 2333/875 |
| `Ruthenian Archers` | `infantry/missile` | 48/1 | 4/2/3/3/3 | 5 | 1067/401 |
| `Lettish Crossbowmen` | `infantry/skirmish` | 52/1 | 8/2/1/3/4 | 7 | 1580/594 |
| `Lithuanian Skirmishers` | `infantry/skirmish` | 52/1 | 10/2/0/5/0 | 6 | 374/374 |
| `Saracen Archers` | `infantry/missile` | 56/1 | 3/1/1/3/0 | 3 | 848/318 |
| `Daylami Light Infantry` | `infantry/light` | 48/1 | 6/4/2/4/4 | 8 | 1546/580 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 48/1 | 3/3/9/5/5 | 8 | 2405/902 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 4/9/10/2/4 | 7 | 2789/1046 |
| `Steppe Alans` | `infantry/missile` | 48/1 | 4/2/1/4/3 | 8 | 1306/490 |
| `Pechenegs` | `cavalry/missile` | 40/1 | 3/2/0/1/3 | 6 | 1426/535 |
| `Doppelsoldner` | `infantry/heavy` | 48/1 | 12/7/10/9/0 | 10 | 2789/1046 |
| `Lithuanian Axemen` | `infantry/light` | 56/1 | 3/1/1/4/4 | 9 | 389/389 |
| `Prussian Axemen` | `infantry/heavy` | 48/1 | 4/3/5/3/5 | 7 | 1593/599 |
| `Prussian Auxillia` | `cavalry/skirmish` | 28/1 | 11/5/4/4/3 | 6 | 1327/499 |
| `Vlach Axemen` | `infantry/light` | 48/1 | 3/3/1/4/4 | 7 | 1133/425 |
| `Mourtatoi` | `infantry/missile` | 48/1 | 6/2/3/6/3 | 9 | 1792/672 |
| `Syrian Auxilliaries` | `infantry/light` | 60/1 | 2/1/0/2/3 | 7 | 768/289 |
| `Heavy Turkopole archer` | `infantry/missile` | 48/1 | 6/1/1/4/3 | 8 | 2010/754 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 24/1 | 6/10/11/4/5 | 8 | 3250/1219 |
| `Highlanders` | `infantry/light` | 56/1 | 6/5/1/4/3 | 9 | 492/492 |
| `Scots Skirmisher` | `infantry/skirmish` | 52/1 | 8/1/0/3/0 | 8 | 338/338 |
| `Norse Archers` | `infantry/missile` | 48/1 | 4/1/2/3/3 | 8 | 402/402 |
| `Bondir` | `infantry/light` | 56/1 | 3/2/1/2/4 | 8 | 292/292 |
| `Viking Raiders` | `infantry/light` | 56/1 | 5/4/4/6/3 | 10 | 497/497 |

</details>

<details><summary><code>aragon</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 10/0/0/15/0 | 14 | 1500/342 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `SE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/10/5/7 | 12 | 239/478 |
| `SE Late Bodyguard` | `cavalry/heavy` | 10/1 | 9/13/22/9/2 | 14 | 328/655 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Caballeros Villanos` | `cavalry/skirmish` | 28/1 | 10/6/3/3/3 | 5 | 1319/496 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Aventurier` | `infantry/skirmish` | 48/1 | 12/3/11/6/0 | 7 | 2581/874 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Javelinmen` | `infantry/skirmish` | 52/1 | 11/2/0/3/2 | 5 | 737/277 |
| `Almughavars` | `infantry/skirmish` | 48/1 | 14/3/2/8/2 | 8 | 1668/627 |
| `Sword and Buckler Men` | `infantry/light` | 64/1 | 6/4/7/9/3 | 12 | 3712/1281 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 5/2/5/4/3 | 5 | 619/619 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Tercio Pikemen` | `infantry/spearmen` | 80/1 | 3/3/2/2/0 | 9 | 2170/815 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Dismounted KM` | `infantry/heavy` | 40/1 | 5/3/8/8/5 | 16 | 691/691 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 6/12/12/6/3 | 15 | 739/739 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Light Men at Arms` | `infantry/heavy` | 48/1 | 5/3/5/5/3 | 8 | 1762/662 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Caballeros Hidalgos` | `cavalry/skirmish` | 24/1 | 13/8/7/5/5 | 12 | 486/972 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>byzantium</code>（30 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/3/0 | 3 | 661/248 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `georgian light archer` | `infantry/missile` | 48/1 | 3/1/0/4/0 | 6 | 390/390 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Acontistae` | `infantry/skirmish` | 52/1 | 9/2/1/2/2 | 5 | 406/406 |
| `Acritae` | `infantry/skirmish` | 52/1 | 12/3/2/4/3 | 10 | 1550/582 |
| `Mounted Acritae` | `cavalry/skirmish` | 32/1 | 12/5/5/2/3 | 9 | 2293/862 |
| `Alamanoi` | `infantry/heavy` | 48/1 | 8/4/10/8/5 | 10 | 2730/1024 |
| `Archontopoulai` | `cavalry/heavy` | 32/1 | 5/9/13/3/4 | 9 | 2644/994 |
| `Greek Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/14/6/5 | 13 | 241/482 |
| `Castrophilakae` | `infantry/heavy` | 48/1 | 7/3/9/6/5 | 7 | 2270/764 |
| `Cavalarii` | `cavalry/missile` | 32/1 | 4/5/7/3/2 | 9 | 2091/786 |
| `Contaratoi` | `infantry/spearmen` | 60/1 | 1/2/2/2/5 | 4 | 362/362 |
| `Gasmuli` | `infantry/skirmish` | 48/1 | 10/2/9/4/0 | 8 | 2213/830 |
| `Latin Handgunners` | `infantry/skirmish` | 48/1 | 10/1/10/6/0 | 9 | 2544/954 |
| `Latinikon` | `cavalry/heavy` | 24/1 | 5/11/11/2/5 | 7 | 2256/846 |
| `Pronoiarii` | `cavalry/heavy` | 24/1 | 6/12/13/4/4 | 12 | 616/1231 |
| `Scholarii` | `cavalry/heavy` | 32/1 | 6/8/15/4/4 | 10 | 3083/1159 |
| `Scoutatoi` | `infantry/spearmen` | 60/1 | 4/3/7/5/5 | 10 | 2950/1108 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 7/4/7/5/5 | 10 | 3102/1151 |
| `Siphonatores` | `infantry/missile` | 32/1 | 10/2/9/6/3 | 11 | 1822/685 |
| `Skythikoi` | `cavalry/missile` | 32/1 | 3/3/3/2/3 | 7 | 1841/647 |
| `Spartharii tou Vasileos` | `infantry/heavy` | 36/1 | 9/3/11/9/5 | 12 | 2200/827 |
| `Stratiotae` | `cavalry/light` | 24/1 | 4/9/9/3/4 | 9 | 2978/1117 |
| `Toxotae` | `infantry/missile` | 48/1 | 2/1/2/1/1 | 3 | 352/352 |
| `Varangian Guard` | `infantry/heavy` | 48/1 | 9/5/11/9/0 | 10 | 2842/1066 |
| `Menaulatoi` | `infantry/spearmen` | 80/1 | 3/4/8/5/0 | 10 | 2822/1061 |

</details>

<details><summary><code>cumans</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 12 | 864/144 |
| `Cuman Horse Militia` | `cavalry/missile` | 32/1 | 2/4/1/2/3 | 8 | 450/450 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/1/0 | 3 | 650/244 |
| `EE Peasants` | `infantry/light` | 60/1 | 2/2/1/1/0 | 4 | 434/163 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 2/2/1/1/3 | 3 | 335/335 |
| `Dismounted Khagan Druzhina` | `infantry/spearmen` | 40/1 | 5/4/9/6/5 | 14 | 574/1147 |
| `Kasogi` | `infantry/light` | 60/1 | 3/1/0/3/4 | 4 | 258/258 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Behk Druzhina` | `cavalry/missile` | 32/1 | 4/5/5/4/3 | 9 | 709/709 |
| `Kasogi Senior Militia` | `infantry/spearmen` | 60/1 | 2/2/3/3/4 | 4 | 380/380 |
| `Cuman Bodyguard` | `cavalry/heavy` | 10/1 | 6/9/11/6/3 | 13 | 250/499 |
| `Khagan Druzhina` | `cavalry/heavy` | 24/1 | 6/8/10/3/3 | 11 | 558/1115 |
| `Dismounted Cuman Militia` | `infantry/missile` | 56/1 | 3/1/0/4/3 | 9 | 454/454 |
| `Dismounted Bekh Druzhina` | `infantry/missile` | 56/1 | 6/3/4/7/3 | 10 | 857/857 |

</details>

<details><summary><code>denmark</code>（54 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 14 | 1368/252 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 12 | 408/108 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Obudshaer` | `infantry/heavy` | 64/1 | 8/6/13/8/0 | 12 | 4070/1610 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Gotland Footmen` | `infantry/heavy` | 40/1 | 7/5/6/8/5 | 14 | 541/1082 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |
| `Landevearnmenn` | `infantry/spearmen` | 60/1 | 2/3/2/4/3 | 5 | 403/403 |
| `Skjoldborgsmenn` | `infantry/spearmen` | 60/1 | 3/4/2/5/4 | 8 | 1378/518 |
| `Norse Axemen` | `infantry/heavy` | 40/1 | 7/6/8/8/2 | 14 | 533/1066 |
| `Norse Swordsmen` | `infantry/heavy` | 48/1 | 10/4/6/6/5 | 7 | 2112/643 |
| `Swordstaff Militia` | `infantry/heavy` | 80/1 | 4/4/12/3/0 | 4 | 964/964 |

</details>

<details><summary><code>eastern_european</code>（3 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 5800/1020 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |

</details>

<details><summary><code>egypt</code>（37 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 3640/780 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Fari Horse Archers` | `cavalry/missile` | 24/1 | 4/5/8/3/4 | 11 | 470/940 |
| `Fari Lancers` | `cavalry/heavy` | 24/1 | 5/8/9/4/4 | 11 | 453/906 |
| `Dismounted Fari Archers` | `infantry/missile` | 40/1 | 5/2/7/6/4 | 13 | 522/1044 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 4/7/1/2/3 | 4 | 642/642 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/12/3/5 | 9 | 2254/847 |
| `Dismounted Mamluk Archers` | `infantry/missile` | 48/1 | 6/2/11/6/5 | 11 | 2005/754 |
| `Mamluks` | `cavalry/heavy` | 28/1 | 7/11/12/4/5 | 10 | 2843/1015 |
| `ME Bodyguard` | `cavalry/heavy` | 13/1 | 5/9/11/7/4 | 11 | 1405/498 |
| `ME Late Bodyguard` | `cavalry/heavy` | 10/1 | 7/11/13/9/4 | 14 | 279/558 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Ottoman Infantry` | `infantry/missile` | 52/1 | 6/1/7/8/3 | 12 | 2266/852 |
| `Naffatun` | `infantry/skirmish` | 26/1 | 15/3/7/6/0 | 11 | 1236/465 |
| `Shurtah Militia` | `infantry/spearmen` | 60/1 | 1/2/0/1/3 | 3 | 287/287 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 60/1 | 3/3/5/3/5 | 7 | 1417/533 |
| `Ahdath Militia` | `infantry/spearmen` | 60/1 | 2/2/1/2/3 | 4 | 364/364 |
| `ME Crossbowmen` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 1387/520 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/4/6/0 | 6 | 440/440 |
| `Tabardariyya` | `infantry/heavy` | 52/1 | 10/5/10/10/0 | 12 | 3182/1142 |
| `Dismounted Fari Lancers` | `infantry/spearmen` | 40/1 | 4/4/6/7/5 | 9 | 414/828 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `ME Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/3/10/3/7 | 9 | 1689/869 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Heavy Archers` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 8 | 2055/772 |
| `ME Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 5/7/6/4/5 | 10 | 2654/998 |
| `Abtal Cavalry` | `cavalry/heavy` | 32/1 | 5/8/10/3/5 | 9 | 2802/1054 |
| `Amirs Guard` | `cavalry/heavy` | 26/1 | 6/9/11/6/4 | 10 | 2810/1124 |
| `Jaridah Cavalry` | `cavalry/light` | 32/1 | 7/6/7/4/3 | 9 | 1932/726 |
| `Tawashi Light Cavalry` | `cavalry/light` | 32/1 | 6/8/6/3/3 | 10 | 1600/600 |
| `Khassaki` | `cavalry/heavy` | 32/1 | 7/11/13/6/5 | 11 | 3245/1220 |
| `Dismounted Ghulams` | `infantry/heavy` | 52/1 | 4/4/4/8/5 | 12 | 2450/807 |
| `Al Haqa Infantry` | `infantry/heavy` | 60/1 | 6/3/2/2/4 | 4 | 380/380 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |

</details>

<details><summary><code>england</code>（53 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `English Knights` | `cavalry/heavy` | 24/1 | 7/12/16/3/3 | 11 | 637/1273 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 5/10/11/4/5 | 12 | 575/1150 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Yeoman Archers` | `infantry/missile` | 48/1 | 7/1/4/4/1 | 6 | 1698/638 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Dismounted Longbowmen` | `infantry/missile` | 48/1 | 8/3/8/8/1 | 8 | 2336/878 |
| `Fyrd Spearmen` | `infantry/spearmen` | 80/1 | 2/2/1/2/3 | 4 | 369/369 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `Heavy Billmen` | `infantry/heavy` | 48/1 | 6/5/9/6/0 | 7 | 2031/721 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Militia Serjeants` | `infantry/heavy` | 60/1 | 5/4/6/5/0 | 7 | 1411/530 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted English Knights` | `infantry/heavy` | 40/1 | 8/7/14/8/0 | 14 | 669/1337 |
| `Dismounted Norman Knights` | `infantry/heavy` | 40/1 | 9/5/9/8/5 | 14 | 620/1240 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Mortar` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Light Men at Arms` | `infantry/heavy` | 48/1 | 5/3/5/5/3 | 8 | 1762/662 |
| `Norman Cavalry` | `cavalry/heavy` | 24/1 | 5/9/8/4/4 | 12 | 525/1050 |
| `Dismounted Norman Cavalry` | `infantry/heavy` | 40/1 | 7/5/7/8/4 | 14 | 561/1121 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Archer Militia` | `infantry/missile` | 48/1 | 3/1/1/2/0 | 3 | 345/345 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>france</code>（60 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `French Chivalric Knights` | `cavalry/heavy` | 24/1 | 8/12/16/5/5 | 14 | 1586/1586 |
| `Noble Knights` | `cavalry/heavy` | 24/1 | 8/12/17/4/5 | 12 | 673/1346 |
| `Lancers` | `cavalry/heavy` | 24/1 | 7/14/27/4/0 | 12 | 808/1615 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 5/10/11/4/5 | 12 | 575/1150 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Aventurier` | `infantry/skirmish` | 48/1 | 12/3/11/6/0 | 7 | 2581/874 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Dismounted French Archers` | `infantry/missile` | 48/1 | 6/2/7/4/0 | 6 | 1693/636 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Voulgier` | `infantry/heavy` | 60/1 | 6/5/6/7/0 | 7 | 1933/726 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Partisan Militia` | `infantry/heavy` | 60/1 | 5/4/5/4/0 | 5 | 588/588 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Noble Knights` | `infantry/heavy` | 40/1 | 8/7/14/8/0 | 14 | 669/1337 |
| `Dismounted Norman Knights` | `infantry/heavy` | 40/1 | 9/5/9/8/5 | 14 | 620/1240 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Light Men at Arms` | `infantry/heavy` | 48/1 | 5/3/5/5/3 | 8 | 1762/662 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Scots Guard` | `infantry/missile` | 48/1 | 7/3/13/5/0 | 6 | 2657/999 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>georgia</code>（27 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/3/0 | 3 | 661/248 |
| `georgian light spearmen` | `infantry/spearmen` | 60/1 | 2/2/5/3/4 | 5 | 573/573 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `georgian dismounted heavy horse archers` | `infantry/missile` | 48/1 | 5/2/9/8/3 | 14 | 2634/990 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `georgian mandaturi` | `infantry/light` | 60/1 | 6/12/5/8/3 | 7 | 2179/819 |
| `georgian medium spearmen` | `infantry/spearmen` | 50/1 | 3/3/6/5/5 | 6 | 1442/542 |
| `georgian heavy lancers` | `cavalry/heavy` | 24/1 | 5/9/10/5/4 | 12 | 2074/780 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `georgian light archer` | `infantry/missile` | 48/1 | 3/1/0/4/0 | 6 | 390/390 |
| `georgian dismounted heavy lancers` | `infantry/heavy` | 48/1 | 8/8/9/10/4 | 14 | 2916/1096 |
| `georgian heavy archer` | `infantry/missile` | 48/1 | 4/1/6/4/4 | 6 | 611/611 |
| `aor trans nobles` | `cavalry/heavy` | 24/1 | 4/1/7/3/3 | 11 | 2336/876 |
| `georgian light horse archers` | `cavalry/missile` | 32/1 | 3/1/1/4/0 | 4 | 1106/416 |
| `georgian medium lancers` | `cavalry/heavy` | 30/1 | 5/8/7/3/4 | 7 | 1866/702 |
| `bodyguard georgia` | `cavalry/missile` | 10/1 | 5/3/14/5/4 | 12 | 213/425 |
| `georgian heavy horse archers` | `cavalry/missile` | 28/1 | 5/1/10/6/3 | 12 | 2314/870 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `georgian medium swordsmen` | `infantry/light` | 48/1 | 6/3/8/6/4 | 8 | 2004/754 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `georgian medium swordsmen cavalry` | `cavalry/heavy` | 24/1 | 6/12/12/4/4 | 12 | 585/1170 |
| `Gasmuli` | `infantry/skirmish` | 48/1 | 10/2/9/4/0 | 8 | 2213/830 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |

</details>

<details><summary><code>greek</code>（7 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 5800/1020 |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 14 | 732/234 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 14 | 1464/252 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |

</details>

<details><summary><code>hre</code>（61 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Imperial Knights` | `cavalry/heavy` | 24/1 | 7/12/17/4/4 | 12 | 673/1346 |
| `Gothic Knights` | `cavalry/heavy` | 24/1 | 7/14/23/4/0 | 12 | 752/1504 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Italian MAA` | `cavalry/heavy` | 28/1 | 6/12/12/3/4 | 5 | 2613/982 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 5/10/11/4/5 | 12 | 575/1150 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Early Reiters` | `cavalry/skirmish` | 32/1 | 9/4/25/4/0 | 10 | 2870/1079 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `Zweihander` | `infantry/heavy` | 48/1 | 10/7/10/8/0 | 8 | 2488/860 |
| `Forlorn Hope` | `infantry/heavy` | 48/1 | 9/5/11/4/0 | 6 | 2304/778 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 40/1 | 6/4/14/8/5 | 14 | 705/1409 |
| `Dismounted Gothic Knights` | `infantry/heavy` | 40/1 | 12/7/20/8/0 | 14 | 826/1651 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 8/3/13/6/4 | 7 | 2677/957 |
| `Dismounted Norman Knights` | `infantry/heavy` | 40/1 | 9/5/9/8/5 | 14 | 620/1240 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Hussites` | `infantry/skirmish` | 48/1 | 11/3/5/8/0 | 16 | 792/792 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Burgher Pikemen` | `infantry/spearmen` | 80/1 | 1/2/2/0/0 | 5 | 531/531 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>hungary</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `E Chivalric Knights` | `cavalry/heavy` | 24/1 | 6/12/22/4/5 | 12 | 1558/1558 |
| `Royal Banderium` | `cavalry/heavy` | 24/1 | 7/14/23/5/5 | 12 | 764/1528 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Hussars` | `cavalry/light` | 28/1 | 5/11/3/5/3 | 6 | 1728/627 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Hungarian Nobles` | `cavalry/missile` | 24/1 | 4/5/8/5/3 | 13 | 434/867 |
| `Cuman Horse Militia` | `cavalry/missile` | 32/1 | 2/4/1/2/3 | 8 | 450/450 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/3/0 | 3 | 661/248 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Pavise Crossbow Militia` | `infantry/skirmish` | 52/1 | 7/1/5/1/7 | 3 | 569/569 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `EE Peasants` | `infantry/light` | 60/1 | 2/2/1/1/0 | 4 | 434/163 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 2/2/1/1/3 | 3 | 335/335 |
| `Pavise Spearmen` | `infantry/spearmen` | 60/1 | 4/3/3/5/8 | 6 | 1783/670 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 40/1 | 9/2/20/8/5 | 14 | 828/1656 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Hussites` | `infantry/skirmish` | 48/1 | 11/3/5/8/0 | 16 | 792/792 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>jerusalem</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 13 | 456/132 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Noble Knights` | `cavalry/heavy` | 24/1 | 8/12/17/4/5 | 12 | 673/1346 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 5/10/11/4/5 | 12 | 575/1150 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Dismounted French Archers` | `infantry/missile` | 48/1 | 6/2/7/4/0 | 6 | 1693/636 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Voulgier` | `infantry/heavy` | 60/1 | 6/5/6/7/0 | 7 | 1933/726 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Partisan Militia` | `infantry/heavy` | 60/1 | 5/4/5/4/0 | 5 | 588/588 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `georgian light archer` | `infantry/missile` | 48/1 | 3/1/0/4/0 | 6 | 390/390 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Noble Knights` | `infantry/heavy` | 40/1 | 8/7/14/8/0 | 14 | 669/1337 |
| `Dismounted Norman Knights` | `infantry/heavy` | 40/1 | 9/5/9/8/5 | 14 | 620/1240 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Mortar` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Templar Guard` | `infantry/heavy` | 40/1 | 10/7/20/7/0 | 15 | 927/927 |
| `Templar Squires` | `infantry/heavy` | 48/1 | 4/4/5/7/4 | 12 | 1556/585 |
| `Noble Spearmen` | `infantry/spearmen` | 48/1 | 5/4/10/7/4 | 12 | 1770/666 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Light Men at Arms` | `infantry/heavy` | 48/1 | 5/3/5/5/3 | 8 | 1762/662 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Knights of Jerusalem` | `cavalry/heavy` | 24/1 | 5/11/7/4/5 | 12 | 563/1126 |
| `Templar Confrere Knights` | `cavalry/heavy` | 24/1 | 4/10/6/2/6 | 5 | 1887/652 |
| `Constable of Jerusalem` | `cavalry/heavy` | 20/1 | 7/12/12/5/3 | 12 | 505/1010 |
| `Dismounted Knights Of Jerusalem` | `infantry/spearmen` | 40/1 | 4/4/6/8/5 | 14 | 513/1025 |
| `Dismounted Knights of Antioch` | `infantry/heavy` | 40/1 | 7/5/9/5/0 | 14 | 303/606 |
| `Templar Sergeant` | `infantry/spearmen` | 48/1 | 7/4/5/4/6 | 6 | 1607/604 |
| `Templar Crossbowmen` | `infantry/skirmish` | 48/1 | 10/1/5/3/0 | 7 | 633/633 |
| `Knights of Antioch` | `cavalry/heavy` | 24/1 | 6/11/10/4/4 | 13 | 331/662 |
| `Edessan Guard` | `infantry/heavy` | 48/1 | 8/6/9/8/0 | 8 | 1742/655 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 40/1 | 9/5/8/9/8 | 16 | 456/913 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |

</details>

<details><summary><code>kievan_rus</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 12 | 864/144 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Druzhina` | `cavalry/heavy` | 24/1 | 7/8/8/4/5 | 12 | 529/1058 |
| `Senior Mounted Militia` | `cavalry/heavy` | 32/1 | 4/9/6/3/5 | 4 | 540/540 |
| `EE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/13/6/4 | 13 | 258/516 |
| `EE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/12/15/9/3 | 14 | 284/568 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/1/0 | 3 | 650/244 |
| `EE Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/0 | 4 | 413/413 |
| `Cossack Musketeers` | `infantry/skirmish` | 64/1 | 16/3/0/6/0 | 11 | 2146/780 |
| `EE Peasants` | `infantry/light` | 60/1 | 2/2/1/1/0 | 4 | 434/163 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 2/2/1/1/3 | 3 | 335/335 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Berdiche Axemen` | `infantry/heavy` | 48/1 | 7/5/7/8/0 | 8 | 1986/689 |
| `Rus Senior Militia` | `infantry/spearmen` | 60/1 | 3/2/3/2/5 | 4 | 565/565 |
| `Dismounted Druzhina` | `infantry/heavy` | 40/1 | 7/3/7/8/5 | 14 | 535/1069 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Smolensk Infantry` | `infantry/spearmen` | 60/1 | 3/3/4/4/4 | 8 | 1603/601 |
| `Luchniki` | `infantry/missile` | 48/1 | 5/1/8/6/3 | 6 | 1934/727 |
| `Mounted Luchniki` | `cavalry/missile` | 32/1 | 4/5/9/5/3 | 5 | 1587/597 |
| `Scandinavian Guard` | `infantry/heavy` | 48/1 | 8/5/10/7/0 | 7 | 2246/810 |
| `Berdiche Militia` | `infantry/light` | 48/1 | 5/5/4/4/0 | 6 | 1098/411 |
| `Junior Militia` | `infantry/light` | 60/1 | 3/1/0/2/3 | 4 | 468/468 |
| `Kievan Palace Guard` | `infantry/spearmen` | 48/1 | 4/4/11/7/3 | 11 | 1846/694 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Boyars` | `cavalry/heavy` | 24/1 | 6/10/12/3/4 | 11 | 596/1192 |
| `Heavy Boyars` | `cavalry/heavy` | 24/1 | 7/12/15/3/5 | 11 | 647/1294 |
| `Polotsk Boyar Druzhina` | `cavalry/skirmish` | 24/1 | 12/6/11/4/5 | 6 | 2219/801 |
| `Dismounted Boyars` | `infantry/heavy` | 40/1 | 8/4/10/6/4 | 13 | 575/1150 |
| `Dismounted Junior Druzhina` | `infantry/missile` | 48/1 | 5/3/6/6/3 | 7 | 1620/609 |
| `Junior Druzhina` | `cavalry/missile` | 32/1 | 4/6/7/3/3 | 5 | 2250/750 |

</details>

<details><summary><code>lithuania</code>（27 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Lith Bodyguard` | `cavalry/heavy` | 10/1 | 5/8/9/6/4 | 13 | 232/463 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 2/6/0/4/3 | 7 | 387/387 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/1/0 | 3 | 650/244 |
| `EE Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/0 | 4 | 413/413 |
| `EE Peasants` | `infantry/light` | 60/1 | 2/2/1/1/0 | 4 | 434/163 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 2/2/1/1/3 | 3 | 335/335 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `Followers of Perkunas` | `infantry/light` | 40/1 | 6/4/1/3/0 | 13 | 506/506 |
| `Giltines Chosen` | `infantry/heavy` | 40/1 | 9/7/7/7/0 | 15 | 658/658 |
| `Lithuanian Noble Sons` | `infantry/heavy` | 40/1 | 10/3/7/5/5 | 12 | 492/983 |
| `Ducal Axe` | `infantry/heavy` | 48/1 | 8/5/7/5/0 | 6 | 1620/609 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 48/1 | 11/2/0/5/0 | 6 | 856/294 |
| `Noble Sons Cavalry` | `cavalry/heavy` | 24/1 | 10/4/8/2/4 | 11 | 465/929 |
| `Dievas Guard` | `cavalry/heavy` | 24/1 | 6/8/12/3/5 | 13 | 727/727 |
| `Noble Cavalry` | `cavalry/heavy` | 24/1 | 6/8/9/4/5 | 12 | 554/1108 |
| `Ducal Cavalry` | `cavalry/light` | 24/1 | 5/8/5/2/4 | 5 | 1068/402 |
| `Lithuanian Noble Infantry` | `infantry/heavy` | 40/1 | 9/4/8/8/5 | 14 | 544/1087 |
| `L Cavalry Militia` | `cavalry/skirmish` | 32/1 | 10/6/2/1/0 | 7 | 377/377 |
| `Baltic Spearmen` | `infantry/spearmen` | 80/1 | 2/2/1/3/4 | 8 | 436/436 |
| `Ducal Spearmen` | `infantry/spearmen` | 56/1 | 3/3/4/4/4 | 9 | 457/457 |
| `L Regular Infantry` | `infantry/heavy` | 40/1 | 6/4/12/7/5 | 13 | 616/1231 |
| `Late Lithuanian Spearman` | `infantry/spearmen` | 48/1 | 5/3/8/6/7 | 7 | 2396/797 |
| `L Regular Cavalry` | `cavalry/heavy` | 24/1 | 7/11/13/4/5 | 12 | 609/1217 |

</details>

<details><summary><code>middle_eastern</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dhow` | `ship/light` | 18/1 | 5/0/0/6/0 | 13 | 346/108 |

</details>

<details><summary><code>mongols</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Kashtim Thralls` | `infantry/light` | 56/1 | 3/2/0/3/2 | 8 | 279/279 |
| `Hoshiga Horse Archers` | `cavalry/missile` | 32/1 | 3/5/0/2/3 | 8 | 437/437 |
| `Hoschuchi Lancers` | `cavalry/light` | 28/1 | 5/10/9/3/3 | 8 | 806/806 |
| `Khorchi Horse Archers` | `cavalry/missile` | 32/1 | 5/5/11/4/4 | 6 | 2296/815 |
| `Turhagut Lancers` | `cavalry/heavy` | 26/1 | 6/9/13/4/4 | 10 | 2781/1013 |
| `Lubchiten Horse Archers` | `cavalry/missile` | 28/1 | 4/5/2/3/3 | 8 | 604/604 |
| `Khabutu Archers` | `infantry/missile` | 48/1 | 6/2/0/4/3 | 9 | 433/433 |
| `Disamounted Turhagut` | `infantry/heavy` | 52/1 | 5/3/10/8/4 | 12 | 3133/1126 |
| `Sibiryaki Junior Militia` | `infantry/missile` | 48/1 | 4/2/1/2/0 | 4 | 246/246 |
| `Keshikten Bodyguard` | `cavalry/heavy` | 10/1 | 6/7/14/7/3 | 13 | 270/540 |
| `Merguen Archers` | `infantry/missile` | 48/1 | 7/2/8/6/3 | 10 | 840/840 |
| `Dismounted Khorchi Archers` | `infantry/missile` | 48/1 | 7/2/10/7/4 | 7 | 2570/966 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `AS Rocket Launcher` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Nukeri Horse Archers` | `cavalry/missile` | 32/1 | 5/5/9/3/3 | 8 | 809/809 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 60/1 | 3/3/4/3/0 | 4 | 366/366 |

</details>

<details><summary><code>moors</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 3640/780 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Fari Horse Archers` | `cavalry/missile` | 24/1 | 4/5/8/3/4 | 11 | 470/940 |
| `Fari Lancers` | `cavalry/heavy` | 24/1 | 5/8/9/4/4 | 11 | 453/906 |
| `Dismounted Fari Archers` | `infantry/missile` | 40/1 | 5/2/7/6/4 | 13 | 522/1044 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 4/7/1/2/3 | 4 | 642/642 |
| `Granadine Lancers` | `cavalry/heavy` | 32/1 | 5/13/8/4/4 | 6 | 2329/875 |
| `Christian Guard` | `cavalry/heavy` | 24/1 | 5/11/7/4/7 | 8 | 2500/950 |
| `Black Guard` | `cavalry/heavy` | 26/1 | 6/11/8/6/4 | 11 | 2621/906 |
| `Camel Gunners` | `cavalry/skirmish` | 28/1 | 16/4/0/1/0 | 7 | 509/509 |
| `ME Bodyguard` | `cavalry/heavy` | 13/1 | 5/9/11/7/4 | 11 | 1405/498 |
| `ME Late Bodyguard` | `cavalry/heavy` | 10/1 | 7/11/13/9/4 | 14 | 279/558 |
| `ME Hand Gunners` | `infantry/skirmish` | 52/1 | 11/3/7/4/0 | 10 | 2696/855 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 60/1 | 3/3/5/3/5 | 7 | 1417/533 |
| `Ahdath Militia` | `infantry/spearmen` | 60/1 | 2/2/1/2/3 | 4 | 364/364 |
| `ME Crossbowmen` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 1387/520 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/4/6/0 | 6 | 440/440 |
| `Urban Militia` | `infantry/heavy` | 60/1 | 3/2/5/6/5 | 6 | 730/730 |
| `Dismounted Christian Guard` | `infantry/heavy` | 48/1 | 8/4/5/8/7 | 10 | 2300/795 |
| `Dismounted Fari Lancers` | `infantry/spearmen` | 40/1 | 4/4/6/7/5 | 9 | 414/828 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `ME Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/3/10/3/7 | 9 | 1689/869 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Heavy Archers` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 8 | 2055/772 |
| `ME Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Tawashi Light Cavalry` | `cavalry/light` | 32/1 | 6/8/6/3/3 | 10 | 1600/600 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |

</details>

<details><summary><code>northern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 5800/1020 |

</details>

<details><summary><code>norway</code>（56 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 14 | 1368/252 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 12 | 408/108 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Royal Hirdsmen` | `infantry/heavy` | 60/1 | 7/6/6/8/5 | 14 | 404/808 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Mortar` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Gotland Footmen` | `infantry/heavy` | 40/1 | 7/5/6/8/5 | 14 | 541/1082 |
| `Svenner` | `cavalry/light` | 24/1 | 5/8/2/2/0 | 5 | 1269/476 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |
| `Atgeirmenn` | `infantry/heavy` | 48/1 | 8/4/6/5/0 | 6 | 1743/557 |
| `Landevearnmenn` | `infantry/spearmen` | 60/1 | 2/3/2/4/3 | 5 | 403/403 |
| `Geitir` | `infantry/skirmish` | 40/1 | 9/2/5/4/4 | 12 | 420/839 |
| `Skjoldborgsmenn` | `infantry/spearmen` | 60/1 | 3/4/2/5/4 | 8 | 1378/518 |
| `Norse Axemen` | `infantry/heavy` | 40/1 | 7/6/8/8/2 | 14 | 533/1066 |
| `Norse Swordsmen` | `infantry/heavy` | 48/1 | 10/4/6/6/5 | 7 | 2112/643 |
| `Swordstaff Militia` | `infantry/heavy` | 80/1 | 4/4/12/3/0 | 4 | 964/964 |

</details>

<details><summary><code>papal_states</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 5800/1020 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 13 | 456/132 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Italian MAA` | `cavalry/heavy` | 28/1 | 6/12/12/3/4 | 5 | 2613/982 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 5/10/11/4/5 | 12 | 575/1150 |
| `Broken Lances` | `cavalry/heavy` | 24/1 | 8/14/15/4/0 | 8 | 605/974 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/8/8/1/4 | 3 | 771/771 |
| `SE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/10/5/7 | 12 | 239/478 |
| `SE Late Bodyguard` | `cavalry/heavy` | 10/1 | 9/13/22/9/2 | 14 | 328/655 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Pavise Crossbow Militia` | `infantry/skirmish` | 52/1 | 7/1/5/1/7 | 3 | 569/569 |
| `Genoese Crossbowmen` | `infantry/skirmish` | 48/1 | 9/2/5/3/7 | 7 | 2248/843 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Papal Guard` | `infantry/spearmen` | 48/1 | 5/4/6/7/6 | 15 | 591/591 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 8/3/13/6/4 | 7 | 2677/957 |
| `Swiss Guard` | `infantry/heavy` | 64/1 | 8/6/13/10/0 | 12 | 4429/1687 |
| `Dismounted Norman Knights` | `infantry/heavy` | 40/1 | 9/5/9/8/5 | 14 | 620/1240 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 7/4/15/7/3 | 9 | 3245/1217 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Mortar` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>pisa</code>（60 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 5800/1020 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 13 | 456/132 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Italian MAA` | `cavalry/heavy` | 28/1 | 6/12/12/3/4 | 5 | 2613/982 |
| `Broken Lances` | `cavalry/heavy` | 24/1 | 8/14/15/4/0 | 8 | 605/974 |
| `Famiglia Ducale` | `cavalry/heavy` | 24/1 | 7/14/23/3/0 | 11 | 1478/1478 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/8/8/1/4 | 3 | 771/771 |
| `SE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/10/5/7 | 12 | 239/478 |
| `SE Late Bodyguard` | `cavalry/heavy` | 10/1 | 9/13/22/9/2 | 14 | 328/655 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Aventurier` | `infantry/skirmish` | 48/1 | 12/3/11/6/0 | 7 | 2581/874 |
| `Genoese Crossbowmen` | `infantry/skirmish` | 48/1 | 9/2/5/3/7 | 7 | 2248/843 |
| `Genoese Crossbow Militia` | `infantry/skirmish` | 52/1 | 8/1/5/2/7 | 7 | 734/734 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `Voulgier` | `infantry/heavy` | 60/1 | 6/5/6/7/0 | 7 | 1933/726 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 8/3/13/6/4 | 7 | 2677/957 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 7/4/15/7/3 | 9 | 3245/1217 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Monster Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1498/266 |
| `Carroccio Standard V` | `siege/light` | 32/1 | 5/4/5/5/7 | 12 | 1111/444 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>poland</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Polish Nobles` | `cavalry/heavy` | 24/1 | 5/9/8/3/5 | 11 | 522/1044 |
| `Polish Knights` | `cavalry/heavy` | 24/1 | 6/11/10/4/5 | 12 | 541/1081 |
| `Polish Guard` | `cavalry/heavy` | 24/1 | 7/13/23/4/4 | 12 | 750/1499 |
| `Polish Retainers` | `cavalry/heavy` | 24/1 | 4/12/8/3/4 | 11 | 421/842 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Hussars` | `cavalry/light` | 28/1 | 5/11/3/5/3 | 6 | 1728/627 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 2/6/0/4/3 | 7 | 387/387 |
| `Polish Shooters` | `cavalry/skirmish` | 32/1 | 7/5/3/2/0 | 5 | 1215/457 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/1/0 | 3 | 650/244 |
| `EE Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/0 | 4 | 413/413 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `EE Peasants` | `infantry/light` | 60/1 | 2/2/1/1/0 | 4 | 434/163 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 2/2/1/1/3 | 3 | 335/335 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Polish Knights` | `infantry/heavy` | 40/1 | 7/5/7/8/5 | 14 | 516/1031 |
| `Dismounted Polish Nobles` | `infantry/heavy` | 40/1 | 6/4/6/6/5 | 13 | 477/944 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `Hussites` | `infantry/skirmish` | 48/1 | 11/3/5/8/0 | 16 | 792/792 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Smolensk Infantry` | `infantry/spearmen` | 60/1 | 3/3/4/4/4 | 8 | 1603/601 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Heavy Hussars` | `cavalry/heavy` | 32/1 | 7/12/11/5/3 | 10 | 3499/1260 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>portugal</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 10/0/0/15/0 | 14 | 1500/342 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Portuguese Knights` | `cavalry/heavy` | 24/1 | 7/12/16/5/4 | 12 | 664/1327 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `SE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/10/5/7 | 12 | 239/478 |
| `SE Late Bodyguard` | `cavalry/heavy` | 10/1 | 9/13/22/9/2 | 14 | 328/655 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Caballeros Villanos` | `cavalry/skirmish` | 28/1 | 10/6/3/3/3 | 5 | 1319/496 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Javelinmen` | `infantry/skirmish` | 52/1 | 11/2/0/3/2 | 5 | 737/277 |
| `Almughavars` | `infantry/skirmish` | 48/1 | 14/3/2/8/2 | 8 | 1668/627 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 5/2/5/4/3 | 5 | 619/619 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Aventuros` | `infantry/spearmen` | 64/1 | 3/4/5/2/0 | 9 | 2146/850 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Portuguese Knights` | `infantry/heavy` | 40/1 | 9/7/15/7/0 | 13 | 753/1506 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Caballeros Hidalgos` | `cavalry/skirmish` | 24/1 | 13/8/7/5/5 | 12 | 486/972 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>rum</code>（35 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 3640/780 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Fari Horse Archers` | `cavalry/missile` | 24/1 | 4/5/8/3/4 | 11 | 470/940 |
| `Fari Lancers` | `cavalry/heavy` | 24/1 | 5/8/9/4/4 | 11 | 453/906 |
| `Dismounted Fari Archers` | `infantry/missile` | 40/1 | 5/2/7/6/4 | 13 | 522/1044 |
| `Quapukulu` | `cavalry/heavy` | 32/1 | 7/11/15/5/4 | 10 | 3337/1254 |
| `ME Bodyguard` | `cavalry/heavy` | 13/1 | 5/9/11/7/4 | 11 | 1405/498 |
| `ME Late Bodyguard` | `cavalry/heavy` | 10/1 | 7/11/13/9/4 | 14 | 279/558 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Ottoman Infantry` | `infantry/missile` | 52/1 | 6/1/7/8/3 | 12 | 2266/852 |
| `Janissary Archers` | `infantry/missile` | 48/1 | 6/2/5/7/0 | 11 | 2681/1008 |
| `Janissary Musketeers` | `infantry/skirmish` | 52/1 | 18/3/5/8/0 | 12 | 2729/1026 |
| `Naffatun` | `infantry/skirmish` | 26/1 | 15/3/7/6/0 | 11 | 1236/465 |
| `ME Hand Gunners` | `infantry/skirmish` | 52/1 | 11/3/7/4/0 | 10 | 2696/855 |
| `Janissary Heavy Inf` | `infantry/heavy` | 52/1 | 9/6/5/9/0 | 12 | 2571/848 |
| `Ahdath Militia` | `infantry/spearmen` | 60/1 | 2/2/1/2/3 | 4 | 364/364 |
| `ME Crossbowmen` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 1387/520 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/4/6/0 | 6 | 440/440 |
| `Dismounted Fari Lancers` | `infantry/spearmen` | 40/1 | 4/4/6/7/5 | 9 | 414/828 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `Janissary Arquebusiers` | `infantry/skirmish` | 52/1 | 12/4/5/8/0 | 12 | 2711/1019 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `ME Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/3/10/3/7 | 9 | 1689/869 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Heavy Archers` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 8 | 2055/772 |
| `ME Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Monster Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1373/241 |
| `Turkish Ghulams` | `cavalry/heavy` | 24/1 | 6/9/12/4/5 | 10 | 3404/1222 |
| `iqta'dar` | `cavalry/missile` | 24/1 | 4/5/5/4/4 | 8 | 1704/639 |
| `Turkish Crossbowmen` | `infantry/skirmish` | 52/1 | 10/1/3/4/0 | 9 | 1527/574 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 5/7/6/4/5 | 10 | 2654/998 |
| `Tawashi Light Cavalry` | `cavalry/light` | 32/1 | 6/8/6/3/3 | 10 | 1600/600 |
| `Dismounted Ghulams` | `infantry/heavy` | 52/1 | 4/4/4/8/5 | 12 | 2450/807 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |

</details>

<details><summary><code>russia</code>（35 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 12 | 864/144 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Druzhina` | `cavalry/heavy` | 24/1 | 7/8/8/4/5 | 12 | 529/1058 |
| `Senior Mounted Militia` | `cavalry/heavy` | 32/1 | 4/9/6/3/5 | 4 | 540/540 |
| `EE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/13/6/4 | 13 | 258/516 |
| `EE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/12/15/9/3 | 14 | 284/568 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/1/0 | 3 | 650/244 |
| `EE Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/0 | 4 | 413/413 |
| `Cossack Musketeers` | `infantry/skirmish` | 64/1 | 16/3/0/6/0 | 11 | 2146/780 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `EE Peasants` | `infantry/light` | 60/1 | 2/2/1/1/0 | 4 | 434/163 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 2/2/1/1/3 | 3 | 335/335 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Berdiche Axemen` | `infantry/heavy` | 48/1 | 7/5/7/8/0 | 8 | 1986/689 |
| `Rus Senior Militia` | `infantry/spearmen` | 60/1 | 3/2/3/2/5 | 4 | 565/565 |
| `Dismounted Druzhina` | `infantry/heavy` | 40/1 | 7/3/7/8/5 | 14 | 535/1069 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Smolensk Infantry` | `infantry/spearmen` | 60/1 | 3/3/4/4/4 | 8 | 1603/601 |
| `Luchniki` | `infantry/missile` | 48/1 | 5/1/8/6/3 | 6 | 1934/727 |
| `Mounted Luchniki` | `cavalry/missile` | 32/1 | 4/5/9/5/3 | 5 | 1587/597 |
| `Berdiche Militia` | `infantry/light` | 48/1 | 5/5/4/4/0 | 6 | 1098/411 |
| `Junior Militia` | `infantry/light` | 60/1 | 3/1/0/2/3 | 4 | 468/468 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Boyars` | `cavalry/heavy` | 24/1 | 6/10/12/3/4 | 11 | 596/1192 |
| `Heavy Boyars` | `cavalry/heavy` | 24/1 | 7/12/15/3/5 | 11 | 647/1294 |
| `Polotsk Boyar Druzhina` | `cavalry/skirmish` | 24/1 | 12/6/11/4/5 | 6 | 2219/801 |
| `Novgorod Home Guard` | `infantry/spearmen` | 40/1 | 5/2/11/6/4 | 13 | 487/973 |
| `Dismounted Boyars` | `infantry/heavy` | 40/1 | 8/4/10/6/4 | 13 | 575/1150 |
| `Dismounted Junior Druzhina` | `infantry/missile` | 48/1 | 5/3/6/6/3 | 7 | 1620/609 |
| `Junior Druzhina` | `cavalry/missile` | 32/1 | 4/6/7/3/3 | 5 | 2250/750 |

</details>

<details><summary><code>scotland</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `NE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/14/22/9/2 | 14 | 326/652 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Mortar` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Mounted Calivermen` | `cavalry/skirmish` | 24/1 | 12/5/5/2/0 | 5 | 1922/614 |
| `Calivermen` | `infantry/skirmish` | 64/1 | 12/2/5/5/0 | 10 | 3113/1037 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Scots Guard` | `infantry/missile` | 48/1 | 7/3/13/5/0 | 6 | 2657/999 |
| `Archer Militia` | `infantry/missile` | 48/1 | 3/1/1/2/0 | 3 | 345/345 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |
| `Thanes` | `infantry/heavy` | 40/1 | 8/6/10/9/0 | 14 | 585/1169 |
| `Highland Nobles` | `infantry/heavy` | 48/1 | 6/6/8/8/0 | 8 | 367/734 |
| `Scots Spearmen` | `infantry/spearmen` | 48/1 | 2/3/3/4/0 | 6 | 870/327 |
| `Scots Pikemen` | `infantry/spearmen` | 48/1 | 3/3/7/5/0 | 6 | 1158/435 |
| `Scots Longbow` | `infantry/missile` | 48/1 | 7/3/2/6/0 | 8 | 1291/486 |
| `Scots Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/5/0 | 5 | 341/341 |

</details>

<details><summary><code>serbia</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/8/8/1/4 | 3 | 771/771 |
| `E Chivalric Knights` | `cavalry/heavy` | 24/1 | 6/12/22/4/5 | 12 | 1558/1558 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `EE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/13/6/4 | 13 | 258/516 |
| `EE Late Bodyguard` | `cavalry/heavy` | 10/1 | 8/12/15/9/3 | 14 | 284/568 |
| `Serbian Knights` | `cavalry/heavy` | 24/1 | 7/12/20/4/5 | 12 | 706/1411 |
| `Hussars` | `cavalry/light` | 28/1 | 5/11/3/5/3 | 6 | 1728/627 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/3/0 | 3 | 661/248 |
| `Pavise Crossbow Militia` | `infantry/skirmish` | 52/1 | 7/1/5/1/7 | 3 | 569/569 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pavise Spearmen` | `infantry/spearmen` | 60/1 | 4/3/3/5/8 | 6 | 1783/670 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 40/1 | 9/2/20/8/5 | 14 | 828/1656 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Serpentine` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2228/389 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Dismounted Vlastelcici` | `infantry/heavy` | 40/1 | 6/4/6/7/5 | 13 | 472/943 |
| `Bashtinik Infantry` | `infantry/light` | 40/1 | 4/4/2/6/3 | 12 | 1210/450 |
| `Dismounted Vlastela` | `infantry/missile` | 40/1 | 6/1/9/8/4 | 14 | 604/1207 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Bashtinik Archers` | `infantry/missile` | 40/1 | 4/1/2/3/0 | 11 | 1362/424 |
| `Vlastela` | `cavalry/missile` | 24/1 | 4/1/10/4/4 | 12 | 592/1183 |
| `Vlastelcici` | `cavalry/heavy` | 24/1 | 5/9/7/3/5 | 11 | 503/1006 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Castrophilakae` | `infantry/heavy` | 48/1 | 7/3/9/6/5 | 7 | 2270/764 |
| `Contaratoi` | `infantry/spearmen` | 60/1 | 1/2/2/2/5 | 4 | 362/362 |
| `Pronoiarii` | `cavalry/heavy` | 24/1 | 6/12/13/4/4 | 12 | 616/1231 |
| `Stratiotae` | `cavalry/light` | 24/1 | 4/9/9/3/4 | 9 | 2978/1117 |
| `Toxotae` | `infantry/missile` | 48/1 | 2/1/2/1/1 | 3 | 352/352 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>sicily</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 5800/1020 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 13 | 456/132 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Italian MAA` | `cavalry/heavy` | 28/1 | 6/12/12/3/4 | 5 | 2613/982 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 5/10/11/4/5 | 12 | 575/1150 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/8/8/1/4 | 3 | 771/771 |
| `SE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/10/5/7 | 12 | 239/478 |
| `SE Late Bodyguard` | `cavalry/heavy` | 10/1 | 9/13/22/9/2 | 14 | 328/655 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/3/0 | 3 | 661/248 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Pavise Crossbow Militia` | `infantry/skirmish` | 52/1 | 7/1/5/1/7 | 3 | 569/569 |
| `Genoese Crossbowmen` | `infantry/skirmish` | 48/1 | 9/2/5/3/7 | 7 | 2248/843 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Sword and Buckler Men` | `infantry/light` | 64/1 | 6/4/7/9/3 | 12 | 3712/1281 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 8/3/13/6/4 | 7 | 2677/957 |
| `Dismounted Norman Knights` | `infantry/heavy` | 40/1 | 9/5/9/8/5 | 14 | 620/1240 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 7/4/15/7/3 | 9 | 3245/1217 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Mortar` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Norman Cavalry` | `cavalry/heavy` | 24/1 | 5/9/8/4/4 | 12 | 525/1050 |
| `Dismounted Norman Cavalry` | `infantry/heavy` | 40/1 | 7/5/7/8/4 | 14 | 561/1121 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>slave</code>（127 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 14 | 880/168 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 13 | 456/132 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 432/144 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `English Knights` | `cavalry/heavy` | 24/1 | 7/12/16/3/3 | 11 | 637/1273 |
| `Imperial Knights` | `cavalry/heavy` | 24/1 | 7/12/17/4/4 | 12 | 673/1346 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Italian MAA` | `cavalry/heavy` | 28/1 | 6/12/12/3/4 | 5 | 2613/982 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 5/10/11/4/5 | 12 | 575/1150 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/8/8/1/4 | 3 | 771/771 |
| `Druzhina` | `cavalry/heavy` | 24/1 | 7/8/8/4/5 | 12 | 529/1058 |
| `E Chivalric Knights` | `cavalry/heavy` | 24/1 | 6/12/22/4/5 | 12 | 1558/1558 |
| `Polish Nobles` | `cavalry/heavy` | 24/1 | 5/9/8/3/5 | 11 | 522/1044 |
| `Polish Knights` | `cavalry/heavy` | 24/1 | 6/11/10/4/5 | 12 | 541/1081 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `NE Bodyguard` | `cavalry/heavy` | 10/1 | 6/12/10/5/7 | 12 | 239/478 |
| `EE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/13/6/4 | 13 | 258/516 |
| `Royal Hirdsmen` | `infantry/heavy` | 60/1 | 7/6/6/8/5 | 14 | 404/808 |
| `Serbian Knights` | `cavalry/heavy` | 24/1 | 7/12/20/4/5 | 12 | 706/1411 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Early Reiters` | `cavalry/skirmish` | 32/1 | 9/4/25/4/0 | 10 | 2870/1079 |
| `Caballeros Villanos` | `cavalry/skirmish` | 28/1 | 10/6/3/3/3 | 5 | 1319/496 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 2/6/0/4/3 | 7 | 387/387 |
| `Polish Shooters` | `cavalry/skirmish` | 32/1 | 7/5/3/2/0 | 5 | 1215/457 |
| `Cuman Horse Militia` | `cavalry/missile` | 32/1 | 2/4/1/2/3 | 8 | 450/450 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/3/0 | 3 | 661/248 |
| `Yeoman Archers` | `infantry/missile` | 48/1 | 7/1/4/4/1 | 6 | 1698/638 |
| `georgian light spearmen` | `infantry/spearmen` | 60/1 | 2/2/5/3/4 | 5 | 573/573 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Pavise Crossbow Militia` | `infantry/skirmish` | 52/1 | 7/1/5/1/7 | 3 | 569/569 |
| `Genoese Crossbowmen` | `infantry/skirmish` | 48/1 | 9/2/5/3/7 | 7 | 2248/843 |
| `Genoese Crossbow Militia` | `infantry/skirmish` | 52/1 | 8/1/5/2/7 | 7 | 734/734 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/1/0 | 3 | 650/244 |
| `EE Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/0 | 4 | 413/413 |
| `Javelinmen` | `infantry/skirmish` | 52/1 | 11/2/0/3/2 | 5 | 737/277 |
| `Almughavars` | `infantry/skirmish` | 48/1 | 14/3/2/8/2 | 8 | 1668/627 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 5/2/5/4/3 | 5 | 619/619 |
| `EE Peasants` | `infantry/light` | 60/1 | 2/2/1/1/0 | 4 | 434/163 |
| `georgian medium spearmen` | `infantry/spearmen` | 50/1 | 3/3/6/5/5 | 6 | 1442/542 |
| `Fyrd Spearmen` | `infantry/spearmen` | 80/1 | 2/2/1/2/3 | 4 | 369/369 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 2/2/1/1/3 | 3 | 335/335 |
| `Pavise Spearmen` | `infantry/spearmen` | 60/1 | 4/3/3/5/8 | 6 | 1783/670 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 48/1 | 4/4/8/6/5 | 7 | 2189/735 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Rus Senior Militia` | `infantry/spearmen` | 60/1 | 3/2/3/2/5 | 4 | 565/565 |
| `Dismounted English Knights` | `infantry/heavy` | 40/1 | 8/7/14/8/0 | 14 | 669/1337 |
| `Dismounted Polish Nobles` | `infantry/heavy` | 40/1 | 6/4/6/6/5 | 13 | 477/944 |
| `Dismounted Druzhina` | `infantry/heavy` | 40/1 | 7/3/7/8/5 | 14 | 535/1069 |
| `Fari Horse Archers` | `cavalry/missile` | 24/1 | 4/5/8/3/4 | 11 | 470/940 |
| `Dismounted Fari Archers` | `infantry/missile` | 40/1 | 5/2/7/6/4 | 13 | 522/1044 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 4/7/1/2/3 | 4 | 642/642 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/12/3/5 | 9 | 2254/847 |
| `Dismounted Mamluk Archers` | `infantry/missile` | 48/1 | 6/2/11/6/5 | 11 | 2005/754 |
| `Mamluks` | `cavalry/heavy` | 28/1 | 7/11/12/4/5 | 10 | 2843/1015 |
| `ME Bodyguard` | `cavalry/heavy` | 13/1 | 5/9/11/7/4 | 11 | 1405/498 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Shurtah Militia` | `infantry/spearmen` | 60/1 | 1/2/0/1/3 | 3 | 287/287 |
| `Kashtim Thralls` | `infantry/light` | 56/1 | 3/2/0/3/2 | 8 | 279/279 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 60/1 | 3/3/5/3/5 | 7 | 1417/533 |
| `Ahdath Militia` | `infantry/spearmen` | 60/1 | 2/2/1/2/3 | 4 | 364/364 |
| `ME Crossbowmen` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 1387/520 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/4/6/0 | 6 | 440/440 |
| `Dismounted Fari Lancers` | `infantry/spearmen` | 40/1 | 4/4/6/7/5 | 9 | 414/828 |
| `Lubchiten Horse Archers` | `cavalry/missile` | 28/1 | 4/5/2/3/3 | 8 | 604/604 |
| `Sibiryaki Junior Militia` | `infantry/missile` | 48/1 | 4/2/1/2/0 | 4 | 246/246 |
| `Merguen Archers` | `infantry/missile` | 48/1 | 7/2/8/6/3 | 10 | 840/840 |
| `Kasogi` | `infantry/light` | 60/1 | 3/1/0/3/4 | 4 | 258/258 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `ME Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/3/10/3/7 | 9 | 1689/869 |
| `Hussites` | `infantry/skirmish` | 48/1 | 11/3/5/8/0 | 16 | 792/792 |
| `Dismounted KM` | `infantry/heavy` | 40/1 | 5/3/8/8/5 | 16 | 691/691 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 6/12/12/6/3 | 15 | 739/739 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `georgian medium swordsmen` | `infantry/light` | 48/1 | 6/3/8/6/4 | 8 | 2004/754 |
| `Turkish Ghulams` | `cavalry/heavy` | 24/1 | 6/9/12/4/5 | 10 | 3404/1222 |
| `Norman Cavalry` | `cavalry/heavy` | 24/1 | 5/9/8/4/4 | 12 | 525/1050 |
| `Dismounted Norman Cavalry` | `infantry/heavy` | 40/1 | 7/5/7/8/4 | 14 | 561/1121 |
| `Nukeri Horse Archers` | `cavalry/missile` | 32/1 | 5/5/9/3/3 | 8 | 809/809 |
| `Gotland Footmen` | `infantry/heavy` | 40/1 | 7/5/6/8/5 | 14 | 541/1082 |
| `Dismounted Vlastelcici` | `infantry/heavy` | 40/1 | 6/4/6/7/5 | 13 | 472/943 |
| `Bashtinik Infantry` | `infantry/light` | 40/1 | 4/4/2/6/3 | 12 | 1210/450 |
| `Dismounted Vlastela` | `infantry/missile` | 40/1 | 6/1/9/8/4 | 14 | 604/1207 |
| `Bashtinik Archers` | `infantry/missile` | 40/1 | 4/1/2/3/0 | 11 | 1362/424 |
| `Vlastela` | `cavalry/missile` | 24/1 | 4/1/10/4/4 | 12 | 592/1183 |
| `Vlastelcici` | `cavalry/heavy` | 24/1 | 5/9/7/3/5 | 11 | 503/1006 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 5/7/6/4/5 | 10 | 2654/998 |
| `Abtal Cavalry` | `cavalry/heavy` | 32/1 | 5/8/10/3/5 | 9 | 2802/1054 |
| `Amirs Guard` | `cavalry/heavy` | 26/1 | 6/9/11/6/4 | 10 | 2810/1124 |
| `Jaridah Cavalry` | `cavalry/light` | 32/1 | 7/6/7/4/3 | 9 | 1932/726 |
| `Tawashi Light Cavalry` | `cavalry/light` | 32/1 | 6/8/6/3/3 | 10 | 1600/600 |
| `Dismounted Ghulams` | `infantry/heavy` | 52/1 | 4/4/4/8/5 | 12 | 2450/807 |
| `Dismounted Cuman Militia` | `infantry/missile` | 56/1 | 3/1/0/4/3 | 9 | 454/454 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 60/1 | 3/3/4/3/0 | 4 | 366/366 |
| `Polotsk Boyar Druzhina` | `cavalry/skirmish` | 24/1 | 12/6/11/4/5 | 6 | 2219/801 |
| `Alamanoi` | `infantry/heavy` | 48/1 | 8/4/10/8/5 | 10 | 2730/1024 |
| `Cavalarii` | `cavalry/missile` | 32/1 | 4/5/7/3/2 | 9 | 2091/786 |
| `Contaratoi` | `infantry/spearmen` | 60/1 | 1/2/2/2/5 | 4 | 362/362 |
| `Pronoiarii` | `cavalry/heavy` | 24/1 | 6/12/13/4/4 | 12 | 616/1231 |
| `Scoutatoi` | `infantry/spearmen` | 60/1 | 4/3/7/5/5 | 10 | 2950/1108 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 7/4/7/5/5 | 10 | 3102/1151 |
| `Skythikoi` | `cavalry/missile` | 32/1 | 3/3/3/2/3 | 7 | 1841/647 |
| `Stratiotae` | `cavalry/light` | 24/1 | 4/9/9/3/4 | 9 | 2978/1117 |
| `Toxotae` | `infantry/missile` | 48/1 | 2/1/2/1/1 | 3 | 352/352 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Caballeros Hidalgos` | `cavalry/skirmish` | 24/1 | 13/8/7/5/5 | 12 | 486/972 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Archer Militia` | `infantry/missile` | 48/1 | 3/1/1/2/0 | 3 | 345/345 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Scots Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/5/0 | 5 | 341/341 |
| `Landevearnmenn` | `infantry/spearmen` | 60/1 | 2/3/2/4/3 | 5 | 403/403 |
| `Skjoldborgsmenn` | `infantry/spearmen` | 60/1 | 3/4/2/5/4 | 8 | 1378/518 |
| `Norse Axemen` | `infantry/heavy` | 40/1 | 7/6/8/8/2 | 14 | 533/1066 |
| `Norse Swordsmen` | `infantry/heavy` | 48/1 | 10/4/6/6/5 | 7 | 2112/643 |

</details>

<details><summary><code>southern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |

</details>

<details><summary><code>spain</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 10/0/0/15/0 | 14 | 1500/342 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/6/7/1/4 | 3 | 461/461 |
| `SE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/10/5/7 | 12 | 239/478 |
| `SE Late Bodyguard` | `cavalry/heavy` | 10/1 | 9/13/22/9/2 | 14 | 328/655 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Caballeros Villanos` | `cavalry/skirmish` | 28/1 | 10/6/3/3/3 | 5 | 1319/496 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Aventurier` | `infantry/skirmish` | 48/1 | 12/3/11/6/0 | 7 | 2581/874 |
| `Pavise Crossbowmen` | `infantry/skirmish` | 48/1 | 8/1/5/4/8 | 6 | 2050/555 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Javelinmen` | `infantry/skirmish` | 52/1 | 11/2/0/3/2 | 5 | 737/277 |
| `Almughavars` | `infantry/skirmish` | 48/1 | 14/3/2/8/2 | 8 | 1668/627 |
| `Sword and Buckler Men` | `infantry/light` | 64/1 | 6/4/7/9/3 | 12 | 3712/1281 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 5/2/5/4/3 | 5 | 619/619 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 1/2/1/1/4 | 3 | 334/334 |
| `Axe Militia` | `infantry/light` | 60/1 | 3/2/1/1/3 | 3 | 330/330 |
| `Tercio Pikemen` | `infantry/spearmen` | 80/1 | 3/3/2/2/0 | 9 | 2170/815 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Basilisk` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Arbalest Militia` | `infantry/skirmish` | 52/1 | 10/1/5/3/0 | 4 | 580/580 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Caballeros Hidalgos` | `cavalry/skirmish` | 24/1 | 13/8/7/5/5 | 12 | 486/972 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Armats` | `cavalry/heavy` | 24/1 | 6/12/15/4/3 | 8 | 2608/978 |
| `Dismounted Armats` | `infantry/heavy` | 48/1 | 8/3/13/7/4 | 9 | 3013/1130 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>turks</code>（39 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 3640/780 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Fari Horse Archers` | `cavalry/missile` | 24/1 | 4/5/8/3/4 | 11 | 470/940 |
| `Fari Lancers` | `cavalry/heavy` | 24/1 | 5/8/9/4/4 | 11 | 453/906 |
| `Dismounted Fari Archers` | `infantry/missile` | 40/1 | 5/2/7/6/4 | 13 | 522/1044 |
| `Quapukulu` | `cavalry/heavy` | 32/1 | 7/11/15/5/4 | 10 | 3337/1254 |
| `ME Bodyguard` | `cavalry/heavy` | 13/1 | 5/9/11/7/4 | 11 | 1405/498 |
| `ME Late Bodyguard` | `cavalry/heavy` | 10/1 | 7/11/13/9/4 | 14 | 279/558 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Ottoman Infantry` | `infantry/missile` | 52/1 | 6/1/7/8/3 | 12 | 2266/852 |
| `Naffatun` | `infantry/skirmish` | 26/1 | 15/3/7/6/0 | 11 | 1236/465 |
| `ME Hand Gunners` | `infantry/skirmish` | 52/1 | 11/3/7/4/0 | 10 | 2696/855 |
| `Ahdath Militia` | `infantry/spearmen` | 60/1 | 2/2/1/2/3 | 4 | 364/364 |
| `ME Crossbowmen` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 1387/520 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/4/6/0 | 6 | 440/440 |
| `Dismounted Fari Lancers` | `infantry/spearmen` | 40/1 | 4/4/6/7/5 | 9 | 414/828 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `ME Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/3/10/3/7 | 9 | 1689/869 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Heavy Archers` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 8 | 2055/772 |
| `ME Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Turkish Ghulams` | `cavalry/heavy` | 24/1 | 6/9/12/4/5 | 10 | 3404/1222 |
| `iqta'dar` | `cavalry/missile` | 24/1 | 4/5/5/4/4 | 8 | 1704/639 |
| `Turkish Crossbowmen` | `infantry/skirmish` | 52/1 | 10/1/3/4/0 | 9 | 1527/574 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 5/7/6/4/5 | 10 | 2654/998 |
| `Amirs Guard` | `cavalry/heavy` | 26/1 | 6/9/11/6/4 | 10 | 2810/1124 |
| `Tawashi Light Cavalry` | `cavalry/light` | 32/1 | 6/8/6/3/3 | 10 | 1600/600 |
| `Dismounted Ghulams` | `infantry/heavy` | 52/1 | 4/4/4/8/5 | 12 | 2450/807 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Sibyan al Khass` | `cavalry/missile` | 28/1 | 4/6/10/4/1 | 8 | 2234/838 |
| `Persian Archers` | `infantry/missile` | 48/1 | 6/1/8/4/2 | 8 | 1570/589 |
| `Armored Horsearchers` | `cavalry/missile` | 32/1 | 3/3/9/4/2 | 8 | 1717/644 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 20/1 | 7/6/14/3/4 | 11 | 504/1008 |
| `Persian Spearmen` | `infantry/spearmen` | 48/1 | 3/2/11/5/5 | 8 | 2650/994 |
| `Armored Spearmen` | `infantry/spearmen` | 48/1 | 5/3/11/8/5 | 12 | 3362/1225 |
| `Imperial Guard` | `cavalry/heavy` | 32/1 | 7/6/15/5/4 | 10 | 3214/1208 |
| `Dismounted Imperial Guard` | `infantry/heavy` | 64/1 | 10/5/13/9/0 | 12 | 4429/1662 |

</details>

<details><summary><code>venice</code>（60 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 5800/1020 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 13 | 456/132 |
| `Feudal Knights` | `cavalry/heavy` | 24/1 | 6/11/12/4/5 | 12 | 586/1172 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 7/14/13/4/0 | 10 | 3446/1275 |
| `Italian MAA` | `cavalry/heavy` | 28/1 | 6/12/12/3/4 | 5 | 2613/982 |
| `Broken Lances` | `cavalry/heavy` | 24/1 | 8/14/15/4/0 | 8 | 605/974 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 4/8/8/1/4 | 3 | 771/771 |
| `SE Bodyguard` | `cavalry/heavy` | 10/1 | 6/11/10/5/7 | 12 | 239/478 |
| `SE Late Bodyguard` | `cavalry/heavy` | 10/1 | 9/13/22/9/2 | 14 | 328/655 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/11/8/5/7 | 14 | 794/794 |
| `Mounted Sergeants` | `cavalry/light` | 28/1 | 4/9/4/4/3 | 5 | 1341/504 |
| `Stradiots` | `cavalry/light` | 24/1 | 5/9/5/5/3 | 8 | 1989/746 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 28/1 | 7/6/5/1/0 | 4 | 1358/510 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 664/249 |
| `Aventurier` | `infantry/skirmish` | 48/1 | 12/3/11/6/0 | 7 | 2581/874 |
| `Pavise Crossbow Militia` | `infantry/skirmish` | 52/1 | 7/1/5/1/7 | 3 | 569/569 |
| `Genoese Crossbowmen` | `infantry/skirmish` | 48/1 | 9/2/5/3/7 | 7 | 2248/843 |
| `Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/1/2/1 | 4 | 414/414 |
| `Venetian Archers` | `infantry/missile` | 60/1 | 5/2/8/5/0 | 6 | 1872/704 |
| `Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 8 | 1389/521 |
| `Arquebusiers` | `infantry/skirmish` | 48/1 | 14/1/9/4/0 | 8 | 2309/866 |
| `Hand Gunners` | `infantry/skirmish` | 48/1 | 10/3/11/5/6 | 8 | 2810/1054 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 14/1/5/5/0 | 9 | 1985/556 |
| `Sergeant Spearmen` | `infantry/spearmen` | 48/1 | 2/3/2/4/5 | 5 | 1523/481 |
| `Armored Sergeants` | `infantry/spearmen` | 48/1 | 3/3/6/5/6 | 6 | 1649/620 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 2/3/2/1/0 | 6 | 1491/559 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 1/2/1/4/0 | 5 | 502/502 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/3/5 | 4 | 513/513 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/2/3/7 | 4 | 597/597 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 9/4/10/6/4 | 7 | 2034/765 |
| `Billmen` | `infantry/heavy` | 60/1 | 6/4/1/4/0 | 5 | 584/584 |
| `NE Urban Militia` | `infantry/heavy` | 60/1 | 7/3/1/4/0 | 5 | 512/512 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/3/4/0 | 5 | 461/461 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 48/1 | 4/4/8/6/5 | 7 | 2189/735 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 40/1 | 8/4/13/8/5 | 14 | 589/1177 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 8/3/13/6/4 | 7 | 2677/957 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 7/4/15/7/3 | 9 | 3245/1217 |
| `Urban Crossbow Militia` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 417/417 |
| `Late Pikemen` | `infantry/spearmen` | 80/1 | 3/3/11/1/0 | 11 | 2045/769 |
| `Late Musketeers` | `infantry/skirmish` | 48/1 | 24/1/0/5/0 | 7 | 1491/561 |
| `NE Trebuchet` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1446/235 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 11/6/2/2/0 | 9 | 2624/865 |
| `NE Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `NE Mortar` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Culverin` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `NE Monster Ribault` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1498/266 |
| `Carroccio Standard V` | `siege/light` | 32/1 | 5/4/5/5/7 | 12 | 1111/444 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 40/1 | 7/5/8/9/6 | 16 | 798/798 |
| `Light Swordsmen` | `infantry/light` | 48/1 | 4/4/2/4/4 | 6 | 1126/423 |
| `Prussian Archers` | `infantry/missile` | 48/1 | 4/2/2/5/2 | 7 | 1175/442 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `Mailed Knights` | `cavalry/heavy` | 24/1 | 5/10/7/3/7 | 11 | 471/942 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/16/4/5 | 12 | 640/1280 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 8/14/23/5/0 | 10 | 4258/1637 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 40/1 | 9/3/14/8/5 | 14 | 686/1372 |
| `Halberd MAA` | `infantry/heavy` | 48/1 | 8/6/13/6/0 | 9 | 2864/1074 |
| `Dismounted Sword Mailed Knights` | `infantry/heavy` | 40/1 | 7/4/6/7/7 | 13 | 457/914 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 40/1 | 7/6/6/7/2 | 13 | 471/941 |
| `Halberdiers` | `infantry/heavy` | 48/1 | 9/6/13/7/0 | 9 | 2957/1109 |

</details>

<details><summary><code>zengid</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 3640/780 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 2400/528 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 1440/288 |
| `Fari Horse Archers` | `cavalry/missile` | 24/1 | 4/5/8/3/4 | 11 | 470/940 |
| `Fari Lancers` | `cavalry/heavy` | 24/1 | 5/8/9/4/4 | 11 | 453/906 |
| `Dismounted Fari Archers` | `infantry/missile` | 40/1 | 5/2/7/6/4 | 13 | 522/1044 |
| `Quapukulu` | `cavalry/heavy` | 32/1 | 7/11/15/5/4 | 10 | 3337/1254 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 4/7/1/2/3 | 4 | 642/642 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/12/3/5 | 9 | 2254/847 |
| `Dismounted Mamluk Archers` | `infantry/missile` | 48/1 | 6/2/11/6/5 | 11 | 2005/754 |
| `Mamluks` | `cavalry/heavy` | 28/1 | 7/11/12/4/5 | 10 | 2843/1015 |
| `ME Bodyguard` | `cavalry/heavy` | 13/1 | 5/9/11/7/4 | 11 | 1405/498 |
| `ME Late Bodyguard` | `cavalry/heavy` | 10/1 | 7/11/13/9/4 | 14 | 279/558 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 2/1/0/2/0 | 4 | 669/251 |
| `Ottoman Infantry` | `infantry/missile` | 52/1 | 6/1/7/8/3 | 12 | 2266/852 |
| `Naffatun` | `infantry/skirmish` | 26/1 | 15/3/7/6/0 | 11 | 1236/465 |
| `ME Hand Gunners` | `infantry/skirmish` | 52/1 | 11/3/7/4/0 | 10 | 2696/855 |
| `Shurtah Militia` | `infantry/spearmen` | 60/1 | 1/2/0/1/3 | 3 | 287/287 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 60/1 | 3/3/5/3/5 | 7 | 1417/533 |
| `Ahdath Militia` | `infantry/spearmen` | 60/1 | 2/2/1/2/3 | 4 | 364/364 |
| `ME Crossbowmen` | `infantry/skirmish` | 52/1 | 6/1/2/3/0 | 4 | 1387/520 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 5/4/4/6/0 | 6 | 440/440 |
| `Dismounted Fari Lancers` | `infantry/spearmen` | 40/1 | 4/4/6/7/5 | 9 | 414/828 |
| `ME Trebuchet` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 2168/353 |
| `ME Bombard` | `siege/missile` | 12/1 | 1/1/1/3/0 | 11 | 1388/317 |
| `ME Heavy Spearmen` | `infantry/spearmen` | 60/1 | 3/3/10/3/7 | 9 | 1689/869 |
| `ME Grand Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Heavy Archers` | `infantry/missile` | 60/1 | 6/2/8/7/3 | 8 | 2055/772 |
| `ME Cannon` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |
| `ME Monster Bombard` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1373/241 |
| `Turkish Ghulams` | `cavalry/heavy` | 24/1 | 6/9/12/4/5 | 10 | 3404/1222 |
| `iqta'dar` | `cavalry/missile` | 24/1 | 4/5/5/4/4 | 8 | 1704/639 |
| `Caliphs Guard` | `infantry/heavy` | 60/1 | 6/4/9/9/4 | 12 | 3311/1134 |
| `Turkish Crossbowmen` | `infantry/skirmish` | 52/1 | 10/1/3/4/0 | 9 | 1527/574 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 5/7/6/4/5 | 10 | 2654/998 |
| `Abtal Cavalry` | `cavalry/heavy` | 32/1 | 5/8/10/3/5 | 9 | 2802/1054 |
| `Amirs Guard` | `cavalry/heavy` | 26/1 | 6/9/11/6/4 | 10 | 2810/1124 |
| `Jaridah Cavalry` | `cavalry/light` | 32/1 | 7/6/7/4/3 | 9 | 1932/726 |
| `Tawashi Light Cavalry` | `cavalry/light` | 32/1 | 6/8/6/3/3 | 10 | 1600/600 |
| `Khassaki` | `cavalry/heavy` | 32/1 | 7/11/13/6/5 | 11 | 3245/1220 |
| `Dismounted Ghulams` | `infantry/heavy` | 52/1 | 4/4/4/8/5 | 12 | 2450/807 |
| `Al Haqa Infantry` | `infantry/heavy` | 60/1 | 6/3/2/2/4 | 4 | 380/380 |
| `Mangonel` | `siege/missile` | 8/1 | 1/1/1/3/0 | 11 | 1486/259 |

</details>
