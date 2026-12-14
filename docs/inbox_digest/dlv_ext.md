# DLV_ext (Deus lo Vult)

- **來源路徑**: `inbox/DLV_ext`（已驗證清除）
- **檔案識別 (`slug`)**: `dlv_ext`
- **CAS 入庫狀態**: `dlv_ext@6.2`（100% 可還原；20,073 檔 / 6.73 GB / 驗證 12,280 物件 / 索引 `m2ex-data-vault/indexes/dlv_ext@6.2.json`）
- **規模概覽**: 勢力 **31** | 建築線 **116** | 兵種 **505** | `campaign_script` **2** 份（共 **943** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 2 份)
#### `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **55941** | `monitor_event`: **472** | Counters: **325** | `historic_event`: **1148** | `spawn_army`: **222** | Parser 狀態: `OK`
- 主要監聽事件: `SettlementTurnStart` (112), `FactionTurnStart` (86), `CharacterTurnEnd` (39), `BecomesFactionLeader` (28), `CharacterComesOfAge` (25), `GeneralCaptureSettlement` (20), `FactionTurnEnd` (15), `PreFactionTurnStart` (13), `SettlementTurnEnd` (10), `UnitTrained` (9)
- 歷史事件範例: `aimoney`, `ask_crown_duty`, `ask_loan`, `credit1`, `credit10`, `credit2`, `credit3`, `credit4`, `credit5`, `credit6`, `credit7`, `credit8`, `credit9`, `crown_duty_1000`, `crown_duty_10000`, `crown_duty_10500`, `crown_duty_11000`, `crown_duty_11500`, `crown_duty_12000`, `crown_duty_12500`, `crown_duty_13000`, `crown_duty_13500`, `crown_duty_14000`, `crown_duty_14500`, `crown_duty_1500` ... (+1123)
- 計數器範例: `2_turns`, `Aberdeen_siege`, `Abydus_siege`, `Acre_siege`, `Adana_siege`, `Adrianople_siege`, `Ajaccio_siege`, `Al`, `Aleppo_siege`, `Alexandria_siege`, `Algiers_siege`, `Angers_siege`, `Angora_siege`, `Antioch_siege`, `Antwerp_siege`, `Arguin_siege`, `Arhus_siege`, `Assouan_siege`, `Athens_siege`, `Atil_siege` ... (+305)

#### `data/world/maps/campaign/custom/Historical_Campaign/campaign_script.txt`
- 行數: **55217** | `monitor_event`: **471** | Counters: **323** | `historic_event`: **1148** | `spawn_army`: **195** | Parser 狀態: `OK`
- 主要監聽事件: `SettlementTurnStart` (112), `FactionTurnStart` (86), `CharacterTurnEnd` (39), `BecomesFactionLeader` (28), `CharacterComesOfAge` (25), `GeneralCaptureSettlement` (20), `FactionTurnEnd` (15), `PreFactionTurnStart` (12), `SettlementTurnEnd` (10), `UnitTrained` (9)
- 歷史事件範例: `aimoney`, `ask_crown_duty`, `ask_loan`, `credit1`, `credit10`, `credit2`, `credit3`, `credit4`, `credit5`, `credit6`, `credit7`, `credit8`, `credit9`, `crown_duty_1000`, `crown_duty_10000`, `crown_duty_10500`, `crown_duty_11000`, `crown_duty_11500`, `crown_duty_12000`, `crown_duty_12500`, `crown_duty_13000`, `crown_duty_13500`, `crown_duty_14000`, `crown_duty_14500`, `crown_duty_1500` ... (+1123)
- 計數器範例: `2_turns`, `Aberdeen_siege`, `Abydus_siege`, `Acre_siege`, `Adana_siege`, `Adrianople_siege`, `Ajaccio_siege`, `Al`, `Aleppo_siege`, `Alexandria_siege`, `Algiers_siege`, `Angers_siege`, `Angora_siege`, `Antioch_siege`, `Antwerp_siege`, `Arguin_siege`, `Arhus_siege`, `Assouan_siege`, `Athens_siege`, `Atil_siege` ... (+303)

### 其他腳本與事件檔
- `descr_events.txt` (2): `data/world/maps/campaign/imperial_campaign/descr_events.txt`, `data/world/maps/campaign/custom/Historical_Campaign/descr_events.txt`
- `.py` (13): `data/UI/sd_converter_1_0.py`, `data/banners/textures/texture_converter.py`, `data/text/strings_bin_converter.py`, `data/unit_models/_generals_and_captains/northern_captain/textures/texture_converter.py`, `data/unit_models/_generals_and_captains/northern_general/textures/texture_converter.py`, `data/unit_models/_units/Lithuania/Textures/texture_converter.py`, `data/unit_models/_units/en_lmail_hmail/textures/texture_converter.py`, `data/unit_models/_units/en_peasant_padded/textures/texture_converter.py`, `data/unit_models/_units/es_greek_greek_heavy/textures/texture_converter.py`, `data/unit_models/_units/ln_3qplate_halfplate/textures/texture_converter.py`, `data/unit_models/_units/ln_brigandine_heavy/textures/texture_converter.py`, `data/unit_models/_units/ln_gothic_rn_plate/textures/texture_converter.py` ... (+1)

---

## 2. 勢力 (Factions)

來源：`data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `england, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `france, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `hre, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `spain, spawned_on_event` | `southern_european` | `catholic` | False | True |
| `venice, spawned_on_event` | `southern_european` | `catholic` | True | True |
| `sicily, spawned_on_event` | `southern_european` | `catholic` | False | True |
| `milan, spawned_on_event` | `southern_european` | `catholic` | True | True |
| `scotland, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `byzantium, spawned_on_event` | `greek` | `orthodox` | True | True |
| `russia, spawned_on_event` | `eastern_european` | `orthodox` | True | True |
| `moors, spawned_on_event` | `middle_eastern` | `islam` | True | True |
| `turks, spawned_on_event` | `middle_eastern` | `islam` | True | True |
| `egypt, spawned_on_event` | `middle_eastern` | `islam` | True | True |
| `denmark, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `portugal, spawned_on_event` | `southern_european` | `catholic` | True | True |
| `poland, spawned_on_event` | `eastern_european` | `catholic` | True | True |
| `hungary, spawned_on_event` | `eastern_european` | `catholic` | True | True |
| `papal_states` | `southern_european` | `catholic` | False | False |
| `aztecs` | `mesoamerican` | `pagan` | False | True |
| `mongols, spawned_on_event` | `middle_eastern` | `pagan` | True | True |
| `timurids, spawned_on_event` | `eastern_european` | `orthodox` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |
| `flanders, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `kiev, spawned_on_event` | `eastern_european` | `orthodox` | False | True |
| `ireland, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `lit, spawned_on_event` | `northern_european` | `pagan` | True | True |
| `teutons, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `elo, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `armenia, spawned_on_event` | `greek` | `orthodox` | True | True |
| `hedjaz, spawned_on_event` | `middle_eastern` | `islam` | False | True |
| `norway, spawned_on_event` | `northern_european` | `catholic` | True | True |

### 戰役劇本設定 (`descr_strat.txt`)

#### `data/descr_strat.txt`
- 起始: `1180 summer` | 結束: `1630 winter` | 時間比例: `0.5`
- 可玩勢力 (28): `norway`, `england`, `france`, `hre`, `spain`, `venice`, `sicily`, `milan`, `scotland`, `byzantium`, `russia`, `moors`, `turks`, `egypt`, `denmark`, `portugal`, `poland`, `hungary`, `mongols`, `flanders`, `kiev`, `lit`, `teutons`, `ireland`, `elo`, `armenia`, `timurids`, `papal_states`
- 不可玩勢力 (3): `slave`, `hedjaz`, `aztecs`
- 初始城鎮數: `slave`:100, `aztecs`:9, `hre`:6, `turks`:6, `france`:5, `byzantium`:5, `moors`:5, `elo`:4, `venice`:4, `egypt`:4, `england`:3, `teutons`:3, `spain`:3, `hedjaz`:3, `hungary`:3, `norway`:2, `flanders`:2, `sicily`:2, `milan`:2, `armenia`:2

#### `data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1180 summer` | 結束: `1918 winter` | 時間比例: `0.5`
- 可玩勢力 (30): `norway`, `england`, `france`, `hre`, `spain`, `venice`, `sicily`, `milan`, `scotland`, `byzantium`, `russia`, `moors`, `turks`, `egypt`, `denmark`, `portugal`, `poland`, `hungary`, `mongols`, `flanders`, `kiev`, `lit`, `teutons`, `ireland`, `elo`, `armenia`, `timurids`, `papal_states`, `aztecs`, `hedjaz`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:78, `byzantium`:18, `hre`:16, `england`:8, `turks`:6, `france`:5, `moors`:5, `elo`:4, `venice`:4, `egypt`:4, `lit`:4, `teutons`:3, `spain`:3, `hedjaz`:3, `hungary`:3, `norway`:2, `flanders`:2, `sicily`:2, `milan`:2, `armenia`:2

#### `data/world/maps/campaign/custom/Historical_Campaign/descr_strat.txt`
- 起始: `1180 summer` | 結束: `1630 winter` | 時間比例: `0.5`
- 可玩勢力 (30): `norway`, `england`, `france`, `hre`, `spain`, `venice`, `sicily`, `milan`, `scotland`, `byzantium`, `russia`, `moors`, `turks`, `egypt`, `denmark`, `portugal`, `poland`, `hungary`, `mongols`, `flanders`, `kiev`, `lit`, `teutons`, `ireland`, `elo`, `armenia`, `timurids`, `papal_states`, `aztecs`, `hedjaz`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:52, `hre`:14, `byzantium`:13, `moors`:13, `england`:11, `aztecs`:9, `turks`:8, `egypt`:7, `hedjaz`:6, `france`:5, `elo`:5, `sicily`:5, `hungary`:5, `spain`:4, `scotland`:4, `milan`:3, `poland`:3, `norway`:2, `teutons`:2, `flanders`:2

---

## 3. 建築樹 (Building Tree)

來源：`data/export_descr_buildings.txt`（共 **116** 條建築線，隱藏資源 **28** 個）

