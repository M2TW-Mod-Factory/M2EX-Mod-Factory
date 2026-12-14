# vendor_mods/ROCSS_M2EX (ROC_LMA_IX)

- **來源路徑**: `/tmp/m2ex_inbox_digest/vendor_rocss_m2ex`
- **CAS 入庫狀態**: `roc_lma_ix@1.0`（100% 可還原；41,787 檔 / 19.60 GB / 去重省 17.18 GB / 驗證 28,760 物件 / 索引 `roc_lma_ix@1.0.json`）
- **檔案識別 (`slug`)**: `vendor_rocss_m2ex`
- **規模概覽**: 勢力 **30** | 建築線 **93** | 兵種 **500** | `campaign_script` **1** 份（共 **448** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `ROC_LMA_IX/Data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **25054** | `monitor_event`: **448** | Counters: **262** | `historic_event`: **140** | `spawn_army`: **298** | Parser 狀態: `OK`
- 主要監聽事件: `CityRiots` (79), `GeneralCaptureSettlement` (62), `BecomesFactionLeader` (59), `PreFactionTurnStart` (55), `SettlementTurnStart` (40), `FactionTurnStart` (33), `UnitTrained` (22), `CharacterTurnStart` (20), `EventCounter` (18), `CrusadeCalled` (14)
- 歷史事件範例: `FRANKFURT`, `GUARD_RETURNS`, `REEMERGING_FACTIONS`, `agent_limit`, `america_discovered`, `aragon_emerged`, `aragon_king_event`, `aragon_regent_event`, `black_death_hits1`, `bulgaria_emerged`, `bulgaria_king_event`, `bulgaria_regent_event`, `byzantium_emerged`, `byzantium_king_event`, `byzantium_regent_event`, `cairo_christendom_captured`, `cairo_islam_captured`, `cairo_orthodox_captured`, `capital_change`, `capital_riot`, `constantinople_byzantium_captured`, `constantinople_islam_captured`, `constantinople_latin_captured`, `cumans_emerged`, `cumans_king_event` ... (+115)
- 計數器範例: `AI_GRP`, `AI_HTC`, `AI_reinforcements`, `AI_reinforcements_tc`, `Arhus_occupied`, `Cairo_occupied`, `Constantinople_occupied`, `Cordoba_occupied`, `Edinburgh_occupied`, `Eikundarsund_occupied`, `Embi_occupied`, `FK_special`, `FaW_and_S`, `Frankfurt_occupied`, `Genoa_occupied`, `Iconium_occupied`, `Isfahan_occupied`, `Jerusalem_occupied`, `Kerman_occupied`, `Kiev_occupied` ... (+242)

### 其他腳本與事件檔
- `descr_events.txt` (1): `ROC_LMA_IX/Data/world/maps/campaign/imperial_campaign/descr_events.txt`
- `.lua` (2): `ROC_LMA_IX/Data/youneuoy_Data/plugins/lua/ROCSS VIII/log_always.lua`, `ROC_LMA_IX/Data/youneuoy_Data/plugins/lua/luaPluginScript with just unit limit and merge armies.lua`
- `.py` (27): `ROC_LMA_IX/Data/unit_models/Aura units/ansar archers/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/NORSE/sprites/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/NORSE/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_generals_and_captains/northern_captain/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_generals_and_captains/northern_general/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_units/Lithuania/Textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_units/en_lmail_hmail/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_units/en_peasant_padded/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_units/es_greek_greek_heavy/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_units/ln_3qplate_halfplate/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_units/ln_brigandine_heavy/textures/texture_converter.py`, `ROC_LMA_IX/Data/unit_models/_units/ln_gothic_rn_plate/textures/texture_converter.py` ... (+15)

---

## 2. 勢力 (Factions)

來源：`ROC_LMA_IX/Data/descr_sm_factions.txt`（共 **30** 個勢力）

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
| `mongols` | `middle_eastern` | `pagan` | True | True |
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
| `timurids, spawned_on_event` | `middle_eastern` | `islam` | True | True |
| `norway` | `northern_european` | `catholic` | True | True |
| `jerusalem` | `northern_european` | `catholic` | True | True |
| `kwarezm` | `middle_eastern` | `islam` | True | True |
| `bulgaria` | `eastern_european` | `orthodox` | True | True |
| `slave` | `southern_european` | `heretic` | True | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `ROC_LMA_IX/Data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1330 summer` | 結束: `1730 winter` | 時間比例: `1.0`
- 可玩勢力 (28): `venice`, `sicily`, `bulgaria`, `milan`, `denmark`, `egypt`, `scotland`, `mongols`, `timurids`, `turks`, `france`, `hre`, `england`, `portugal`, `poland`, `byzantium`, `moors`, `russia`, `spain`, `hungary`, `teutonic_order`, `lithuania`, `kievan_rus`, `norway`, `cumans`, `jerusalem`, `kwarezm`, `aragon`
- 不可玩勢力 (2): `papal_states`, `slave`
- 初始城鎮數: `turks`:15, `hre`:14, `slave`:13, `moors`:12, `egypt`:9, `mongols`:9, `france`:9, `kwarezm`:9, `england`:8, `russia`:7, `kievan_rus`:7, `timurids`:7, `jerusalem`:7, `poland`:6, `venice`:5, `sicily`:5, `milan`:5, `denmark`:5, `byzantium`:5, `hungary`:5

---

## 3. 建築樹 (Building Tree)

來源：`ROC_LMA_IX/Data/export_descr_buildings.txt`（共 **93** 條建築線，隱藏資源 **64** 個）

- `hidden_resources`: `Constable Iqta Constantinople Khassaki river silk_road crusader crusade jihad horde_target no_pirates no_brigands wonder1 wonder2 wonder3 wonder4 wonder5 wonder6 wonder7 wonder8 venice scotland england france portugal spain aragon moors milan papal_states sicily hre norway denmark poland` ...

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 271 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 74 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `castle` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 68 |
| `barracks` | `city` | 7 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks → army_barracks → royal_armoury | 87 |
| `hinterland_byzantine_imperial_barracks` | `city` | 1 | imperial_barracks | 3 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 103 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 32 |
| `missiles` | `castle` | 4 | bowyer → practice_range → archery_range → marksmans_range | 52 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 6 |
| `castle_siege` | `castle` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 6 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 19 |
| `castle_cannon` | `castle` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 19 |
| `urban_equestrian` | `city` | 2 | racing_track → sultans_racing_track | 0 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 17 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 17 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 0 |
| `admiralty` | `city` | 2 | naval_academy → admiralty | 0 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 0 |
| `hinterland_roads` | `city` | 3 | roads → paved_roads → highways | 0 |
| `hinterland_castle_roads` | `castle` | 3 | c_roads → c_paved_roads → c_highways | 0 |
| `hinterland_farms` | `city` | 4 | farms → farms+1 → farms+2 → farms+3 | 0 |
| `hinterland_mines` | `city` | 2 | mines → mines+1 | 0 |
| `hinterland_castle_mines` | `castle` | 2 | c_mines → c_mines+1 | 0 |
| `health` | `city` | 2 | public_baths → aqueduct | 0 |
| `hospital` | `city` | 2 | bimaristan → great_bimaristan | 0 |
| `academic` | `city` | 2 | alchemists_lab → alchemy_school | 2 |
| `temple_dievas` | `city` | 3 | dievas_altar → dievas_sanctuary → dievas_temple | 1 |
| `temple_dievas_castle` | `castle` | 1 | c_dievas_altar | 0 |
| `temple_perkunas` | `city` | 3 | perkunas_altar → perkunas_sanctuary → perkunas_temple | 1 |
| `temple_perkunas_castle` | `castle` | 1 | c_perkunas_altar | 0 |
| `temple_giltine` | `city` | 3 | giltine_altar → giltine_sanctuary → giltine_temple | 1 |
| `temple_giltine_castle` | `castle` | 1 | c_giltine_altar | 0 |
| `temple_tengir` | `city` | 3 | tengir_altar → tengir_sanctuary → tengir_temple | 0 |
| `temple_tengir_castle` | `castle` | 1 | c_tengir_altar | 0 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 3 |
| `temple_catholic_castle` | `castle` | 2 | small_chapel → chapel | 0 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 0 |
| `temple_orthodox_castle` | `castle` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 1 |
| `temple_muslim_castle` | `castle` | 2 | c_small_masjid → c_masjid | 0 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 1 |
| `castle_taverns` | `castle` | 1 | c_brothel | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 8 |
| `byzantine_mercenary_barracks` | `castle` | 3 | mercenary_barracks → mercenary_barracks2 → mercenary_barracks3 | 4 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 0 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 2 | printing_press → printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `tourney` | `castle` | 2 | jousting_lists → tourney_fields | 0 |
| `castle_academic` | `castle` | 2 | castle_library → academy | 0 |
| `caravan` | `city` | 3 | caravan_stop → caravanersary → silk_road_stop | 3 |
| `castle_caravan` | `castle` | 2 | c_caravan_stop → c_caravanersary | 3 |
| `templars_chapter_house` | `city` | 3 | templars_minor_ch → templars_major_ch → templars_hq | 2 |
| `st_johns_chapter_house` | `city` | 3 | st_johns_minor_ch → st_johns_major_ch → st_johns_hq | 2 |
| `teutonic_knights_chapter_house` | `city` | 3 | teutonic_knights_minor_ch → teutonic_knights_major_ch → teutonic_knights_hq | 2 |
| `knights_of_santiago_chapter_house` | `city` | 3 | knights_of_santiago_minor_ch → knights_of_santiago_major_ch → knights_of_santiago_hq | 2 |
| `montesa_chapter_house` | `city` | 3 | montesa_minor_ch → montesa_major_ch → montesa_hq | 2 |
| `education_libraries` | `city` | 2 | library → great_library | 0 |
| `education_university` | `city` | 3 | school → university → great_university | 0 |
| `bakery` | `city` | 2 | bakery → pastry_shop | 0 |
| `castle_bakery` | `castle` | 1 | c_bakery | 0 |
| `stonemason` | `city` | 1 | stonemason | 0 |
| `logging_camp` | `city` | 1 | logging_camp | 0 |
| `castle_gallows` | `castle` | 1 | c_gallows | 0 |
| `hinterland_river_access` | `city` | 1 | river_port | 0 |
| `wonders1` | `city` | 1 | wonder_aqueduct | 0 |
| `wonders2` | `city` | 1 | wonder_hagia_sophia | 0 |
| `wonders3` | `city` | 1 | wonder_holy_sepulchre | 1 |
| `wonders4` | `city` | 1 | wonder_dome_rock | 0 |
| `wonders5` | `city` | 1 | wonder_kaaba | 0 |
| `wonders6` | `city` | 1 | wonder_st_marks_basilica | 0 |
| `wonders7` | `city` | 1 | wonder_notre_dame | 0 |
| `wonders8` | `city` | 1 | wonder_cordoba_mosque | 0 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 0 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 0 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 0 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_swordsmiths_guild` | `city` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_woodsmens_guild` | `castle` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 0 |
| `guild_horse_breeders_guild` | `castle` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `guild_hanseatic_guild` | `city` | 1 | hanseatic_guild | 0 |
| `convert_to_castle` | `city` | 3 | village_to_wooden_castle → small_town_to_stone_keep → large_town_to_castle | 0 |
| `convert_to_city` | `castle` | 5 | wooden_castle_to_village → stone_keep_to_small_town → castle_to_large_town → large_castle_to_city → fortress_to_city | 0 |
| `guild_jewish_commune_guild` | `city` | 3 | jewish_commune → jewish_synagogue → jewish_grand_synagogue | 0 |
| `ros_temp_buildings` | `city` | 2 | ros_po_bonus → ros_target | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`ROC_LMA_IX/Data/export_descr_unit.txt`（共 **500** 支兵種）

- 兵種分類統計: `infantry/heavy` (125), `cavalry/heavy` (96), `infantry/missile` (71), `infantry/spearmen` (56), `infantry/skirmish` (37), `infantry/light` (21), `siege/missile` (21), `ship/light` (19), `cavalry/skirmish` (18), `cavalry/light` (17), `cavalry/missile` (14), `cavalry/spearmen` (4), `handler/light` (1)

### 各勢力兵種表

<details><summary><code>aragon</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 4/3/3/4/0 | 8 | 420/200 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/5/5/3 | 9 | 550/160 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `NE Arbalesters` | `infantry/missile` | 60/1 | 13/2/9/8/0 | 12 | 850/250 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Light Men at Arms` | `infantry/light` | 60/1 | 6/3/5/6/5 | 11 | 500/180 |
| `Almughavars` | `infantry/skirmish` | 60/1 | 15/3/3/9/3 | 14 | 550/200 |
| `Swordsmen Militia` | `infantry/heavy` | 60/1 | 14/6/8/6/0 | 9 | 650/200 |
| `Almogavar Long Spearmen` | `infantry/spearmen` | 80/1 | 5/3/4/6/0 | 11 | 750/200 |
| `Dismounted Spanish Knights` | `infantry/heavy` | 60/1 | 10/5/10/8/4 | 15 | 800/400 |
| `Tercio Pikemen` | `infantry/spearmen` | 80/1 | 6/5/8/7/0 | 14 | 850/300 |
| `Sword and Buckler Men` | `infantry/heavy` | 60/1 | 9/4/9/9/4 | 13 | 850/220 |
| `Basque Archers` | `infantry/missile` | 60/1 | 5/2/5/6/0 | 10 | 600/180 |
| `Spanish Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/8/6/0 | 11 | 700/200 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Alforrats` | `cavalry/light` | 24/1 | 7/10/5/5/3 | 11 | 400/180 |
| `Spanish Knights` | `cavalry/heavy` | 24/1 | 8/14/11/5/4 | 16 | 1100/550 |
| `Conquisadore` | `cavalry/heavy` | 32/1 | 8/16/9/7/4 | 16 | 1400/300 |
| `Catalan Knights` | `cavalry/heavy` | 32/1 | 7/14/21/6/4 | 14 | 1500/350 |
| `SP Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/13/6/4 | 18 | 800/0 |
| `SP Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/21/8/4 | 18 | 800/0 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 4/3/6/3/6 | 8 | 350/350 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 300/120 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 14 | 890/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 14 | 1940/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>bulgaria</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `EE Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 195/60 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/8/9/0 | 12 | 850/250 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 26/3/5/5/0 | 12 | 750/250 |
| `Bulgarian Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 400/160 |
| `Bulgarian Axemen` | `infantry/heavy` | 60/1 | 6/4/6/5/4 | 9 | 600/180 |
| `Slav Militia` | `infantry/light` | 80/1 | 4/3/3/4/0 | 8 | 600/180 |
| `Bulgarian Spearmen` | `infantry/spearmen` | 80/1 | 4/3/7/4/6 | 10 | 700/180 |
| `Bulgarian Guard` | `infantry/heavy` | 60/1 | 9/4/8/6/5 | 14 | 850/220 |
| `Bulgarian Heavy Infantry` | `infantry/heavy` | 60/1 | 9/4/8/6/5 | 14 | 850/250 |
| `Dismounted Boyars` | `infantry/heavy` | 60/1 | 10/5/11/7/4 | 15 | 850/400 |
| `Bulgarian Guards` | `infantry/heavy` | 60/1 | 17/6/10/8/0 | 15 | 850/250 |
| `Bulgarian Crossbowmen` | `infantry/missile` | 60/1 | 9/2/7/3/5 | 9 | 650/200 |
| `Bulgarian Heavy Archers` | `infantry/missile` | 60/1 | 5/3/8/6/4 | 12 | 850/220 |
| `Bulgarian Cavalry` | `cavalry/heavy` | 32/1 | 8/12/7/5/4 | 12 | 750/250 |
| `Bulgarian Light Lancers` | `cavalry/light` | 24/1 | 5/4/8/5/4 | 13 | 850/250 |
| `Boyars` | `cavalry/heavy` | 24/1 | 8/12/11/6/5 | 16 | 1200/600 |
| `Heavy Boyars` | `cavalry/heavy` | 32/1 | 6/14/18/6/4 | 16 | 2200/350 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/20/7/4 | 18 | 800/0 |
| `Serbian Hussars` | `cavalry/light` | 24/1 | 7/12/7/5/4 | 13 | 650/650 |
| `Serbian Knights` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 13 | 750/750 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/4 | 8 | 400/140 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>byzantium</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Contaratoi` | `infantry/spearmen` | 80/1 | 3/2/3/2/6 | 8 | 450/160 |
| `Acritae` | `infantry/skirmish` | 60/1 | 11/2/5/6/4 | 10 | 500/150 |
| `Scoutatoi` | `infantry/spearmen` | 80/1 | 4/4/8/3/6 | 14 | 750/200 |
| `Castrophilakae` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 11 | 750/200 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 800/220 |
| `Menaulatoi` | `infantry/spearmen` | 80/1 | 6/3/9/7/0 | 12 | 850/220 |
| `Pronoia Infantry` | `infantry/heavy` | 60/1 | 10/5/10/6/4 | 14 | 850/400 |
| `Spartharii tou Vasileos` | `infantry/heavy` | 60/1 | 14/4/11/9/5 | 16 | 900/300 |
| `Elite Varangian Axemen` | `infantry/heavy` | 60/1 | 25/7/13/10/3 | 17 | 900/350 |
| `Tzangratores` | `infantry/missile` | 60/1 | 8/1/3/3/0 | 5 | 400/140 |
| `Toxotae` | `infantry/missile` | 60/1 | 4/2/5/4/3 | 7 | 550/160 |
| `Italian Crossbowmen` | `infantry/missile` | 60/1 | 10/2/6/4/0 | 8 | 650/180 |
| `Latin Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 8 | 650/650 |
| `Mourtatoi` | `infantry/missile` | 60/1 | 6/2/8/6/4 | 14 | 850/250 |
| `Siphonatores` | `infantry/missile` | 24/1 | 9/3/8/5/3 | 12 | 700/200 |
| `Stratiotae` | `cavalry/light` | 24/1 | 4/9/4/3/5 | 11 | 700/200 |
| `Skythikoi` | `cavalry/skirmish` | 24/1 | 5/3/5/3/3 | 9 | 450/450 |
| `Cavalarii` | `cavalry/heavy` | 24/1 | 4/12/9/4/5 | 13 | 800/220 |
| `Pronoiarii` | `cavalry/heavy` | 24/1 | 8/12/16/7/4 | 16 | 1400/800 |
| `Scholarii` | `cavalry/heavy` | 32/1 | 9/14/22/8/5 | 17 | 1800/450 |
| `Greek Bodyguard` | `cavalry/heavy` | 12/1 | 6/12/18/8/5 | 18 | 800/0 |
| `Catalans` | `infantry/missile` | 60/1 | 5/2/7/5/3 | 12 | 550/550 |
| `Mercenary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/6/5/0 | 8 | 600/600 |
| `Frankish Knights` | `cavalry/heavy` | 24/1 | 10/16/12/8/4 | 15 | 850/850 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/4/7/3 | 8 | 500/150 |
| `Turkish Archers` | `infantry/missile` | 60/1 | 4/1/4/5/3 | 8 | 500/160 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/4/3/4 | 10 | 500/180 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `carrohus crew2` | `cavalry/spearmen` | 24/6 | 9/3/2/5/10 | 17 | 1500/750 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>cumans</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/5/3/6 | 8 | 400/180 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Junior Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/4 | 11 | 850/220 |
| `EE Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 195/60 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/8/9/0 | 12 | 850/250 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 26/3/5/5/0 | 12 | 750/250 |
| `Georgian Infantry` | `infantry/light` | 60/1 | 7/3/5/6/5 | 11 | 500/180 |
| `Georgian Heavy Spearmen` | `infantry/spearmen` | 80/1 | 4/4/8/3/7 | 12 | 800/200 |
| `Georgian Heavy Infantry` | `infantry/heavy` | 60/1 | 9/4/9/6/5 | 13 | 850/250 |
| `Dismounted Georgian Nobles` | `infantry/heavy` | 60/1 | 10/4/10/8/4 | 15 | 800/400 |
| `Georgian Aznaur` | `infantry/heavy` | 60/1 | 16/5/10/8/0 | 14 | 850/250 |
| `Georgian Archers` | `infantry/missile` | 60/1 | 4/2/7/6/3 | 9 | 650/200 |
| `Dismounted Georgian Noble Archers` | `infantry/missile` | 60/1 | 5/2/8/6/4 | 14 | 850/250 |
| `Georgian Cavalry` | `cavalry/heavy` | 32/1 | 4/4/7/5/5 | 13 | 800/220 |
| `Georgian Lancers` | `cavalry/heavy` | 24/1 | 8/12/8/5/5 | 13 | 800/220 |
| `Georgian Noble Archers` | `cavalry/missile` | 32/1 | 5/5/8/6/4 | 14 | 1200/600 |
| `Georgian Nobles` | `cavalry/heavy` | 24/1 | 10/14/10/7/5 | 18 | 1200/600 |
| `G Royal Guard` | `cavalry/heavy` | 32/1 | 7/14/19/6/4 | 19 | 1600/350 |
| `Cuman Bodyguard` | `cavalry/heavy` | 12/1 | 6/12/17/7/5 | 16 | 800/0 |
| `Steppe Kazaks` | `cavalry/skirmish` | 32/1 | 5/5/2/2/0 | 9 | 450/450 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/4/7/3 | 8 | 500/150 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Turkish Archers` | `infantry/missile` | 60/1 | 4/1/4/5/3 | 8 | 500/160 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/4/3/4 | 10 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/10/7/4/4 | 10 | 650/200 |
| `ME Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `ME Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `ME Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `ME Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `ME Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `ME Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>denmark</code>（54 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/8/3/8 | 11 | 800/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/3/5/4 | 12 | 600/180 |
| `Swordstaff Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/0 | 9 | 500/160 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 13 | 700/220 |
| `Dismounted Huscarls` | `infantry/heavy` | 60/1 | 11/5/9/5/5 | 16 | 800/400 |
| `Norse Axemen` | `infantry/heavy` | 60/1 | 17/5/8/8/0 | 13 | 750/240 |
| `Dismounted Armored Clergy` | `infantry/heavy` | 60/1 | 17/6/12/6/0 | 14 | 800/140 |
| `Stormenn` | `infantry/heavy` | 60/1 | 12/6/14/8/3 | 15 | 850/300 |
| `Obudshaer` | `infantry/heavy` | 60/1 | 18/6/12/8/0 | 13 | 850/300 |
| `Norse Archers` | `infantry/missile` | 60/1 | 3/2/5/5/4 | 10 | 550/180 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/8/8/0 | 9 | 700/200 |
| `Scouts` | `cavalry/light` | 24/1 | 3/7/4/4/0 | 9 | 400/120 |
| `Huscarls` | `cavalry/heavy` | 24/1 | 10/4/8/4/5 | 15 | 700/400 |
| `Armored Clergy` | `cavalry/heavy` | 24/1 | 11/5/14/4/3 | 15 | 850/150 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/5 | 16 | 1100/550 |
| `Danish Royal Knights` | `cavalry/heavy` | 32/1 | 9/14/24/4/5 | 14 | 2400/400 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/16/5/4 | 18 | 800/0 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/26/7/4 | 18 | 800/0 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/4 | 11 | 700/700 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Mercenary Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/6/0 | 7 | 400/400 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/8 | 8 | 700/700 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 15 | 710/120 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 15 | 540/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>eastern_european</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |

</details>

<details><summary><code>egypt</code>（47 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/7/3/5 | 9 | 500/160 |
| `Hashishim` | `infantry/heavy` | 60/1 | 13/3/10/8/4 | 17 | 900/300 |
| `ME Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 180/100 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/5/3/4 | 7 | 450/140 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Nubian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/1/5/4 | 11 | 350/120 |
| `Desert Raiders` | `infantry/light` | 60/1 | 4/3/2/6/2 | 10 | 500/150 |
| `Arab Spearmen` | `infantry/spearmen` | 80/1 | 4/3/5/6/5 | 11 | 750/220 |
| `Arab Swordsmen` | `infantry/heavy` | 60/1 | 6/4/5/7/3 | 11 | 550/180 |
| `Al Haqa Infantry` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 13 | 750/200 |
| `Ayyubid Infantry` | `infantry/heavy` | 60/1 | 8/4/10/5/4 | 14 | 800/220 |
| `Tabardariyya` | `infantry/heavy` | 60/1 | 21/7/9/9/0 | 15 | 850/280 |
| `Desert Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 7 | 450/150 |
| `Mamluk Foot Archers` | `infantry/missile` | 60/1 | 4/1/8/6/4 | 15 | 850/250 |
| `Berber Arquebusiers` | `infantry/skirmish` | 60/1 | 22/4/4/9/0 | 15 | 750/250 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 6/9/4/5/3 | 12 | 600/180 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/7/5/4 | 14 | 800/400 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 9/9/9/9/0 | 16 | 900/450 |
| `Royal Mamluks` | `cavalry/heavy` | 32/1 | 6/12/16/6/4 | 18 | 1300/650 |
| `Khassaki` | `cavalry/heavy` | 32/1 | 7/14/18/6/4 | 18 | 2400/400 |
| `ME Bodyguard` | `cavalry/heavy` | 12/1 | 8/12/18/7/4 | 18 | 800/0 |
| `Sudanese Tribesmen` | `infantry/light` | 60/1 | 10/3/1/7/2 | 8 | 400/400 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/6/4 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/spearmen` | 80/1 | 4/3/7/5/4 | 11 | 600/300 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 8/4/8/8/4 | 17 | 700/700 |
| `Armenian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/7/4 | 11 | 750/750 |
| `Sudanese Mercenaries` | `infantry/heavy` | 60/1 | 16/7/8/7/0 | 12 | 750/750 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 5/2/5/6/4 | 8 | 700/700 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/4 | 9 | 450/450 |
| `Bedouin Cavalry` | `cavalry/light` | 24/1 | 7/10/6/3/5 | 9 | 500/500 |
| `Bedouin Camel Riders` | `cavalry/skirmish` | 24/1 | 11/6/4/4/0 | 9 | 350/350 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/4 | 14 | 700/350 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/12/14/7/4 | 12 | 800/800 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 300/120 |
| `Desert Cavalry` | `cavalry/skirmish` | 24/1 | 10/5/1/2/4 | 5 | 300/120 |
| `ME Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `ME Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `ME Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `ME Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `ME Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `ME Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `ME Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `AS Rocket Launcher` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |

</details>

<details><summary><code>england</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Militia Serjeants` | `infantry/heavy` | 60/1 | 9/5/4/5/0 | 8 | 400/160 |
| `Macemen` | `infantry/light` | 60/1 | 6/3/6/6/4 | 11 | 550/180 |
| `Heavy Bill Militia` | `infantry/heavy` | 60/1 | 8/4/9/5/4 | 11 | 850/220 |
| `Billmen` | `infantry/heavy` | 60/1 | 14/6/8/7/0 | 11 | 750/220 |
| `Heavy Billmen` | `infantry/heavy` | 60/1 | 17/6/10/8/0 | 13 | 850/250 |
| `Dismounted English Knights` | `infantry/heavy` | 60/1 | 22/7/11/8/0 | 16 | 800/400 |
| `Armored Swordsmen` | `infantry/heavy` | 60/1 | 11/4/11/8/4 | 15 | 850/250 |
| `Longbowmen` | `infantry/missile` | 60/1 | 5/2/2/6/2 | 11 | 700/220 |
| `Yeoman Archers` | `infantry/missile` | 60/1 | 6/2/6/8/2 | 13 | 800/300 |
| `Dismounted Longbowmen` | `infantry/missile` | 60/1 | 7/3/10/8/2 | 13 | 850/300 |
| `Hobilars` | `cavalry/light` | 24/1 | 4/8/4/4/0 | 8 | 400/140 |
| `English Knights` | `cavalry/heavy` | 24/1 | 9/12/13/5/4 | 16 | 1200/600 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/16/5/4 | 18 | 800/0 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/26/7/4 | 18 | 800/0 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Mercenary Spearmen` | `infantry/spearmen` | 80/1 | 4/4/8/2/8 | 8 | 600/600 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Welsh Longbowmen` | `infantry/missile` | 60/1 | 5/1/4/4/0 | 8 | 500/500 |
| `Mercenary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/6/5/0 | 8 | 600/600 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>france</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 4/3/3/4/0 | 8 | 420/200 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/8/3/8 | 11 | 800/220 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `IT Bodyguard` | `cavalry/heavy` | 12/1 | 7/14/16/6/4 | 18 | 800/0 |
| `Berrovieri_Raider Infantry` | `infantry/heavy` | 60/1 | 6/4/7/6/4 | 10 | 600/200 |
| `Armored Sergeants` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Partisan Militia` | `infantry/heavy` | 60/1 | 8/4/4/6/2 | 8 | 400/160 |
| `Voulgier` | `infantry/heavy` | 60/1 | 15/5/8/6/2 | 13 | 800/220 |
| `French Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 13 | 800/250 |
| `Dismounted Noble Knights` | `infantry/heavy` | 60/1 | 20/7/11/8/0 | 16 | 850/450 |
| `French Arbalesters` | `infantry/missile` | 60/1 | 12/3/9/6/0 | 13 | 850/250 |
| `Scots Guard` | `infantry/missile` | 60/1 | 6/3/11/9/2 | 14 | 850/300 |
| `French Arquebusiers` | `infantry/skirmish` | 60/1 | 30/3/6/12/0 | 15 | 900/250 |
| `Mounted Sergeants` | `cavalry/light` | 24/1 | 6/10/6/3/5 | 12 | 500/180 |
| `French Chivalric Knights` | `cavalry/heavy` | 24/1 | 10/14/14/6/4 | 18 | 1400/700 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 10/16/26/8/0 | 16 | 2400/450 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/26/7/4 | 18 | 800/0 |
| `Noble Spearmen` | `infantry/heavy` | 60/1 | 16/6/11/8/0 | 13 | 850/250 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Flemish Pikemen` | `infantry/spearmen` | 80/1 | 5/4/5/6/0 | 11 | 600/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Free Company Men at Arms` | `infantry/heavy` | 60/1 | 15/7/11/6/0 | 11 | 700/700 |
| `Swiss Pikemen` | `infantry/spearmen` | 80/1 | 7/5/8/8/0 | 16 | 850/850 |
| `Swiss Halberdiers` | `infantry/heavy` | 60/1 | 19/6/11/9/0 | 16 | 950/950 |
| `Arbalesters` | `infantry/missile` | 60/1 | 12/1/8/3/8 | 10 | 800/800 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Frankish Knights` | `cavalry/heavy` | 24/1 | 10/16/12/8/4 | 15 | 850/850 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>greek</code>（8 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 15 | 640/150 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 15 | 740/200 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |

</details>

<details><summary><code>hre</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/6/7/0 | 8 | 400/160 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 4/3/3/4/0 | 8 | 420/200 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/5/5/3 | 9 | 550/160 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `NE Arbalesters` | `infantry/missile` | 60/1 | 13/2/9/8/0 | 12 | 850/250 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/8/3/8 | 11 | 800/220 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Berrovieri_Raider Infantry` | `infantry/heavy` | 60/1 | 6/4/7/6/4 | 10 | 600/200 |
| `Mounted Sergeants` | `cavalry/light` | 24/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/3/8/3/8 | 11 | 650/220 |
| `Zweihander` | `infantry/heavy` | 60/1 | 17/7/8/9/0 | 13 | 750/220 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 60/1 | 10/4/13/7/4 | 15 | 800/400 |
| `Landsknecht` | `infantry/spearmen` | 80/1 | 7/4/9/6/0 | 14 | 850/300 |
| `Landsknecht Halberdiers` | `infantry/heavy` | 60/1 | 19/7/9/9/0 | 14 | 900/300 |
| `Doppelsoldner` | `infantry/heavy` | 60/1 | 24/7/11/9/0 | 14 | 900/350 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/2/5/3/8 | 9 | 750/220 |
| `Landsknecht Arquebusiers` | `infantry/skirmish` | 60/1 | 30/3/5/10/0 | 15 | 800/220 |
| `Imperial Knights` | `cavalry/heavy` | 24/1 | 7/14/15/5/4 | 14 | 1200/600 |
| `Early Reiters` | `cavalry/skirmish` | 32/1 | 18/4/22/4/3 | 14 | 1800/350 |
| `Gothic Knights` | `cavalry/heavy` | 32/1 | 9/16/24/6/4 | 14 | 2400/400 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/16/5/4 | 18 | 800/0 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/26/7/4 | 18 | 800/0 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 5/4/7/4/6 | 10 | 600/600 |
| `Sergeant Swordsmen` | `infantry/heavy` | 60/1 | 5/4/6/6/4 | 8 | 300/300 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 60/1 | 9/5/11/7/4 | 12 | 600/600 |
| `Swiss Halberdiers` | `infantry/heavy` | 60/1 | 19/6/11/9/0 | 16 | 950/950 |
| `Free Company Longbowmen` | `infantry/missile` | 60/1 | 6/2/5/6/2 | 8 | 700/700 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 6/14/13/6/4 | 11 | 850/850 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>hungary</code>（50 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/6/7/0 | 8 | 400/160 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `NE Arbalesters` | `infantry/missile` | 60/1 | 13/2/9/8/0 | 12 | 850/250 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/8/3/8 | 11 | 800/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/6/2/8 | 8 | 500/180 |
| `S Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 3 | 190/100 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/5/2/8 | 6 | 550/190 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Berrovieri_Raider Infantry` | `infantry/heavy` | 60/1 | 6/4/7/6/4 | 10 | 600/200 |
| `H Pavise Spearmen` | `infantry/spearmen` | 80/1 | 5/4/8/3/8 | 11 | 850/220 |
| `Hungarian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/5/5 | 11 | 750/200 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 60/1 | 9/4/11/7/5 | 15 | 800/400 |
| `Armati Halberdiers` | `infantry/heavy` | 60/1 | 16/6/13/7/0 | 15 | 850/250 |
| `Bosnian Archers` | `infantry/missile` | 60/1 | 4/3/5/5/3 | 8 | 550/180 |
| `H Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/8 | 9 | 750/220 |
| `Magyar Cavalry` | `cavalry/skirmish` | 32/1 | 5/6/4/3/3 | 10 | 500/210 |
| `Hussars` | `cavalry/light` | 32/1 | 7/14/7/5/4 | 16 | 700/280 |
| `E Chivalric Knights` | `cavalry/heavy` | 24/1 | 6/14/13/4/5 | 16 | 1200/600 |
| `Royal Banderium` | `cavalry/heavy` | 32/1 | 8/14/22/5/5 | 18 | 2400/400 |
| `HU Bodyguard` | `cavalry/heavy` | 12/1 | 10/14/15/5/5 | 18 | 800/0 |
| `HU Late Bodyguard` | `cavalry/heavy` | 12/1 | 10/16/24/6/5 | 18 | 800/0 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 5/4/7/4/6 | 10 | 600/600 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Albanian Cavalry` | `cavalry/light` | 24/1 | 5/10/5/3/4 | 9 | 400/400 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `carrohus crew1` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 17 | 1500/750 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>jerusalem</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 4/3/3/4/0 | 8 | 420/200 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/6/2/8 | 8 | 500/180 |
| `Spadacini` | `infantry/light` | 60/1 | 5/4/5/5/6 | 11 | 450/180 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 6/4/6/6/4 | 8 | 500/180 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Yeoman Archers` | `infantry/missile` | 60/1 | 6/2/6/8/2 | 13 | 800/300 |
| `Armored Sergeants` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `French Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 13 | 800/250 |
| `Mounted Sergeants` | `cavalry/light` | 24/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Zweihander` | `infantry/heavy` | 60/1 | 17/7/8/9/0 | 13 | 750/220 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/2/5/3/8 | 9 | 750/220 |
| `Frankish Swordsmen` | `infantry/light` | 60/1 | 11/6/7/8/0 | 11 | 500/160 |
| `Templar Squires` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 14 | 750/150 |
| `Noble Spearmen` | `infantry/heavy` | 60/1 | 16/6/11/8/0 | 13 | 850/250 |
| `Dismounted Knights Of Jerusalem` | `infantry/heavy` | 60/1 | 10/4/12/6/4 | 16 | 800/150 |
| `Templar Guard` | `infantry/heavy` | 60/1 | 24/8/12/8/0 | 18 | 900/200 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 22/7/13/9/0 | 18 | 900/200 |
| `Hospitaller Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/8/8/0 | 11 | 750/220 |
| `Templar Confrere Knights` | `cavalry/heavy` | 24/1 | 9/12/8/6/4 | 17 | 1100/180 |
| `Knights of Jerusalem` | `cavalry/heavy` | 32/1 | 10/12/12/6/4 | 17 | 1400/220 |
| `Constable of Jerusalem` | `cavalry/heavy` | 32/1 | 12/14/20/6/4 | 17 | 2500/450 |
| `CS Bodyguard` | `cavalry/heavy` | 12/1 | 10/14/14/8/4 | 18 | 800/0 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/4/7/3 | 8 | 500/150 |
| `Turkish Archers` | `infantry/missile` | 60/1 | 4/1/4/5/3 | 8 | 500/160 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/4/3/4 | 10 | 500/180 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Monster Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1350/400 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>kievan_rus</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/5/3/6 | 8 | 400/180 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Junior Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/4 | 11 | 850/220 |
| `EE Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 195/60 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/8/9/0 | 12 | 850/250 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 26/3/5/5/0 | 12 | 750/250 |
| `Dismounted Boyars` | `infantry/heavy` | 60/1 | 10/5/11/7/4 | 15 | 850/400 |
| `Boyars` | `cavalry/heavy` | 24/1 | 8/12/11/6/5 | 16 | 1200/600 |
| `Heavy Boyars` | `cavalry/heavy` | 32/1 | 6/14/18/6/4 | 16 | 2200/350 |
| `Chude Militia` | `infantry/skirmish` | 60/1 | 11/1/3/4/4 | 8 | 400/150 |
| `Dismounted Druzhina` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 12 | 750/220 |
| `Slavic Javelinmen` | `infantry/heavy` | 60/1 | 8/4/9/5/5 | 13 | 850/250 |
| `Kievan Palace Guard` | `infantry/heavy` | 60/1 | 17/6/13/9/0 | 15 | 850/250 |
| `Scandinavian Guard` | `infantry/heavy` | 60/1 | 22/7/11/8/0 | 15 | 850/300 |
| `Dismounted Junior Druzhina` | `infantry/missile` | 60/1 | 4/3/7/5/4 | 13 | 650/200 |
| `Luchniki` | `infantry/missile` | 60/1 | 5/2/8/6/4 | 14 | 850/250 |
| `Junior Druzhina` | `cavalry/missile` | 24/1 | 4/6/6/5/4 | 12 | 650/220 |
| `Druzhina` | `cavalry/heavy` | 24/1 | 5/12/8/5/4 | 14 | 750/200 |
| `Luchniki Horsemen` | `cavalry/missile` | 32/1 | 6/6/7/6/4 | 14 | 900/250 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/20/7/4 | 18 | 800/0 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/4 | 11 | 700/700 |
| `Mercenary Rus Swordsmen` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 13 | 750/750 |
| `Cossack Mercenaries` | `infantry/skirmish` | 60/1 | 28/3/4/6/0 | 11 | 800/800 |
| `Mercenary Rus Cavalry` | `cavalry/heavy` | 24/1 | 7/10/7/5/4 | 14 | 650/650 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/4 | 8 | 400/140 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `carrohus crew3` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 14 | 1500/750 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>kwarezm</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/7/3/5 | 9 | 500/160 |
| `Hashishim` | `infantry/heavy` | 60/1 | 13/3/10/8/4 | 17 | 900/300 |
| `ME Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 180/100 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/5/3/4 | 7 | 450/140 |
| `ME Hand Gunners` | `infantry/skirmish` | 60/1 | 20/4/4/8/0 | 13 | 750/200 |
| `ME Bodyguard` | `cavalry/heavy` | 12/1 | 8/12/18/7/4 | 18 | 800/0 |
| `Daylami Light Infantry` | `infantry/skirmish` | 60/1 | 12/3/2/8/3 | 10 | 400/150 |
| `Persian Spearmen` | `infantry/spearmen` | 80/1 | 5/4/8/6/4 | 12 | 650/200 |
| `Persian Swordsmen` | `infantry/heavy` | 60/1 | 7/3/8/5/4 | 12 | 600/180 |
| `Daylami Axemen` | `infantry/heavy` | 60/1 | 15/7/8/8/0 | 13 | 800/220 |
| `Daylami Infantry` | `infantry/skirmish` | 60/1 | 12/3/8/7/4 | 12 | 800/250 |
| `Dismounted Imperial Guard` | `infantry/spearmen` | 80/1 | 8/5/11/7/4 | 15 | 800/400 |
| `Persian Archers` | `infantry/missile` | 60/1 | 4/2/5/6/4 | 11 | 550/180 |
| `Iraq Heavy Archers` | `infantry/missile` | 60/1 | 5/1/8/6/4 | 13 | 850/250 |
| `Persian Lancers` | `cavalry/heavy` | 32/1 | 8/9/5/5/4 | 10 | 650/220 |
| `Sibyan al Khass` | `cavalry/missile` | 32/1 | 6/6/6/6/4 | 14 | 800/250 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 32/1 | 10/8/14/6/4 | 16 | 1200/600 |
| `Armored Horsearchers` | `cavalry/missile` | 32/1 | 6/6/18/7/0 | 14 | 1200/300 |
| `Imperial Guard` | `cavalry/heavy` | 32/1 | 8/14/21/7/4 | 16 | 1400/700 |
| `Elephants` | `cavalry/heavy` | 18/1 | 20/1/5/3/0 | 18 | 2400/1200 |
| `Elephant Naffatun` | `cavalry/heavy` | 18/1 | 15/3/5/3/0 | 18 | 2400/1200 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/6/4 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/spearmen` | 80/1 | 4/3/7/5/4 | 11 | 600/300 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 8/4/8/8/4 | 17 | 700/700 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/4 | 14 | 700/350 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/12/14/7/4 | 12 | 800/800 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/4/7/3 | 8 | 500/150 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Turkish Archers` | `infantry/missile` | 60/1 | 4/1/4/5/3 | 8 | 500/160 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/4/3/4 | 10 | 500/180 |
| `ME Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `ME Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `ME Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `ME Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `ME Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `ME Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `ME Monster Bombard` | `siege/missile` | 16/1 | 1/1/3/3/0 | 11 | 2500/400 |
| `AS Rocket Launcher` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `dhow` | `ship/light` | 18/1 | 5/0/0/6/0 | 15 | 510/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |

</details>

<details><summary><code>lithuania</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/6/7/0 | 8 | 400/160 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `EE Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 195/60 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Baltic Spearmen` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 250/120 |
| `Ducal Spearmen` | `infantry/spearmen` | 80/1 | 3/3/5/2/7 | 11 | 450/150 |
| `Followers of Perkunas` | `infantry/light` | 60/1 | 15/4/1/5/0 | 10 | 500/100 |
| `Ducal Axe` | `infantry/heavy` | 60/1 | 13/5/5/6/0 | 13 | 600/220 |
| `L Catholic Infantry` | `infantry/heavy` | 60/1 | 8/4/9/5/6 | 12 | 850/220 |
| `Late Lithuanian Spearman` | `infantry/spearmen` | 80/1 | 4/4/8/3/7 | 13 | 800/220 |
| `L Regular Infantry` | `infantry/heavy` | 60/1 | 9/5/8/6/7 | 13 | 850/250 |
| `Lithuanian Noble Infantry` | `infantry/heavy` | 60/1 | 11/4/8/6/7 | 16 | 750/350 |
| `Dismounted L Knights` | `infantry/heavy` | 60/1 | 11/5/11/7/4 | 17 | 900/450 |
| `Giltines Chosen` | `infantry/heavy` | 60/1 | 20/7/9/7/0 | 14 | 800/180 |
| `L Catholic Guard` | `infantry/heavy` | 60/1 | 17/7/11/8/0 | 16 | 850/250 |
| `Lithuanian Archers` | `infantry/missile` | 60/1 | 4/3/4/5/4 | 8 | 500/160 |
| `Ruthenian Archers` | `infantry/missile` | 60/1 | 5/2/6/6/4 | 9 | 700/200 |
| `Lithuanian Cavalry` | `cavalry/missile` | 24/1 | 4/6/5/4/0 | 10 | 300/140 |
| `Noble Cavalry` | `cavalry/heavy` | 24/1 | 9/12/8/6/6 | 16 | 900/450 |
| `L Regular Cavalry` | `cavalry/heavy` | 32/1 | 7/12/13/4/6 | 16 | 1200/300 |
| `Dievas Guard` | `cavalry/heavy` | 32/1 | 9/12/14/5/6 | 15 | 1400/200 |
| `Lithuanian Knights` | `cavalry/heavy` | 32/1 | 8/14/12/6/4 | 18 | 1400/700 |
| `Lith Bodyguard` | `cavalry/heavy` | 12/1 | 7/14/13/7/5 | 18 | 800/0 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>middle_eastern</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dhow` | `ship/light` | 18/1 | 5/0/0/6/0 | 15 | 510/150 |

</details>

<details><summary><code>milan</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/120 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/6/2/8 | 8 | 500/180 |
| `Spadacini` | `infantry/light` | 60/1 | 5/4/5/5/6 | 11 | 450/180 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 6/4/6/6/4 | 8 | 500/180 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 4/3/4/3/3 | 8 | 420/180 |
| `Serragente Officers` | `infantry/heavy` | 60/1 | 17/6/10/7/0 | 14 | 850/400 |
| `Condotta Pikemen` | `infantry/spearmen` | 80/1 | 5/4/9/5/2 | 11 | 850/250 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Ronconieri Milanesi` | `infantry/heavy` | 60/1 | 15/6/10/6/3 | 12 | 850/250 |
| `S Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 3 | 190/100 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/5/2/8 | 6 | 550/190 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Petardiers` | `infantry/skirmish` | 24/1 | 15/3/8/6/0 | 12 | 700/200 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/4 | 9 | 350/150 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 24/1 | 7/12/14/4/4 | 16 | 1100/550 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 8/14/22/6/4 | 14 | 2400/350 |
| `IT Bodyguard` | `cavalry/heavy` | 12/1 | 7/14/16/6/4 | 18 | 800/0 |
| `IT Late Bodyguard` | `cavalry/heavy` | 12/1 | 7/16/24/7/4 | 18 | 800/0 |
| `Genoese Mariners` | `infantry/heavy` | 60/1 | 14/6/7/6/2 | 11 | 750/200 |
| `Genoese Ducal Guard` | `infantry/heavy` | 60/1 | 16/6/11/6/3 | 13 | 850/250 |
| `Genoese Crossbowmen` | `infantry/missile` | 60/1 | 13/2/8/3/8 | 11 | 850/250 |
| `Genoese Arbalesters` | `infantry/missile` | 60/1 | 15/3/9/6/2 | 13 | 850/300 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Arbalesters` | `infantry/missile` | 60/1 | 12/1/8/3/8 | 10 | 800/800 |
| `Black Band Arquebusiers` | `infantry/skirmish` | 60/1 | 15/2/8/9/2 | 15 | 850/850 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Monster Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1350/400 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>mongols</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 180/100 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `ME Hand Gunners` | `infantry/skirmish` | 60/1 | 20/4/4/8/0 | 13 | 750/200 |
| `Eastern Spearmen` | `infantry/spearmen` | 80/1 | 2/2/1/5/2 | 9 | 200/100 |
| `Kashtim Thralls` | `infantry/light` | 60/1 | 2/1/1/5/3 | 6 | 150/100 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 80/1 | 4/3/6/4/4 | 9 | 320/150 |
| `Cuman Heavy Infantry` | `infantry/heavy` | 60/1 | 7/4/7/6/4 | 12 | 750/200 |
| `Dismounted Khagan Druzhina` | `infantry/heavy` | 60/1 | 8/4/8/4/8 | 13 | 850/250 |
| `Disamounted Turhagut` | `infantry/heavy` | 80/1 | 5/4/8/3/8 | 13 | 750/220 |
| `Cuman Heavy Spearmen` | `infantry/spearmen` | 80/1 | 6/4/10/6/4 | 14 | 850/250 |
| `Khabutu Archers` | `infantry/missile` | 60/1 | 5/1/1/7/3 | 11 | 450/180 |
| `Repeater Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/3/4 | 10 | 850/250 |
| `Cuman Heavy Archer` | `infantry/missile` | 60/1 | 5/2/7/7/4 | 12 | 800/400 |
| `Dismounted Khorchi Archers` | `infantry/missile` | 60/1 | 7/2/8/7/4 | 13 | 850/300 |
| `Hoshiga Horse Archers` | `cavalry/missile` | 40/1 | 4/5/1/2/3 | 12 | 600/240 |
| `Hoschuchi Lancers` | `cavalry/light` | 40/1 | 8/9/5/3/4 | 14 | 600/220 |
| `Khorchi Horse Archers` | `cavalry/missile` | 40/1 | 7/4/10/5/4 | 14 | 1200/350 |
| `Turhagut Lancers` | `cavalry/heavy` | 40/1 | 9/10/10/6/4 | 14 | 1200/350 |
| `Kipchak Cavalry` | `cavalry/missile` | 32/1 | 6/5/7/5/4 | 14 | 1200/600 |
| `Bolghar Nobles` | `cavalry/heavy` | 32/1 | 10/14/17/6/4 | 18 | 1500/800 |
| `Keshikten Bodyguard` | `cavalry/heavy` | 12/1 | 7/4/13/7/5 | 16 | 800/0 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/12/14/7/4 | 12 | 800/800 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/10/7/4/4 | 10 | 650/200 |
| `ME Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `ME Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `ME Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `ME Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `AS Rocket Launcher` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `dhow` | `ship/light` | 18/1 | 5/0/0/6/0 | 15 | 510/150 |

</details>