- `hidden_resources`: `sparta rome italy america atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin horde_target no_pirates no_brigands metropolis desert rlondon1 rjerusalem2 rconstantinople3 rbaghdad4 rmekka5 rvenecia6 rparis7 rcordoba8 rfrankfurt9 rmoscow10`

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 70 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 66 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `castle` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 102 |
| `barracks` | `city` | 7 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks → army_barracks → royal_armoury | 91 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 120 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 4 |
| `missiles` | `castle` | 4 | bowyer → practice_range → archery_range → marksmans_range | 49 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 19 |
| `castle_siege` | `castle` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 19 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 22 |
| `castle_cannon` | `castle` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 22 |
| `urban_equestrian` | `castle` | 2 | racing_track → sultans_racing_track | 7 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 8 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 19 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 1 |
| `admiralty` | `castle` | 2 | naval_academy → admiralty | 0 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 0 |
| `hinterland_roads` | `city` | 3 | roads → paved_roads → highways | 0 |
| `hinterland_castle_roads` | `castle` | 3 | c_roads → c_paved_roads → c_highways | 0 |
| `hinterland_farms` | `city` | 4 | farms → farms+1 → farms+2 → farms+3 | 0 |
| `hinterland_mines` | `city` | 2 | mines → mines+1 | 0 |
| `hinterland_castle_mines` | `castle` | 2 | c_mines → c_mines+1 | 0 |
| `routes` | `city` | 1 | amber_route | 0 |
| `health` | `city` | 5 | well → sewers → public_baths → aqueduct → city_plumbing | 0 |
| `hospital` | `city` | 2 | bimaristan → great_bimaristan | 0 |
| `academic` | `city` | 2 | alchemists_lab → alchemy_school | 0 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 1 |
| `temple_catholic_castle` | `castle` | 2 | small_chapel → chapel | 1 |
| `temple_heretic` | `city` | 1 | h_church | 0 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 1 |
| `temple_orthodox_castle` | `castle` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 0 |
| `temple_muslim_castle` | `castle` | 2 | c_small_masjid → c_masjid | 0 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 2 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 5 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 1 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 2 | printing_press → printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `tourney` | `castle` | 2 | jousting_lists → tourney_fields | 0 |
| `castle_academic` | `castle` | 2 | library → academy | 0 |
| `caravan` | `castle` | 2 | caravan_stop → caravanersary | 3 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 1 |
| `guild_assassins_muslim_guild` | `city` | 3 | eastern_assassins_guild → m_eastern_assassins_guild → gm_eastern_assassins_guild | 1 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 24 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 0 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 6 |
| `guild_alchemists_guild` | `city` | 3 | alchemists_guild → m_alchemists_guild → gm_alchemists_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_swordsmiths_guild` | `city` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_templars_chapter_house` | `city` | 3 | templars_minor_ch → templars_major_ch → templars_hq | 3 |
| `guild_st_johns_chapter_house` | `city` | 3 | st_johns_minor_ch → st_johns_major_ch → st_johns_hq | 3 |
| `guild_teutonic_knights_chapter_house` | `city` | 3 | teutonic_knights_minor_ch → teutonic_knights_major_ch → teutonic_knights_hq | 6 |
| `guild_knights_of_santiago_chapter_house` | `city` | 3 | knights_of_santiago_minor_ch → knights_of_santiago_major_ch → knights_of_santiago_hq | 2 |
| `guild_woodsmens_guild` | `castle` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 1 |
| `guild_horse_breeders_guild` | `city` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `guild_hanseatic_guild` | `city` | 1 | hanseatic_guild | 0 |
| `slave_market` | `city` | 1 | slave_market | 0 |
| `forging_shop` | `city` | 1 | forging_shop | 0 |
| `forging_shop_c` | `castle` | 1 | forging_shop_c | 0 |
| `mint_coin` | `city` | 1 | mint_coin | 0 |
| `jeweller_shop` | `city` | 1 | jeweller_shop | 0 |
| `joiner_shop` | `city` | 2 | joiner_shop → sawmill | 0 |
| `joiner_shop_c` | `castle` | 2 | joiner_shop_c → sawmill_c | 0 |
| `winery_guild` | `city` | 2 | vineyard → winery_guild | 0 |
| `textile_factory` | `city` | 1 | textile_factory | 0 |
| `cotton_factory` | `city` | 1 | cotton_factory | 0 |
| `silk_factory` | `city` | 1 | silk_factory | 0 |
| `fishers_quarter` | `city` | 1 | fishers_quarter | 0 |
| `windmill` | `city` | 1 | windmill | 0 |
| `sugar_refinery` | `city` | 1 | sugar_refinery | 0 |
| `marble_workshop` | `city` | 1 | marble_workshop | 0 |
| `wool_factory` | `city` | 2 | wool_farm → wool_factory | 0 |
| `hunters_hut` | `city` | 1 | hunters_hut | 0 |
| `glass_blower` | `city` | 1 | glass_blower | 0 |
| `saltern` | `city` | 1 | saltern | 0 |
| `bakery` | `city` | 1 | bakery | 0 |
| `brewery` | `city` | 1 | brewery | 0 |
| `temple_velnias` | `city` | 3 | temple_velnias → m_temple_velnias → gm_temple_velnias | 0 |
| `synagogue` | `city` | 2 | synagogue → m_synagogue | 0 |
| `aztec_aqueduct` | `city` | 1 | aztec_aqueduct | 0 |
| `chultun` | `city` | 1 | chultun | 0 |
| `observatory` | `city` | 1 | observatory | 0 |
| `meso_market` | `city` | 3 | marketplace → plaza → great_plaza | 0 |
| `meso_palace` | `city` | 3 | palace → palace_complex → acropolis | 2 |
| `temple_pagan` | `city` | 3 | pyramid → great_pyramid → high_temple | 4 |
| `temazcal` | `city` | 1 | temazcal | 0 |
| `ball_court` | `city` | 2 | ball_court → great_ball_court | 2 |
| `skull_rack` | `city` | 1 | skull_rack | 1 |
| `mayan_farms` | `city` | 4 | forest_gardens → wild_harvesting → raised_fields → managed_fallows | 0 |
| `ordo_dominicana` | `city` | 3 | hermit_dom → monast_dom → abbey_dom | 0 |
| `ordo_franciscana` | `city` | 3 | hermit_franc → monast_franc → abbey_franc | 0 |
| `ordo_anchorit` | `city` | 3 | hermit_anchorit → monast_anchorit → abbey_anchorit | 0 |
| `ordo_cenobit` | `city` | 3 | hermit_cenobit → monast_cenobit → abbey_cenobit | 0 |
| `ordo_sufi` | `city` | 3 | hermit_sufi → monast_sufi → abbey_sufi | 0 |
| `ordo_sunnit` | `city` | 3 | hermit_sunnit → monast_sunnit → abbey_sunnit | 0 |
| `punishment` | `city` | 3 | dungeon → execution → torture | 0 |
| `education` | `city` | 2 | scholarium → university | 0 |
| `mercenary_camp` | `castle` | 3 | camp → merc_quarter → merc_barracks | 16 |
| `london1` | `city` | 1 | tower1 | 0 |
| `jerusalem2` | `city` | 1 | dome_rock | 0 |
| `constantinople3` | `city` | 1 | hagia_sophia | 0 |
| `baghdad4` | `city` | 1 | bayt_al_hikma | 0 |
| `mekka5` | `city` | 1 | kaaba | 0 |
| `venecia6` | `city` | 1 | palazzo_ducale | 0 |
| `paris7` | `city` | 1 | notre_dame | 0 |
| `cordoba8` | `city` | 1 | cordoba_mosque | 0 |
| `frankfurt9` | `city` | 1 | roemer | 0 |
| `moscow10` | `city` | 1 | kremlin | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`data/export_descr_unit.txt`（共 **505** 支兵種）

- 兵種分類統計: `infantry/heavy` (92), `cavalry/heavy` (82), `infantry/missile` (68), `infantry/spearmen` (58), `infantry/light` (49), `siege/missile` (46), `cavalry/missile` (32), `infantry/skirmish` (32), `ship/light` (21), `cavalry/light` (13), `cavalry/skirmish` (9), `siege/light` (3)

### 各勢力兵種表

<details><summary><code>armenia</code>（30 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 14 | 2700/270 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 14 | 3000/300 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `S Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `S Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/6/0 | 5 | 765/76 |
| `Southern Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `SE Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 60/1 | 12/3/15/17/6 | 14 | 1604/320 |
| `Turkopoles` | `cavalry/missile` | 32/1 | 6/1/4/14/3 | 11 | 1975/194 |
| `GR Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `GR Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `GR Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `GR Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `ME Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Armount Archers` | `infantry/missile` | 56/1 | 5/1/2/7/0 | 11 | 784/78 |
| `Sepuhhractoi` | `cavalry/heavy` | 32/1 | 14/6/15/19/2 | 15 | 3952/395 |
| `Armenianh Infantry` | `infantry/heavy` | 60/1 | 12/2/6/16/7 | 13 | 1024/102 |
| `Shinakan Zork` | `infantry/light` | 60/1 | 7/2/2/21/4 | 11 | 376/37 |
| `Dismounted Nakharars Lancers` | `infantry/heavy` | 60/1 | 13/3/7/17/7 | 15 | 1872/227 |
| `Nakharars Lancers` | `cavalry/heavy` | 32/1 | 11/12/7/17/5 | 15 | 1824/182 |
| `Arcity Spearmen` | `infantry/spearmen` | 72/1 | 10/3/8/20/8 | 13 | 1410/141 |
| `Armenian Militia` | `infantry/spearmen` | 80/1 | 6/2/1/15/7 | 9 | 880/88 |
| `Latinn Crossbow Militia` | `infantry/missile` | 56/1 | 8/1/5/10/8 | 7 | 860/86 |
| `Aspatak Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/4 | 11 | 1420/142 |
| `Armen Gunners` | `infantry/skirmish` | 56/1 | 10/1/6/13/0 | 9 | 1308/130 |
| `GR Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>aztecs</code>（12 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 14 | 2310/231 |
| `Aztec Peasants` | `infantry/light` | 72/1 | 4/2/1/12/4 | 7 | 180/90 |
| `Aztec Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/16/4 | 11 | 270/125 |
| `Aztec Archers` | `infantry/missile` | 72/1 | 5/1/4/13/4 | 9 | 1370/125 |
| `Aztec Spear Throwers` | `infantry/skirmish` | 72/1 | 9/1/2/13/4 | 9 | 1220/125 |
| `Aztec Warriors` | `infantry/light` | 72/1 | 9/3/4/16/4 | 11 | 1320/155 |
| `Jaguar Warriors` | `infantry/light` | 72/1 | 10/4/4/17/4 | 14 | 1570/185 |
| `Eagle Warriors` | `infantry/light` | 60/1 | 14/7/5/17/0 | 15 | 1490/0 |
| `Cuahchiqueh` | `infantry/heavy` | 60/1 | 11/4/5/17/4 | 15 | 1540/100 |
| `Coyote Priests` | `infantry/light` | 36/1 | 12/4/5/18/4 | 16 | 1480/100 |
| `Arrow Warriors` | `infantry/skirmish` | 56/1 | 8/1/4/17/4 | 8 | 1400/100 |
| `Aztec Bodyguard` | `infantry/heavy` | 16/1 | 13/5/5/21/4 | 18 | 1410/0 |

</details>

<details><summary><code>byzantium</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `S Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `S Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/6/0 | 5 | 765/76 |
| `Southern Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `SE Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Scutatoi Pikemen` | `infantry/spearmen` | 100/1 | 9/1/4/14/0 | 12 | 2265/260 |
| `Acontistae` | `infantry/skirmish` | 56/1 | 7/1/1/10/4 | 9 | 700/70 |
| `Acritae` | `infantry/light` | 60/1 | 13/1/4/14/4 | 9 | 805/80 |
| `Mounted Acritae` | `cavalry/skirmish` | 32/1 | 13/1/3/14/2 | 11 | 1310/130 |
| `Alamanoi` | `infantry/heavy` | 60/1 | 12/2/9/17/6 | 14 | 3085/308 |
| `Archontopoulai` | `cavalry/heavy` | 32/1 | 8/4/11/12/3 | 9 | 2170/210 |
| `Greek Bodyguard` | `cavalry/heavy` | 16/1 | 12/4/17/20/5 | 19 | 1725/172 |
| `Castrophilakae` | `infantry/heavy` | 60/1 | 11/2/9/15/5 | 12 | 2350/235 |
| `Cavalarii` | `cavalry/missile` | 32/1 | 5/1/5/16/2 | 11 | 1890/189 |
| `Contaratoi` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Gasmuli` | `infantry/missile` | 56/1 | 10/2/8/5/0 | 10 | 465/335 |
| `Latin Handgunners` | `infantry/missile` | 56/1 | 14/1/8/13/0 | 8 | 1605/160 |
| `Latinikon` | `cavalry/heavy` | 32/1 | 11/14/12/17/5 | 15 | 3755/375 |
| `Mourtatoi` | `infantry/missile` | 56/1 | 7/1/5/15/4 | 11 | 2700/270 |
| `Pronoiarii` | `cavalry/heavy` | 32/1 | 10/11/11/16/5 | 13 | 3150/315 |
| `Scholarii` | `cavalry/heavy` | 32/1 | 14/6/15/19/2 | 17 | 4080/408 |
| `Scoutatoi` | `infantry/spearmen` | 72/1 | 8/3/6/20/7 | 12 | 1440/144 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 11/2/6/15/7 | 12 | 1740/174 |
| `Siphonatores` | `infantry/missile` | 16/1 | 18/1/9/20/0 | 15 | 1080/108 |
| `Skythikoi` | `cavalry/skirmish` | 32/1 | 6/1/8/16/2 | 11 | 2455/245 |
| `Spartharii tou Vasileos` | `infantry/heavy` | 60/1 | 13/3/11/17/7 | 17 | 2600/260 |
| `Stratiotae` | `cavalry/heavy` | 32/1 | 11/5/3/15/5 | 12 | 2150/215 |
| `Toxotae` | `infantry/skirmish` | 56/1 | 5/1/2/11/4 | 8 | 650/65 |
| `Varangian Guard` | `infantry/heavy` | 60/1 | 15/6/9/18/0 | 15 | 2130/213 |
| `Menaulatoi` | `infantry/spearmen` | 72/1 | 10/4/9/23/0 | 13 | 1350/135 |

</details>

<details><summary><code>denmark</code>（47 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 14 | 2910/291 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 14 | 2000/200 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 11/4/6/16/4 | 15 | 2190/219 |
| `Armored Clergy` | `cavalry/heavy` | 32/1 | 10/4/15/17/4 | 16 | 2415/241 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Scouts` | `cavalry/light` | 32/1 | 9/3/4/2/4 | 11 | 780/78 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Crossbowmen` | `infantry/missile` | 56/1 | 6/1/6/12/0 | 6 | 690/69 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Norse Archers` | `infantry/skirmish` | 56/1 | 5/1/4/13/6 | 11 | 1170/117 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Viking Raiders` | `infantry/light` | 60/1 | 8/3/2/12/6 | 11 | 990/99 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Swordstaff Militia` | `infantry/heavy` | 60/1 | 9/4/7/16/0 | 9 | 825/82 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 11/2/6/16/6 | 12 | 1140/114 |
| `Norse Axemen` | `infantry/heavy` | 60/1 | 15/6/9/17/4 | 15 | 2145/214 |
| `Obudshaer` | `infantry/heavy` | 60/1 | 14/6/13/21/0 | 15 | 2655/265 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 60/1 | 13/3/13/18/6 | 16 | 2700/270 |
| `Dismounted Huscarls` | `infantry/heavy` | 60/1 | 11/4/7/16/6 | 15 | 1580/225 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 60/1 | 10/3/13/17/6 | 14 | 1650/330 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Axemen` | `infantry/heavy` | 60/1 | 12/5/6/15/0 | 12 | 765/152 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>eastern_european</code>（22 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 10/13/17/17/4 | 14 | 3960/396 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 10/13/12/17/4 | 13 | 4405/440 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 11/14/14/19/2 | 14 | 3615/362 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 10/3/7/17/3 | 12 | 1945/188 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 5/1/5/13/0 | 9 | 2395/238 |
| `Slav Mercenaries` | `infantry/light` | 72/1 | 7/2/2/19/6 | 11 | 958/95 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 100/1 | 11/1/2/16/0 | 14 | 3460/460 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 72/1 | 10/4/9/22/7 | 13 | 3556/310 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 13/6/7/19/4 | 15 | 1920/384 |
| `Armenian Archers` | `infantry/missile` | 56/1 | 5/1/2/14/4 | 12 | 1765/172 |
| `Ghazis` | `infantry/light` | 60/1 | 9/3/2/15/4 | 11 | 585/116 |
| `EE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `EE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `EE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `EE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 56/1 | 5/1/2/9/0 | 8 | 1840/180 |
| `Bulgarian Brigands Mercs` | `infantry/skirmish` | 56/1 | 5/1/4/14/4 | 8 | 1405/140 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 100/1 | 12/1/2/16/0 | 14 | 3430/445 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1880/180 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 5/1/2/14/3 | 7 | 2125/224 |
| `EE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>egypt</code>（39 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 4300/430 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 3000/300 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 7/1/2/13/3 | 7 | 720/72 |
| `Bedouin Camel Riders` | `cavalry/missile` | 32/1 | 6/1/2/14/3 | 9 | 1065/212 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 11/4/6/16/3 | 13 | 2145/214 |
| `Mamluk Archers` | `cavalry/skirmish` | 32/1 | 7/1/7/14/2 | 12 | 3780/378 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 11/5/9/17/2 | 15 | 3765/376 |
| `Royal Mamluks` | `cavalry/heavy` | 32/1 | 14/6/13/19/4 | 17 | 5460/546 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 12/6/15/20/0 | 16 | 4010/402 |
| `ME Bodyguard` | `cavalry/heavy` | 16/1 | 14/6/15/20/4 | 18 | 1560/156 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/1 | 13/13/17/21/4 | 19 | 2385/238 |
| `ME Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/7/0 | 5 | 585/58 |
| `Naffatun` | `infantry/missile` | 24/1 | 23/1/7/13/0 | 10 | 795/79 |
| `Desert Archers` | `infantry/missile` | 56/1 | 5/1/2/13/4 | 6 | 1115/111 |
| `Nubian Archers` | `infantry/missile` | 56/1 | 5/1/2/13/4 | 7 | 1095/109 |
| `ME Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/6/0 | 5 | 765/76 |
| `Sudanese Gunners` | `infantry/missile` | 56/1 | 13/1/2/13/0 | 10 | 915/91 |
| `ME Peasants` | `infantry/light` | 80/1 | 2/0/1/7/0 | 7 | 590/59 |
| `Kurdish Javelinmen` | `infantry/skirmish` | 56/1 | 8/1/2/15/6 | 11 | 890/89 |
| `Nubian Spearmen` | `infantry/spearmen` | 72/1 | 10/2/2/21/4 | 13 | 1440/144 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 5/3/1/15/7 | 7 | 590/59 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 72/1 | 10/3/7/21/4 | 13 | 1885/248 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 7/5/1/15/0 | 8 | 375/74 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 6/3/5/14/7 | 9 | 925/92 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/5/16/0 | 9 | 720/72 |
| `Hashishim` | `infantry/heavy` | 36/1 | 15/4/9/22/4 | 17 | 1935/193 |
| `Tabardariyya` | `infantry/heavy` | 60/1 | 15/6/9/18/0 | 16 | 2865/286 |
| `ME Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `ME Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `ME Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `ME Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 11/3/2/17/4 | 11 | 1650/165 |
| `Muslim Swordsmen` | `infantry/light` | 72/1 | 11/3/6/19/4 | 13 | 1220/122 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 13/6/9/18/2 | 15 | 3030/303 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 10/4/9/18/4 | 15 | 2250/225 |
| `ME Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>elo</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Crossbowmen` | `infantry/missile` | 56/1 | 6/1/6/12/0 | 6 | 690/69 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Religious Fanatics` | `infantry/light` | 80/1 | 7/4/1/12/0 | 8 | 440/44 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Noble Knights` | `infantry/heavy` | 60/1 | 14/6/13/18/0 | 16 | 2670/267 |
| `Christian Guard` | `cavalry/heavy` | 32/1 | 11/13/8/18/4 | 14 | 1860/186 |
| `Dismounted Christian Guard` | `infantry/heavy` | 60/1 | 13/3/9/19/4 | 14 | 1650/165 |
| `GR Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `GR Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `GR Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `GR Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `Great Cross` | `siege/light` | 36/1 | 11/3/9/24/7 | 14 | 750/150 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Edessan Guard` | `infantry/heavy` | 60/1 | 14/6/9/17/0 | 15 | 2175/217 |
| `Edessan Squires` | `infantry/heavy` | 60/1 | 10/3/8/17/6 | 14 | 1640/164 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `GR Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>england</code>（50 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `English Knights` | `cavalry/heavy` | 32/1 | 11/14/13/17/4 | 16 | 3495/349 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 9/17/7/18/0 | 13 | 3435/343 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Hobilars` | `cavalry/light` | 32/1 | 10/3/4/16/0 | 12 | 705/140 |
| `Mounted Longbowmen` | `cavalry/missile` | 32/1 | 7/1/5/13/0 | 8 | 2050/205 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Longbowmen` | `infantry/missile` | 56/1 | 5/1/2/11/4 | 6 | 1695/169 |
| `Yeoman Archers` | `infantry/missile` | 56/1 | 6/1/2/12/4 | 9 | 2880/288 |
| `Sherwood Archers` | `infantry/skirmish` | 24/1 | 9/1/5/21/0 | 14 | 2630/250 |
| `Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/6/0 | 5 | 765/76 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Dismounted Longbowmen` | `infantry/skirmish` | 56/1 | 7/1/6/16/4 | 12 | 3225/322 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Levy Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/18/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Armored Swordsmen` | `infantry/heavy` | 60/1 | 12/2/12/17/6 | 14 | 2685/268 |
| `Billmen` | `infantry/heavy` | 60/1 | 12/5/2/15/0 | 12 | 1290/129 |
| `Heavy Billmen` | `infantry/heavy` | 60/1 | 12/5/8/19/0 | 12 | 1845/184 |
| `Bill Militia` | `infantry/heavy` | 60/1 | 9/4/1/12/0 | 8 | 645/64 |
| `Heavy Bill Militia` | `infantry/heavy` | 60/1 | 9/4/7/16/0 | 9 | 885/88 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted English Knights` | `infantry/heavy` | 60/1 | 14/6/13/18/0 | 16 | 2670/267 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `Irish Kerns Mercs` | `infantry/skirmish` | 56/1 | 7/1/2/9/0 | 6 | 620/85 |
| `Welsh Spearmen Mercs` | `infantry/spearmen` | 72/1 | 9/3/2/19/4 | 11 | 1350/135 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Sergeant Swordsmen` | `infantry/light` | 60/1 | 10/2/6/15/6 | 11 | 840/84 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>flanders</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Pavise Crossbow Militia` | `infantry/missile` | 56/1 | 7/1/5/8/8 | 6 | 645/64 |
| `Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/6/0 | 5 | 765/76 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Flemish Pikemen` | `infantry/spearmen` | 100/1 | 10/1/2/15/0 | 13 | 2180/218 |
| `Goedendag Militia` | `infantry/heavy` | 60/1 | 9/4/1/12/0 | 8 | 1140/114 |
| `Armored Goedendag Militia` | `infantry/heavy` | 60/1 | 11/4/7/18/0 | 11 | 1296/126 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Flemish Badelaar Militia` | `infantry/heavy` | 60/1 | 9/2/5/11/6 | 9 | 1212/121 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Noble Knights` | `infantry/heavy` | 60/1 | 14/6/13/18/0 | 16 | 2670/267 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Flemish Merchant Macemen` | `infantry/heavy` | 60/1 | 9/3/13/17/6 | 14 | 1320/132 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>france</code>（56 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Noble Knights` | `cavalry/heavy` | 32/1 | 11/14/15/18/4 | 16 | 3915/391 |
| `Lancers` | `cavalry/heavy` | 32/1 | 11/16/24/21/0 | 17 | 6165/616 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 10/16/21/20/0 | 16 | 5565/556 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 32/1 | 10/11/8/16/5 | 13 | 3650/365 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `French Mounted Archers` | `cavalry/missile` | 32/1 | 5/1/7/13/0 | 8 | 850/155 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Crossbowmen` | `infantry/missile` | 56/1 | 6/1/6/12/0 | 6 | 690/69 |
| `Aventurier` | `infantry/skirmish` | 56/1 | 8/1/8/15/0 | 11 | 1335/133 |
| `Scots Guard` | `infantry/skirmish` | 56/1 | 7/1/13/16/0 | 12 | 1920/192 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Dismounted French Archers` | `infantry/missile` | 56/1 | 5/1/8/13/0 | 9 | 1830/183 |
| `Free Company Longbowmen` | `infantry/missile` | 56/1 | 5/1/6/13/0 | 7 | 1245/248 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Religious Fanatics` | `infantry/light` | 80/1 | 7/4/1/12/0 | 8 | 440/44 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Pikemen` | `infantry/spearmen` | 100/1 | 8/1/2/13/0 | 11 | 2285/228 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Voulgier` | `infantry/heavy` | 60/1 | 13/5/6/20/0 | 13 | 1620/162 |
| `Partisan Militia` | `infantry/heavy` | 60/1 | 9/4/5/16/0 | 9 | 810/81 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 60/1 | 13/3/13/18/6 | 16 | 2700/270 |
| `Dismounted Noble Knights` | `infantry/heavy` | 60/1 | 14/6/13/18/0 | 16 | 2670/267 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Flemish Pikemen Mercs` | `infantry/spearmen` | 100/1 | 10/1/6/14/0 | 11 | 2850/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Sergeant Swordsmen` | `infantry/light` | 60/1 | 10/2/6/15/6 | 11 | 840/84 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>greek</code>（25 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 14 | 2700/270 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 14 | 3000/300 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 10/13/17/17/4 | 14 | 3960/396 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 10/13/12/17/4 | 13 | 4405/440 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 11/14/14/19/2 | 14 | 3615/362 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 10/3/7/17/3 | 12 | 1945/188 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 5/1/5/13/0 | 9 | 2395/238 |
| `Slav Mercenaries` | `infantry/light` | 72/1 | 7/2/2/19/6 | 11 | 958/95 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 100/1 | 11/1/2/16/0 | 14 | 3460/460 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 72/1 | 10/4/9/22/7 | 13 | 3556/310 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 13/6/7/19/4 | 15 | 1920/384 |
| `Armenian Archers` | `infantry/missile` | 56/1 | 5/1/2/14/4 | 12 | 1765/172 |
| `Ghazis` | `infantry/light` | 60/1 | 9/3/2/15/4 | 11 | 585/116 |
| `GR Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `GR Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `GR Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `GR Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 56/1 | 5/1/2/9/0 | 8 | 1840/180 |
| `Bulgarian Brigands Mercs` | `infantry/skirmish` | 56/1 | 5/1/4/14/4 | 8 | 1405/140 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 100/1 | 12/1/2/16/0 | 14 | 3430/445 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1880/180 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 5/1/2/14/3 | 7 | 2125/224 |
| `GR Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>hedjaz</code>（14 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Bedouin Camel Riders` | `cavalry/missile` | 32/1 | 6/1/2/14/3 | 9 | 1065/212 |
| `ME Bodyguard` | `cavalry/heavy` | 16/1 | 14/6/15/20/4 | 18 | 1560/156 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/1 | 13/13/17/21/4 | 19 | 2385/238 |
| `Desert Archers` | `infantry/missile` | 56/1 | 5/1/2/13/4 | 6 | 1115/111 |
| `Abid Al Javelinmenn` | `infantry/skirmish` | 56/1 | 8/1/2/12/7 | 9 | 820/82 |
| `Ahdath Militiaa` | `infantry/spearmen` | 80/1 | 4/1/1/14/7 | 8 | 590/59 |
| `Bedouinspearmen` | `infantry/spearmen` | 72/1 | 8/2/2/19/5 | 12 | 340/155 |
| `Bhevyhr` | `cavalry/heavy` | 32/1 | 13/6/8/18/4 | 15 | 800/185 |
| `Arabc Gunners` | `cavalry/missile` | 32/1 | 18/1/2/16/0 | 12 | 870/225 |
| `Yemani Javelinmen` | `infantry/skirmish` | 56/1 | 8/1/2/12/7 | 9 | 780/75 |
| `Abbysini Tribesmen` | `infantry/light` | 60/1 | 11/2/2/17/4 | 12 | 1260/100 |
| `Jihadawwi'a` | `infantry/light` | 60/1 | 9/5/2/16/0 | 9 | 830/70 |
| `Afarrr Camel Spearmens` | `cavalry/heavy` | 32/1 | 10/5/2/15/4 | 11 | 1460/145 |
| `Arabguard` | `infantry/heavy` | 40/1 | 14/4/8/20/5 | 15 | 1940/200 |

</details>