<details><summary><code>moors</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/7/3/5 | 9 | 500/160 |
| `Hashishim` | `infantry/heavy` | 60/1 | 13/3/10/8/4 | 17 | 900/300 |
| `ME Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 180/100 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/5/3/4 | 7 | 450/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/1/5/4 | 11 | 350/120 |
| `Berber Arquebusiers` | `infantry/skirmish` | 60/1 | 22/4/4/9/0 | 15 | 750/250 |
| `ME Bodyguard` | `cavalry/heavy` | 12/1 | 8/12/18/7/4 | 18 | 800/0 |
| `Moorish Auxiliaries` | `infantry/light` | 60/1 | 4/3/5/6/4 | 11 | 400/180 |
| `Urban Militia` | `infantry/heavy` | 60/1 | 6/4/8/5/4 | 10 | 600/200 |
| `Granadine Infantry` | `infantry/skirmish` | 60/1 | 13/3/7/7/4 | 14 | 850/220 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 80/1 | 6/4/8/5/4 | 12 | 750/220 |
| `Berber Footmen` | `infantry/heavy` | 60/1 | 8/3/9/5/4 | 13 | 800/220 |
| `Dismounted Christian Guard` | `infantry/heavy` | 60/1 | 9/4/10/7/4 | 15 | 750/350 |
| `Christian Crossbowmen` | `infantry/missile` | 60/1 | 9/1/4/6/0 | 8 | 500/180 |
| `Berber Heavy Archers` | `infantry/missile` | 60/1 | 4/2/8/5/4 | 11 | 800/220 |
| `Granadine Jinetes` | `cavalry/skirmish` | 24/1 | 11/5/5/3/4 | 9 | 450/180 |
| `Granadine Lancers` | `cavalry/heavy` | 32/1 | 8/12/5/7/4 | 12 | 700/220 |
| `Tuareg Camel Archers` | `cavalry/skirmish` | 32/1 | 5/4/7/5/0 | 10 | 600/200 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 8/10/7/5/4 | 11 | 600/200 |
| `Sipahis` | `cavalry/missile` | 32/1 | 5/6/7/4/4 | 14 | 800/400 |
| `Christian Guard` | `cavalry/heavy` | 24/1 | 7/14/10/7/4 | 16 | 1200/600 |
| `Camel Gunners` | `cavalry/skirmish` | 32/1 | 28/4/3/5/0 | 10 | 850/250 |
| `Sudanese Tribesmen` | `infantry/light` | 60/1 | 10/3/1/7/2 | 8 | 400/400 |
| `Tribal Warrior` | `infantry/light` | 60/1 | 5/3/0/6/5 | 8 | 255/255 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 4/3/6/3/6 | 8 | 350/350 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/6/4 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/spearmen` | 80/1 | 4/3/7/5/4 | 11 | 600/300 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 8/4/8/8/4 | 17 | 700/700 |
| `Sudanese Mercenaries` | `infantry/heavy` | 60/1 | 16/7/8/7/0 | 12 | 750/750 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 5/2/5/6/4 | 8 | 700/700 |
| `Numidian Cavalry` | `cavalry/skirmish` | 24/1 | 11/6/2/3/4 | 8 | 400/400 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/4 | 9 | 450/450 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/4 | 14 | 700/350 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 300/120 |
| `Desert Cavalry` | `cavalry/skirmish` | 24/1 | 10/5/1/2/4 | 5 | 300/120 |
| `ME Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `ME Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `ME Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `ME Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `ME Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `ME Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `ME Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |

</details>

<details><summary><code>northern_european</code>（2 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |

</details>

<details><summary><code>norway</code>（52 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/8/3/8 | 11 | 800/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/3/5/4 | 12 | 600/180 |
| `Swordstaff Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/0 | 9 | 500/160 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 13 | 700/220 |
| `Dismounted Huscarls` | `infantry/heavy` | 60/1 | 11/5/9/5/5 | 16 | 800/400 |
| `Norse Axemen` | `infantry/heavy` | 60/1 | 17/5/8/8/0 | 13 | 750/240 |
| `Dismounted Armored Clergy` | `infantry/heavy` | 60/1 | 17/6/12/6/0 | 14 | 800/140 |
| `Norse Archers` | `infantry/missile` | 60/1 | 3/2/5/5/4 | 10 | 550/180 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/8/8/0 | 9 | 700/200 |
| `Huscarls` | `cavalry/heavy` | 24/1 | 10/4/8/4/5 | 15 | 700/400 |
| `Armored Clergy` | `cavalry/heavy` | 24/1 | 11/5/14/4/3 | 15 | 850/150 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/5 | 16 | 1100/550 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/16/5/4 | 18 | 800/0 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/26/7/4 | 18 | 800/0 |
| `Drengjar` | `infantry/heavy` | 60/1 | 11/2/5/6/5 | 10 | 650/200 |
| `Norse Spearmen` | `infantry/spearmen` | 80/1 | 6/4/9/4/8 | 14 | 850/220 |
| `Gotland Footmen` | `infantry/heavy` | 60/1 | 19/7/8/8/0 | 14 | 800/250 |
| `Noble Hirdsmen` | `infantry/heavy` | 60/1 | 21/7/10/9/0 | 16 | 900/300 |
| `Svenner` | `cavalry/heavy` | 24/1 | 5/10/7/4/5 | 12 | 750/220 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 15 | 710/120 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 15 | 540/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>papal_states</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/5/5/3 | 9 | 550/160 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/120 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/6/2/8 | 8 | 500/180 |
| `Spadacini` | `infantry/light` | 60/1 | 5/4/5/5/6 | 11 | 450/180 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 6/4/6/6/4 | 8 | 500/180 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 4/3/4/3/3 | 8 | 420/180 |
| `Serragente Officers` | `infantry/heavy` | 60/1 | 17/6/10/7/0 | 14 | 850/400 |
| `Condotta Pikemen` | `infantry/spearmen` | 80/1 | 5/4/9/5/2 | 11 | 850/250 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Ronconieri Milanesi` | `infantry/heavy` | 60/1 | 15/6/10/6/3 | 12 | 850/250 |
| `S Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 3 | 190/100 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/5/2/8 | 6 | 550/190 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Petardiers` | `infantry/skirmish` | 24/1 | 15/3/8/6/0 | 12 | 700/200 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/4 | 9 | 350/150 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 24/1 | 7/12/14/4/4 | 16 | 1100/550 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 8/14/22/6/4 | 14 | 2400/350 |
| `IT Bodyguard` | `cavalry/heavy` | 12/1 | 7/14/16/6/4 | 18 | 800/0 |
| `IT Late Bodyguard` | `cavalry/heavy` | 12/1 | 7/16/24/7/4 | 18 | 800/0 |
| `Papal Guard` | `infantry/spearmen` | 80/1 | 8/4/8/5/7 | 15 | 850/250 |
| `Swiss Guard` | `infantry/heavy` | 60/1 | 20/7/12/10/0 | 17 | 900/350 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/8 | 8 | 700/700 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |

</details>

<details><summary><code>poland</code>（53 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/6/7/0 | 8 | 400/160 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `NE Arbalesters` | `infantry/missile` | 60/1 | 13/2/9/8/0 | 12 | 850/250 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/8/3/8 | 11 | 800/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/5/3/6 | 8 | 400/180 |
| `EE Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 195/60 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Berrovieri_Raider Infantry` | `infantry/heavy` | 60/1 | 6/4/7/6/4 | 10 | 600/200 |
| `Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/3/8/3/8 | 11 | 650/220 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/2/5/3/8 | 9 | 750/220 |
| `Hussars` | `cavalry/light` | 32/1 | 7/14/7/5/4 | 16 | 700/280 |
| `HU Bodyguard` | `cavalry/heavy` | 12/1 | 10/14/15/5/5 | 18 | 800/0 |
| `HU Late Bodyguard` | `cavalry/heavy` | 12/1 | 10/16/24/6/5 | 18 | 800/0 |
| `Lithuanian Archers` | `infantry/missile` | 60/1 | 4/3/4/5/4 | 8 | 500/160 |
| `Lithuanian Cavalry` | `cavalry/missile` | 24/1 | 4/6/5/4/0 | 10 | 300/140 |
| `Armored Axemen` | `infantry/heavy` | 60/1 | 7/4/8/6/4 | 12 | 750/200 |
| `Dismounted Polish Knights` | `infantry/heavy` | 60/1 | 9/4/10/7/4 | 15 | 800/400 |
| `Polish Retainers` | `cavalry/heavy` | 24/1 | 6/14/7/4/5 | 12 | 700/220 |
| `Polish Knights` | `cavalry/heavy` | 24/1 | 9/14/12/4/5 | 16 | 1300/650 |
| `Heavy Hussars` | `cavalry/heavy` | 32/1 | 10/16/11/7/3 | 16 | 1400/350 |
| `Polish Guard` | `cavalry/heavy` | 32/1 | 9/16/20/6/5 | 16 | 2500/450 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 5/4/7/4/6 | 10 | 600/600 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `carrohus crew1` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 17 | 1500/750 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>portugal</code>（58 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 4/3/3/4/0 | 8 | 420/200 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/5/5/3 | 9 | 550/160 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `NE Arbalesters` | `infantry/missile` | 60/1 | 13/2/9/8/0 | 12 | 850/250 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Alforrats` | `cavalry/light` | 24/1 | 7/10/5/5/3 | 11 | 400/180 |
| `Conquisadore` | `cavalry/heavy` | 32/1 | 8/16/9/7/4 | 16 | 1400/300 |
| `SP Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/13/6/4 | 18 | 800/0 |
| `SP Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/21/8/4 | 18 | 800/0 |
| `Provisionati Targeteers` | `infantry/spearmen` | 80/1 | 4/3/7/4/7 | 10 | 600/180 |
| `Provisionati Swordsmen` | `infantry/heavy` | 60/1 | 6/4/7/5/6 | 11 | 700/200 |
| `Lusitanian Javelinmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Dismounted Portuguese Knights` | `infantry/heavy` | 60/1 | 19/7/11/7/0 | 15 | 800/400 |
| `Aventuros` | `infantry/spearmen` | 80/1 | 8/6/8/6/0 | 15 | 850/250 |
| `Conto Crossbowmen` | `infantry/missile` | 60/1 | 13/3/8/7/0 | 13 | 850/250 |
| `Milanese Arquebusiers` | `infantry/skirmish` | 60/1 | 19/1/8/6/0 | 11 | 700/200 |
| `Portuguese Knights` | `cavalry/heavy` | 24/1 | 6/14/12/5/4 | 16 | 1100/550 |
| `El Cid Knights` | `cavalry/heavy` | 32/1 | 9/14/19/7/4 | 14 | 1500/300 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 4/3/6/3/6 | 8 | 350/350 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 300/120 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 14 | 890/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 14 | 1940/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>russia</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/5/3/6 | 8 | 400/180 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `Berdiche Militia` | `infantry/light` | 60/1 | 11/4/7/6/0 | 9 | 500/150 |
| `Junior Militia` | `infantry/heavy` | 60/1 | 9/4/8/6/4 | 11 | 850/220 |
| `EE Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 195/60 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `Lithuanian Arquebusiers` | `infantry/skirmish` | 60/1 | 22/2/8/6/0 | 11 | 850/250 |
| `Cossack Musketeers` | `infantry/skirmish` | 60/1 | 28/3/8/9/0 | 12 | 850/250 |
| `Cossack Gunners` | `cavalry/skirmish` | 32/1 | 26/3/5/5/0 | 12 | 750/250 |
| `Dismounted Boyars` | `infantry/heavy` | 60/1 | 10/5/11/7/4 | 15 | 850/400 |
| `Boyars` | `cavalry/heavy` | 24/1 | 8/12/11/6/5 | 16 | 1200/600 |
| `Heavy Boyars` | `cavalry/heavy` | 32/1 | 6/14/18/6/4 | 16 | 2200/350 |
| `Dismounted Druzhina` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 12 | 750/220 |
| `Dismounted Junior Druzhina` | `infantry/missile` | 60/1 | 4/3/7/5/4 | 13 | 650/200 |
| `Luchniki` | `infantry/missile` | 60/1 | 5/2/8/6/4 | 14 | 850/250 |
| `Junior Druzhina` | `cavalry/missile` | 24/1 | 4/6/6/5/4 | 12 | 650/220 |
| `Druzhina` | `cavalry/heavy` | 24/1 | 5/12/8/5/4 | 14 | 750/200 |
| `Luchniki Horsemen` | `cavalry/missile` | 32/1 | 6/6/7/6/4 | 14 | 900/250 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/20/7/4 | 18 | 800/0 |
| `Novgorod Home Guard` | `infantry/spearmen` | 80/1 | 7/4/8/4/7 | 13 | 850/250 |
| `Berdiche Axemen` | `infantry/heavy` | 60/1 | 19/7/12/7/0 | 13 | 850/250 |
| `Dismounted Dvor` | `infantry/missile` | 60/1 | 4/2/6/5/4 | 11 | 750/200 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/4 | 11 | 700/700 |
| `Mercenary Rus Swordsmen` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 13 | 750/750 |
| `Cossack Mercenaries` | `infantry/skirmish` | 60/1 | 28/3/4/6/0 | 11 | 800/800 |
| `Mercenary Rus Cavalry` | `cavalry/heavy` | 24/1 | 7/10/7/5/4 | 14 | 650/650 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/4 | 8 | 400/140 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `carrohus crew3` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 14 | 1500/750 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 14 | 610/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>scotland</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/6/7/0 | 8 | 400/160 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/16/5/4 | 18 | 800/0 |
| `NE Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/26/7/4 | 18 | 800/0 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Scots Pike Militia` | `infantry/spearmen` | 80/1 | 5/3/2/4/0 | 7 | 320/180 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 18/5/7/8/0 | 11 | 800/200 |
| `Lochaber Axemen` | `infantry/heavy` | 60/1 | 18/5/9/8/0 | 11 | 850/220 |
| `Heavy Pike Militia` | `infantry/spearmen` | 80/1 | 6/3/8/6/0 | 11 | 750/220 |
| `Scots Home Guard` | `infantry/heavy` | 60/1 | 10/5/9/7/4 | 12 | 800/220 |
| `Noble Swordsmen` | `infantry/heavy` | 60/1 | 12/5/11/8/4 | 16 | 800/400 |
| `Noble Pikemen` | `infantry/spearmen` | 80/1 | 9/5/12/8/0 | 16 | 850/400 |
| `Highland Nobles` | `infantry/heavy` | 60/1 | 24/7/8/9/0 | 16 | 850/250 |
| `Highland Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 11 | 250/100 |
| `Noble Highland Archers` | `infantry/missile` | 60/1 | 6/2/7/8/0 | 13 | 850/250 |
| `Calivermen` | `infantry/skirmish` | 60/1 | 30/3/5/7/0 | 12 | 750/220 |
| `Border Horse` | `cavalry/light` | 24/1 | 4/9/4/4/0 | 10 | 400/140 |
| `Irish Knights` | `cavalry/heavy` | 24/1 | 7/12/11/6/4 | 15 | 1300/350 |
| `Mounted Calivermen` | `cavalry/skirmish` | 32/1 | 25/6/4/4/0 | 12 | 600/220 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Mercenary Welsh` | `infantry/heavy` | 60/1 | 17/6/9/8/0 | 11 | 750/750 |
| `Welsh Longbowmen` | `infantry/missile` | 60/1 | 5/1/4/4/0 | 8 | 500/500 |
| `Mercenary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/6/5/0 | 8 | 600/600 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>sicily</code>（54 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/120 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/6/2/8 | 8 | 500/180 |
| `Spadacini` | `infantry/light` | 60/1 | 5/4/5/5/6 | 11 | 450/180 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 6/4/6/6/4 | 8 | 500/180 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 4/3/4/3/3 | 8 | 420/180 |
| `Condotta Pikemen` | `infantry/spearmen` | 80/1 | 5/4/9/5/2 | 11 | 850/250 |
| `Ronconieri Milanesi` | `infantry/heavy` | 60/1 | 15/6/10/6/3 | 12 | 850/250 |
| `S Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 3 | 190/100 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/5/2/8 | 6 | 550/190 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Petardiers` | `infantry/skirmish` | 24/1 | 15/3/8/6/0 | 12 | 700/200 |
| `Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/7/4/0 | 9 | 600/200 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/4 | 9 | 350/150 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 8/14/22/6/4 | 14 | 2400/350 |
| `Sword and Buckler Men` | `infantry/heavy` | 60/1 | 9/4/9/9/4 | 13 | 850/220 |
| `SP Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/13/6/4 | 18 | 800/0 |
| `SP Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/21/8/4 | 18 | 800/0 |
| `S Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/4/9/3/8 | 11 | 750/220 |
| `Dismounted Norman Knights` | `infantry/heavy` | 60/1 | 12/6/11/6/4 | 17 | 850/450 |
| `Foot Condottieri` | `infantry/heavy` | 60/1 | 18/6/12/7/0 | 13 | 850/250 |
| `Sicilian Muslim Archers` | `infantry/missile` | 60/1 | 5/2/6/7/3 | 11 | 750/200 |
| `S Pavise Crossbowmen` | `infantry/missile` | 60/1 | 12/1/8/3/8 | 11 | 850/240 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 9/14/11/6/4 | 18 | 1300/650 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Arbalesters` | `infantry/missile` | 60/1 | 12/1/8/3/8 | 10 | 800/800 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Condottieri` | `cavalry/heavy` | 24/1 | 8/14/21/7/0 | 11 | 1000/1000 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>slave</code>（169 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/6/7/0 | 8 | 400/160 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/120 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/6/2/8 | 8 | 500/180 |
| `Spadacini` | `infantry/light` | 60/1 | 5/4/5/5/6 | 11 | 450/180 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 6/4/6/6/4 | 8 | 500/180 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `S Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 3 | 190/100 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/5/2/8 | 6 | 550/190 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 24/1 | 7/12/14/4/4 | 16 | 1100/550 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 2/1/2/2/6 | 5 | 160/100 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/3/1/5/0 | 7 | 200/100 |
| `Rus Senior Militia` | `infantry/spearmen` | 80/1 | 3/2/5/3/6 | 8 | 400/180 |
| `Smolensk Infantry` | `infantry/spearmen` | 80/1 | 4/3/7/4/5 | 10 | 650/180 |
| `EE Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 195/60 |
| `EE Crossbow Militia` | `infantry/missile` | 60/1 | 9/1/5/3/4 | 8 | 600/180 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/7/3/5 | 9 | 500/160 |
| `ME Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 180/100 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/5/3/4 | 7 | 450/140 |
| `Basque Archers` | `infantry/missile` | 60/1 | 5/2/5/6/0 | 10 | 600/180 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Bulgarian Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 400/160 |
| `Bulgarian Light Lancers` | `cavalry/light` | 24/1 | 5/4/8/5/4 | 13 | 850/250 |
| `Contaratoi` | `infantry/spearmen` | 80/1 | 3/2/3/2/6 | 8 | 450/160 |
| `Scoutatoi` | `infantry/spearmen` | 80/1 | 4/4/8/3/6 | 14 | 750/200 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 9/4/8/5/6 | 14 | 800/220 |
| `Tzangratores` | `infantry/missile` | 60/1 | 8/1/3/3/0 | 5 | 400/140 |
| `Toxotae` | `infantry/missile` | 60/1 | 4/2/5/4/3 | 7 | 550/160 |
| `Mourtatoi` | `infantry/missile` | 60/1 | 6/2/8/6/4 | 14 | 850/250 |
| `Stratiotae` | `cavalry/light` | 24/1 | 4/9/4/3/5 | 11 | 700/200 |
| `Skythikoi` | `cavalry/skirmish` | 24/1 | 5/3/5/3/3 | 9 | 450/450 |
| `Cavalarii` | `cavalry/heavy` | 24/1 | 4/12/9/4/5 | 13 | 800/220 |
| `Pronoiarii` | `cavalry/heavy` | 24/1 | 8/12/16/7/4 | 16 | 1400/800 |
| `Viking Raiders` | `infantry/light` | 60/1 | 5/3/3/5/4 | 12 | 600/180 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 13 | 700/220 |
| `Norse Archers` | `infantry/missile` | 60/1 | 3/2/5/5/4 | 10 | 550/180 |
| `Crossbowmen` | `infantry/missile` | 60/1 | 8/1/8/8/0 | 9 | 700/200 |
| `Scouts` | `cavalry/light` | 24/1 | 3/7/4/4/0 | 9 | 400/120 |
| `Huscarls` | `cavalry/heavy` | 24/1 | 10/4/8/4/5 | 15 | 700/400 |
| `Chivalric Knights` | `cavalry/heavy` | 24/1 | 7/12/13/4/5 | 16 | 1100/550 |
| `Nubian Spearmen` | `infantry/spearmen` | 80/1 | 3/3/1/5/4 | 11 | 350/120 |
| `Desert Raiders` | `infantry/light` | 60/1 | 4/3/2/6/2 | 10 | 500/150 |
| `Desert Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 7 | 450/150 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 6/9/4/5/3 | 12 | 600/180 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 4/4/7/5/4 | 14 | 800/400 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 9/9/9/9/0 | 16 | 900/450 |
| `Billmen` | `infantry/heavy` | 60/1 | 14/6/8/7/0 | 11 | 750/220 |
| `Dismounted English Knights` | `infantry/heavy` | 60/1 | 22/7/11/8/0 | 16 | 800/400 |
| `Armored Swordsmen` | `infantry/heavy` | 60/1 | 11/4/11/8/4 | 15 | 850/250 |
| `Longbowmen` | `infantry/missile` | 60/1 | 5/2/2/6/2 | 11 | 700/220 |
| `Yeoman Archers` | `infantry/missile` | 60/1 | 6/2/6/8/2 | 13 | 800/300 |
| `Hobilars` | `cavalry/light` | 24/1 | 4/8/4/4/0 | 8 | 400/140 |
| `English Knights` | `cavalry/heavy` | 24/1 | 9/12/13/5/4 | 16 | 1200/600 |
| `Armored Sergeants` | `infantry/spearmen` | 80/1 | 4/4/8/2/7 | 11 | 700/220 |
| `Mounted Sergeants` | `cavalry/light` | 24/1 | 6/10/6/3/5 | 12 | 500/180 |
| `Pavise Spearmen` | `infantry/spearmen` | 80/1 | 4/3/8/3/8 | 11 | 650/220 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/2/5/3/8 | 9 | 750/220 |
| `Imperial Knights` | `cavalry/heavy` | 24/1 | 7/14/15/5/4 | 14 | 1200/600 |
| `Early Reiters` | `cavalry/skirmish` | 32/1 | 18/4/22/4/3 | 14 | 1800/350 |
| `NE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/16/5/4 | 18 | 800/0 |
| `Bosnian Archers` | `infantry/missile` | 60/1 | 4/3/5/5/3 | 8 | 550/180 |
| `Magyar Cavalry` | `cavalry/skirmish` | 32/1 | 5/6/4/3/3 | 10 | 500/210 |
| `E Chivalric Knights` | `cavalry/heavy` | 24/1 | 6/14/13/4/5 | 16 | 1200/600 |
| `HU Bodyguard` | `cavalry/heavy` | 12/1 | 10/14/15/5/5 | 18 | 800/0 |
| `Chude Militia` | `infantry/skirmish` | 60/1 | 11/1/3/4/4 | 8 | 400/150 |
| `EE Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/20/7/4 | 18 | 800/0 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 32/1 | 10/8/14/6/4 | 16 | 1200/600 |
| `Elephants` | `cavalry/heavy` | 18/1 | 20/1/5/3/0 | 18 | 2400/1200 |
| `Elephant Naffatun` | `cavalry/heavy` | 18/1 | 15/3/5/3/0 | 18 | 2400/1200 |
| `Lithuanian Archers` | `infantry/missile` | 60/1 | 4/3/4/5/4 | 8 | 500/160 |
| `Lithuanian Cavalry` | `cavalry/missile` | 24/1 | 4/6/5/4/0 | 10 | 300/140 |
| `Kashtim Thralls` | `infantry/light` | 60/1 | 2/1/1/5/3 | 6 | 150/100 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 80/1 | 4/3/6/4/4 | 9 | 320/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 80/1 | 6/4/8/5/4 | 12 | 750/220 |
| `Christian Crossbowmen` | `infantry/missile` | 60/1 | 9/1/4/6/0 | 8 | 500/180 |
| `Granadine Jinetes` | `cavalry/skirmish` | 24/1 | 11/5/5/3/4 | 9 | 450/180 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 8/10/7/5/4 | 11 | 600/200 |
| `Drengjar` | `infantry/heavy` | 60/1 | 11/2/5/6/5 | 10 | 650/200 |
| `Norse Spearmen` | `infantry/spearmen` | 80/1 | 6/4/9/4/8 | 14 | 850/220 |
| `Polish Knights` | `cavalry/heavy` | 24/1 | 9/14/12/4/5 | 16 | 1300/650 |
| `Provisionati Targeteers` | `infantry/spearmen` | 80/1 | 4/3/7/4/7 | 10 | 600/180 |
| `Lusitanian Javelinmen` | `infantry/skirmish` | 60/1 | 13/2/4/9/3 | 11 | 550/200 |
| `Highlanders` | `infantry/light` | 60/1 | 7/4/1/5/3 | 11 | 550/160 |
| `Scots Pike Militia` | `infantry/spearmen` | 80/1 | 5/3/2/4/0 | 7 | 320/180 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 18/5/7/8/0 | 11 | 800/200 |
| `Highland Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 11 | 250/100 |
| `Border Horse` | `cavalry/light` | 24/1 | 4/9/4/4/0 | 10 | 400/140 |
| `Sicilian Muslim Archers` | `infantry/missile` | 60/1 | 5/2/6/7/3 | 11 | 750/200 |
| `Norman Knights` | `cavalry/heavy` | 24/1 | 9/14/11/6/4 | 18 | 1300/650 |
| `Order Spearmen` | `infantry/spearmen` | 80/1 | 5/4/8/4/6 | 12 | 650/120 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Sudanese Tribesmen` | `infantry/light` | 60/1 | 10/3/1/7/2 | 8 | 400/400 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 4/3/6/3/6 | 8 | 350/350 |
| `Mercenary Spearmen` | `infantry/spearmen` | 80/1 | 4/4/8/2/8 | 8 | 600/600 |
| `Prussian Spearmen` | `infantry/spearmen` | 80/1 | 5/4/7/4/6 | 10 | 600/600 |
| `Sergeant Swordsmen` | `infantry/heavy` | 60/1 | 5/4/6/6/4 | 8 | 300/300 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/6/4 | 13 | 500/250 |
| `Viking Mercenaries` | `infantry/heavy` | 60/1 | 7/3/6/7/4 | 11 | 700/700 |
| `Mutatawwi'a` | `infantry/spearmen` | 80/1 | 4/3/7/5/4 | 11 | 600/300 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Armenian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/7/4 | 11 | 750/750 |
| `Flemish Pikemen` | `infantry/spearmen` | 80/1 | 5/4/5/6/0 | 11 | 600/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Hindu Swordsmen` | `infantry/heavy` | 60/1 | 9/4/8/8/4 | 11 | 750/750 |
| `Mercenary Rus Swordsmen` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 13 | 750/750 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 60/1 | 9/5/11/7/4 | 12 | 600/600 |
| `Sudanese Mercenaries` | `infantry/heavy` | 60/1 | 16/7/8/7/0 | 12 | 750/750 |
| `Mercenary Welsh` | `infantry/heavy` | 60/1 | 17/6/9/8/0 | 11 | 750/750 |
| `Free Company Men at Arms` | `infantry/heavy` | 60/1 | 15/7/11/6/0 | 11 | 700/700 |
| `Swiss Pikemen` | `infantry/spearmen` | 80/1 | 7/5/8/8/0 | 16 | 850/850 |
| `Armenian Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 6 | 350/350 |
| `Mercenary Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/6/0 | 7 | 400/400 |
| `Welsh Longbowmen` | `infantry/missile` | 60/1 | 5/1/4/4/0 | 8 | 500/500 |
| `Arbalesters` | `infantry/missile` | 60/1 | 12/1/8/3/8 | 10 | 800/800 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 60/1 | 10/1/6/3/8 | 8 | 700/700 |
| `Catalans` | `infantry/missile` | 60/1 | 5/2/7/5/3 | 12 | 550/550 |
| `Sudanese Longbowmen` | `infantry/missile` | 60/1 | 5/2/5/6/4 | 8 | 700/700 |
| `Free Company Longbowmen` | `infantry/missile` | 60/1 | 6/2/5/6/2 | 8 | 700/700 |
| `Mercenary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/6/5/0 | 8 | 600/600 |
| `Cossack Mercenaries` | `infantry/skirmish` | 60/1 | 28/3/4/6/0 | 11 | 800/800 |
| `Steppe Kazaks` | `cavalry/skirmish` | 32/1 | 5/5/2/2/0 | 9 | 450/450 |
| `Numidian Cavalry` | `cavalry/skirmish` | 24/1 | 11/6/2/3/4 | 8 | 400/400 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/4 | 9 | 450/450 |
| `Bedouin Cavalry` | `cavalry/light` | 24/1 | 7/10/6/3/5 | 9 | 500/500 |
| `Bedouin Camel Riders` | `cavalry/skirmish` | 24/1 | 11/6/4/4/0 | 9 | 350/350 |
| `Albanian Cavalry` | `cavalry/light` | 24/1 | 5/10/5/3/4 | 9 | 400/400 |
| `Serbian Hussars` | `cavalry/light` | 24/1 | 7/12/7/5/4 | 13 | 650/650 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/4 | 14 | 700/350 |
| `Mercenary Rus Cavalry` | `cavalry/heavy` | 24/1 | 7/10/7/5/4 | 14 | 650/650 |
| `Serbian Knights` | `cavalry/heavy` | 24/1 | 9/14/11/4/5 | 13 | 750/750 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Hindu Cavalry` | `cavalry/heavy` | 24/1 | 9/14/9/7/4 | 12 | 800/800 |
| `Armenian Cavalry` | `cavalry/heavy` | 24/1 | 8/12/9/7/4 | 13 | 750/750 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/12/14/7/4 | 12 | 800/800 |
| `Mercenary German Knights` | `cavalry/heavy` | 24/1 | 6/14/13/6/4 | 11 | 850/850 |
| `Frankish Knights` | `cavalry/heavy` | 24/1 | 10/16/12/8/4 | 15 | 850/850 |
| `Condottieri` | `cavalry/heavy` | 24/1 | 8/14/21/7/0 | 11 | 1000/1000 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 300/120 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 300/120 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 3/2/2/4/3 | 7 | 300/120 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/4/7/3 | 8 | 500/150 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Turkish Archers` | `infantry/missile` | 60/1 | 4/1/4/5/3 | 8 | 500/160 |
| `Desert Cavalry` | `cavalry/skirmish` | 24/1 | 10/5/1/2/4 | 5 | 300/120 |
| `Pechenegs` | `cavalry/missile` | 32/1 | 4/2/1/2/4 | 8 | 400/140 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/4/3/4 | 10 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/10/7/4/4 | 10 | 650/200 |
| `carrohus crew1` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 17 | 1500/750 |
| `carrohus crew3` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 14 | 1500/750 |
| `carrohus crew4` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 14 | 1500/750 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 565/525 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/300 |