<details><summary><code>hre</code>（52 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Imperial Knights` | `cavalry/heavy` | 32/1 | 11/14/15/17/4 | 16 | 3885/388 |
| `Gothic Knights` | `cavalry/heavy` | 32/1 | 10/16/24/22/0 | 16 | 5415/541 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Teutonic Knights` | `cavalry/heavy` | 32/1 | 11/14/12/17/4 | 16 | 4335/433 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 32/1 | 10/11/8/16/5 | 13 | 3650/365 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 15/1/8/18/0 | 15 | 3450/345 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/6/8/8 | 7 | 720/72 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Religious Fanatics` | `infantry/light` | 80/1 | 7/4/1/12/0 | 8 | 440/44 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Zweihander` | `infantry/heavy` | 60/1 | 14/5/8/16/0 | 12 | 2400/240 |
| `Forlorn Hope` | `infantry/heavy` | 36/1 | 17/7/9/19/0 | 15 | 1500/250 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 60/1 | 10/4/13/17/6 | 16 | 2520/252 |
| `Dismounted Gothic Knights` | `infantry/heavy` | 60/1 | 16/6/19/18/0 | 16 | 3540/354 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 60/1 | 10/3/13/17/6 | 14 | 1650/330 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Swabian Swordsmen` | `infantry/heavy` | 60/1 | 13/5/6/15/0 | 11 | 840/84 |
| `Dismounted Teutonic Knights` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 14/4/9/19/6 | 17 | 2880/288 |
| `Ritterbruder` | `cavalry/heavy` | 32/1 | 12/12/12/19/4 | 17 | 3690/369 |
| `Halbbruder` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 14 | 2710/315 |
| `Dismounted Halbbruder` | `infantry/heavy` | 60/1 | 13/6/9/20/0 | 14 | 1630/255 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>hungary</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 3000/300 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 12/6/13/17/4 | 16 | 3525/352 |
| `Royal Banderium` | `cavalry/heavy` | 32/1 | 11/16/18/19/4 | 17 | 5970/597 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Hussars` | `cavalry/light` | 32/1 | 9/11/5/15/4 | 12 | 1800/180 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 5/1/4/13/0 | 8 | 1695/169 |
| `Hungarian Nobles` | `cavalry/missile` | 32/1 | 7/1/6/17/2 | 13 | 2910/291 |
| `S Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Crossbowmen` | `infantry/missile` | 56/1 | 6/1/6/12/0 | 6 | 690/69 |
| `Pavise Crossbow Militia` | `infantry/missile` | 56/1 | 7/1/5/8/8 | 6 | 645/64 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Bosnian Archers` | `infantry/missile` | 56/1 | 5/1/2/11/5 | 6 | 1140/114 |
| `EE Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Slav Levies` | `infantry/light` | 72/1 | 7/1/2/16/6 | 11 | 555/55 |
| `Croat Axemen` | `infantry/light` | 60/1 | 11/5/4/14/0 | 11 | 795/79 |
| `Transilvanian Peasants` | `infantry/light` | 60/1 | 7/4/1/13/0 | 7 | 420/42 |
| `EE Town Militia` | `infantry/light` | 80/1 | 4/1/1/15/7 | 8 | 500/50 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Pavise Spearmen` | `infantry/spearmen` | 72/1 | 9/3/6/18/8 | 12 | 930/93 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Battlefield Assassins` | `infantry/light` | 36/1 | 14/4/4/19/6 | 15 | 1650/165 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 60/1 | 13/3/13/18/6 | 16 | 2730/273 |
| `EE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `EE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `EE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `EE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `EE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `EE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `EE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `CE Wagon Fort` | `infantry/missile` | 60/1 | 10/1/4/16/0 | 11 | 1250/150 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `EE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>ireland</code>（37 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 14 | 2910/291 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 14 | 2000/200 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Javelinmen` | `infantry/skirmish` | 56/1 | 7/1/2/13/4 | 8 | 690/69 |
| `Viking Raiders` | `infantry/light` | 60/1 | 8/3/2/12/6 | 11 | 990/99 |
| `Irish Kerns` | `infantry/skirmish` | 56/1 | 7/1/2/9/0 | 7 | 480/48 |
| `Highland Nobles` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 14 | 1470/147 |
| `Galloglaich` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1005/100 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Irish Mounted Bodyguard` | `cavalry/skirmish` | 36/1 | 15/1/5/21/4 | 18 | 2176/217 |
| `Irish Bowmen` | `infantry/missile` | 56/1 | 5/1/4/13/4 | 8 | 724/72 |
| `Irish Archers` | `infantry/missile` | 56/1 | 5/1/6/17/4 | 13 | 1104/110 |
| `Calivermen` | `infantry/missile` | 56/1 | 13/1/6/16/0 | 12 | 1590/159 |
| `Irish Spearmen` | `infantry/spearmen` | 60/1 | 13/1/2/16/4 | 11 | 1260/126 |
| `Irish Pikemen` | `infantry/spearmen` | 100/1 | 9/1/2/14/0 | 12 | 1200/120 |
| `Irish Swordsmen` | `infantry/light` | 60/1 | 12/1/2/12/6 | 9 | 776/76 |
| `Cruitearan Gorm` | `infantry/light` | 56/1 | 12/1/2/15/7 | 12 | 1084/108 |
| `Irish Hammermen` | `infantry/heavy` | 60/1 | 12/4/9/18/5 | 15 | 2664/266 |
| `Irish Warrior Monks` | `infantry/heavy` | 25/1 | 12/4/7/17/7 | 15 | 3150/315 |
| `Irish Scouts` | `cavalry/missile` | 32/1 | 4/1/2/16/0 | 11 | 1072/107 |
| `Irish Missile Cavalry` | `cavalry/missile` | 32/1 | 6/1/7/17/0 | 12 | 2100/210 |
| `Irish Cavalry` | `cavalry/skirmish` | 32/1 | 8/1/4/14/3 | 9 | 1632/163 |
| `Irish Heavy Cavalry` | `cavalry/missile` | 32/1 | 13/2/6/17/4 | 15 | 1868/186 |
| `Mounted Calivermen` | `cavalry/missile` | 32/1 | 13/1/7/16/0 | 12 | 2152/215 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>kiev</code>（31 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 11 | 3300/330 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 11 | 3480/348 |
| `Druzhina` | `cavalry/heavy` | 32/1 | 12/5/8/16/5 | 13 | 1395/139 |
| `Tsars Guard` | `cavalry/heavy` | 32/1 | 14/6/15/17/5 | 17 | 4845/484 |
| `EE Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/4/3/13/4 | 10 | 810/81 |
| `EE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/10/18/4 | 17 | 1590/159 |
| `EE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/15/21/2 | 19 | 2400/240 |
| `Kazaks` | `cavalry/missile` | 32/1 | 5/1/4/11/0 | 5 | 1215/121 |
| `Boyar Sons` | `cavalry/missile` | 32/1 | 13/1/6/15/4 | 14 | 2010/201 |
| `Dvor Cavalry` | `cavalry/missile` | 32/1 | 7/1/13/15/5 | 12 | 3975/397 |
| `Cossack Cavalry` | `cavalry/missile` | 32/1 | 5/1/2/13/3 | 9 | 1680/168 |
| `EE Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Cossack Musketeers` | `infantry/missile` | 56/1 | 18/1/2/13/0 | 10 | 1350/135 |
| `EE Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/7/6 | 6 | 735/73 |
| `EE Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/3/11/0 | 6 | 480/48 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `EE Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/4/1/12/0 | 8 | 510/51 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `EE Spearmen` | `infantry/spearmen` | 72/1 | 8/3/4/18/7 | 11 | 990/99 |
| `Berdiche Axemen` | `infantry/heavy` | 60/1 | 14/6/9/17/0 | 14 | 1470/147 |
| `Norse Swordsmen_2` | `infantry/heavy` | 60/1 | 11/2/8/16/6 | 12 | 1300/130 |
| `Dismounted Druchima` | `infantry/heavy` | 60/1 | 12/2/10/16/7 | 13 | 1965/196 |
| `Dismounted Boyar Sons` | `infantry/heavy` | 60/1 | 11/4/11/17/7 | 16 | 2875/287 |
| `Dismounted Dvor` | `infantry/skirmish` | 60/1 | 7/1/9/15/7 | 12 | 2550/255 |
| `EE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Gulay Gorod` | `infantry/missile` | 56/1 | 9/1/4/16/0 | 11 | 1736/173 |
| `Axemen` | `infantry/heavy` | 60/1 | 12/5/6/15/0 | 12 | 765/152 |

</details>

<details><summary><code>lit</code>（50 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 11 | 3300/330 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Polish Retainers` | `cavalry/heavy` | 32/1 | 9/11/7/16/4 | 12 | 2010/201 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Hussars` | `cavalry/light` | 32/1 | 9/11/5/15/4 | 12 | 1800/180 |
| `EE Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `EE Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/3/11/0 | 6 | 480/48 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Dismounted Lithuanian Cavalry` | `infantry/missile` | 56/1 | 5/1/2/12/6 | 7 | 1080/108 |
| `EE Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/4/1/12/0 | 8 | 510/51 |
| `EE Town Militia` | `infantry/light` | 80/1 | 4/1/1/15/7 | 8 | 500/50 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `EE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `EE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `EE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `CE Wagon Fort` | `infantry/missile` | 60/1 | 10/1/4/16/0 | 11 | 1250/150 |
| `Ruthenian Archers` | `infantry/missile` | 56/1 | 5/1/8/15/5 | 13 | 1300/130 |
| `Ducal Axe` | `infantry/heavy` | 72/1 | 13/6/9/16/0 | 13 | 945/94 |
| `Lithuanian Noble Sons` | `infantry/heavy` | 60/1 | 14/1/9/16/6 | 15 | 1410/141 |
| `Noble Sons Cavalry` | `cavalry/heavy` | 32/1 | 14/1/8/16/4 | 15 | 2130/213 |
| `Baltic Hunters` | `infantry/missile` | 56/1 | 5/1/6/10/0 | 7 | 1050/105 |
| `Baltic Spearmen` | `infantry/spearmen` | 72/1 | 8/2/4/14/7 | 9 | 645/64 |
| `Ducal Cavalry` | `cavalry/heavy` | 32/1 | 11/5/7/15/4 | 12 | 1245/124 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 5/1/4/13/4 | 9 | 945/94 |
| `Letts Crossbowmen` | `infantry/missile` | 56/1 | 6/1/4/11/0 | 7 | 1230/120 |
| `Baltic Raiders` | `infantry/light` | 72/1 | 13/1/4/13/7 | 11 | 620/80 |
| `Lithuanian Axemen` | `infantry/light` | 60/1 | 9/3/6/14/6 | 12 | 645/64 |
| `Ducal Sword Infantry` | `infantry/heavy` | 60/1 | 11/2/7/15/6 | 12 | 1500/150 |
| `Noble Inf` | `infantry/heavy` | 60/1 | 14/3/9/18/7 | 16 | 2400/240 |
| `Lithuanian Skirmishers` | `infantry/skirmish` | 56/1 | 6/1/3/10/0 | 5 | 400/40 |
| `Lit Bodyguard` | `cavalry/heavy` | 16/1 | 15/7/8/20/4 | 18 | 2036/203 |
| `Lithuania Regular swordsmans` | `infantry/heavy` | 60/1 | 13/3/9/16/7 | 13 | 2385/238 |
| `Lithuanian Gunmans` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 9 | 1395/139 |
| `Lithuanian Archers` | `infantry/missile` | 56/1 | 5/1/8/13/0 | 8 | 1170/117 |
| `Lithuanian Regular Crossbowmans` | `infantry/missile` | 56/1 | 8/1/8/16/0 | 11 | 1090/109 |
| `Lithuanian Regular Spearmans` | `infantry/spearmen` | 72/1 | 10/3/9/22/7 | 13 | 930/93 |
| `Lithuanian Regular Cavalry` | `cavalry/heavy` | 32/1 | 12/5/9/16/5 | 13 | 2010/201 |
| `EE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `Shooters` | `infantry/missile` | 48/5 | 40/2/17/6/0 | 20 | 650/150 |
| `Late Bodyguard` | `cavalry/heavy` | 12/100 | 30/30/50/7/3 | 99 | 870/250 |
| `Gothic Gunner` | `cavalry/missile` | 32/5 | 30/30/17/6/0 | 19 | 920/250 |
| `Archer Cavalry` | `cavalry/missile` | 32/1 | 10/3/5/4/4 | 15 | 840/185 |
| `Scots mercenary` | `infantry/missile` | 48/1 | 19/3/8/5/0 | 17 | 800/175 |
| `bismark` | `ship/light` | 60/1 | 350/0/0/350/0 | 11 | 2200/450 |
| `LIT Cannon` | `siege/missile` | 48/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>middle_eastern</code>（17 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 14 | 2310/231 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 10/13/17/17/4 | 14 | 3960/396 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 10/13/12/17/4 | 13 | 4405/440 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 11/14/14/19/2 | 14 | 3615/362 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 10/3/7/17/3 | 12 | 1945/188 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 5/1/5/13/0 | 9 | 2395/238 |
| `Slav Mercenaries` | `infantry/light` | 72/1 | 7/2/2/19/6 | 11 | 958/95 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 100/1 | 11/1/2/16/0 | 14 | 3460/460 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 72/1 | 10/4/9/22/7 | 13 | 3556/310 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 13/6/7/19/4 | 15 | 1920/384 |
| `Armenian Archers` | `infantry/missile` | 56/1 | 5/1/2/14/4 | 12 | 1765/172 |
| `Ghazis` | `infantry/light` | 60/1 | 9/3/2/15/4 | 11 | 585/116 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 56/1 | 5/1/2/9/0 | 8 | 1840/180 |
| `Bulgarian Brigands Mercs` | `infantry/skirmish` | 56/1 | 5/1/4/14/4 | 8 | 1405/140 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 100/1 | 12/1/2/16/0 | 14 | 3430/445 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1880/180 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 5/1/2/14/3 | 7 | 2125/224 |

</details>

<details><summary><code>milan</code>（52 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 14 | 2460/246 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 9/13/13/16/4 | 13 | 1785/178 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 9/17/14/18/0 | 15 | 3480/348 |
| `Famiglia Ducale` | `cavalry/heavy` | 32/1 | 10/16/20/20/0 | 16 | 5415/541 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/12/6/14/4 | 10 | 1035/103 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Genoese Crossbowmen` | `infantry/missile` | 56/1 | 10/1/9/11/8 | 11 | 1920/182 |
| `Genoese Crossbow Militia` | `infantry/missile` | 56/1 | 8/1/8/8/8 | 7 | 645/124 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Musketeers` | `infantry/missile` | 56/1 | 17/1/4/13/0 | 8 | 1680/168 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Religious Fanatics` | `infantry/light` | 80/1 | 7/4/1/12/0 | 8 | 440/44 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Italian Militia` | `infantry/light` | 80/1 | 5/1/1/15/7 | 8 | 700/70 |
| `Italian Spear Militia` | `infantry/spearmen` | 80/1 | 6/2/3/15/7 | 9 | 1155/115 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Italian MAA` | `infantry/heavy` | 60/1 | 11/2/13/16/6 | 13 | 1440/144 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 13/2/15/18/6 | 16 | 3165/316 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 60/1 | 10/3/13/17/6 | 14 | 1650/330 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Carroccio Standard M` | `siege/light` | 36/1 | 11/4/9/24/7 | 14 | 1125/112 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Sergeant Swordsmen` | `infantry/light` | 60/1 | 10/2/6/15/6 | 11 | 840/84 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Pisan and Geonese sailors` | `infantry/light` | 72/1 | 6/5/1/13/0 | 7 | 975/97 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>mongols</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 12/6/15/20/0 | 16 | 4010/402 |
| `ME Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/7/0 | 5 | 585/58 |
| `Naffatun` | `infantry/missile` | 24/1 | 23/1/7/13/0 | 10 | 795/79 |
| `ME Peasants` | `infantry/light` | 80/1 | 2/0/1/7/0 | 7 | 590/59 |
| `ME Town Militia` | `infantry/spearmen` | 80/1 | 4/2/1/15/7 | 7 | 468/46 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 5/3/1/15/7 | 7 | 590/59 |
| `ME Levy Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/17/7 | 11 | 540/54 |
| `Mongol Horse Archers` | `cavalry/missile` | 32/1 | 7/1/8/12/3 | 9 | 1680/84 |
| `Mongol Light Lancers` | `cavalry/light` | 32/1 | 12/4/8/16/3 | 13 | 1605/80 |
| `Mongol Heavy Archers` | `cavalry/skirmish` | 32/1 | 7/1/11/14/3 | 13 | 2865/143 |
| `Mongol Heavy Lancers` | `cavalry/heavy` | 32/1 | 12/4/15/16/3 | 15 | 3675/184 |
| `Khan's Guard` | `cavalry/heavy` | 32/1 | 12/4/17/17/3 | 16 | 4815/242 |
| `Mongol Foot Archers` | `infantry/missile` | 56/1 | 7/1/2/10/5 | 8 | 1665/83 |
| `Mongol Infantry` | `infantry/heavy` | 56/1 | 10/4/11/16/7 | 15 | 1725/86 |
| `Mongol Bodyguard` | `cavalry/heavy` | 16/1 | 15/7/17/21/3 | 19 | 1530/153 |
| `Dismounted Archers` | `infantry/missile` | 56/1 | 7/1/8/11/5 | 9 | 1695/84 |
| `Dismounted Light Lancers` | `infantry/spearmen` | 72/1 | 10/3/8/22/5 | 13 | 1515/76 |
| `Dismounted Heavy Archers` | `infantry/skirmish` | 56/1 | 7/1/11/16/5 | 13 | 2445/122 |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | 72/1 | 11/4/11/26/5 | 15 | 2340/117 |
| `AS Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `AS Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `AS Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `AS Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>moors</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 4300/430 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 3000/300 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 7/1/2/13/3 | 7 | 720/72 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 11/4/6/16/3 | 13 | 2145/214 |
| `Granadine Jinetes` | `cavalry/skirmish` | 32/1 | 8/1/6/14/3 | 11 | 1020/102 |
| `Granadine Lancers` | `cavalry/heavy` | 32/1 | 11/13/6/18/4 | 15 | 3030/303 |
| `Christian Guard` | `cavalry/heavy` | 32/1 | 11/13/8/18/4 | 14 | 1860/186 |
| `Granadine CB Cav` | `cavalry/missile` | 32/1 | 6/1/5/13/0 | 9 | 1005/100 |
| `Camel Gunners` | `cavalry/missile` | 32/1 | 17/1/2/16/0 | 12 | 900/90 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 12/5/2/17/4 | 13 | 1035/103 |
| `ME Bodyguard` | `cavalry/heavy` | 16/1 | 14/6/15/20/4 | 18 | 1560/156 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/1 | 13/13/17/21/4 | 19 | 2385/238 |
| `Desert Archers` | `infantry/missile` | 56/1 | 5/1/2/13/4 | 6 | 1115/111 |
| `ME Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/6/13/0 | 9 | 1605/160 |
| `Sudanese Gunners` | `infantry/missile` | 56/1 | 13/1/2/13/0 | 10 | 915/91 |
| `Sudanese Javelinmen` | `infantry/skirmish` | 56/1 | 8/1/2/12/7 | 9 | 465/92 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 56/1 | 5/1/1/10/0 | 5 | 375/37 |
| `ME Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/5/10/0 | 5 | 609/60 |
| `ME Peasants` | `infantry/light` | 80/1 | 2/0/1/7/0 | 7 | 590/59 |
| `Nubian Spearmen` | `infantry/spearmen` | 72/1 | 10/2/2/21/4 | 13 | 1440/144 |
| `ME Town Militia` | `infantry/spearmen` | 80/1 | 4/2/1/15/7 | 7 | 468/46 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 5/3/1/15/7 | 7 | 590/59 |
| `Berber Spearmen` | `infantry/spearmen` | 72/1 | 8/2/2/20/4 | 12 | 645/64 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 72/1 | 10/3/2/24/4 | 14 | 1455/145 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 72/1 | 10/3/7/21/4 | 13 | 1885/248 |
| `Dismounted Tuareg` | `infantry/spearmen` | 60/1 | 12/4/2/20/7 | 14 | 1988/198 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 7/5/1/15/0 | 8 | 375/74 |
| `Hashishim` | `infantry/heavy` | 36/1 | 15/4/9/22/4 | 17 | 1935/193 |
| `Urban Militia` | `infantry/heavy` | 60/1 | 8/2/5/13/6 | 9 | 825/82 |
| `Dismounted Christian Guard` | `infantry/heavy` | 60/1 | 13/3/9/19/4 | 14 | 1650/165 |
| `ME Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `ME Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `ME Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `ME Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 11/3/2/17/4 | 11 | 1650/165 |
| `Andalusian Infantry` | `infantry/spearmen` | 72/1 | 11/4/9/24/7 | 14 | 960/192 |
| `Muslim Swordsmen` | `infantry/light` | 72/1 | 11/3/6/19/4 | 13 | 1220/122 |
| `ME Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>northern_european</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 11 | 3300/330 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 10/13/17/17/4 | 14 | 3960/396 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 10/13/12/17/4 | 13 | 4405/440 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 11/14/14/19/2 | 14 | 3615/362 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 10/3/7/17/3 | 12 | 1945/188 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 5/1/5/13/0 | 9 | 2395/238 |
| `Slav Mercenaries` | `infantry/light` | 72/1 | 7/2/2/19/6 | 11 | 958/95 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 100/1 | 11/1/2/16/0 | 14 | 3460/460 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 72/1 | 10/4/9/22/7 | 13 | 3556/310 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 13/6/7/19/4 | 15 | 1920/384 |
| `Armenian Archers` | `infantry/missile` | 56/1 | 5/1/2/14/4 | 12 | 1765/172 |
| `Ghazis` | `infantry/light` | 60/1 | 9/3/2/15/4 | 11 | 585/116 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 56/1 | 5/1/2/9/0 | 8 | 1840/180 |
| `Bulgarian Brigands Mercs` | `infantry/skirmish` | 56/1 | 5/1/4/14/4 | 8 | 1405/140 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 100/1 | 12/1/2/16/0 | 14 | 3430/445 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1880/180 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 5/1/2/14/3 | 7 | 2125/224 |

</details>

<details><summary><code>norway</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 14 | 2910/291 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 14 | 2000/200 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 11/4/6/16/4 | 15 | 2190/219 |
| `Armored Clergy` | `cavalry/heavy` | 32/1 | 10/4/15/17/4 | 16 | 2415/241 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Crossbowmen` | `infantry/missile` | 56/1 | 6/1/6/12/0 | 6 | 690/69 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Norse Archers` | `infantry/skirmish` | 56/1 | 5/1/4/13/6 | 11 | 1170/117 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Viking Raiders` | `infantry/light` | 60/1 | 8/3/2/12/6 | 11 | 990/99 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Swordstaff Militia` | `infantry/heavy` | 60/1 | 9/4/7/16/0 | 9 | 825/82 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 11/2/6/16/6 | 12 | 1140/114 |
| `Obudshaer` | `infantry/heavy` | 60/1 | 14/6/13/21/0 | 15 | 2655/265 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 60/1 | 13/3/13/18/6 | 16 | 2700/270 |
| `Dismounted Huscarls` | `infantry/heavy` | 60/1 | 11/4/7/16/6 | 15 | 1580/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Sami Axemen` | `infantry/heavy` | 60/1 | 14/6/9/17/0 | 14 | 1365/136 |
| `Gotland Footmen` | `infantry/heavy` | 60/1 | 17/6/9/19/0 | 16 | 2325/232 |
| `Svenner` | `cavalry/light` | 32/1 | 9/3/4/16/0 | 11 | 765/76 |
| `Peasant Spearmen` | `infantry/spearmen` | 72/1 | 5/2/1/14/6 | 8 | 655/65 |
| `Theigns` | `infantry/spearmen` | 72/1 | 10/3/8/22/7 | 13 | 1150/115 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>papal_states</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 14 | 2460/246 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 9/13/13/16/4 | 13 | 1785/178 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 9/17/14/18/0 | 15 | 3480/348 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/12/6/14/4 | 10 | 1035/103 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/6/8/8 | 7 | 720/72 |
| `Pavise Crossbow Militia` | `infantry/missile` | 56/1 | 7/1/5/8/8 | 6 | 645/64 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Religious Fanatics` | `infantry/light` | 80/1 | 7/4/1/12/0 | 8 | 440/44 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Italian Militia` | `infantry/light` | 80/1 | 5/1/1/15/7 | 8 | 700/70 |
| `Italian Spear Militia` | `infantry/spearmen` | 80/1 | 6/2/3/15/7 | 9 | 1155/115 |
| `Papal Guard` | `infantry/spearmen` | 72/1 | 12/4/7/26/7 | 15 | 1785/178 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Italian MAA` | `infantry/heavy` | 60/1 | 11/2/13/16/6 | 13 | 1440/144 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 13/2/15/18/6 | 16 | 3165/316 |
| `Swiss Guard` | `infantry/heavy` | 60/1 | 15/7/9/22/0 | 16 | 3300/330 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `Great Cross` | `siege/light` | 36/1 | 11/3/9/24/7 | 14 | 750/150 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Sergeant Swordsmen` | `infantry/light` | 60/1 | 10/2/6/15/6 | 11 | 840/84 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Pisan and Geonese sailors` | `infantry/light` | 72/1 | 6/5/1/13/0 | 7 | 975/97 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>poland</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 11 | 3300/330 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Druzhina` | `cavalry/heavy` | 32/1 | 12/5/8/16/5 | 13 | 1395/139 |
| `Polish Nobles` | `cavalry/heavy` | 32/1 | 13/1/6/16/5 | 14 | 2445/244 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Polish Guard` | `cavalry/heavy` | 32/1 | 11/16/18/19/4 | 17 | 5970/597 |
| `Polish Retainers` | `cavalry/heavy` | 32/1 | 9/11/7/16/4 | 12 | 2010/201 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Hussars` | `cavalry/light` | 32/1 | 9/11/5/15/4 | 12 | 1800/180 |
| `Polish Shooters` | `cavalry/missile` | 32/1 | 6/1/4/13/4 | 9 | 825/82 |
| `EE Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `EE Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/3/11/0 | 6 | 480/48 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `EE Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/4/1/12/0 | 8 | 510/51 |
| `EE Town Militia` | `infantry/light` | 80/1 | 4/1/1/15/7 | 8 | 500/50 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `EE Spearmen` | `infantry/spearmen` | 72/1 | 8/3/4/18/7 | 11 | 990/99 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Dismounted Polish Knights` | `infantry/heavy` | 60/1 | 13/3/13/18/6 | 16 | 2730/273 |
| `Dismounted Polish Nobles` | `infantry/heavy` | 60/1 | 13/1/9/17/6 | 14 | 2565/256 |
| `EE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `EE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `EE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `EE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `EE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `EE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `CE Wagon Fort` | `infantry/missile` | 60/1 | 10/1/4/16/0 | 11 | 1250/150 |
| `Hussites` | `infantry/missile` | 56/1 | 8/1/6/16/0 | 11 | 1680/168 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `EE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>portugal</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 11 | 3450/345 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 11 | 6600/660 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Portuguese Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 11/14/8/19/3 | 15 | 3150/315 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Knights of Santiago` | `cavalry/heavy` | 32/1 | 12/14/9/19/4 | 16 | 3960/396 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/1/4/15/4 | 11 | 810/81 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/6/8/8 | 7 | 720/72 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Musketeers` | `infantry/missile` | 56/1 | 17/1/4/13/0 | 8 | 1680/168 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Portuguese Arquebusiers` | `infantry/skirmish` | 56/1 | 14/1/6/16/0 | 12 | 1230/123 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Lusitanian Javelinmen` | `infantry/skirmish` | 56/1 | 8/1/2/15/4 | 11 | 990/99 |
| `Almughavars` | `infantry/light` | 56/1 | 13/1/2/20/4 | 13 | 1035/103 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 8/1/5/13/5 | 9 | 705/70 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Aventuros` | `infantry/spearmen` | 100/1 | 11/1/6/16/0 | 14 | 2900/290 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Conquistadores` | `infantry/heavy` | 60/1 | 13/3/9/19/5 | 15 | 2550/255 |
| `Dismounted Portuguese Knights` | `infantry/heavy` | 60/1 | 14/6/13/18/0 | 16 | 2670/267 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 14/4/9/19/6 | 16 | 3090/309 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>russia</code>（31 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 11 | 3300/330 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 11 | 3480/348 |
| `Druzhina` | `cavalry/heavy` | 32/1 | 12/5/8/16/5 | 13 | 1395/139 |
| `Tsars Guard` | `cavalry/heavy` | 32/1 | 14/6/15/17/5 | 17 | 4845/484 |
| `EE Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/4/3/13/4 | 10 | 810/81 |
| `EE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/10/18/4 | 17 | 1590/159 |
| `EE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/15/21/2 | 19 | 2400/240 |
| `Kazaks` | `cavalry/missile` | 32/1 | 5/1/4/11/0 | 5 | 1215/121 |
| `Boyar Sons` | `cavalry/missile` | 32/1 | 13/1/6/15/4 | 14 | 2010/201 |
| `Dvor Cavalry` | `cavalry/missile` | 32/1 | 7/1/13/15/5 | 12 | 3975/397 |
| `Cossack Cavalry` | `cavalry/missile` | 32/1 | 5/1/2/13/3 | 9 | 1680/168 |
| `EE Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Cossack Musketeers` | `infantry/missile` | 56/1 | 18/1/2/13/0 | 10 | 1350/135 |
| `EE Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/7/6 | 6 | 735/73 |
| `EE Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/3/11/0 | 6 | 480/48 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `EE Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/4/1/12/0 | 8 | 510/51 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `EE Spearmen` | `infantry/spearmen` | 72/1 | 8/3/4/18/7 | 11 | 990/99 |
| `Berdiche Axemen` | `infantry/heavy` | 60/1 | 14/6/9/17/0 | 14 | 1470/147 |
| `Norse Swordsmen_2` | `infantry/heavy` | 60/1 | 11/2/8/16/6 | 12 | 1300/130 |
| `Dismounted Druchima` | `infantry/heavy` | 60/1 | 12/2/10/16/7 | 13 | 1965/196 |
| `Dismounted Boyar Sons` | `infantry/heavy` | 60/1 | 11/4/11/17/7 | 16 | 2875/287 |
| `Dismounted Dvor` | `infantry/skirmish` | 60/1 | 7/1/9/15/7 | 12 | 2550/255 |
| `EE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Gulay Gorod` | `infantry/missile` | 56/1 | 9/1/4/16/0 | 11 | 1736/173 |
| `Axemen` | `infantry/heavy` | 60/1 | 12/5/6/15/0 | 12 | 765/152 |

</details>

<details><summary><code>scotland</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Border Horse` | `cavalry/light` | 32/1 | 10/3/4/17/0 | 12 | 780/156 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Yeoman Archers` | `infantry/missile` | 56/1 | 6/1/2/12/4 | 9 | 2880/288 |
| `Highland Archers` | `infantry/skirmish` | 56/1 | 5/1/2/11/4 | 6 | 765/76 |
| `Noble Highland Archers` | `infantry/skirmish` | 56/1 | 6/3/7/15/4 | 13 | 1590/159 |
| `Mercenary Arquebusiers` | `infantry/missile` | 56/1 | 13/1/6/12/0 | 7 | 1615/162 |
| `Free Company Longbowmen` | `infantry/missile` | 56/1 | 5/1/6/13/0 | 7 | 1245/248 |
| `Highland Rabble` | `infantry/light` | 80/1 | 3/1/1/10/0 | 8 | 590/59 |
| `Highlanders` | `infantry/light` | 72/1 | 8/3/2/14/4 | 11 | 975/97 |
| `Highland Pikemen` | `infantry/spearmen` | 100/1 | 9/1/2/13/0 | 11 | 1440/144 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Scots Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 850/85 |
| `Heavy Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/11/13/0 | 10 | 1425/142 |
| `Noble Pikemen` | `infantry/spearmen` | 100/1 | 10/1/13/16/0 | 13 | 3730/373 |
| `Heavy Billmen` | `infantry/heavy` | 60/1 | 12/5/8/19/0 | 12 | 1845/184 |
| `Highland Nobles` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 14 | 1470/147 |
| `Noble Swordsmen` | `infantry/heavy` | 60/1 | 13/4/15/18/6 | 15 | 2685/268 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>sicily</code>（47 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 14 | 2460/246 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Norman Knights` | `cavalry/heavy` | 32/1 | 11/14/9/18/4 | 15 | 3810/381 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/12/6/14/4 | 10 | 1035/103 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `S Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/6/8/8 | 7 | 720/72 |
| `Pavise Crossbow Militia` | `infantry/missile` | 56/1 | 7/1/5/8/8 | 6 | 645/64 |
| `Sicilian Muslim Archers` | `infantry/missile` | 56/1 | 6/1/4/13/0 | 8 | 1140/114 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Southern Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Sword and Buckler Men` | `infantry/light` | 60/1 | 11/2/6/16/5 | 12 | 2250/225 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Italian Militia` | `infantry/light` | 80/1 | 5/1/1/15/7 | 8 | 700/70 |
| `Italian Spear Militia` | `infantry/spearmen` | 80/1 | 6/2/3/15/7 | 9 | 1155/115 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Dismounted Italian MAA` | `infantry/heavy` | 60/1 | 11/2/13/16/6 | 13 | 1440/144 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 13/2/15/18/6 | 16 | 3165/316 |
| `Dismounted Norman Knights` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 15 | 3105/310 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Sergeant Swordsmen` | `infantry/light` | 60/1 | 10/2/6/15/6 | 11 | 840/84 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Pisan and Geonese sailors` | `infantry/light` | 72/1 | 6/5/1/13/0 | 7 | 975/97 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>slave</code>（189 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 14 | 2610/261 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 14 | 3960/392 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 1800/280 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Norman Knights` | `cavalry/heavy` | 32/1 | 11/14/9/18/4 | 15 | 3810/381 |
| `English Knights` | `cavalry/heavy` | 32/1 | 11/14/13/17/4 | 16 | 3495/349 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Imperial Knights` | `cavalry/heavy` | 32/1 | 11/14/15/17/4 | 16 | 3885/388 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 9/13/13/16/4 | 13 | 1785/178 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 12/6/13/17/4 | 16 | 3525/352 |
| `Polish Nobles` | `cavalry/heavy` | 32/1 | 13/1/6/16/5 | 14 | 2445/244 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 11/4/6/16/4 | 15 | 2190/219 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 32/1 | 10/11/8/16/5 | 13 | 3650/365 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 10/13/17/17/4 | 14 | 3960/396 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 10/13/12/17/4 | 13 | 4405/440 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 11/14/14/19/2 | 14 | 3615/362 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Border Horse` | `cavalry/light` | 32/1 | 10/3/4/17/0 | 12 | 780/156 |
| `Hobilars` | `cavalry/light` | 32/1 | 10/3/4/16/0 | 12 | 705/140 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 10/3/7/17/3 | 12 | 1945/188 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/1/4/15/4 | 11 | 810/81 |
| `Kazaks` | `cavalry/missile` | 32/1 | 5/1/4/11/0 | 5 | 1215/121 |
| `Boyar Sons` | `cavalry/missile` | 32/1 | 13/1/6/15/4 | 14 | 2010/201 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 5/1/4/13/0 | 8 | 1695/169 |
| `Polish Shooters` | `cavalry/missile` | 32/1 | 6/1/4/13/4 | 9 | 825/82 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 5/1/5/13/0 | 9 | 2395/238 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `S Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `S Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/6/0 | 5 | 765/76 |
| `Longbowmen` | `infantry/missile` | 56/1 | 5/1/2/11/4 | 6 | 1695/169 |
| `Highland Archers` | `infantry/skirmish` | 56/1 | 5/1/2/11/4 | 6 | 765/76 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Crossbowmen` | `infantry/missile` | 56/1 | 6/1/6/12/0 | 6 | 690/69 |
| `Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/6/8/8 | 7 | 720/72 |
| `Pavise Crossbow Militia` | `infantry/missile` | 56/1 | 7/1/5/8/8 | 6 | 645/64 |
| `Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/6/0 | 5 | 765/76 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Sicilian Muslim Archers` | `infantry/missile` | 56/1 | 6/1/4/13/0 | 8 | 1140/114 |
| `EE Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `EE Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/7/6 | 6 | 735/73 |
| `EE Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/3/11/0 | 6 | 480/48 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/8/9/8 | 7 | 1625/164 |
| `Mercenary Arquebusiers` | `infantry/missile` | 56/1 | 13/1/6/12/0 | 7 | 1615/162 |
| `Free Company Longbowmen` | `infantry/missile` | 56/1 | 5/1/6/13/0 | 7 | 1245/248 |
| `Mercenary Crossbowmen` | `infantry/missile` | 56/1 | 8/1/4/13/0 | 7 | 1640/164 |
| `Balkan Archers` | `infantry/missile` | 56/1 | 5/1/1/7/0 | 5 | 1040/108 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Southern Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Highland Rabble` | `infantry/light` | 80/1 | 3/1/1/10/0 | 8 | 590/59 |
| `Highlanders` | `infantry/light` | 72/1 | 8/3/2/14/4 | 11 | 975/97 |
| `Javelinmen` | `infantry/skirmish` | 56/1 | 7/1/2/13/4 | 8 | 690/69 |
| `EE Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Woodsmen` | `infantry/light` | 60/1 | 8/4/1/12/0 | 8 | 510/51 |
| `Slav Levies` | `infantry/light` | 72/1 | 7/1/2/16/6 | 11 | 555/55 |
| `Croat Axemen` | `infantry/light` | 60/1 | 11/5/4/14/0 | 11 | 795/79 |
| `Transilvanian Peasants` | `infantry/light` | 60/1 | 7/4/1/13/0 | 7 | 420/42 |
| `Viking Raiders` | `infantry/light` | 60/1 | 8/3/2/12/6 | 11 | 990/99 |
| `Irish Kerns` | `infantry/skirmish` | 56/1 | 7/1/2/9/0 | 7 | 480/48 |
| `Catalans` | `infantry/skirmish` | 56/1 | 9/1/5/18/4 | 11 | 2200/220 |
| `Slav Mercenaries` | `infantry/light` | 72/1 | 7/2/2/19/6 | 11 | 958/95 |
| `Pilgrims` | `infantry/light` | 80/1 | 2/1/1/9/0 | 7 | 280/55 |
| `Religious Fanatics` | `infantry/light` | 80/1 | 7/4/1/12/0 | 8 | 440/44 |
| `Flagellants` | `infantry/light` | 80/1 | 8/4/1/12/4 | 9 | 540/85 |
| `Levy Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/18/7 | 11 | 720/72 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Scots Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 850/85 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `SE Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Italian Militia` | `infantry/light` | 80/1 | 5/1/1/15/7 | 8 | 700/70 |
| `Italian Spear Militia` | `infantry/spearmen` | 80/1 | 6/2/3/15/7 | 9 | 1155/115 |
| `Flemish Pikemen` | `infantry/spearmen` | 100/1 | 10/1/2/15/0 | 13 | 2180/218 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 100/1 | 11/1/2/16/0 | 14 | 3460/460 |
| `Mercenary Spearmen` | `infantry/spearmen` | 72/1 | 8/3/6/18/7 | 10 | 1960/192 |
| `Crusader Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/186 |
| `Armored Swordsmen` | `infantry/heavy` | 60/1 | 12/2/12/17/6 | 14 | 2685/268 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Norse Swordsmen` | `infantry/heavy` | 60/1 | 11/2/6/16/6 | 12 | 1140/114 |
| `Norse Swordsmen_2` | `infantry/heavy` | 60/1 | 11/2/8/16/6 | 12 | 1300/130 |
| `Galloglaich` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1005/100 |
| `Free Company Men at Arms` | `infantry/heavy` | 60/1 | 12/6/12/15/0 | 11 | 2620/264 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 72/1 | 10/4/9/22/7 | 13 | 3556/310 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 60/1 | 12/3/15/17/6 | 14 | 1604/320 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 60/1 | 10/3/13/17/6 | 14 | 1650/330 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/2/14/3 | 8 | 1680/168 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 7/1/2/13/3 | 7 | 720/72 |
| `Bedouin Cavalry` | `cavalry/light` | 32/1 | 11/4/2/16/3 | 11 | 2250/225 |
| `Bedouin Camel Riders` | `cavalry/missile` | 32/1 | 6/1/2/14/3 | 9 | 1065/212 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 11/4/6/16/3 | 13 | 2145/214 |
| `Mamluk Archers` | `cavalry/skirmish` | 32/1 | 7/1/7/14/2 | 12 | 3780/378 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 11/5/9/17/2 | 15 | 3765/376 |
| `Granadine Jinetes` | `cavalry/skirmish` | 32/1 | 8/1/6/14/3 | 11 | 1020/102 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 12/5/2/17/4 | 13 | 1035/103 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 12/6/15/20/0 | 16 | 4010/402 |
| `ME Bodyguard` | `cavalry/heavy` | 16/1 | 14/6/15/20/4 | 18 | 1560/156 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/1 | 13/13/17/21/4 | 19 | 2385/238 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 13/6/7/19/4 | 15 | 1920/384 |
| `Turkopoles` | `cavalry/missile` | 32/1 | 6/1/4/14/3 | 11 | 1975/194 |
| `Akinjis` | `cavalry/missile` | 32/1 | 5/1/2/11/0 | 11 | 1625/164 |
| `ME Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/7/0 | 5 | 585/58 |
| `Turkish Archers` | `infantry/missile` | 56/1 | 5/1/4/11/4 | 6 | 1170/117 |
| `Turkish Javelinmen` | `infantry/skirmish` | 56/1 | 8/1/2/14/4 | 9 | 690/69 |
| `Desert Archers` | `infantry/missile` | 56/1 | 5/1/2/13/4 | 6 | 1115/111 |
| `Nubian Archers` | `infantry/missile` | 56/1 | 5/1/2/13/4 | 7 | 1095/109 |
| `Sudanese Javelinmen` | `infantry/skirmish` | 56/1 | 8/1/2/12/7 | 9 | 465/92 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 56/1 | 5/1/1/10/0 | 5 | 375/37 |
| `Armenian Archers` | `infantry/missile` | 56/1 | 5/1/2/14/4 | 12 | 1765/172 |
| `ME Peasants` | `infantry/light` | 80/1 | 2/0/1/7/0 | 7 | 590/59 |
| `Nubian Spearmen` | `infantry/spearmen` | 72/1 | 10/2/2/21/4 | 13 | 1440/144 |
| `ME Town Militia` | `infantry/spearmen` | 80/1 | 4/2/1/15/7 | 7 | 468/46 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 5/3/1/15/7 | 7 | 590/59 |
| `ME Levy Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/17/7 | 11 | 540/54 |
| `Sudanese Tribesmen` | `infantry/light` | 60/1 | 12/2/2/18/4 | 13 | 765/152 |
| `Ghazis` | `infantry/light` | 60/1 | 9/3/2/15/4 | 11 | 585/116 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 7/5/1/15/0 | 8 | 375/74 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 6/3/5/14/7 | 9 | 925/92 |
| `Aztec Peasants` | `infantry/light` | 72/1 | 4/2/1/12/4 | 7 | 180/90 |
| `Aztec Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/16/4 | 11 | 270/125 |
| `Aztec Archers` | `infantry/missile` | 72/1 | 5/1/4/13/4 | 9 | 1370/125 |
| `Aztec Spear Throwers` | `infantry/skirmish` | 72/1 | 9/1/2/13/4 | 9 | 1220/125 |
| `Aztec Warriors` | `infantry/light` | 72/1 | 9/3/4/16/4 | 11 | 1320/155 |
| `Jaguar Warriors` | `infantry/light` | 72/1 | 10/4/4/17/4 | 14 | 1570/185 |
| `Tlaxcalan Mercenaries` | `infantry/light` | 60/1 | 9/3/2/16/4 | 11 | 1280/125 |
| `Tlaxcalan Archers` | `infantry/missile` | 56/1 | 5/1/2/14/0 | 9 | 1310/100 |
| `Native Mercenaries` | `infantry/light` | 72/1 | 9/3/2/15/4 | 11 | 1260/155 |
| `Native Archers` | `infantry/missile` | 56/1 | 5/1/2/12/0 | 9 | 1230/100 |
| `Native Warriors` | `infantry/light` | 72/1 | 9/3/2/15/4 | 11 | 1250/125 |
| `CE Wagon Fort` | `infantry/missile` | 60/1 | 10/1/4/16/0 | 11 | 1250/150 |
| `Hussites` | `infantry/missile` | 56/1 | 8/1/6/16/0 | 11 | 1680/168 |
| `Great Cross` | `siege/light` | 36/1 | 11/3/9/24/7 | 14 | 750/150 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 56/1 | 5/1/2/9/0 | 8 | 1840/180 |
| `Bulgarian Brigands Mercs` | `infantry/skirmish` | 56/1 | 5/1/4/14/4 | 8 | 1405/140 |
| `Irish Kerns Mercs` | `infantry/skirmish` | 56/1 | 7/1/2/9/0 | 6 | 620/85 |
| `Welsh Spearmen Mercs` | `infantry/spearmen` | 72/1 | 9/3/2/19/4 | 11 | 1350/135 |
| `Flemish Pikemen Mercs` | `infantry/spearmen` | 100/1 | 10/1/6/14/0 | 11 | 2850/380 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 100/1 | 12/1/2/16/0 | 14 | 3430/445 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1880/180 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 5/1/2/14/3 | 7 | 2125/224 |
| `Afghan Javelinmen Mercs` | `infantry/light` | 56/1 | 13/1/2/16/7 | 10 | 1900/180 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 11/3/2/17/4 | 11 | 1650/165 |
| `Mercenary Ribault` | `siege/missile` | 16/1 | 4/3/4/6/0 | 8 | 6370/637 |
| `Mercenary Monster Ribault` | `siege/missile` | 16/1 | 4/3/4/6/0 | 8 | 8500/800 |
| `Mercenary Monster Bombard` | `siege/missile` | 32/1 | 4/3/4/6/0 | 8 | 11000/1200 |
| `Mercenary Rocket Launcher` | `siege/missile` | 16/1 | 4/3/4/6/0 | 8 | 6100/600 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Nakharars Lancers` | `cavalry/heavy` | 32/1 | 11/12/7/17/5 | 15 | 1824/182 |
| `Armenian Militia` | `infantry/spearmen` | 80/1 | 6/2/1/15/7 | 9 | 880/88 |
| `Latinn Crossbow Militia` | `infantry/missile` | 56/1 | 8/1/5/10/8 | 7 | 860/86 |
| `Bhevyhr` | `cavalry/heavy` | 32/1 | 13/6/8/18/4 | 15 | 800/185 |
| `Abbysini Tribesmen` | `infantry/light` | 60/1 | 11/2/2/17/4 | 12 | 1260/100 |
| `Order Spearmen` | `infantry/spearmen` | 72/1 | 11/3/12/24/7 | 14 | 2445/244 |
| `Ghulams` | `cavalry/heavy` | 32/1 | 13/6/9/18/2 | 15 | 3030/303 |
| `Dismounted Ghulams` | `infantry/heavy` | 60/1 | 10/4/9/18/4 | 15 | 2250/225 |
| `Aghlumi` | `cavalry/heavy` | 16/1 | 15/7/8/22/4 | 18 | 2344/234 |
| `Eri Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Kartlian Spearmen` | `infantry/spearmen` | 72/1 | 10/3/8/20/7 | 12 | 1180/118 |
| `Baltic Hunters` | `infantry/missile` | 56/1 | 5/1/6/10/0 | 7 | 1050/105 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 5/1/4/13/4 | 9 | 945/94 |
| `Acontistae` | `infantry/skirmish` | 56/1 | 7/1/1/10/4 | 9 | 700/70 |
| `Acritae` | `infantry/light` | 60/1 | 13/1/4/14/4 | 9 | 805/80 |
| `Mounted Acritae` | `cavalry/skirmish` | 32/1 | 13/1/3/14/2 | 11 | 1310/130 |
| `Alamanoi` | `infantry/heavy` | 60/1 | 12/2/9/17/6 | 14 | 3085/308 |
| `Archontopoulai` | `cavalry/heavy` | 32/1 | 8/4/11/12/3 | 9 | 2170/210 |
| `Greek Bodyguard` | `cavalry/heavy` | 16/1 | 12/4/17/20/5 | 19 | 1725/172 |
| `Castrophilakae` | `infantry/heavy` | 60/1 | 11/2/9/15/5 | 12 | 2350/235 |
| `Cavalarii` | `cavalry/missile` | 32/1 | 5/1/5/16/2 | 11 | 1890/189 |
| `Contaratoi` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Gasmuli` | `infantry/missile` | 56/1 | 10/2/8/5/0 | 10 | 465/335 |
| `Latin Handgunners` | `infantry/missile` | 56/1 | 14/1/8/13/0 | 8 | 1605/160 |
| `Latinikon` | `cavalry/heavy` | 32/1 | 11/14/12/17/5 | 15 | 3755/375 |
| `Mourtatoi` | `infantry/missile` | 56/1 | 7/1/5/15/4 | 11 | 2700/270 |
| `Pronoiarii` | `cavalry/heavy` | 32/1 | 10/11/11/16/5 | 13 | 3150/315 |
| `Scholarii` | `cavalry/heavy` | 32/1 | 14/6/15/19/2 | 17 | 4080/408 |
| `Scoutatoi` | `infantry/spearmen` | 72/1 | 8/3/6/20/7 | 12 | 1440/144 |
| `Scoutatoi Swordsmen` | `infantry/heavy` | 60/1 | 11/2/6/15/7 | 12 | 1740/174 |
| `Siphonatores` | `infantry/missile` | 16/1 | 18/1/9/20/0 | 15 | 1080/108 |
| `Skythikoi` | `cavalry/skirmish` | 32/1 | 6/1/8/16/2 | 11 | 2455/245 |
| `Spartharii tou Vasileos` | `infantry/heavy` | 60/1 | 13/3/11/17/7 | 17 | 2600/260 |
| `Stratiotae` | `cavalry/heavy` | 32/1 | 11/5/3/15/5 | 12 | 2150/215 |
| `Toxotae` | `infantry/skirmish` | 56/1 | 5/1/2/11/4 | 8 | 650/65 |
| `Varangian Guard` | `infantry/heavy` | 60/1 | 15/6/9/18/0 | 15 | 2130/213 |
| `Menaulatoi` | `infantry/spearmen` | 72/1 | 10/4/9/23/0 | 13 | 1350/135 |

</details>

<details><summary><code>southern_european</code>（17 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 3000/300 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 10/13/17/17/4 | 14 | 3960/396 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 10/13/12/17/4 | 13 | 4405/440 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 11/14/14/19/2 | 14 | 3615/362 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 10/3/7/17/3 | 12 | 1945/188 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 5/1/5/13/0 | 9 | 2395/238 |
| `Slav Mercenaries` | `infantry/light` | 72/1 | 7/2/2/19/6 | 11 | 958/95 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 100/1 | 11/1/2/16/0 | 14 | 3460/460 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 72/1 | 10/4/9/22/7 | 13 | 3556/310 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 13/6/7/19/4 | 15 | 1920/384 |
| `Armenian Archers` | `infantry/missile` | 56/1 | 5/1/2/14/4 | 12 | 1765/172 |
| `Ghazis` | `infantry/light` | 60/1 | 9/3/2/15/4 | 11 | 585/116 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 56/1 | 5/1/2/9/0 | 8 | 1840/180 |
| `Bulgarian Brigands Mercs` | `infantry/skirmish` | 56/1 | 5/1/4/14/4 | 8 | 1405/140 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 100/1 | 12/1/2/16/0 | 14 | 3430/445 |
| `Galloglaich Mercs` | `infantry/heavy` | 60/1 | 13/6/7/16/0 | 12 | 1880/180 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 5/1/2/14/3 | 7 | 2125/224 |