</details>

<details><summary><code>southern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |

</details>

<details><summary><code>spain</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Pike Militia` | `infantry/spearmen` | 80/1 | 4/3/3/4/0 | 8 | 420/200 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Peasant Crossbowmen` | `infantry/missile` | 60/1 | 6/1/1/3/0 | 3 | 120/100 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `Prussian Archers` | `infantry/missile` | 60/1 | 3/2/5/5/3 | 9 | 550/160 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `NE Arbalesters` | `infantry/missile` | 60/1 | 13/2/9/8/0 | 12 | 850/250 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Light Men at Arms` | `infantry/light` | 60/1 | 6/3/5/6/5 | 11 | 500/180 |
| `Swordsmen Militia` | `infantry/heavy` | 60/1 | 14/6/8/6/0 | 9 | 650/200 |
| `Dismounted Spanish Knights` | `infantry/heavy` | 60/1 | 10/5/10/8/4 | 15 | 800/400 |
| `Tercio Pikemen` | `infantry/spearmen` | 80/1 | 6/5/8/7/0 | 14 | 850/300 |
| `Sword and Buckler Men` | `infantry/heavy` | 60/1 | 9/4/9/9/4 | 13 | 850/220 |
| `Spanish Arquebusiers` | `infantry/skirmish` | 60/1 | 20/1/8/6/0 | 11 | 700/200 |
| `Jinetes` | `cavalry/skirmish` | 24/1 | 13/6/4/3/3 | 11 | 500/180 |
| `Alforrats` | `cavalry/light` | 24/1 | 7/10/5/5/3 | 11 | 400/180 |
| `Spanish Knights` | `cavalry/heavy` | 24/1 | 8/14/11/5/4 | 16 | 1100/550 |
| `Conquisadore` | `cavalry/heavy` | 32/1 | 8/16/9/7/4 | 16 | 1400/300 |
| `Catalan Knights` | `cavalry/heavy` | 32/1 | 7/14/21/6/4 | 14 | 1500/350 |
| `SP Bodyguard` | `cavalry/heavy` | 12/1 | 8/14/13/6/4 | 18 | 800/0 |
| `SP Late Bodyguard` | `cavalry/heavy` | 12/1 | 8/16/21/8/4 | 18 | 800/0 |
| `Pavise Crossbowmen` | `infantry/missile` | 60/1 | 11/2/5/3/8 | 9 | 750/220 |
| `Castilian Infantry` | `infantry/skirmish` | 60/1 | 12/2/5/7/3 | 11 | 600/200 |
| `Navarrese Infantry` | `infantry/heavy` | 60/1 | 16/6/9/7/0 | 11 | 800/220 |
| `Monteros de Espinosa` | `infantry/heavy` | 60/1 | 20/6/13/8/0 | 16 | 900/300 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Andalusian Infantry` | `infantry/spearmen` | 80/1 | 4/3/6/3/6 | 8 | 350/350 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/1/6/3 | 8 | 300/120 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 14 | 890/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 14 | 1940/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>teutonic_order</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/4/2/7 | 7 | 500/150 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 8/5/6/7/0 | 8 | 400/160 |
| `Pikemen` | `infantry/spearmen` | 80/1 | 5/4/8/6/0 | 11 | 800/250 |
| `Halberdiers` | `infantry/heavy` | 60/1 | 16/6/12/7/0 | 13 | 850/250 |
| `Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/0 | 3 | 180/90 |
| `Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/2/5/0 | 3 | 200/120 |
| `German Handgunners` | `infantry/skirmish` | 60/1 | 11/2/8/7/0 | 11 | 650/200 |
| `Arbalest Militia` | `infantry/missile` | 60/1 | 12/2/8/6/0 | 10 | 750/220 |
| `Hand Gunners` | `infantry/skirmish` | 60/1 | 18/1/8/3/8 | 11 | 800/220 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Order Militia` | `infantry/light` | 60/1 | 5/3/5/7/5 | 8 | 500/180 |
| `Burgher Pikemen` | `infantry/spearmen` | 80/1 | 4/3/5/5/0 | 9 | 500/180 |
| `Order Spearmen` | `infantry/spearmen` | 80/1 | 5/4/8/4/6 | 12 | 650/120 |
| `Prussian Axemen` | `infantry/heavy` | 60/1 | 8/4/8/6/4 | 13 | 750/120 |
| `Sword Brethren` | `infantry/heavy` | 60/1 | 10/5/9/7/4 | 14 | 800/150 |
| `Dismounted Halbbruder` | `infantry/heavy` | 60/1 | 21/7/12/8/0 | 17 | 900/200 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Prussian Archer` | `infantry/missile` | 60/1 | 3/2/4/6/3 | 9 | 500/140 |
| `Livonian Auxiliaries` | `infantry/missile` | 60/1 | 10/2/6/3/7 | 11 | 700/180 |
| `Knechten` | `cavalry/light` | 24/1 | 4/10/4/3/5 | 13 | 500/120 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Grandmaster Knights` | `cavalry/heavy` | 32/1 | 9/14/22/6/4 | 17 | 2400/400 |
| `TO Bodyguard` | `cavalry/heavy` | 12/1 | 10/14/13/7/5 | 18 | 800/0 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `NE Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `NE Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `NE Serpentine` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1100/150 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 15 | 540/150 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 14 | 840/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 15 | 710/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>

<details><summary><code>timurids</code>（44 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hashishim` | `infantry/heavy` | 60/1 | 13/3/10/8/4 | 17 | 900/300 |
| `ME Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 180/100 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `ME Hand Gunners` | `infantry/skirmish` | 60/1 | 20/4/4/8/0 | 13 | 750/200 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 32/1 | 10/8/14/6/4 | 16 | 1200/600 |
| `Elephants` | `cavalry/heavy` | 18/1 | 20/1/5/3/0 | 18 | 2400/1200 |
| `Elephant Naffatun` | `cavalry/heavy` | 18/1 | 15/3/5/3/0 | 18 | 2400/1200 |
| `Eastern Spearmen` | `infantry/spearmen` | 80/1 | 2/2/1/5/2 | 9 | 200/100 |
| `Kashtim Thralls` | `infantry/light` | 60/1 | 2/1/1/5/3 | 6 | 150/100 |
| `Sibiryaki Senior Militia` | `infantry/spearmen` | 80/1 | 4/3/6/4/4 | 9 | 320/150 |
| `Khabutu Archers` | `infantry/missile` | 60/1 | 5/1/1/7/3 | 11 | 450/180 |
| `Repeater Crossbowmen` | `infantry/missile` | 60/1 | 8/1/4/3/4 | 10 | 850/250 |
| `Dismounted Khorchi Archers` | `infantry/missile` | 60/1 | 7/2/8/7/4 | 13 | 850/300 |
| `Hoshiga Horse Archers` | `cavalry/missile` | 40/1 | 4/5/1/2/3 | 12 | 600/240 |
| `Hoschuchi Lancers` | `cavalry/light` | 40/1 | 8/9/5/3/4 | 14 | 600/220 |
| `Khorchi Horse Archers` | `cavalry/missile` | 40/1 | 7/4/10/5/4 | 14 | 1200/350 |
| `Turhagut Lancers` | `cavalry/heavy` | 40/1 | 9/10/10/6/4 | 14 | 1200/350 |
| `Keshikten Bodyguard` | `cavalry/heavy` | 12/1 | 7/4/13/7/5 | 16 | 800/0 |
| `Indian Swordsmen` | `infantry/heavy` | 60/1 | 6/4/6/7/4 | 11 | 750/200 |
| `Indian Spearmen` | `infantry/spearmen` | 80/1 | 4/3/6/4/4 | 10 | 600/150 |
| `Hindu Axemen` | `infantry/heavy` | 60/1 | 16/7/8/8/0 | 12 | 750/220 |
| `Rajput Heavy Infantry` | `infantry/heavy` | 60/1 | 10/5/11/7/4 | 14 | 850/240 |
| `Timurid Halberdier` | `infantry/heavy` | 60/1 | 17/6/11/8/0 | 15 | 850/250 |
| `Ghazni Heavy Spearmen` | `infantry/missile` | 80/1 | 6/2/10/6/4 | 14 | 900/450 |
| `Tarkhan Heroes` | `cavalry/heavy` | 32/1 | 8/14/18/6/4 | 18 | 1400/700 |
| `Elephant Artillery Mercs` | `cavalry/heavy` | 12/1 | 45/3/5/3/0 | 18 | 3200/1600 |
| `Elephant Rocketeer` | `cavalry/heavy` | 12/1 | 63/3/5/3/0 | 18 | 3200/1600 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/6/4 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/spearmen` | 80/1 | 4/3/7/5/4 | 11 | 600/300 |
| `Hindu Swordsmen` | `infantry/heavy` | 60/1 | 9/4/8/8/4 | 11 | 750/750 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/4 | 14 | 700/350 |
| `Hindu Cavalry` | `cavalry/heavy` | 24/1 | 9/14/9/7/4 | 12 | 800/800 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/12/14/7/4 | 12 | 800/800 |
| `Afghan Javelinmen` | `infantry/skirmish` | 60/1 | 12/3/2/7/3 | 10 | 400/150 |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | 80/1 | 4/3/6/5/4 | 9 | 500/180 |
| `Tartar Lancers` | `cavalry/light` | 32/1 | 8/10/7/4/4 | 10 | 650/200 |
| `ME Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `ME Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `ME Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `ME Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `ME Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `AS Rocket Launcher` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `dhow` | `ship/light` | 18/1 | 5/0/0/6/0 | 15 | 510/150 |

</details>

<details><summary><code>turks</code>（48 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 2/1/1/2/5 | 5 | 180/100 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 3/3/7/3/5 | 9 | 500/160 |
| `Hashishim` | `infantry/heavy` | 60/1 | 13/3/10/8/4 | 17 | 900/300 |
| `ME Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/2/3 | 3 | 180/100 |
| `ME Crossbow Militia` | `infantry/missile` | 60/1 | 7/1/5/3/4 | 7 | 450/140 |
| `Naffatun` | `infantry/skirmish` | 24/1 | 15/3/4/6/0 | 12 | 700/200 |
| `Azabs` | `infantry/light` | 60/1 | 3/2/2/4/3 | 8 | 350/140 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 80/1 | 4/3/3/5/6 | 9 | 600/160 |
| `Janissary Swordsmen` | `infantry/heavy` | 60/1 | 10/5/8/7/4 | 15 | 850/250 |
| `Sipahi Macemen` | `infantry/heavy` | 60/1 | 9/4/10/6/4 | 16 | 850/250 |
| `Janissary Heavy Inf` | `infantry/heavy` | 60/1 | 18/7/9/8/3 | 15 | 850/250 |
| `Ottoman Palace Guards` | `infantry/heavy` | 60/1 | 21/7/12/9/0 | 17 | 900/300 |
| `Janissary Archers` | `infantry/missile` | 60/1 | 6/2/6/8/4 | 15 | 800/220 |
| `Ottoman Infantry` | `infantry/missile` | 60/1 | 6/2/9/7/4 | 16 | 850/250 |
| `Janissary Arquebusiers` | `infantry/skirmish` | 60/1 | 20/4/6/8/0 | 15 | 750/250 |
| `Janissary Musketeers` | `infantry/skirmish` | 60/1 | 30/3/6/8/0 | 15 | 800/250 |
| `Turkish Ghulams` | `cavalry/heavy` | 32/1 | 8/10/9/5/4 | 13 | 800/220 |
| `Seljuk Archers` | `cavalry/missile` | 32/1 | 5/4/8/6/4 | 14 | 1200/600 |
| `Sipahi Lancers` | `cavalry/heavy` | 32/1 | 6/12/12/7/4 | 15 | 1200/600 |
| `Deli Frontier Cavalry` | `cavalry/light` | 32/1 | 7/12/5/6/4 | 12 | 700/200 |
| `iqta'dar` | `cavalry/missile` | 32/1 | 6/4/17/6/4 | 16 | 1600/800 |
| `Quapukulu` | `cavalry/heavy` | 32/1 | 9/14/19/7/4 | 16 | 1400/400 |
| `ME Late Bodyguard` | `cavalry/heavy` | 12/1 | 6/14/21/8/4 | 18 | 800/0 |
| `Ghazis` | `infantry/heavy` | 60/1 | 5/3/5/6/4 | 13 | 500/250 |
| `Mutatawwi'a` | `infantry/spearmen` | 80/1 | 4/3/7/5/4 | 11 | 600/300 |
| `Mercenary Saracens` | `infantry/heavy` | 60/1 | 8/4/8/8/4 | 17 | 700/700 |
| `Armenian Infantry` | `infantry/heavy` | 60/1 | 8/4/8/7/4 | 11 | 750/750 |
| `Armenian Archers` | `infantry/missile` | 60/1 | 4/1/2/6/2 | 6 | 350/350 |
| `Akinjis` | `cavalry/skirmish` | 24/1 | 4/4/4/3/4 | 9 | 450/450 |
| `Jihadi Ghulams` | `cavalry/heavy` | 32/1 | 9/10/8/6/4 | 14 | 700/350 |
| `Armenian Cavalry` | `cavalry/heavy` | 24/1 | 8/12/9/7/4 | 13 | 750/750 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 24/1 | 6/12/14/7/4 | 12 | 800/800 |
| `Turkish Javelinmen` | `infantry/skirmish` | 60/1 | 11/1/4/7/3 | 8 | 500/150 |
| `Turkish Archers` | `infantry/missile` | 60/1 | 4/1/4/5/3 | 8 | 500/160 |
| `Turkomans` | `cavalry/skirmish` | 32/1 | 5/4/4/3/4 | 10 | 500/180 |
| `ME Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `ME Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `ME Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `ME Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `ME Grand Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `ME Cannon` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1300/250 |
| `ME Monster Bombard` | `siege/missile` | 16/1 | 1/1/3/3/0 | 11 | 2500/400 |
| `ME Basilisk` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1600/400 |
| `AS Rocket Launcher` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1500/250 |
| `carrohus crew4` | `cavalry/spearmen` | 24/6 | 33/2/2/5/10 | 14 | 1500/750 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 1190/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 14 | 1010/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 15 | 740/200 |

</details>

<details><summary><code>venice</code>（56 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/5/12/8/5 | 18 | 850/200 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 9/4/13/7/5 | 18 | 850/200 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 10/5/12/7/5 | 18 | 850/200 |
| `Dismounted KM` | `infantry/heavy` | 60/1 | 10/5/12/6/5 | 16 | 850/160 |
| `Knights Templar` | `cavalry/heavy` | 24/1 | 9/14/12/7/5 | 19 | 1450/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 24/1 | 7/14/13/6/5 | 19 | 1450/250 |
| `Knights of Santiago` | `cavalry/heavy` | 24/1 | 7/14/12/7/5 | 19 | 1320/250 |
| `Knights of Montesa` | `cavalry/heavy` | 24/1 | 7/14/12/6/5 | 17 | 1200/200 |
| `Musketeers` | `infantry/skirmish` | 60/1 | 36/2/2/8/0 | 11 | 700/250 |
| `Mounted Crossbowmen` | `cavalry/skirmish` | 32/1 | 7/6/8/5/0 | 10 | 700/200 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 22/4/12/6/0 | 12 | 800/250 |
| `Mounted Arquebusiers` | `cavalry/skirmish` | 32/1 | 24/6/8/4/2 | 10 | 700/240 |
| `Urban Spear Militia` | `infantry/spearmen` | 80/1 | 2/2/2/2/7 | 7 | 300/120 |
| `Pavise Spear Militia` | `infantry/spearmen` | 80/1 | 3/2/6/2/8 | 8 | 500/180 |
| `Spadacini` | `infantry/light` | 60/1 | 5/4/5/5/6 | 11 | 450/180 |
| `Ronconieri Militia` | `infantry/light` | 60/1 | 6/4/6/6/4 | 8 | 500/180 |
| `Lanzelonghe Militia` | `infantry/spearmen` | 80/1 | 4/3/4/3/3 | 8 | 420/180 |
| `Serragente Officers` | `infantry/heavy` | 60/1 | 17/6/10/7/0 | 14 | 850/400 |
| `Condotta Pikemen` | `infantry/spearmen` | 80/1 | 5/4/9/5/2 | 11 | 850/250 |
| `Rotulari` | `infantry/heavy` | 60/1 | 8/4/10/7/4 | 13 | 800/200 |
| `Ronconieri Milanesi` | `infantry/heavy` | 60/1 | 15/6/10/6/3 | 12 | 850/250 |
| `S Peasant Archers` | `infantry/missile` | 60/1 | 2/1/1/3/2 | 3 | 190/100 |
| `Urban Crossbow Militia` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 5 | 450/140 |
| `Pavise Crossbow Militia` | `infantry/missile` | 60/1 | 10/1/5/2/8 | 6 | 550/190 |
| `Schiopettieri Handgunners` | `infantry/skirmish` | 60/1 | 14/2/8/5/0 | 11 | 650/200 |
| `Petardiers` | `infantry/skirmish` | 24/1 | 15/3/8/6/0 | 12 | 700/200 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 24/1 | 3/12/6/3/4 | 9 | 350/150 |
| `Signori Noble Cavalry` | `cavalry/heavy` | 24/1 | 7/12/14/4/4 | 16 | 1100/550 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 8/14/22/6/4 | 14 | 2400/350 |
| `IT Bodyguard` | `cavalry/heavy` | 12/1 | 7/14/16/6/4 | 18 | 800/0 |
| `IT Late Bodyguard` | `cavalry/heavy` | 12/1 | 7/16/24/7/4 | 18 | 800/0 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 12/4/12/6/5 | 17 | 850/200 |
| `Ritterbruder` | `cavalry/heavy` | 24/1 | 9/14/12/6/5 | 19 | 1250/220 |
| `Excusati Guard` | `infantry/spearmen` | 80/1 | 5/4/8/4/8 | 13 | 800/220 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 60/1 | 10/4/8/6/6 | 13 | 850/250 |
| `Venetian Archers` | `infantry/missile` | 60/1 | 5/3/6/7/2 | 11 | 800/200 |
| `Aventurier` | `infantry/missile` | 60/1 | 13/3/9/6/2 | 13 | 850/300 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 60/1 | 24/1/5/5/2 | 9 | 750/220 |
| `Stradiots` | `cavalry/light` | 32/1 | 9/10/6/5/4 | 16 | 700/250 |
| `Crusader Sergeants` | `infantry/spearmen` | 80/1 | 4/3/6/3/7 | 12 | 450/200 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 8/4/8/7/5 | 15 | 600/300 |
| `Arbalesters` | `infantry/missile` | 60/1 | 12/1/8/3/8 | 10 | 800/800 |
| `Black Band Arquebusiers` | `infantry/skirmish` | 60/1 | 15/2/8/9/2 | 15 | 850/850 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 7/12/8/5/5 | 16 | 700/350 |
| `NE Ballista` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 500/150 |
| `NE Catapult` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 600/150 |
| `NE Trebuchet` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 700/250 |
| `NE Bombard` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 900/250 |
| `NE Monster Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1350/400 |
| `NE Mortar` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 800/250 |
| `NE Ribault` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 650/250 |
| `NE Culverin` | `siege/missile` | 24/1 | 1/1/3/3/0 | 11 | 1200/250 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 14 | 1540/350 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 14 | 1190/275 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 15 | 660/150 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 2000/0 |

</details>