</details>

<details><summary><code>spain</code>（47 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 11 | 3450/345 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 11 | 6600/660 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 11/14/13/18/4 | 16 | 3525/352 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 10/16/21/20/0 | 16 | 5565/556 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 11/14/8/19/3 | 15 | 3150/315 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Knights of Santiago` | `cavalry/heavy` | 32/1 | 12/14/9/19/4 | 16 | 3960/396 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/1/4/15/4 | 11 | 810/81 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/6/8/8 | 7 | 720/72 |
| `Crossbow Militia` | `infantry/missile` | 56/1 | 5/1/1/6/0 | 5 | 420/42 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Musketeers` | `infantry/missile` | 56/1 | 17/1/4/13/0 | 8 | 1680/168 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Javelinmen` | `infantry/skirmish` | 56/1 | 7/1/2/13/4 | 8 | 690/69 |
| `Almughavars` | `infantry/light` | 56/1 | 13/1/2/20/4 | 13 | 1035/103 |
| `Sword and Buckler Men` | `infantry/light` | 60/1 | 11/2/6/16/5 | 12 | 2250/225 |
| `Swordsmen Militia` | `infantry/light` | 60/1 | 8/1/5/13/5 | 9 | 705/70 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Tercio Pikemen` | `infantry/spearmen` | 100/1 | 11/1/3/16/0 | 14 | 3150/315 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 60/1 | 13/3/13/18/6 | 16 | 2700/270 |
| `Dismounted Conquistadores` | `infantry/heavy` | 60/1 | 13/3/9/19/5 | 15 | 2550/255 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights of Santiago` | `infantry/heavy` | 60/1 | 14/4/9/19/6 | 16 | 3090/309 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>teutons</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 14 | 2400/240 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Imperial Knights` | `cavalry/heavy` | 32/1 | 11/14/15/17/4 | 16 | 3885/388 |
| `NE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/1/7/13/4 | 10 | 915/91 |
| `Teutonic Knights` | `cavalry/heavy` | 32/1 | 11/14/12/17/4 | 16 | 4335/433 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Reiters` | `cavalry/skirmish` | 32/1 | 15/1/8/18/0 | 15 | 3450/345 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Pavise Crossbowmen` | `infantry/missile` | 56/1 | 8/1/6/8/8 | 7 | 720/72 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Town Militia` | `infantry/light` | 80/1 | 4/2/1/15/6 | 8 | 496/49 |
| `Spear Militia` | `infantry/spearmen` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Noble Pikemen` | `infantry/spearmen` | 100/1 | 10/1/13/16/0 | 13 | 3730/373 |
| `Zweihander` | `infantry/heavy` | 60/1 | 14/5/8/16/0 | 12 | 2400/240 |
| `Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/1/16/0 | 9 | 810/81 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 60/1 | 10/4/13/17/6 | 16 | 2520/252 |
| `Dismounted Gothic Knights` | `infantry/heavy` | 60/1 | 16/6/19/18/0 | 16 | 3540/354 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `NE Serpentine` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Teutonic Knights` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Prussian Archers` | `infantry/missile` | 56/1 | 5/1/2/14/4 | 8 | 765/76 |
| `Order Spearmen` | `infantry/spearmen` | 72/1 | 11/3/12/24/7 | 14 | 2445/244 |
| `Dismounted Ritterbruder` | `infantry/heavy` | 60/1 | 14/4/9/19/6 | 17 | 2880/288 |
| `Ritterbruder` | `cavalry/heavy` | 32/1 | 12/12/12/19/4 | 17 | 3690/369 |
| `Halbbruder` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 14 | 2710/315 |
| `Dismounted Halbbruder` | `infantry/heavy` | 60/1 | 13/6/9/20/0 | 14 | 1630/255 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>timurids</code>（33 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 11 | 3300/330 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 14 | 2910/291 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 11 | 3480/348 |
| `EE Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `EE Archer Militia` | `infantry/missile` | 56/1 | 3/1/1/7/6 | 6 | 735/73 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `EE Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `EE Spear Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `EE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `EE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `EE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `EE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `EE Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `EE Basilisk` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Aznaurs` | `cavalry/light` | 32/1 | 11/2/5/17/3 | 12 | 1548/154 |
| `Aghlumi` | `cavalry/heavy` | 16/1 | 15/7/8/22/4 | 18 | 2344/234 |
| `Eristavs` | `cavalry/heavy` | 32/1 | 12/5/10/17/4 | 13 | 2108/220 |
| `Tadzreuli` | `cavalry/heavy` | 32/1 | 13/6/10/17/4 | 15 | 2712/271 |
| `Kypchaks` | `cavalry/missile` | 32/1 | 5/1/4/13/0 | 8 | 1440/144 |
| `Khevsur Warriors` | `infantry/heavy` | 60/1 | 11/3/8/17/5 | 12 | 1320/132 |
| `Aznauri Infantry` | `infantry/heavy` | 60/1 | 13/3/11/18/6 | 15 | 1772/177 |
| `Georgian Heavy Militia` | `infantry/spearmen` | 80/1 | 8/2/5/18/7 | 11 | 1235/120 |
| `Eri Militia` | `infantry/light` | 80/1 | 5/2/1/14/7 | 8 | 590/59 |
| `Kartlian Spearmen` | `infantry/spearmen` | 72/1 | 10/3/8/20/7 | 12 | 1180/118 |
| `Monaspa Infantry` | `infantry/heavy` | 60/1 | 13/3/11/17/7 | 15 | 1628/162 |
| `Monaspa Archers` | `infantry/skirmish` | 56/1 | 7/1/9/17/4 | 13 | 1692/169 |
| `Svanian Archers` | `infantry/missile` | 56/1 | 6/1/4/16/4 | 11 | 1224/122 |
| `Monaspa Lancers` | `cavalry/heavy` | 32/1 | 14/6/10/18/4 | 16 | 2700/270 |
| `Georgian Mercenaries` | `infantry/heavy` | 60/1 | 10/2/6/14/6 | 11 | 728/72 |
| `Metsikhovne` | `infantry/spearmen` | 72/1 | 10/4/8/21/0 | 12 | 1050/105 |
| `Caucasian Mountaineers` | `infantry/heavy` | 56/1 | 13/1/2/15/7 | 12 | 920/92 |
| `EE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>turks</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 14 | 4300/430 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 11 | 3810/381 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 14 | 3000/300 |
| `Turkish Horse Archers` | `cavalry/missile` | 32/1 | 5/1/2/11/0 | 7 | 1215/121 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/2/14/3 | 8 | 1680/168 |
| `Sipahis` | `cavalry/skirmish` | 32/1 | 7/1/6/16/3 | 12 | 2460/246 |
| `Sipahi Lancers` | `cavalry/heavy` | 32/1 | 12/5/6/17/4 | 14 | 2205/220 |
| `Quapukulu` | `cavalry/heavy` | 32/1 | 14/6/15/18/4 | 17 | 5145/514 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 12/6/15/20/0 | 16 | 4010/402 |
| `ME Bodyguard` | `cavalry/heavy` | 16/1 | 14/6/15/20/4 | 18 | 1560/156 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/1 | 13/13/17/21/4 | 19 | 2385/238 |
| `ME Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/7/0 | 5 | 585/58 |
| `Turkish Archers` | `infantry/missile` | 56/1 | 5/1/4/11/4 | 6 | 1170/117 |
| `Ottoman Infantry` | `infantry/skirmish` | 56/1 | 6/1/5/16/6 | 12 | 2535/253 |
| `Janissary Archers` | `infantry/missile` | 56/1 | 7/1/7/16/0 | 12 | 3375/337 |
| `Janissary Musketeers` | `infantry/missile` | 56/1 | 18/1/7/16/0 | 13 | 2310/231 |
| `Turkish Javelinmen` | `infantry/skirmish` | 56/1 | 8/1/2/14/4 | 9 | 690/69 |
| `Naffatun` | `infantry/missile` | 24/1 | 23/1/7/13/0 | 10 | 795/79 |
| `ME Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/6/13/0 | 9 | 1605/160 |
| `ME Peasants` | `infantry/light` | 80/1 | 2/0/1/7/0 | 7 | 590/59 |
| `Azabs` | `infantry/light` | 72/1 | 5/2/2/17/4 | 9 | 510/51 |
| `ME Town Militia` | `infantry/spearmen` | 80/1 | 4/2/1/15/7 | 7 | 468/46 |
| `ME Spear Militia` | `infantry/spearmen` | 80/1 | 5/3/1/15/7 | 7 | 590/59 |
| `Mutatawwi'a` | `infantry/light` | 60/1 | 7/5/1/15/0 | 8 | 375/74 |
| `Janissary Heavy Inf` | `infantry/heavy` | 60/1 | 15/7/7/22/0 | 16 | 3645/364 |
| `Saracen Militia` | `infantry/spearmen` | 80/1 | 6/3/5/14/7 | 9 | 925/92 |
| `ME Halberd Militia` | `infantry/heavy` | 60/1 | 9/4/5/16/0 | 9 | 720/72 |
| `Hashishim` | `infantry/heavy` | 36/1 | 15/4/9/22/4 | 17 | 1935/193 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 72/1 | 10/4/6/23/6 | 14 | 1950/195 |
| `ME Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `ME Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `ME Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `ME Cannon` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |
| `ME Monster Bombard` | `siege/missile` | 32/1 | 4/1/4/9/0 | 9 | 10000/900 |
| `Afghan Javelinmen Mercs` | `infantry/light` | 56/1 | 13/1/2/16/7 | 10 | 1900/180 |
| `Muslim Swordsmen` | `infantry/light` | 72/1 | 11/3/6/19/4 | 13 | 1220/122 |
| `Turkish Cavalry` | `cavalry/heavy` | 32/1 | 12/5/6/16/4 | 11 | 2536/253 |
| `Hasham` | `cavalry/heavy` | 32/1 | 11/14/8/19/3 | 15 | 1920/192 |
| `Dismounted Hasham` | `infantry/heavy` | 60/1 | 13/3/9/19/5 | 15 | 3855/385 |
| `ME Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>

<details><summary><code>venice</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 11 | 5400/540 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 11 | 4350/435 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 14 | 2460/246 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/11/7/16/5 | 14 | 2370/237 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/13/9/17/4 | 16 | 3330/333 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 9/13/13/16/4 | 13 | 1785/178 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 9/17/14/18/0 | 15 | 3480/348 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/12/6/14/4 | 10 | 1035/103 |
| `SE Bodyguard` | `cavalry/heavy` | 16/1 | 12/14/9/19/4 | 17 | 1665/166 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/1 | 12/17/20/22/2 | 19 | 2490/249 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 11/14/12/18/4 | 16 | 4350/435 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 11/12/8/17/5 | 15 | 1905/380 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 10/5/4/14/5 | 11 | 915/91 |
| `Stradiots` | `cavalry/light` | 32/1 | 12/5/4/16/0 | 13 | 1645/164 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 6/1/5/11/0 | 6 | 1860/186 |
| `Peasant Archers` | `infantry/missile` | 56/1 | 2/1/1/6/0 | 5 | 585/58 |
| `Peasant Crossbowmen` | `infantry/missile` | 56/1 | 4/1/1/6/0 | 5 | 375/37 |
| `Pavise Crossbow Militia` | `infantry/missile` | 56/1 | 7/1/5/8/8 | 6 | 645/64 |
| `Venetian Archers` | `infantry/skirmish` | 56/1 | 6/1/9/16/0 | 12 | 2535/253 |
| `Arquebusiers` | `infantry/missile` | 56/1 | 13/1/4/13/0 | 8 | 1395/139 |
| `Musketeers` | `infantry/missile` | 56/1 | 17/1/4/13/0 | 8 | 1680/168 |
| `Hand Gunners` | `infantry/skirmish` | 56/1 | 10/1/8/13/0 | 9 | 2085/208 |
| `Peasants` | `infantry/light` | 80/1 | 3/1/1/11/0 | 7 | 590/59 |
| `Sergeant Spearmen` | `infantry/spearmen` | 72/1 | 8/3/2/19/7 | 11 | 720/72 |
| `Armored Sergeants` | `infantry/spearmen` | 72/1 | 9/3/6/20/7 | 12 | 930/93 |
| `Pike Militia` | `infantry/spearmen` | 100/1 | 6/1/1/13/0 | 9 | 1350/135 |
| `Italian Militia` | `infantry/light` | 80/1 | 5/1/1/15/7 | 8 | 700/70 |
| `Italian Spear Militia` | `infantry/spearmen` | 80/1 | 6/2/3/15/7 | 9 | 1155/115 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 60/1 | 11/3/9/15/7 | 13 | 2115/211 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 60/1 | 12/3/9/16/6 | 14 | 2385/238 |
| `Dismounted Italian MAA` | `infantry/heavy` | 60/1 | 11/2/13/16/6 | 13 | 1440/144 |
| `Dismounted Broken Lances` | `infantry/heavy` | 60/1 | 13/2/15/18/6 | 16 | 3165/316 |
| `NE Ballista` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3000/300 |
| `NE Catapult` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 3500/350 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 4500/450 |
| `NE Bombard` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Mortar` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5000/500 |
| `NE Culverin` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 6000/600 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 7000/700 |
| `Carroccio Standard V` | `siege/light` | 36/1 | 11/4/9/24/7 | 14 | 1125/112 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 60/1 | 13/3/9/17/7 | 15 | 1560/312 |
| `Sergeant Swordsmen` | `infantry/light` | 60/1 | 10/2/6/15/6 | 11 | 840/84 |
| `Dismounted Mailed Knights` | `infantry/heavy` | 60/1 | 13/6/9/16/0 | 14 | 1980/198 |
| `Dismounted Knights Templar` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | 60/1 | 13/3/9/18/6 | 16 | 3090/309 |
| `Canons of the Holy Sepulcher` | `infantry/heavy` | 60/1 | 16/6/7/18/0 | 15 | 2810/325 |
| `Pisan and Geonese sailors` | `infantry/light` | 72/1 | 6/5/1/13/0 | 7 | 975/97 |
| `Templar Sergeant` | `infantry/spearmen` | 72/1 | 11/4/7/24/7 | 14 | 1230/246 |
| `NE Mangonel` | `siege/missile` | 16/1 | 4/1/4/9/0 | 9 | 5500/550 |

</details>
