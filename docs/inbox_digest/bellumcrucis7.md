# Bellum Crucis 7

- **來源路徑**: `/tmp/m2ex_inbox_digest/bellumcrucis7`
- **CAS 入庫狀態**: `bellum_crucis@7.0`（100% 可還原；39,284 檔 / 13.10 GB / 去重省 5.69 GB / 驗證 18,404 物件 / 索引 `bellum_crucis@7.0.json`）
- **檔案識別 (`slug`)**: `bellumcrucis7`
- **規模概覽**: 勢力 **31** | 建築線 **128** | 兵種 **498** | `campaign_script` **4** 份（共 **3619** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 4 份)
#### `BellumCrucis7/data/world/maps/base/campaign_script.txt`
- 行數: **35747** | `monitor_event`: **540** | Counters: **259** | `historic_event`: **86** | `spawn_army`: **41** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (179), `BuildingCompleted` (39), `BecomesFactionLeader` (30), `SettlementTurnStart` (28), `CharacterTurnStart` (18), `PreFactionTurnStart` (12), `BattlePlayerUnitAttacksEnemyUnit` (7), `BattleEnemyUnitAttacksPlayerUnit` (6), `ExterminatePopulation` (5), `UnitDisbanded` (5)
- 歷史事件範例: `abenezra`, `abu`, `abulafia`, `arnaldo_da_brescia`, `barons_antipope`, `barons_antipope_death`, `barons_converts`, `barons_heretic_conversion`, `barons_reconversion`, `barons_reconverts`, `bogomili`, `britannia_discovered`, `cecco_d_ascoli`, `cumans_conversion`, `cumans_converts`, `david_alroy`, `dolcino_da_novara`, `dorbolo`, `egypt_conversion`, `egypt_converts`, `eliezer`, `england_antipapal_election_emperor_event`, `england_papal_election_emperor_event`, `esclarmonde_de_foix`, `fine_templari` ... (+61)
- 計數器範例: `Jerusalem_Christians`, `Jerusalem_Muslims`, `Medina_Christians`, `Medina_Muslims`, `a2u10_distance`, `a2u10_status`, `a2u10_stuck`, `a2u11_distance`, `a2u11_status`, `a2u11_stuck`, `a2u12_distance`, `a2u12_status`, `a2u12_stuck`, `a2u13_distance`, `a2u13_status`, `a2u13_stuck`, `a2u14_distance`, `a2u14_status`, `a2u14_stuck`, `a2u15_distance` ... (+239)

#### `BellumCrucis7/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **35743** | `monitor_event`: **540** | Counters: **259** | `historic_event`: **86** | `spawn_army`: **41** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (179), `BuildingCompleted` (39), `BecomesFactionLeader` (30), `SettlementTurnStart` (28), `CharacterTurnStart` (18), `PreFactionTurnStart` (12), `BattlePlayerUnitAttacksEnemyUnit` (7), `BattleEnemyUnitAttacksPlayerUnit` (6), `ExterminatePopulation` (5), `UnitDisbanded` (5)
- 歷史事件範例: `abenezra`, `abu`, `abulafia`, `arnaldo_da_brescia`, `barons_antipope`, `barons_antipope_death`, `barons_converts`, `barons_heretic_conversion`, `barons_reconversion`, `barons_reconverts`, `bogomili`, `britannia_discovered`, `cecco_d_ascoli`, `cumans_conversion`, `cumans_converts`, `david_alroy`, `dolcino_da_novara`, `dorbolo`, `egypt_conversion`, `egypt_converts`, `eliezer`, `england_antipapal_election_emperor_event`, `england_papal_election_emperor_event`, `esclarmonde_de_foix`, `fine_templari` ... (+61)
- 計數器範例: `Jerusalem_Christians`, `Jerusalem_Muslims`, `Medina_Christians`, `Medina_Muslims`, `a2u10_distance`, `a2u10_status`, `a2u10_stuck`, `a2u11_distance`, `a2u11_status`, `a2u11_stuck`, `a2u12_distance`, `a2u12_status`, `a2u12_stuck`, `a2u13_distance`, `a2u13_status`, `a2u13_stuck`, `a2u14_distance`, `a2u14_status`, `a2u14_stuck`, `a2u15_distance` ... (+239)

#### `BellumCrucis7/data/world/maps/campaign/custom/Ufficiale/campaign_script.txt`
- 行數: **39093** | `monitor_event`: **1999** | Counters: **346** | `historic_event`: **408** | `spawn_army`: **220** | Parser 狀態: `OK`
- 主要監聽事件: `CharacterTurnEnd` (739), `FactionTurnStart` (236), `SabotageMission` (197), `UnitTrained` (116), `SettlementTurnStart` (115), `CharacterTurnStart` (85), `FactionTurnEnd` (73), `BecomesFactionLeader` (58), `PostBattle` (53), `BuildingCompleted` (39)
- 歷史事件範例: `Abd_al_Mumin_Masmuda`, `Abd_al_Mumin_Masmuda_execution`, `Abd_al_Mumin_Masmuda_freedom`, `Abu_Yaqub_Yusuf_Masmuda`, `Abu_Yaqub_Yusuf_Masmuda_execution`, `Abu_Yaqub_Yusuf_Masmuda_freedom`, `Alfonso_I_Henriques`, `Alfonso_I_Henriques_execution`, `Alfonso_I_Henriques_freedom`, `Alfonso_VII_de_Borgona`, `Alfonso_VII_de_Borgona_execution`, `Alfonso_VII_de_Borgona_freedom`, `Almarico_I_Angio`, `Almarico_I_Angio_execution`, `Almarico_I_Angio_freedom`, `Andrei_I_Bogolyubsky`, `Andrei_I_Bogolyubsky_execution`, `Andrei_I_Bogolyubsky_freedom`, `Andronico_II_Comneno`, `Andronico_II_Comneno_execution`, `Andronico_II_Comneno_freedom`, `Baldovino_III_Angio`, `Baldovino_III_Angio_execution`, `Baldovino_III_Angio_freedom`, `Boleslao_IV_il_Ricciuto` ... (+383)
- 計數器範例: `Abd_al_Mumin_Masmuda`, `Abo_siege`, `Abu_Yaqub_Yusuf_Masmuda`, `Acri_siege`, `Adana_siege`, `Adrianopoli_siege`, `Ajaccio_siege`, `Aleppo_siege`, `Alessandria_siege`, `Alfonso_I_Henriques`, `Alfonso_VII_de_Borgona`, `Alghero_siege`, `Almarico_I_Angio`, `Amasea_siege`, `Amastri_siege`, `Ancira_siege`, `Ancona_siege`, `Andrei_I_Bogolyubsky_Yurievich`, `Andronico_II_Comneno`, `Angers_siege` ... (+326)

#### `BellumCrucis7/data_backup/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **35746** | `monitor_event`: **540** | Counters: **259** | `historic_event`: **86** | `spawn_army`: **41** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (179), `BuildingCompleted` (39), `BecomesFactionLeader` (30), `SettlementTurnStart` (28), `CharacterTurnStart` (18), `PreFactionTurnStart` (12), `BattlePlayerUnitAttacksEnemyUnit` (7), `BattleEnemyUnitAttacksPlayerUnit` (6), `ExterminatePopulation` (5), `UnitDisbanded` (5)
- 歷史事件範例: `abenezra`, `abu`, `abulafia`, `arnaldo_da_brescia`, `barons_antipope`, `barons_antipope_death`, `barons_converts`, `barons_heretic_conversion`, `barons_reconversion`, `barons_reconverts`, `bogomili`, `britannia_discovered`, `cecco_d_ascoli`, `cumans_conversion`, `cumans_converts`, `david_alroy`, `dolcino_da_novara`, `dorbolo`, `egypt_conversion`, `egypt_converts`, `eliezer`, `england_antipapal_election_emperor_event`, `england_papal_election_emperor_event`, `esclarmonde_de_foix`, `fine_templari` ... (+61)
- 計數器範例: `Jerusalem_Christians`, `Jerusalem_Muslims`, `Medina_Christians`, `Medina_Muslims`, `a2u10_distance`, `a2u10_status`, `a2u10_stuck`, `a2u11_distance`, `a2u11_status`, `a2u11_stuck`, `a2u12_distance`, `a2u12_status`, `a2u12_stuck`, `a2u13_distance`, `a2u13_status`, `a2u13_stuck`, `a2u14_distance`, `a2u14_status`, `a2u14_stuck`, `a2u15_distance` ... (+239)

### 其他腳本與事件檔
- `descr_events.txt` (4): `BellumCrucis7/data/world/maps/base/descr_events.txt`, `BellumCrucis7/data/world/maps/campaign/imperial_campaign/descr_events.txt`, `BellumCrucis7/data/world/maps/campaign/custom/Ufficiale/descr_events.txt`, `BellumCrucis7/data_backup/world/maps/campaign/imperial_campaign/descr_events.txt`
- `.py` (18): `BellumCrucis7/data/banners/textures/texture_converter.py`, `BellumCrucis7/data/battlefield/cliff/texture_converter.py`, `BellumCrucis7/data/battlefield/highland/summer/texture_converter.py`, `BellumCrucis7/data/blockset/textures/faction_variations/cumans/texture_converter.py`, `BellumCrucis7/data/blockset/textures/faction_variations/texture_converter.py`, `BellumCrucis7/data/models_strat/stratmodelconverter_ver1_1.py`, `BellumCrucis7/data/new_vegetation/grass/texture_converter.py`, `BellumCrucis7/data/unit_models/Crociati/textures/texture_converter.py`, `BellumCrucis7/data/unit_models/_generals_and_captains/northern_captain_early/textures/texture_converter.py`, `BellumCrucis7/data/unit_models/_generals_and_captains/textures/Nuova cartella/texture_converter.py`, `BellumCrucis7/data/unit_models/_generals_and_captains/textures/texture_converter.py`, `BellumCrucis7/data/unit_models/_units/ee_peasant_leather/textures/texture_converter.py` ... (+6)

---

## 2. 勢力 (Factions)

來源：`BellumCrucis7/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `england` | `northern_european` | `catholic` | True | True |
| `scotland` | `northern_european` | `catholic` | True | True |
| `russia` | `eastern_european` | `orthodox` | True | True |
| `novgorod` | `eastern_european` | `orthodox` | True | True |
| `poland` | `eastern_european` | `catholic` | True | True |
| `hungary` | `eastern_european` | `catholic` | True | True |
| `denmark` | `mesoamerican` | `catholic` | True | True |
| `barons` | `mesoamerican` | `pagan` | True | True |
| `france` | `northern_european` | `catholic` | True | True |
| `normans` | `southern_european` | `catholic` | True | True |
| `hre` | `northern_european` | `catholic` | True | True |
| `milan` | `southern_european` | `catholic` | True | True |
| `pisa` | `southern_european` | `catholic` | True | True |
| `venice` | `southern_european` | `catholic` | True | True |
| `sicily` | `southern_european` | `catholic` | True | True |
| `papal_states` | `southern_european` | `catholic` | True | False |
| `byzantium` | `greek` | `orthodox` | True | True |
| `spain` | `southern_european` | `catholic` | True | True |
| `portugal` | `southern_european` | `catholic` | True | True |
| `aragon` | `southern_european` | `catholic` | True | True |
| `cumans` | `nativeindian` | `tengri` | True | True |
| `mongols, spawned_on_event` | `nativeindian` | `tengri` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |
| `moors` | `middle_eastern` | `islam` | True | True |
| `zenghids` | `middle_eastern` | `islam` | True | True |
| `turks` | `middle_eastern` | `islam` | True | True |
| `egypt` | `middle_eastern` | `sciiti` | True | True |
| `emirs` | `nativeindian` | `islam` | True | True |
| `aztecs` | `greek` | `orthodox` | True | True |
| `timurids` | `middle_eastern` | `islam` | True | True |
| `saxons` | `mesoamerican` | `catholic` | True | True |

### 戰役劇本設定 (`descr_strat.txt`)

#### `BellumCrucis7/data/descr_strat.txt`
- 起始: `1155 summer` | 結束: `1453 winter` | 時間比例: `0.5`
- 可玩勢力 (29): `england`, `france`, `sicily`, `milan`, `aragon`, `moors`, `portugal`, `spain`, `egypt`, `venice`, `normans`, `zenghids`, `byzantium`, `turks`, `cumans`, `scotland`, `hre`, `hungary`, `denmark`, `russia`, `poland`, `novgorod`, `papal_states`, `pisa`, `aztecs`, `saxons`, `timurids`, `barons`, `emirs`
- 不可玩勢力 (2): `mongols`, `slave`
- 初始城鎮數: `slave`:49, `byzantium`:18, `moors`:11, `hre`:11, `england`:9, `sicily`:8, `russia`:7, `hungary`:7, `cumans`:7, `egypt`:7, `zenghids`:6, `turks`:6, `spain`:5, `normans`:5, `france`:4, `aragon`:4, `novgorod`:4, `poland`:4, `pisa`:3, `denmark`:3

#### `BellumCrucis7/data/world/maps/base/descr_strat.txt`
- 起始: `1155 summer` | 結束: `1453 winter` | 時間比例: `0.5`
- 可玩勢力 (29): `england`, `france`, `sicily`, `milan`, `aragon`, `moors`, `portugal`, `spain`, `egypt`, `venice`, `normans`, `zenghids`, `byzantium`, `turks`, `cumans`, `scotland`, `hre`, `hungary`, `denmark`, `russia`, `poland`, `novgorod`, `papal_states`, `pisa`, `aztecs`, `saxons`, `timurids`, `barons`, `emirs`
- 不可玩勢力 (2): `mongols`, `slave`
- 初始城鎮數: `slave`:52, `byzantium`:16, `moors`:11, `hre`:10, `england`:9, `sicily`:8, `russia`:7, `hungary`:7, `egypt`:7, `cumans`:6, `zenghids`:6, `turks`:6, `spain`:5, `normans`:5, `france`:4, `aragon`:4, `novgorod`:4, `poland`:4, `pisa`:3, `denmark`:3

#### `BellumCrucis7/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1155 summer` | 結束: `1453 winter` | 時間比例: `0.5`
- 可玩勢力 (29): `england`, `france`, `sicily`, `milan`, `aragon`, `moors`, `portugal`, `spain`, `egypt`, `venice`, `normans`, `zenghids`, `byzantium`, `turks`, `cumans`, `scotland`, `hre`, `hungary`, `denmark`, `russia`, `poland`, `novgorod`, `papal_states`, `pisa`, `aztecs`, `saxons`, `timurids`, `barons`, `emirs`
- 不可玩勢力 (2): `mongols`, `slave`
- 初始城鎮數: `slave`:52, `byzantium`:16, `moors`:11, `hre`:10, `england`:9, `sicily`:8, `russia`:7, `hungary`:7, `egypt`:7, `cumans`:6, `zenghids`:6, `turks`:6, `spain`:5, `normans`:5, `france`:4, `aragon`:4, `novgorod`:4, `poland`:4, `pisa`:3, `denmark`:3

#### `BellumCrucis7/data/world/maps/campaign/custom/Ufficiale/descr_strat.txt`
- 起始: `1155 summer` | 結束: `1453 winter` | 時間比例: `0.5`
- 可玩勢力 (29): `england`, `france`, `sicily`, `milan`, `aragon`, `moors`, `portugal`, `spain`, `egypt`, `venice`, `normans`, `zenghids`, `byzantium`, `turks`, `cumans`, `scotland`, `hre`, `hungary`, `denmark`, `russia`, `poland`, `novgorod`, `papal_states`, `pisa`, `aztecs`, `saxons`, `timurids`, `barons`, `emirs`
- 不可玩勢力 (2): `mongols`, `slave`
- 初始城鎮數: `slave`:52, `byzantium`:16, `moors`:11, `hre`:10, `england`:9, `sicily`:8, `russia`:7, `hungary`:7, `egypt`:7, `cumans`:6, `zenghids`:6, `turks`:6, `spain`:5, `normans`:5, `france`:4, `aragon`:4, `novgorod`:4, `poland`:4, `pisa`:3, `denmark`:3

---

## 3. 建築樹 (Building Tree)

來源：`BellumCrucis7/data/export_descr_buildings.txt`（共 **128** 條建築線，隱藏資源 **64** 個）

- `hidden_resources`: `sardegna atlantic teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad horde_target no_pirates no_brigands AORtemplari AORgiovanni AORmontesa not_here commercio scozia irlanda inghilterra francia nordspagna sudspagna fiandre germania norditalia suditalia scandinavia polonia lituania ungheria iugoslavia carpazia bizantinia russianord russiacentro bulgaria alania` ...

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 1 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 1 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `city/castle` | 4 | stables → knights_stables → barons_stables → earls_stables | 121 |
| `barracks` | `city` | 5 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks | 111 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 130 |
| `missiles` | `city` | 4 | bowyer → practice_range → archery_range → marksmans_range | 72 |
| `professional_military` | `castle` | 2 | military_academy → officers_academy | 6 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 4 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 14 |
| `urban_equestrian` | `city` | 2 | racing_track → sultans_racing_track | 0 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `port` | `city` | 5 | fishing_village → port → shipwright → dockyard → naval_drydock | 18 |
| `castle_port` | `castle` | 5 | c_fishing_village → c_port → c_shipwright → c_dockyard → c_naval_drydock | 18 |
| `river_port` | `city` | 3 | river_port1 → river_port2 → river_port3 | 0 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 4 |
| `admiralty` | `city` | 2 | naval_academy → admiralty | 10 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 0 |
| `hinterland_roads` | `city` | 3 | roads → paved_roads → highways | 0 |
| `hinterland_farms` | `city` | 5 | farms → farms+1 → farms+2 → farms+3 → farms+4 | 0 |
| `hinterland_mines` | `city` | 3 | mines → mines+1 → mines+2 | 0 |
| `health` | `city` | 3 | sewers → public_baths → aqueduct | 0 |
| `hospital` | `city` | 3 | ricovero → bimaristan → great_bimaristan | 0 |
| `academic` | `city` | 3 | alchemists_lab → alchemy_school → university | 4 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 1 |
| `temple_catholic_castle` | `castle` | 3 | small_chapel → chapel → great_chapel | 1 |
| `temple_protestant` | `city` | 5 | small_church_p → church_p → abbey_p → cathedral_p → huge_cathedral_p | 1 |
| `temple_protestant_castle` | `castle` | 3 | small_chapel_p → chapel_p → great_chapel_p | 1 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 0 |
| `temple_orthodox_castle` | `castle` | 3 | small_chapel_o → chapel_o → great_chapel_o | 0 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 0 |
| `temple_shia` | `city` | 5 | small_masjid_s → masjid_s → minareted_masjid_s → jama_s → great_jama_s | 0 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 3 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 2 | plaza_del_toro → arena_del_toro | 0 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 3 | printing_press → printing_house → great_printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `tourney` | `castle` | 2 | jousting_lists → tourney_fields | 0 |
| `castle_academic` | `castle` | 3 | small_library → library → academy | 1 |
| `caravan` | `castle` | 2 | caravan_stop → caravanersary | 5 |
| `carta` | `city` | 3 | carta → carta2 → carta3 | 0 |
| `temple_dievas` | `city` | 3 | dievas_altar → dievas_sanctuary → dievas_temple | 0 |
| `temple_perkunas` | `city` | 3 | perkunas_altar → perkunas_sanctuary → perkunas_temple | 0 |
| `temple_giltine` | `city` | 3 | giltine_altar → giltine_sanctuary → giltine_temple | 0 |
| `temple_odino` | `city` | 3 | odino_altar → odino_sanctuary → odino_temple | 2 |
| `temple_thor` | `city` | 3 | thor_altar → thor_sanctuary → thor_temple | 2 |
| `temple_freyr` | `city` | 3 | freyr_altar → freyr_sanctuary → freyr_temple | 2 |
| `quartiere` | `city` | 4 | quartiere1 → quartiere2 → quartiere3 → quartiere4 | 2 |
| `quartierepisa` | `city` | 4 | quartierepisa1 → quartierepisa2 → quartierepisa3 → quartierepisa4 | 3 |
| `quartieregenova` | `city` | 4 | quartieregenova1 → quartieregenova2 → quartieregenova3 → quartieregenova4 | 3 |
| `quartierevenezia` | `city` | 4 | quartierevenezia1 → quartierevenezia2 → quartierevenezia3 → quartierevenezia4 | 3 |
| `quartiereamalfi` | `city` | 4 | quartiereamalfi1 → quartiereamalfi2 → quartiereamalfi3 → quartiereamalfi4 | 3 |
| `quartierefiammingo` | `city` | 4 | quartierefiammingo1 → quartierefiammingo2 → quartierefiammingo3 → quartierefiammingo4 | 2 |
| `quartierenorreno` | `city` | 4 | quartierenorreno1 → quartierenorreno2 → quartierenorreno3 → quartierenorreno4 | 2 |
| `quartieretedesco` | `city` | 4 | quartieretedesco1 → quartieretedesco2 → quartieretedesco3 → quartieretedesco4 | 2 |
| `quartierecatalano` | `city` | 4 | quartierecatalano1 → quartierecatalano2 → quartierecatalano3 → quartierecatalano4 | 2 |
| `quartierearabo` | `city` | 4 | quartierearabo1 → quartierearabo2 → quartierearabo3 → quartierearabo4 | 2 |
| `quartiereturco` | `city` | 4 | quartiereturco1 → quartiereturco2 → quartiereturco3 → quartiereturco4 | 2 |
| `santuffizio` | `city` | 2 | santuffizio → santuffizio2 | 1 |
| `corte` | `city` | 2 | corte → corte2 | 2 |
| `granaio` | `city` | 2 | granaio1 → granaio2 | 0 |
| `mulino` | `city` | 2 | mulino1 → mulino2 | 0 |
| `macello` | `city` | 2 | macello1 → macello2 | 0 |
| `prigione` | `city` | 2 | prigione1 → prigione2 | 1 |
| `segrete` | `castle` | 2 | segrete1 → segrete2 | 1 |
| `foresteria` | `castle` | 2 | foresteria1 → foresteria2 | 0 |
| `hinterland_vigneto` | `city` | 2 | vigneto1 → vigneto2 | 0 |
| `hinterland_oliveto` | `city` | 2 | oliveto → campo_cotone | 0 |
| `hinterland_campo_canapa` | `city` | 2 | campo_canapa → zuccherificio | 0 |
| `hinterland_campo_segale` | `city` | 2 | campo_segale → birreria | 0 |
| `apicoltura` | `city` | 2 | apicoltura1 → apicoltura2 | 1 |
| `allevamento` | `castle` | 2 | allevamento1 → allevamento2 | 0 |
| `pastorizia` | `city` | 2 | pastorizia1 → pastorizia2 | 0 |
| `capanno_caccia` | `city` | 2 | capanno_caccia1 → capanno_caccia2 | 0 |
| `pesca` | `city` | 2 | pesca1 → pesca2 | 0 |
| `salina` | `city` | 2 | salina1 → salina2 | 0 |
| `fabbricante_pece` | `city` | 2 | fabbricante_pece1 → fabbricante_pece2 | 0 |
| `segheria_carbonaia` | `city` | 3 | segheria_carbonaia1 → segheria_carbonaia2 → segheria_carbonaia3 | 0 |
| `marmista` | `city` | 2 | marmista1 → marmista2 | 0 |
| `ceramista` | `city` | 2 | ceramista1 → ceramista2 | 0 |
| `telaio_filanda` | `city` | 2 | telaio → filanda | 0 |
| `orafo` | `city` | 1 | orafo | 0 |
| `casa_templari` | `city` | 3 | casa_templariA → casa_templariB → casa_templariC | 3 |
| `casa_templari_o` | `city` | 3 | casa_templariA_o → casa_templariB_o → casa_templariC_o | 3 |
| `casa_ospitallieri` | `city` | 3 | casa_ospitallieriA → casa_ospitallieriB → casa_ospitallieriC | 3 |
| `casa_lazzariti` | `city` | 3 | casa_lazzaritiA → casa_lazzaritiB → casa_lazzaritiC | 3 |
| `casa_calatrava` | `city` | 3 | casa_calatravaA → casa_calatravaB → casa_calatravaC | 2 |
| `casa_alcantara` | `city` | 3 | casa_alcantaraA → casa_alcantaraB → casa_alcantaraC | 2 |
| `casa_aviz` | `city` | 3 | casa_avizA → casa_avizB → casa_avizC | 3 |
| `casa_teutonici` | `city` | 3 | casa_teutoniciA → casa_teutoniciB → casa_teutoniciC | 3 |
| `casa_portaspada` | `city` | 3 | casa_portaspadaA → casa_portaspadaB → casa_portaspadaC | 3 |
| `casa_santiago` | `city` | 3 | casa_santiagoA → casa_santiagoB → casa_santiagoC | 3 |
| `casa_montesa` | `city` | 3 | montesaA → montesaB → montesaC | 3 |
| `casa_tau` | `city` | 3 | casa_tauA → casa_tauB → casa_tauC | 0 |
| `casa_fidiyan` | `city` | 3 | casa_fidiyanA → casa_fidiyanB → casa_fidiyanC | 2 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_assassins_muslim_guild` | `city` | 3 | eastern_assassins_guild → m_eastern_assassins_guild → gm_eastern_assassins_guild | 3 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 0 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 0 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 0 |
| `guild_alchemists_guild` | `city` | 3 | alchemists_guild → m_alchemists_guild → gm_alchemists_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_swordsmiths_guild` | `castle` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_benedettini` | `castle` | 3 | benedettini → benedettini2 → benedettini3 | 0 |
| `guild_domenicani` | `castle` | 3 | domenicani → domenicani2 → domenicani3 | 0 |
| `guild_cistercensi` | `castle` | 3 | cistercensi → cistercensi2 → cistercensi3 | 0 |
| `guild_carmelitani` | `castle` | 3 | carmelitani → carmelitani2 → carmelitani3 | 0 |
| `guild_padrideserto` | `castle` | 3 | padrideserto → padrideserto2 → padrideserto3 | 0 |
| `guild_cluniacensi` | `castle` | 3 | cluniacensi → cluniacensi2 → cluniacensi3 | 0 |
| `guild_francescani` | `castle` | 3 | francescani → francescani2 → francescani3 | 0 |
| `guild_sangiorgio` | `city` | 3 | sangiorgio → sangiorgio2 → sangiorgio3 | 0 |
| `guild_hansa` | `city` | 3 | hansa → hansa2 → hansa3 | 0 |
| `guild_medici` | `city` | 3 | medici → medici2 → medici3 | 0 |
| `guild_notai` | `city` | 3 | notai → notai2 → notai3 | 0 |
| `guild_sarti` | `city` | 3 | sarti → sarti2 → sarti3 | 0 |
| `hinterland_meraviglia_1` | `city` | 9 | palazzodeinormanni → santasofia → Aljaferia → tower_of_london → santo_sepolcro → san_marco → edimburg_castle → santiago → ... | 2 |
| `hinterland_meraviglia_2` | `city` | 9 | notredame → mezquita → al_azhar → cluny → sanpietro → aquisgrana → cupolaroccia → sannicola → ... | 0 |
| `hinterland_meraviglia_3` | `city` | 9 | duomopisa → wawel → pannonhalma → saint_remi → hippodromo → lanterna → colosseo → roskilde → ... | 0 |
| `hinterland_meraviglia_4` | `city` | 9 | santasofia_novgorod → moschea_omayyadi → santasofia_kiev → castello_cesarea → cattedrale_lisbona → moschea_profeta → moschea_taza → casa_sapienza → ... | 0 |
| `training_facilities` | `city` | 3 | training_encampment → training_compound → training_quarters | 0 |
| `political_systema` | `city` | 7 | regional_demesneA1 → factional_demesneA2 → royal_demesneA3 → factional_demesneB2 → royal_demesneB3 → factional_demesneC2 → royal_demesneC3 | 0 |
| `guild_pastorierranti` | `castle` | 3 | pastorierranti1 → pastorierranti2 → pastorierranti3 | 0 |
| `culturalsystema` | `city` | 7 | cultural_establishment → cultural_affiliation → cultural_identification → cultural_homogeneity → cultural_detachment → cultural_diversity → cultural_heterogeneity | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`BellumCrucis7/data/export_descr_unit.txt`（共 **498** 支兵種）

- 兵種分類統計: `cavalry/heavy` (95), `infantry/missile` (93), `infantry/heavy` (82), `infantry/spearmen` (74), `infantry/light` (45), `cavalry/missile` (38), `ship/light` (25), `cavalry/light` (23), `siege/missile` (15), `siege/light` (4), `handler/light` (1), `handler/heavy` (1), `handler/missile` (1), `handler/spearmen` (1)

### 各勢力兵種表

<details><summary><code>all</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Azeri` | `cavalry/heavy` | 28/2 | 9/6/12/7/2 | 14 | 670/273 |
| `Tolosa Knights` | `cavalry/heavy` | 28/2 | 9/6/7/7/4 | 16 | 660/270 |
| `Shirvans` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 18 | 770/306 |
| `Isles Infantry` | `infantry/light` | 63/2 | 7/1/0/3/4 | 9 | 290/148 |
| `Fanti Arborensi` | `infantry/light` | 58/2 | 9/2/0/5/4 | 13 | 300/150 |
| `Dismounted Tolosa Knights` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 15 | 415/189 |
| `Pisan Crossbowmen` | `infantry/missile` | 53/2 | 11/0/5/4/6 | 12 | 507/219 |
| `Norse Crossbowmen` | `infantry/missile` | 53/2 | 10/0/6/7/0 | 14 | 478/209 |
| `Genoese Crossbowmen` | `infantry/missile` | 48/2 | 14/0/5/9/6 | 12 | 610/253 |
| `Nawatiya` | `infantry/missile` | 58/2 | 9/0/4/5/2 | 15 | 438/196 |
| `Schiavoni` | `infantry/light` | 58/2 | 9/2/5/5/4 | 13 | 350/167 |
| `Amalfi Archers` | `infantry/missile` | 53/2 | 11/0/7/7/0 | 12 | 508/220 |
| `Pisan and Geonese sailors` | `infantry/light` | 63/2 | 8/1/1/4/0 | 12 | 250/133 |
| `Lappon Foot Archers` | `infantry/missile` | 58/2 | 7/0/1/5/1 | 8 | 1094/414 |
| `Guanci` | `infantry/light` | 63/2 | 9/2/0/5/0 | 12 | 960/370 |
| `fire ship` | `ship/light` | 40/1 | 16/0/0/10/0 | 17 | 700/200 |
| `italic galley` | `ship/light` | 40/1 | 16/0/0/16/0 | 17 | 880/250 |
| `merc galley` | `ship/light` | 30/1 | 1/0/0/1/0 | 8 | 470/150 |
| `merc cog` | `ship/light` | 30/1 | 1/0/0/1/0 | 8 | 470/150 |
| `cors galley` | `ship/light` | 30/1 | 3/0/0/3/0 | 11 | 520/150 |
| `cors cog` | `ship/light` | 30/1 | 3/0/0/3/0 | 11 | 500/150 |
| `m galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |
| `m cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `Inquisitor` | `handler/heavy` | 4/1 | 0/0/0/0/0 | 0 | 1000/0 |

</details>

<details><summary><code>aragon</code>（33 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Jinetes` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Alforrats` | `cavalry/heavy` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Hueste` | `infantry/heavy` | 63/2 | 9/2/2/3/0 | 12 | 300/152 |
| `Apellidos` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelinmen` | `infantry/missile` | 63/2 | 3/0/2/3/2 | 9 | 328/161 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 48/2 | 14/4/8/10/4 | 15 | 500/217 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Chivalric Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 15 | 790/313 |
| `Gendarmes` | `cavalry/heavy` | 23/2 | 12/8/15/10/0 | 18 | 810/320 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `Dismounted Calatrava` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 16 | 860/336 |
| `Calatrava Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 16 | 870/340 |
| `Montesa sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 12 | 560/237 |
| `dismounted montesa` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 580/243 |
| `kmontesa` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 870/340 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `caravel` | `ship/light` | 40/1 | 15/0/0/15/0 | 11 | 850/275 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |
| `grande carrack` | `ship/light` | 66/1 | 35/0/0/35/0 | 11 | 1900/350 |

</details>

<details><summary><code>aztecs</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Greek Militia Cavalry` | `cavalry/light` | 38/2 | 5/2/2/3/4 | 9 | 470/208 |
| `Skythikon` | `cavalry/missile` | 38/2 | 8/0/2/3/0 | 8 | 498/218 |
| `Eristavi` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 12 | 567/240 |
| `Egriseli` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 8 | 538/229 |
| `Kataphractoi` | `cavalry/heavy` | 28/2 | 9/6/12/7/2 | 18 | 695/282 |
| `Latinkon` | `cavalry/heavy` | 28/2 | 9/6/6/7/5 | 16 | 660/270 |
| `Toxotai Kataphractoi` | `cavalry/missile` | 28/2 | 12/0/11/7/2 | 15 | 668/272 |
| `SE Town Militia` | `infantry/light` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `Shubosani` | `infantry/spearmen` | 63/2 | 5/1/2/3/2 | 9 | 270/142 |
| `Metsi Lancers` | `infantry/spearmen` | 58/2 | 7/2/5/6/2 | 9 | 320/156 |
| `Kontaratoi` | `infantry/spearmen` | 58/2 | 8/2/3/9/0 | 12 | 321/158 |
| `Byzantine Spearmen` | `infantry/spearmen` | 63/2 | 5/2/2/3/5 | 9 | 310/155 |
| `Dismounted Byzantine Lancers` | `infantry/spearmen` | 58/2 | 7/2/4/5/5 | 12 | 330/160 |
| `Byzantine Infantry` | `infantry/heavy` | 58/2 | 9/2/4/5/5 | 12 | 350/167 |
| `Khevsur` | `infantry/heavy` | 53/2 | 11/3/6/7/2 | 15 | 390/180 |
| `S Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Trebizond Archers` | `infantry/missile` | 58/2 | 9/0/2/5/2 | 11 | 418/189 |
| `Metsi Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 15 | 508/219 |
| `Aznauri` | `infantry/heavy` | 48/2 | 12/4/7/10/5 | 15 | 480/210 |
| `Monaspa` | `cavalry/heavy` | 23/2 | 12/6/12/10/5 | 18 | 805/318 |
| `Greek Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1160/0 |
| `Tadzreuli` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 590/247 |
| `Mounted Tadzreuli` | `cavalry/light` | 23/2 | 14/4/7/10/5 | 17 | 720/290 |
| `Georgian Knights` | `cavalry/heavy` | 23/2 | 12/8/11/10/5 | 16 | 920/357 |

</details>

<details><summary><code>barons</code>（27 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Razziatori` | `cavalry/light` | 43/2 | 4/1/0/2/2 | 8 | 390/182 |
| `Polish Shooters` | `cavalry/missile` | 38/2 | 7/0/2/3/2 | 9 | 488/214 |
| `Polish Retainers` | `cavalry/heavy` | 28/2 | 9/6/6/7/4 | 16 | 650/267 |
| `Polish Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 17 | 790/313 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/0 | 11 | 280/143 |
| `semigalli` | `infantry/light` | 58/2 | 9/2/0/5/4 | 13 | 300/150 |
| `Woodsmen` | `infantry/light` | 63/2 | 9/2/2/3/0 | 8 | 300/152 |
| `EE Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Polish Halbardiers` | `infantry/heavy` | 58/2 | 9/2/7/5/4 | 12 | 370/173 |
| `Nobili Baltici` | `infantry/light` | 58/2 | 9/2/6/5/5 | 12 | 370/173 |
| `Dismounted Polish Retainers` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 15 | 420/190 |
| `EE Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Dismounted Polish Shooters` | `infantry/missile` | 63/2 | 6/0/2/3/2 | 9 | 378/178 |
| `Dismounted Polish Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 15 | 510/220 |
| `Lancieri Corazzati` | `infantry/spearmen` | 48/2 | 12/4/9/9/6 | 19 | 500/216 |
| `Dismounted Polish Nobles` | `infantry/missile` | 48/2 | 10/0/6/9/4 | 14 | 548/233 |
| `samogizi` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 19 | 480/210 |
| `Polish Nobles` | `cavalry/missile` | 23/2 | 11/0/6/10/4 | 13 | 685/289 |
| `Polish Guard` | `cavalry/heavy` | 23/2 | 12/8/10/10/4 | 16 | 800/316 |
| `EE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/10/5 | 20 | 1150/0 |
| `dievas guard` | `cavalry/heavy` | 23/2 | 12/8/11/9/4 | 19 | 800/317 |
| `Hornet Throwers` | `infantry/missile` | 63/2 | 3/0/2/5/0 | 9 | 332/162 |
| `Serpentine` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1203/351 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |
| `ladya` | `ship/light` | 40/1 | 10/0/0/6/0 | 11 | 600/150 |

</details>

<details><summary><code>byzantium</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Greek Militia Cavalry` | `cavalry/light` | 38/2 | 5/2/2/3/4 | 9 | 470/208 |
| `Skythikon` | `cavalry/missile` | 38/2 | 8/0/2/3/0 | 8 | 498/218 |
| `Byzantine Lancers` | `cavalry/heavy` | 33/2 | 7/4/4/5/5 | 11 | 550/233 |
| `Byzantine Cavalry` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 9 | 538/229 |
| `Kataphractoi` | `cavalry/heavy` | 28/2 | 9/6/12/7/2 | 18 | 695/282 |
| `Kavallarioi` | `cavalry/heavy` | 28/2 | 9/6/6/7/5 | 15 | 660/270 |
| `Vardariotai` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 11 | 598/249 |
| `Latinkon` | `cavalry/heavy` | 28/2 | 9/6/6/7/5 | 16 | 660/270 |
| `Byzantine Horse Archers` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 15 | 653/266 |
| `Toxotai Kataphractoi` | `cavalry/missile` | 28/2 | 12/0/11/7/2 | 15 | 668/272 |
| `SE Town Militia` | `infantry/light` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `Byz Militia` | `infantry/light` | 63/2 | 7/1/2/3/2 | 9 | 290/148 |
| `Kontaratoi` | `infantry/spearmen` | 58/2 | 8/2/3/9/0 | 12 | 321/158 |
| `Byzantine Spearmen` | `infantry/spearmen` | 63/2 | 5/2/2/3/5 | 9 | 310/155 |
| `Dismounted Byzantine Lancers` | `infantry/spearmen` | 58/2 | 7/2/4/5/5 | 12 | 330/160 |
| `Byzantine Infantry` | `infantry/heavy` | 58/2 | 9/2/4/5/5 | 12 | 350/167 |
| `Varangian Guard` | `infantry/heavy` | 53/2 | 13/3/6/7/5 | 16 | 440/197 |
| `S Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Trebizond Archers` | `infantry/missile` | 58/2 | 9/0/2/5/2 | 11 | 418/189 |
| `Byzantine Guard Archers` | `infantry/missile` | 53/2 | 11/0/4/8/2 | 15 | 515/221 |
| `Greek Foot Bodyguard` | `infantry/spearmen` | 48/2 | 12/4/7/10/5 | 15 | 480/210 |
| `Greek Heta Bodyguard` | `cavalry/heavy` | 23/2 | 12/8/9/10/5 | 16 | 800/317 |
| `Greek Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1160/0 |
| `Gasmouloi` | `infantry/missile` | 53/2 | 11/0/3/7/6 | 13 | 530/227 |

</details>

<details><summary><code>cumans</code>（21 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Cuman Light Cav` | `cavalry/missile` | 38/2 | 4/0/0/3/2 | 9 | 418/191 |
| `Arceri nobili cumani` | `cavalry/missile` | 33/2 | 10/0/2/6/0 | 9 | 498/216 |
| `Cuman Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 11 | 550/233 |
| `Mongol Heavy Archers` | `cavalry/missile` | 28/2 | 12/0/8/7/2 | 18 | 628/259 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Jav Militia` | `infantry/missile` | 63/2 | 3/0/2/3/4 | 9 | 349/168 |
| `EE Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Steppe Swords` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Steppe Spears` | `infantry/spearmen` | 58/2 | 7/2/6/5/4 | 12 | 340/163 |
| `St Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Steppe Javs` | `infantry/missile` | 63/2 | 3/0/2/3/2 | 9 | 329/161 |
| `Dismounted Archers` | `infantry/missile` | 58/2 | 9/0/2/5/2 | 14 | 418/189 |
| `Dismounted Heavy Archers` | `infantry/missile` | 48/2 | 14/0/6/10/2 | 15 | 598/249 |
| `Khan's Guard` | `cavalry/heavy` | 23/2 | 12/8/11/10/2 | 18 | 790/313 |
| `Mongol Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/11/4 | 23 | 1150/0 |
| `Hornet Throwers` | `infantry/missile` | 63/2 | 3/0/2/5/0 | 9 | 332/162 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |
| `carrack` | `ship/light` | 60/1 | 30/0/0/30/0 | 11 | 1500/350 |
| `galleass` | `ship/light` | 50/1 | 26/0/0/20/0 | 11 | 1150/275 |
| `ladya` | `ship/light` | 40/1 | 10/0/0/6/0 | 11 | 600/150 |
| `war galley` | `ship/light` | 40/1 | 12/0/0/12/0 | 17 | 700/200 |

</details>

<details><summary><code>denmark</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Scouts` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 11 | 520/223 |
| `Mounted Norse Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 13 | 580/243 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Militia Sergeants` | `infantry/light` | 58/2 | 9/2/5/5/0 | 14 | 313/155 |
| `Viking Raiders` | `infantry/light` | 58/2 | 9/2/2/5/4 | 15 | 320/157 |
| `Feudal MAA` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 15 | 350/167 |
| `Nobili Norv` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 14 | 360/170 |
| `Norse Swordsmen` | `infantry/heavy` | 58/2 | 9/2/6/5/5 | 13 | 370/173 |
| `Sami Axemen` | `infantry/heavy` | 58/2 | 11/2/8/6/0 | 12 | 370/173 |
| `Dismounted Danish Knights` | `infantry/heavy` | 53/2 | 11/3/6/7/5 | 15 | 430/193 |
| `Obudshaer` | `infantry/heavy` | 48/2 | 13/4/9/10/0 | 15 | 461/205 |
| `Gotland Footmen` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 15 | 482/211 |
| `EE Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Norse Archers` | `infantry/missile` | 58/2 | 7/0/5/4/3 | 12 | 418/189 |
| `Norse Axemen` | `infantry/heavy` | 48/2 | 16/4/8/11/0 | 16 | 490/213 |
| `Dismounted Huscarls` | `infantry/heavy` | 48/2 | 16/4/8/11/0 | 15 | 490/213 |
| `Dismounted Clergy` | `infantry/heavy` | 48/2 | 13/4/7/11/4 | 15 | 490/214 |
| `Huscarls` | `cavalry/heavy` | 23/2 | 13/4/7/11/4 | 15 | 690/290 |
| `Armored Clergy` | `cavalry/heavy` | 23/2 | 13/6/10/11/4 | 16 | 642/263 |
| `Danish Knights` | `cavalry/heavy` | 23/2 | 14/6/11/10/4 | 16 | 650/267 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |
| `dragon boat` | `ship/light` | 40/1 | 12/0/0/10/0 | 17 | 670/200 |
| `longboat` | `ship/light` | 30/1 | 8/0/0/5/0 | 17 | 500/150 |

</details>

<details><summary><code>eastern_european</code>（138 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hobilars` | `cavalry/light` | 38/2 | 5/2/2/3/0 | 9 | 430/195 |
| `Alan Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 11 | 470/208 |
| `Turkish Horse Archers` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 8 | 488/214 |
| `Mordvini` | `cavalry/light` | 38/2 | 7/2/2/3/0 | 9 | 370/175 |
| `Trapezitoi` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Monapire` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Bardaneri` | `cavalry/light` | 38/2 | 5/2/0/5/0 | 8 | 410/188 |
| `Akinjis` | `cavalry/missile` | 38/2 | 4/0/2/3/4 | 11 | 448/201 |
| `Horseboys` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 10 | 498/216 |
| `Lithuanian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Turkomans` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 10 | 526/225 |
| `Desert Cavalry` | `cavalry/missile` | 33/2 | 6/0/2/6/0 | 11 | 495/215 |
| `Arab Cavalry` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Turkopoles` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 12 | 538/229 |
| `Cavalleria kazara` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Mazowian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 14 | 560/237 |
| `Albanian Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 520/223 |
| `Cuman Horse Archers` | `cavalry/missile` | 28/2 | 12/0/12/7/4 | 11 | 689/279 |
| `Bulgarian Noble` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 14 | 588/246 |
| `Armenian Cavalry` | `cavalry/heavy` | 28/2 | 9/4/6/7/5 | 16 | 640/263 |
| `Black Hats` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `mount_lucsar` | `cavalry/missile` | 28/2 | 12/0/4/7/2 | 13 | 589/246 |
| `Famiglia Ducale` | `cavalry/heavy` | 23/2 | 12/8/15/10/4 | 16 | 848/332 |
| `Highland Rabble` | `infantry/light` | 68/2 | 2/0/0/2/0 | 8 | 180/112 |
| `Contado Militia` | `infantry/light` | 68/2 | 3/0/0/2/4 | 8 | 232/129 |
| `French Longspears` | `infantry/spearmen` | 68/2 | 4/0/0/2/0 | 8 | 200/118 |
| `Transilvanian Peasants` | `infantry/spearmen` | 63/2 | 5/1/2/3/0 | 9 | 251/133 |
| `Slav Mercenaries` | `infantry/light` | 63/2 | 5/1/0/3/4 | 8 | 270/142 |
| `Kazanchis` | `infantry/light` | 63/2 | 5/1/2/3/4 | 9 | 290/148 |
| `alAshair` | `infantry/light` | 63/2 | 5/1/2/3/2 | 8 | 270/142 |
| `Croat Axemen` | `infantry/light` | 58/2 | 11/2/4/5/0 | 12 | 325/158 |
| `Pavise Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Flemish Pikemen` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 13 | 300/150 |
| `turkoman infranty` | `infantry/light` | 58/2 | 9/2/4/5/4 | 12 | 320/160 |
| `Fanti Fiamminghi` | `infantry/heavy` | 58/2 | 7/2/4/5/0 | 12 | 280/143 |
| `Merc Sudovian Tribesmen` | `infantry/light` | 58/2 | 9/2/2/5/2 | 10 | 300/150 |
| `Kartlian` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 13 | 330/160 |
| `Viking Spears` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Andal Spearmen` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `guardia polotsk` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 19 | 360/170 |
| `Crimean Goths` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Fanti Boemi` | `infantry/spearmen` | 58/2 | 7/2/2/5/6 | 12 | 320/156 |
| `Berrovieri` | `infantry/light` | 58/2 | 7/2/4/4/3 | 11 | 325/158 |
| `Sudanese Tribesmen` | `infantry/light` | 58/2 | 9/2/0/5/4 | 12 | 300/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 11 | 330/160 |
| `Lotaringi` | `infantry/spearmen` | 58/2 | 7/2/6/5/5 | 13 | 350/167 |
| `NRW Huskarl` | `infantry/light` | 58/2 | 11/2/2/5/0 | 12 | 300/150 |
| `Galloglaich` | `infantry/heavy` | 58/2 | 11/2/7/6/0 | 14 | 360/170 |
| `Dismounted Arab Cavalry` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 12 | 340/163 |
| `syrian axemen` | `infantry/heavy` | 58/2 | 11/2/2/5/0 | 13 | 300/150 |
| `Highland Pikemen` | `infantry/spearmen` | 58/2 | 7/2/1/6/0 | 12 | 271/140 |
| `Dismounted lanceri kazari` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 15 | 390/180 |
| `Swabian Swordsmen` | `infantry/heavy` | 53/2 | 13/3/7/8/0 | 15 | 420/190 |
| `Zweihander` | `infantry/heavy` | 53/2 | 13/3/7/9/0 | 15 | 422/191 |
| `Greco Latin Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 490/213 |
| `fanti navarresi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 19 | 500/217 |
| `Balkan Archers` | `infantry/missile` | 68/2 | 2/0/4/2/0 | 8 | 280/145 |
| `EE Hunters` | `infantry/missile` | 63/2 | 5/0/2/3/0 | 9 | 334/163 |
| `Turingi` | `infantry/missile` | 63/2 | 5/0/2/3/2 | 8 | 350/168 |
| `Lithuanian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 12 | 398/183 |
| `Desert Archers` | `infantry/missile` | 58/2 | 6/0/1/5/2 | 9 | 370/172 |
| `Nubian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Armenian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Bulgarian Brigands` | `infantry/missile` | 58/2 | 9/0/6/5/2 | 12 | 443/199 |
| `turkoman foot archer` | `infantry/missile` | 58/2 | 8/0/4/5/2 | 12 | 398/183 |
| `Armenians of Celicia` | `infantry/missile` | 58/2 | 9/0/5/4/1 | 12 | 428/193 |
| `French Crossbowmen` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 12 | 419/190 |
| `Besteiros` | `infantry/missile` | 58/2 | 8/0/2/6/0 | 12 | 378/176 |
| `Irish Kerns` | `infantry/missile` | 58/2 | 5/0/0/5/2 | 12 | 348/166 |
| `navarra_light` | `infantry/missile` | 58/2 | 5/0/0/5/4 | 12 | 348/166 |
| `Almughavars` | `infantry/missile` | 53/2 | 7/0/4/7/3 | 15 | 442/198 |
| `venedi` | `infantry/missile` | 48/2 | 9/0/6/7/4 | 14 | 538/230 |
| `Andalusian Crossbowmen` | `infantry/missile` | 53/2 | 10/0/5/7/0 | 13 | 468/206 |
| `Briganti Inglesi` | `infantry/missile` | 53/2 | 11/0/3/8/0 | 15 | 485/210 |
| `Lusitanian Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/4 | 13 | 383/177 |
| `Sudanese Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 12 | 368/172 |
| `peltastoi` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 11 | 368/172 |
| `Lithuanian Warriors` | `infantry/missile` | 58/2 | 6/0/2/7/0 | 13 | 369/172 |
| `giavellottisti valacchi` | `infantry/missile` | 53/2 | 7/0/4/6/5 | 15 | 448/200 |
| `arcieri prussi` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 474/208 |
| `Sicilian Muslim Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 13 | 508/219 |
| `crossbow volinia` | `infantry/missile` | 48/2 | 14/0/5/11/0 | 15 | 564/239 |
| `kursi` | `infantry/missile` | 48/2 | 13/0/4/10/2 | 15 | 554/235 |
| `Heavy Norman Knights` | `cavalry/heavy` | 23/2 | 12/8/10/10/5 | 19 | 810/320 |
| `Pilgrims` | `infantry/light` | 68/2 | 5/0/2/2/2 | 11 | 155/102 |
| `Dismounted Tuareg` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 14 | 300/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 33/2 | 10/0/2/7/2 | 11 | 547/232 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 33/2 | 7/4/2/7/2 | 15 | 529/226 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 28/2 | 9/6/11/7/4 | 15 | 700/280 |
| `Elephants Mercs` | `cavalry/heavy` | 21/7 | 19/12/20/11/0 | 19 | 1300/450 |
| `teutons sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 570/240 |
| `Fanti Teutonici` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Teutonic Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 16 | 880/343 |
| `fitiyanCAV` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 760/304 |
| `fitiyanARC` | `cavalry/missile` | 23/2 | 15/0/7/10/2 | 14 | 778/309 |
| `Greek Firethrower` | `infantry/missile` | 20/2 | 20/0/6/5/0 | 12 | 528/226 |
| `Hand Gunners` | `infantry/missile` | 50/2 | 18/5/7/7/0 | 11 | 608/254 |
| `Mangonel` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1123/331 |
| `Ballista` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 905/276 |
| `Catapult` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1010/303 |
| `Trebuchet` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1041/310 |
| `Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1151/338 |
| `Grand Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1164/341 |
| `Mercenary Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2058/564 |
| `Mercenary Monster Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 20 | 2088/572 |
| `Mercenary Rocket Launcher` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2083/571 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 14 | 1370/507 |
| `Mercenary German Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 13 | 1370/507 |
| `Crusader Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 16 | 1360/503 |
| `Serbian Hussars` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 1320/490 |
| `Bedouin Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 12 | 1100/417 |
| `Mercenary Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 13 | 1590/580 |
| `Condottieri` | `cavalry/heavy` | 23/2 | 12/8/10/10/2 | 12 | 1580/577 |
| `Mutatawwi'a` | `infantry/light` | 68/2 | 6/1/0/5/0 | 13 | 920/357 |
| `Razziatori Gallesi` | `infantry/light` | 58/2 | 9/1/4/5/0 | 12 | 990/380 |
| `Welsh Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 12 | 1098/419 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 53/2 | 9/0/4/4/6 | 12 | 1168/436 |
| `Mercenary Crossbowmen` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 11 | 1090/413 |
| `Ghazis` | `infantry/light` | 58/2 | 8/2/2/5/2 | 11 | 990/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 15 | 1060/403 |
| `Mercenary Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 11 | 1040/397 |
| `Routiers` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 11 | 1040/397 |
| `Free Company Longbowmen` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 1198/450 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 53/2 | 9/3/6/7/5 | 13 | 1100/417 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 53/2 | 10/3/6/7/5 | 14 | 1111/420 |
| `Druzhina Spearmen` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 14 | 1090/413 |
| `Swiss Pikemen` | `infantry/spearmen` | 48/2 | 11/5/9/11/0 | 15 | 1160/437 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 11 | 1180/443 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 1210/453 |
| `carrack` | `ship/light` | 60/1 | 30/0/0/30/0 | 11 | 1500/350 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Alchemist` | `handler/missile` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Witch` | `handler/spearmen` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Radhani_Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 341/163 |
| `Radhani_Archers` | `infantry/missile` | 58/2 | 9/0/3/6/0 | 12 | 409/186 |
| `Communio_Corp` | `infantry/heavy` | 58/2 | 10/2/5/5/4 | 14 | 1062/404 |

</details>

<details><summary><code>egypt</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Isl Light Cav` | `cavalry/light` | 38/2 | 5/2/2/3/4 | 9 | 470/208 |
| `Light Faris` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 10 | 540/230 |
| `iqtadar` | `cavalry/missile` | 33/2 | 10/0/6/5/2 | 12 | 548/233 |
| `Mamluks` | `cavalry/heavy` | 28/2 | 9/6/8/7/4 | 16 | 670/273 |
| `Mamluk Archers` | `cavalry/missile` | 28/2 | 12/0/8/7/2 | 16 | 628/259 |
| `Sibyan al Khass` | `cavalry/heavy` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `ME Spear Militia` | `infantry/spearmen` | 63/2 | 5/1/0/3/4 | 9 | 270/142 |
| `BCahdath` | `infantry/light` | 58/2 | 7/2/2/5/2 | 10 | 280/143 |
| `ME Halberd Militia` | `infantry/spearmen` | 53/2 | 9/3/5/10/0 | 14 | 370/174 |
| `Saracen Militia` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 12 | 330/160 |
| `Ajnad` | `infantry/light` | 58/2 | 8/2/4/5/4 | 12 | 330/160 |
| `ME Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelin Isl` | `infantry/missile` | 63/2 | 3/0/0/3/4 | 9 | 328/161 |
| `Arcieri Mamelucchi` | `infantry/missile` | 53/2 | 11/0/6/7/2 | 19 | 518/223 |
| `Tabardariyya` | `infantry/heavy` | 48/2 | 14/4/8/10/0 | 15 | 460/204 |
| `Dismounted Faris` | `infantry/spearmen` | 48/2 | 12/4/6/10/4 | 15 | 460/203 |
| `Faris` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 740/297 |
| `Royal Mamluks` | `cavalry/heavy` | 23/2 | 12/8/11/10/2 | 17 | 790/313 |
| `ME Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1190/0 |
| `Hashishim` | `infantry/light` | 48/2 | 15/4/6/11/0 | 16 | 560/237 |
| `Heavy Hashishim` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 16 | 580/243 |
| `Mounted Hashishim` | `cavalry/heavy` | 23/2 | 14/8/6/11/4 | 16 | 730/294 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |

</details>

<details><summary><code>emirs</code>（17 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `subash` | `cavalry/light` | 38/2 | 5/2/2/3/2 | 8 | 440/200 |
| `fanciulle bulgare` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 12 | 488/214 |
| `elbir` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 12 | 550/233 |
| `Oglan` | `cavalry/heavy` | 28/2 | 9/6/9/7/4 | 16 | 670/273 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/0 | 11 | 280/143 |
| `Woodsmen` | `infantry/light` | 63/2 | 9/2/2/3/0 | 8 | 300/152 |
| `kursibay` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 12 | 330/160 |
| `birik` | `infantry/spearmen` | 58/2 | 7/2/2/5/2 | 9 | 280/143 |
| `candar` | `infantry/heavy` | 58/2 | 9/2/6/5/5 | 13 | 369/173 |
| `djura` | `infantry/heavy` | 53/2 | 13/3/6/7/5 | 13 | 440/197 |
| `St Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `kaves` | `infantry/missile` | 58/2 | 9/0/2/5/2 | 12 | 418/189 |
| `Yuldash` | `infantry/spearmen` | 48/2 | 12/4/7/10/4 | 19 | 470/207 |
| `yaran` | `cavalry/heavy` | 23/2 | 12/8/11/10/5 | 16 | 820/323 |
| `EE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/10/5 | 20 | 1150/0 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |

</details>

<details><summary><code>england</code>（30 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Mailed Knights` | `cavalry/heavy` | 33/2 | 7/4/5/5/5 | 12 | 550/237 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Militia Sergeants` | `infantry/light` | 58/2 | 9/2/5/5/0 | 14 | 313/155 |
| `Billmen` | `infantry/heavy` | 63/2 | 5/2/2/5/0 | 8 | 288/147 |
| `Armored Sergeants` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Feudal MAA` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 15 | 350/167 |
| `Heavy Billmen` | `infantry/heavy` | 53/2 | 10/3/7/9/0 | 14 | 391/180 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 9 | 373/174 |
| `Yeoman Archers` | `infantry/missile` | 53/2 | 11/0/2/8/2 | 14 | 479/209 |
| `Dismounted Longbowmen` | `infantry/missile` | 48/2 | 14/0/4/11/2 | 15 | 588/246 |
| `Armored Swordsmen` | `infantry/heavy` | 48/2 | 14/4/8/10/4 | 15 | 500/217 |
| `Dismounted English Knights` | `infantry/heavy` | 48/2 | 16/4/8/10/0 | 15 | 480/210 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `English Knights` | `cavalry/heavy` | 23/2 | 12/8/12/10/4 | 16 | 820/324 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |

</details>

<details><summary><code>france</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Mailed Knights` | `cavalry/heavy` | 33/2 | 7/4/5/5/5 | 12 | 550/237 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Noble Knights` | `cavalry/heavy` | 23/2 | 12/8/11/10/4 | 18 | 806/318 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/6/5/0 | 10 | 302/150 |
| `Armored Sergeants` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Feudal MAA` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 15 | 350/167 |
| `Dismounted Noble Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 15 | 510/220 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Gens de Trait` | `infantry/missile` | 53/2 | 11/0/7/7/0 | 15 | 508/219 |
| `Scots Guard` | `infantry/missile` | 48/2 | 14/0/9/10/0 | 15 | 608/253 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Lancers` | `cavalry/heavy` | 23/2 | 12/8/16/10/0 | 18 | 820/323 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `lazzariti sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 11 | 560/237 |
| `Dismounted Lazzariti` | `infantry/heavy` | 48/2 | 13/4/6/9/5 | 15 | 570/240 |
| `Lazzariti Knights` | `cavalry/heavy` | 23/2 | 12/8/7/9/5 | 16 | 870/340 |
| `Serpentine` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1203/351 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |

</details>

<details><summary><code>greek</code>（139 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hobilars` | `cavalry/light` | 38/2 | 5/2/2/3/0 | 9 | 430/195 |
| `Alan Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 11 | 470/208 |
| `Turkish Horse Archers` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 8 | 488/214 |
| `Mordvini` | `cavalry/light` | 38/2 | 7/2/2/3/0 | 9 | 370/175 |
| `Trapezitoi` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Monapire` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Bardaneri` | `cavalry/light` | 38/2 | 5/2/0/5/0 | 8 | 410/188 |
| `Akinjis` | `cavalry/missile` | 38/2 | 4/0/2/3/4 | 11 | 448/201 |
| `Horseboys` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 10 | 498/216 |
| `Lithuanian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Turkomans` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 10 | 526/225 |
| `Desert Cavalry` | `cavalry/missile` | 33/2 | 6/0/2/6/0 | 11 | 495/215 |
| `Arab Cavalry` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Turkopoles` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 12 | 538/229 |
| `Cavalleria kazara` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Mazowian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 14 | 560/237 |
| `Albanian Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 520/223 |
| `Cuman Horse Archers` | `cavalry/missile` | 28/2 | 12/0/12/7/4 | 11 | 689/279 |
| `Bulgarian Noble` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 14 | 588/246 |
| `Armenian Cavalry` | `cavalry/heavy` | 28/2 | 9/4/6/7/5 | 16 | 640/263 |
| `Black Hats` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `mount_lucsar` | `cavalry/missile` | 28/2 | 12/0/4/7/2 | 13 | 589/246 |
| `Famiglia Ducale` | `cavalry/heavy` | 23/2 | 12/8/15/10/4 | 16 | 848/332 |
| `Highland Rabble` | `infantry/light` | 68/2 | 2/0/0/2/0 | 8 | 180/112 |
| `Contado Militia` | `infantry/light` | 68/2 | 3/0/0/2/4 | 8 | 232/129 |
| `French Longspears` | `infantry/spearmen` | 68/2 | 4/0/0/2/0 | 8 | 200/118 |
| `Transilvanian Peasants` | `infantry/spearmen` | 63/2 | 5/1/2/3/0 | 9 | 251/133 |
| `Slav Mercenaries` | `infantry/light` | 63/2 | 5/1/0/3/4 | 8 | 270/142 |
| `Kazanchis` | `infantry/light` | 63/2 | 5/1/2/3/4 | 9 | 290/148 |
| `alAshair` | `infantry/light` | 63/2 | 5/1/2/3/2 | 8 | 270/142 |
| `Croat Axemen` | `infantry/light` | 58/2 | 11/2/4/5/0 | 12 | 325/158 |
| `Pavise Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Flemish Pikemen` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 13 | 300/150 |
| `turkoman infranty` | `infantry/light` | 58/2 | 9/2/4/5/4 | 12 | 320/160 |
| `Fanti Fiamminghi` | `infantry/heavy` | 58/2 | 7/2/4/5/0 | 12 | 280/143 |
| `Merc Sudovian Tribesmen` | `infantry/light` | 58/2 | 9/2/2/5/2 | 10 | 300/150 |
| `Kartlian` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 13 | 330/160 |
| `Viking Spears` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Andal Spearmen` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `guardia polotsk` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 19 | 360/170 |
| `Crimean Goths` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Fanti Boemi` | `infantry/spearmen` | 58/2 | 7/2/2/5/6 | 12 | 320/156 |
| `Berrovieri` | `infantry/light` | 58/2 | 7/2/4/4/3 | 11 | 325/158 |
| `Sudanese Tribesmen` | `infantry/light` | 58/2 | 9/2/0/5/4 | 12 | 300/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 11 | 330/160 |
| `Lotaringi` | `infantry/spearmen` | 58/2 | 7/2/6/5/5 | 13 | 350/167 |
| `NRW Huskarl` | `infantry/light` | 58/2 | 11/2/2/5/0 | 12 | 300/150 |
| `Galloglaich` | `infantry/heavy` | 58/2 | 11/2/7/6/0 | 14 | 360/170 |
| `Dismounted Arab Cavalry` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 12 | 340/163 |
| `syrian axemen` | `infantry/heavy` | 58/2 | 11/2/2/5/0 | 13 | 300/150 |
| `Highland Pikemen` | `infantry/spearmen` | 58/2 | 7/2/1/6/0 | 12 | 271/140 |
| `Dismounted lanceri kazari` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 15 | 390/180 |
| `Swabian Swordsmen` | `infantry/heavy` | 53/2 | 13/3/7/8/0 | 15 | 420/190 |
| `Zweihander` | `infantry/heavy` | 53/2 | 13/3/7/9/0 | 15 | 422/191 |
| `Greco Latin Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 490/213 |
| `fanti navarresi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 19 | 500/217 |
| `Balkan Archers` | `infantry/missile` | 68/2 | 2/0/4/2/0 | 8 | 280/145 |
| `EE Hunters` | `infantry/missile` | 63/2 | 5/0/2/3/0 | 9 | 334/163 |
| `Turingi` | `infantry/missile` | 63/2 | 5/0/2/3/2 | 8 | 350/168 |
| `Lithuanian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 12 | 398/183 |
| `Desert Archers` | `infantry/missile` | 58/2 | 6/0/1/5/2 | 9 | 370/172 |
| `Nubian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Armenian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Bulgarian Brigands` | `infantry/missile` | 58/2 | 9/0/6/5/2 | 12 | 443/199 |
| `turkoman foot archer` | `infantry/missile` | 58/2 | 8/0/4/5/2 | 12 | 398/183 |
| `Armenians of Celicia` | `infantry/missile` | 58/2 | 9/0/5/4/1 | 12 | 428/193 |
| `French Crossbowmen` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 12 | 419/190 |
| `Besteiros` | `infantry/missile` | 58/2 | 8/0/2/6/0 | 12 | 378/176 |
| `Irish Kerns` | `infantry/missile` | 58/2 | 5/0/0/5/2 | 12 | 348/166 |
| `navarra_light` | `infantry/missile` | 58/2 | 5/0/0/5/4 | 12 | 348/166 |
| `Almughavars` | `infantry/missile` | 53/2 | 7/0/4/7/3 | 15 | 442/198 |
| `venedi` | `infantry/missile` | 48/2 | 9/0/6/7/4 | 14 | 538/230 |
| `Andalusian Crossbowmen` | `infantry/missile` | 53/2 | 10/0/5/7/0 | 13 | 468/206 |
| `Briganti Inglesi` | `infantry/missile` | 53/2 | 11/0/3/8/0 | 15 | 485/210 |
| `Lusitanian Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/4 | 13 | 383/177 |
| `Sudanese Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 12 | 368/172 |
| `peltastoi` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 11 | 368/172 |
| `Lithuanian Warriors` | `infantry/missile` | 58/2 | 6/0/2/7/0 | 13 | 369/172 |
| `giavellottisti valacchi` | `infantry/missile` | 53/2 | 7/0/4/6/5 | 15 | 448/200 |
| `arcieri prussi` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 474/208 |
| `Sicilian Muslim Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 13 | 508/219 |
| `crossbow volinia` | `infantry/missile` | 48/2 | 14/0/5/11/0 | 15 | 564/239 |
| `kursi` | `infantry/missile` | 48/2 | 13/0/4/10/2 | 15 | 554/235 |
| `Heavy Norman Knights` | `cavalry/heavy` | 23/2 | 12/8/10/10/5 | 19 | 810/320 |
| `Pilgrims` | `infantry/light` | 68/2 | 5/0/2/2/2 | 11 | 155/102 |
| `Dismounted Tuareg` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 14 | 300/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 33/2 | 10/0/2/7/2 | 11 | 547/232 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 33/2 | 7/4/2/7/2 | 15 | 529/226 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 28/2 | 9/6/11/7/4 | 15 | 700/280 |
| `Elephants Mercs` | `cavalry/heavy` | 21/7 | 19/12/20/11/0 | 19 | 1300/450 |
| `teutons sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 570/240 |
| `Fanti Teutonici` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Teutonic Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 16 | 880/343 |
| `fitiyanCAV` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 760/304 |
| `fitiyanARC` | `cavalry/missile` | 23/2 | 15/0/7/10/2 | 14 | 778/309 |
| `Greek Firethrower` | `infantry/missile` | 20/2 | 20/0/6/5/0 | 12 | 528/226 |
| `Hand Gunners` | `infantry/missile` | 50/2 | 18/5/7/7/0 | 11 | 608/254 |
| `Mangonel` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1123/331 |
| `Ballista` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 905/276 |
| `Catapult` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1010/303 |
| `Trebuchet` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1041/310 |
| `Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1151/338 |
| `Grand Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1164/341 |
| `Mercenary Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2058/564 |
| `Mercenary Monster Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 20 | 2088/572 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 14 | 1370/507 |
| `Mercenary German Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 13 | 1370/507 |
| `Crusader Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 16 | 1360/503 |
| `Serbian Hussars` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 1320/490 |
| `Bedouin Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 12 | 1100/417 |
| `Mercenary Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 13 | 1590/580 |
| `Condottieri` | `cavalry/heavy` | 23/2 | 12/8/10/10/2 | 12 | 1580/577 |
| `Mutatawwi'a` | `infantry/light` | 68/2 | 6/1/0/5/0 | 13 | 920/357 |
| `Razziatori Gallesi` | `infantry/light` | 58/2 | 9/1/4/5/0 | 12 | 990/380 |
| `Welsh Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 12 | 1098/419 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 53/2 | 9/0/4/4/6 | 12 | 1168/436 |
| `Mercenary Crossbowmen` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 11 | 1090/413 |
| `Ghazis` | `infantry/light` | 58/2 | 8/2/2/5/2 | 11 | 990/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 15 | 1060/403 |
| `Mercenary Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 11 | 1040/397 |
| `Routiers` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 11 | 1040/397 |
| `Free Company Longbowmen` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 1198/450 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 53/2 | 9/3/6/7/5 | 13 | 1100/417 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 53/2 | 10/3/6/7/5 | 14 | 1111/420 |
| `Druzhina Spearmen` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 14 | 1090/413 |
| `Swiss Pikemen` | `infantry/spearmen` | 48/2 | 11/5/9/11/0 | 15 | 1160/437 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 11 | 1180/443 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 1210/453 |
| `carrack` | `ship/light` | 60/1 | 30/0/0/30/0 | 11 | 1500/350 |
| `dromon` | `ship/light` | 40/1 | 7/0/0/9/0 | 17 | 600/150 |
| `lanternas` | `ship/light` | 50/1 | 18/0/0/18/0 | 11 | 970/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Alchemist` | `handler/missile` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Witch` | `handler/spearmen` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Radhani_Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 341/163 |
| `Radhani_Archers` | `infantry/missile` | 58/2 | 9/0/3/6/0 | 12 | 409/186 |
| `Communio_Corp` | `infantry/heavy` | 58/2 | 10/2/5/5/4 | 14 | 1062/404 |

</details>

<details><summary><code>hre</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Mailed Knights` | `cavalry/heavy` | 33/2 | 7/4/5/5/5 | 12 | 550/237 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Gothic Knights` | `cavalry/heavy` | 23/2 | 12/8/16/10/0 | 17 | 840/330 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/6/5/0 | 10 | 302/150 |
| `Armored Sergeants` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `ghib_spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/6 | 12 | 350/167 |
| `Feudal MAA` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 15 | 350/167 |
| `Dismounted Gothic Knights` | `infantry/heavy` | 48/2 | 16/4/11/10/0 | 15 | 510/220 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/1 | 12 | 390/180 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 48/2 | 13/4/9/10/4 | 14 | 501/217 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Imperial Knights` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 17 | 850/333 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `lazzariti sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 11 | 560/237 |
| `Dismounted Lazzariti` | `infantry/heavy` | 48/2 | 13/4/6/9/5 | 15 | 570/240 |
| `Lazzariti Knights` | `cavalry/heavy` | 23/2 | 12/8/7/9/5 | 16 | 870/340 |
| `portaspada sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 12 | 560/237 |
| `Dismounted Portaspada` | `infantry/heavy` | 48/2 | 14/4/8/11/0 | 15 | 570/240 |
| `Knights Portaspada` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 870/340 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |

</details>

<details><summary><code>hungary</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `EE Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 9 | 470/208 |
| `Magyar Cavalry` | `cavalry/missile` | 33/2 | 10/0/2/6/0 | 9 | 498/217 |
| `Magyar Retainers` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 12 | 550/233 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Jav Militia` | `infantry/missile` | 63/2 | 3/0/2/3/4 | 9 | 349/168 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Jobbagy` | `infantry/light` | 63/2 | 7/2/3/3/2 | 9 | 310/155 |
| `Magyar Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Steppe Swords` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Halberd Armati` | `infantry/spearmen` | 58/2 | 7/2/7/7/0 | 12 | 330/160 |
| `St Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `EE Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/2 | 12 | 390/180 |
| `Magyar Archers` | `infantry/missile` | 53/2 | 11/0/2/7/4 | 15 | 482/209 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 15 | 510/220 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `E Chivalric Knights` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 16 | 830/327 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `Great Cross` | `siege/light` | 58/2 | 7/2/5/5/5 | 18 | 390/190 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `cavalierisepolcro` | `cavalry/heavy` | 23/2 | 14/8/7/10/5 | 16 | 740/297 |
| `guardianisepolcro` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Serpentine` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1203/351 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `Serbian Knights` | `cavalry/heavy` | 28/2 | 9/6/6/7/5 | 17 | 1460/537 |
| `Battlefield Assassins` | `infantry/light` | 58/2 | 11/2/1/6/4 | 14 | 1050/400 |
| `galleass` | `ship/light` | 50/1 | 26/0/0/20/0 | 11 | 1150/275 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |
| `war galley` | `ship/light` | 40/1 | 12/0/0/12/0 | 17 | 700/200 |
| `First_Pishalki` | `infantry/missile` | 50/2 | 19/5/5/8/0 | 12 | 615/256 |

</details>

<details><summary><code>mesoamerican</code>（141 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hobilars` | `cavalry/light` | 38/2 | 5/2/2/3/0 | 9 | 430/195 |
| `Alan Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 11 | 470/208 |
| `Turkish Horse Archers` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 8 | 488/214 |
| `Mordvini` | `cavalry/light` | 38/2 | 7/2/2/3/0 | 9 | 370/175 |
| `Trapezitoi` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Monapire` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Bardaneri` | `cavalry/light` | 38/2 | 5/2/0/5/0 | 8 | 410/188 |
| `Akinjis` | `cavalry/missile` | 38/2 | 4/0/2/3/4 | 11 | 448/201 |
| `Horseboys` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 10 | 498/216 |
| `Lithuanian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Turkomans` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 10 | 526/225 |
| `Desert Cavalry` | `cavalry/missile` | 33/2 | 6/0/2/6/0 | 11 | 495/215 |
| `Arab Cavalry` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Turkopoles` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 12 | 538/229 |
| `Cavalleria kazara` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Mazowian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 14 | 560/237 |
| `Albanian Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 520/223 |
| `Cuman Horse Archers` | `cavalry/missile` | 28/2 | 12/0/12/7/4 | 11 | 689/279 |
| `Bulgarian Noble` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 14 | 588/246 |
| `Armenian Cavalry` | `cavalry/heavy` | 28/2 | 9/4/6/7/5 | 16 | 640/263 |
| `Black Hats` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `mount_lucsar` | `cavalry/missile` | 28/2 | 12/0/4/7/2 | 13 | 589/246 |
| `Famiglia Ducale` | `cavalry/heavy` | 23/2 | 12/8/15/10/4 | 16 | 848/332 |
| `Highland Rabble` | `infantry/light` | 68/2 | 2/0/0/2/0 | 8 | 180/112 |
| `Contado Militia` | `infantry/light` | 68/2 | 3/0/0/2/4 | 8 | 232/129 |
| `French Longspears` | `infantry/spearmen` | 68/2 | 4/0/0/2/0 | 8 | 200/118 |
| `Transilvanian Peasants` | `infantry/spearmen` | 63/2 | 5/1/2/3/0 | 9 | 251/133 |
| `Slav Mercenaries` | `infantry/light` | 63/2 | 5/1/0/3/4 | 8 | 270/142 |
| `Kazanchis` | `infantry/light` | 63/2 | 5/1/2/3/4 | 9 | 290/148 |
| `alAshair` | `infantry/light` | 63/2 | 5/1/2/3/2 | 8 | 270/142 |
| `Croat Axemen` | `infantry/light` | 58/2 | 11/2/4/5/0 | 12 | 325/158 |
| `Pavise Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Flemish Pikemen` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 13 | 300/150 |
| `turkoman infranty` | `infantry/light` | 58/2 | 9/2/4/5/4 | 12 | 320/160 |
| `Fanti Fiamminghi` | `infantry/heavy` | 58/2 | 7/2/4/5/0 | 12 | 280/143 |
| `Merc Sudovian Tribesmen` | `infantry/light` | 58/2 | 9/2/2/5/2 | 10 | 300/150 |
| `Kartlian` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 13 | 330/160 |
| `Viking Spears` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Andal Spearmen` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `guardia polotsk` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 19 | 360/170 |
| `Crimean Goths` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Fanti Boemi` | `infantry/spearmen` | 58/2 | 7/2/2/5/6 | 12 | 320/156 |
| `Berrovieri` | `infantry/light` | 58/2 | 7/2/4/4/3 | 11 | 325/158 |
| `Sudanese Tribesmen` | `infantry/light` | 58/2 | 9/2/0/5/4 | 12 | 300/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 11 | 330/160 |
| `Lotaringi` | `infantry/spearmen` | 58/2 | 7/2/6/5/5 | 13 | 350/167 |
| `NRW Huskarl` | `infantry/light` | 58/2 | 11/2/2/5/0 | 12 | 300/150 |
| `Galloglaich` | `infantry/heavy` | 58/2 | 11/2/7/6/0 | 14 | 360/170 |
| `Dismounted Arab Cavalry` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 12 | 340/163 |
| `syrian axemen` | `infantry/heavy` | 58/2 | 11/2/2/5/0 | 13 | 300/150 |
| `Highland Pikemen` | `infantry/spearmen` | 58/2 | 7/2/1/6/0 | 12 | 271/140 |
| `Dismounted lanceri kazari` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 15 | 390/180 |
| `Swabian Swordsmen` | `infantry/heavy` | 53/2 | 13/3/7/8/0 | 15 | 420/190 |
| `Zweihander` | `infantry/heavy` | 53/2 | 13/3/7/9/0 | 15 | 422/191 |
| `Greco Latin Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 490/213 |
| `fanti navarresi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 19 | 500/217 |
| `Balkan Archers` | `infantry/missile` | 68/2 | 2/0/4/2/0 | 8 | 280/145 |
| `EE Hunters` | `infantry/missile` | 63/2 | 5/0/2/3/0 | 9 | 334/163 |
| `Turingi` | `infantry/missile` | 63/2 | 5/0/2/3/2 | 8 | 350/168 |
| `Lithuanian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 12 | 398/183 |
| `Desert Archers` | `infantry/missile` | 58/2 | 6/0/1/5/2 | 9 | 370/172 |
| `Nubian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Armenian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Bulgarian Brigands` | `infantry/missile` | 58/2 | 9/0/6/5/2 | 12 | 443/199 |
| `turkoman foot archer` | `infantry/missile` | 58/2 | 8/0/4/5/2 | 12 | 398/183 |
| `Armenians of Celicia` | `infantry/missile` | 58/2 | 9/0/5/4/1 | 12 | 428/193 |
| `French Crossbowmen` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 12 | 419/190 |
| `Besteiros` | `infantry/missile` | 58/2 | 8/0/2/6/0 | 12 | 378/176 |
| `Irish Kerns` | `infantry/missile` | 58/2 | 5/0/0/5/2 | 12 | 348/166 |
| `navarra_light` | `infantry/missile` | 58/2 | 5/0/0/5/4 | 12 | 348/166 |
| `Almughavars` | `infantry/missile` | 53/2 | 7/0/4/7/3 | 15 | 442/198 |
| `venedi` | `infantry/missile` | 48/2 | 9/0/6/7/4 | 14 | 538/230 |
| `Andalusian Crossbowmen` | `infantry/missile` | 53/2 | 10/0/5/7/0 | 13 | 468/206 |
| `Briganti Inglesi` | `infantry/missile` | 53/2 | 11/0/3/8/0 | 15 | 485/210 |
| `Lusitanian Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/4 | 13 | 383/177 |
| `Sudanese Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 12 | 368/172 |
| `peltastoi` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 11 | 368/172 |
| `Lithuanian Warriors` | `infantry/missile` | 58/2 | 6/0/2/7/0 | 13 | 369/172 |
| `giavellottisti valacchi` | `infantry/missile` | 53/2 | 7/0/4/6/5 | 15 | 448/200 |
| `arcieri prussi` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 474/208 |
| `Sicilian Muslim Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 13 | 508/219 |
| `crossbow volinia` | `infantry/missile` | 48/2 | 14/0/5/11/0 | 15 | 564/239 |
| `kursi` | `infantry/missile` | 48/2 | 13/0/4/10/2 | 15 | 554/235 |
| `Heavy Norman Knights` | `cavalry/heavy` | 23/2 | 12/8/10/10/5 | 19 | 810/320 |
| `Pilgrims` | `infantry/light` | 68/2 | 5/0/2/2/2 | 11 | 155/102 |
| `Great Cross` | `siege/light` | 58/2 | 7/2/5/5/5 | 18 | 390/190 |
| `Dismounted Tuareg` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 14 | 300/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 33/2 | 10/0/2/7/2 | 11 | 547/232 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 33/2 | 7/4/2/7/2 | 15 | 529/226 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 28/2 | 9/6/11/7/4 | 15 | 700/280 |
| `Elephants Mercs` | `cavalry/heavy` | 21/7 | 19/12/20/11/0 | 19 | 1300/450 |
| `teutons sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 570/240 |
| `Fanti Teutonici` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Teutonic Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 16 | 880/343 |
| `cavalierisepolcro` | `cavalry/heavy` | 23/2 | 14/8/7/10/5 | 16 | 740/297 |
| `guardianisepolcro` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `fitiyanCAV` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 760/304 |
| `fitiyanARC` | `cavalry/missile` | 23/2 | 15/0/7/10/2 | 14 | 778/309 |
| `Greek Firethrower` | `infantry/missile` | 20/2 | 20/0/6/5/0 | 12 | 528/226 |
| `Hand Gunners` | `infantry/missile` | 50/2 | 18/5/7/7/0 | 11 | 608/254 |
| `Mangonel` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1123/331 |
| `Ballista` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 905/276 |
| `Catapult` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1010/303 |
| `Trebuchet` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1041/310 |
| `Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1151/338 |
| `Grand Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1164/341 |
| `Mercenary Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2058/564 |
| `Mercenary Monster Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 20 | 2088/572 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 14 | 1370/507 |
| `Mercenary German Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 13 | 1370/507 |
| `Crusader Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 16 | 1360/503 |
| `Serbian Hussars` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 1320/490 |
| `Bedouin Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 12 | 1100/417 |
| `Mercenary Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 13 | 1590/580 |
| `Condottieri` | `cavalry/heavy` | 23/2 | 12/8/10/10/2 | 12 | 1580/577 |
| `Mutatawwi'a` | `infantry/light` | 68/2 | 6/1/0/5/0 | 13 | 920/357 |
| `Razziatori Gallesi` | `infantry/light` | 58/2 | 9/1/4/5/0 | 12 | 990/380 |
| `Welsh Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 12 | 1098/419 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 53/2 | 9/0/4/4/6 | 12 | 1168/436 |
| `Mercenary Crossbowmen` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 11 | 1090/413 |
| `Ghazis` | `infantry/light` | 58/2 | 8/2/2/5/2 | 11 | 990/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 15 | 1060/403 |
| `Mercenary Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 11 | 1040/397 |
| `Routiers` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 11 | 1040/397 |
| `Free Company Longbowmen` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 1198/450 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 53/2 | 9/3/6/7/5 | 13 | 1100/417 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 53/2 | 10/3/6/7/5 | 14 | 1111/420 |
| `Druzhina Spearmen` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 14 | 1090/413 |
| `Swiss Pikemen` | `infantry/spearmen` | 48/2 | 11/5/9/11/0 | 15 | 1160/437 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 11 | 1180/443 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 1210/453 |
| `carrack` | `ship/light` | 60/1 | 30/0/0/30/0 | 11 | 1500/350 |
| `gun holk` | `ship/light` | 40/1 | 16/0/0/16/0 | 11 | 800/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Alchemist` | `handler/missile` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Witch` | `handler/spearmen` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Radhani_Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 341/163 |
| `Radhani_Archers` | `infantry/missile` | 58/2 | 9/0/3/6/0 | 12 | 409/186 |
| `Communio_Corp` | `infantry/heavy` | 58/2 | 10/2/5/5/4 | 14 | 1062/404 |

</details>

<details><summary><code>middle_eastern</code>（141 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hobilars` | `cavalry/light` | 38/2 | 5/2/2/3/0 | 9 | 430/195 |
| `Alan Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 11 | 470/208 |
| `Turkish Horse Archers` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 8 | 488/214 |
| `Mordvini` | `cavalry/light` | 38/2 | 7/2/2/3/0 | 9 | 370/175 |
| `Trapezitoi` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Monapire` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Bardaneri` | `cavalry/light` | 38/2 | 5/2/0/5/0 | 8 | 410/188 |
| `Akinjis` | `cavalry/missile` | 38/2 | 4/0/2/3/4 | 11 | 448/201 |
| `Horseboys` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 10 | 498/216 |
| `Lithuanian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Turkomans` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 10 | 526/225 |
| `Desert Cavalry` | `cavalry/missile` | 33/2 | 6/0/2/6/0 | 11 | 495/215 |
| `Arab Cavalry` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Turkopoles` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 12 | 538/229 |
| `Cavalleria kazara` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Mazowian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 14 | 560/237 |
| `Albanian Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 520/223 |
| `Cuman Horse Archers` | `cavalry/missile` | 28/2 | 12/0/12/7/4 | 11 | 689/279 |
| `Bulgarian Noble` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 14 | 588/246 |
| `Armenian Cavalry` | `cavalry/heavy` | 28/2 | 9/4/6/7/5 | 16 | 640/263 |
| `Black Hats` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `mount_lucsar` | `cavalry/missile` | 28/2 | 12/0/4/7/2 | 13 | 589/246 |
| `Famiglia Ducale` | `cavalry/heavy` | 23/2 | 12/8/15/10/4 | 16 | 848/332 |
| `Highland Rabble` | `infantry/light` | 68/2 | 2/0/0/2/0 | 8 | 180/112 |
| `Contado Militia` | `infantry/light` | 68/2 | 3/0/0/2/4 | 8 | 232/129 |
| `French Longspears` | `infantry/spearmen` | 68/2 | 4/0/0/2/0 | 8 | 200/118 |
| `Transilvanian Peasants` | `infantry/spearmen` | 63/2 | 5/1/2/3/0 | 9 | 251/133 |
| `Slav Mercenaries` | `infantry/light` | 63/2 | 5/1/0/3/4 | 8 | 270/142 |
| `Kazanchis` | `infantry/light` | 63/2 | 5/1/2/3/4 | 9 | 290/148 |
| `alAshair` | `infantry/light` | 63/2 | 5/1/2/3/2 | 8 | 270/142 |
| `Croat Axemen` | `infantry/light` | 58/2 | 11/2/4/5/0 | 12 | 325/158 |
| `Pavise Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Flemish Pikemen` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 13 | 300/150 |
| `turkoman infranty` | `infantry/light` | 58/2 | 9/2/4/5/4 | 12 | 320/160 |
| `Fanti Fiamminghi` | `infantry/heavy` | 58/2 | 7/2/4/5/0 | 12 | 280/143 |
| `Merc Sudovian Tribesmen` | `infantry/light` | 58/2 | 9/2/2/5/2 | 10 | 300/150 |
| `Kartlian` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 13 | 330/160 |
| `Viking Spears` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Andal Spearmen` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `guardia polotsk` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 19 | 360/170 |
| `Crimean Goths` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Fanti Boemi` | `infantry/spearmen` | 58/2 | 7/2/2/5/6 | 12 | 320/156 |
| `Berrovieri` | `infantry/light` | 58/2 | 7/2/4/4/3 | 11 | 325/158 |
| `Sudanese Tribesmen` | `infantry/light` | 58/2 | 9/2/0/5/4 | 12 | 300/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 11 | 330/160 |
| `Lotaringi` | `infantry/spearmen` | 58/2 | 7/2/6/5/5 | 13 | 350/167 |
| `NRW Huskarl` | `infantry/light` | 58/2 | 11/2/2/5/0 | 12 | 300/150 |
| `Galloglaich` | `infantry/heavy` | 58/2 | 11/2/7/6/0 | 14 | 360/170 |
| `Dismounted Arab Cavalry` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 12 | 340/163 |
| `syrian axemen` | `infantry/heavy` | 58/2 | 11/2/2/5/0 | 13 | 300/150 |
| `Highland Pikemen` | `infantry/spearmen` | 58/2 | 7/2/1/6/0 | 12 | 271/140 |
| `Dismounted lanceri kazari` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 15 | 390/180 |
| `Swabian Swordsmen` | `infantry/heavy` | 53/2 | 13/3/7/8/0 | 15 | 420/190 |
| `Zweihander` | `infantry/heavy` | 53/2 | 13/3/7/9/0 | 15 | 422/191 |
| `Greco Latin Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 490/213 |
| `fanti navarresi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 19 | 500/217 |
| `Balkan Archers` | `infantry/missile` | 68/2 | 2/0/4/2/0 | 8 | 280/145 |
| `EE Hunters` | `infantry/missile` | 63/2 | 5/0/2/3/0 | 9 | 334/163 |
| `Turingi` | `infantry/missile` | 63/2 | 5/0/2/3/2 | 8 | 350/168 |
| `Lithuanian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 12 | 398/183 |
| `Desert Archers` | `infantry/missile` | 58/2 | 6/0/1/5/2 | 9 | 370/172 |
| `Nubian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Armenian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Bulgarian Brigands` | `infantry/missile` | 58/2 | 9/0/6/5/2 | 12 | 443/199 |
| `turkoman foot archer` | `infantry/missile` | 58/2 | 8/0/4/5/2 | 12 | 398/183 |
| `Armenians of Celicia` | `infantry/missile` | 58/2 | 9/0/5/4/1 | 12 | 428/193 |
| `French Crossbowmen` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 12 | 419/190 |
| `Besteiros` | `infantry/missile` | 58/2 | 8/0/2/6/0 | 12 | 378/176 |
| `Irish Kerns` | `infantry/missile` | 58/2 | 5/0/0/5/2 | 12 | 348/166 |
| `navarra_light` | `infantry/missile` | 58/2 | 5/0/0/5/4 | 12 | 348/166 |
| `Almughavars` | `infantry/missile` | 53/2 | 7/0/4/7/3 | 15 | 442/198 |
| `venedi` | `infantry/missile` | 48/2 | 9/0/6/7/4 | 14 | 538/230 |
| `Andalusian Crossbowmen` | `infantry/missile` | 53/2 | 10/0/5/7/0 | 13 | 468/206 |
| `Briganti Inglesi` | `infantry/missile` | 53/2 | 11/0/3/8/0 | 15 | 485/210 |
| `Lusitanian Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/4 | 13 | 383/177 |
| `Sudanese Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 12 | 368/172 |
| `peltastoi` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 11 | 368/172 |
| `Lithuanian Warriors` | `infantry/missile` | 58/2 | 6/0/2/7/0 | 13 | 369/172 |
| `giavellottisti valacchi` | `infantry/missile` | 53/2 | 7/0/4/6/5 | 15 | 448/200 |
| `arcieri prussi` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 474/208 |
| `Sicilian Muslim Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 13 | 508/219 |
| `crossbow volinia` | `infantry/missile` | 48/2 | 14/0/5/11/0 | 15 | 564/239 |
| `kursi` | `infantry/missile` | 48/2 | 13/0/4/10/2 | 15 | 554/235 |
| `Heavy Norman Knights` | `cavalry/heavy` | 23/2 | 12/8/10/10/5 | 19 | 810/320 |
| `Pilgrims` | `infantry/light` | 68/2 | 5/0/2/2/2 | 11 | 155/102 |
| `Dismounted Tuareg` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 14 | 300/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 33/2 | 10/0/2/7/2 | 11 | 547/232 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 33/2 | 7/4/2/7/2 | 15 | 529/226 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 28/2 | 9/6/11/7/4 | 15 | 700/280 |
| `Elephants Mercs` | `cavalry/heavy` | 21/7 | 19/12/20/11/0 | 19 | 1300/450 |
| `teutons sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 570/240 |
| `Fanti Teutonici` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Teutonic Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 16 | 880/343 |
| `fitiyanCAV` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 760/304 |
| `fitiyanARC` | `cavalry/missile` | 23/2 | 15/0/7/10/2 | 14 | 778/309 |
| `Naffatun` | `infantry/missile` | 20/2 | 20/0/2/5/0 | 12 | 498/216 |
| `ME Hand Gunners` | `infantry/missile` | 50/2 | 18/5/4/8/0 | 19 | 588/247 |
| `Mangonel` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1123/331 |
| `Ballista` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 905/276 |
| `Catapult` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1010/303 |
| `Trebuchet` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1041/310 |
| `Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1151/338 |
| `Grand Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1164/341 |
| `Mercenary Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2058/564 |
| `Mercenary Monster Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 20 | 2243/611 |
| `Mercenary Rocket Launcher` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2083/571 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 14 | 1370/507 |
| `Mercenary German Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 13 | 1370/507 |
| `Crusader Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 16 | 1360/503 |
| `Serbian Hussars` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 1320/490 |
| `Bedouin Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 12 | 1100/417 |
| `Mercenary Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 13 | 1590/580 |
| `Condottieri` | `cavalry/heavy` | 23/2 | 12/8/10/10/2 | 12 | 1580/577 |
| `Mutatawwi'a` | `infantry/light` | 68/2 | 6/1/0/5/0 | 13 | 920/357 |
| `Razziatori Gallesi` | `infantry/light` | 58/2 | 9/1/4/5/0 | 12 | 990/380 |
| `Welsh Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 12 | 1098/419 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 53/2 | 9/0/4/4/6 | 12 | 1168/436 |
| `Mercenary Crossbowmen` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 11 | 1090/413 |
| `Ghazis` | `infantry/light` | 58/2 | 8/2/2/5/2 | 11 | 990/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 15 | 1060/403 |
| `Mercenary Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 11 | 1040/397 |
| `Routiers` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 11 | 1040/397 |
| `Free Company Longbowmen` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 1198/450 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 53/2 | 9/3/6/7/5 | 13 | 1100/417 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 53/2 | 10/3/6/7/5 | 14 | 1111/420 |
| `Druzhina Spearmen` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 14 | 1090/413 |
| `Swiss Pikemen` | `infantry/spearmen` | 48/2 | 11/5/9/11/0 | 15 | 1160/437 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 11 | 1180/443 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 1210/453 |
| `baghlah` | `ship/light` | 60/1 | 21/0/0/27/0 | 17 | 1300/350 |
| `dhow` | `ship/light` | 30/1 | 5/0/0/6/0 | 17 | 470/150 |
| `lanternas` | `ship/light` | 50/1 | 18/0/0/18/0 | 11 | 970/275 |
| `war galley` | `ship/light` | 40/1 | 12/0/0/12/0 | 17 | 700/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Alchemist` | `handler/missile` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Witch` | `handler/spearmen` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Radhani_Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 341/163 |
| `Radhani_Archers` | `infantry/missile` | 58/2 | 9/0/3/6/0 | 12 | 409/186 |
| `Communio_Corp` | `infantry/heavy` | 58/2 | 10/2/5/5/4 | 14 | 1062/404 |

</details>

<details><summary><code>milan</code>（30 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Mounted Berrovieri` | `cavalry/heavy` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 33/2 | 7/4/2/5/4 | 11 | 520/223 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Italian Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `MAA militia` | `infantry/heavy` | 58/2 | 9/2/4/4/4 | 12 | 329/160 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Italian Spear Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/4 | 12 | 320/157 |
| `Bellatores` | `infantry/light` | 58/2 | 8/2/2/5/2 | 12 | 290/147 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 510/220 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Pavise Crossbow Militia` | `infantry/missile` | 58/2 | 9/0/2/5/6 | 12 | 443/199 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Italian MAA` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 16 | 830/327 |
| `Feditori Pisani` | `cavalry/heavy` | 23/2 | 12/8/15/9/4 | 15 | 840/330 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `Fanti Damar` | `infantry/light` | 58/2 | 7/2/4/5/2 | 13 | 300/150 |
| `Carroccio Standard M` | `siege/light` | 58/2 | 7/2/5/5/4 | 17 | 380/177 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |

</details>

<details><summary><code>mongols</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mongol Horse Archers` | `cavalry/missile` | 38/2 | 8/0/2/3/0 | 13 | 488/214 |
| `Mongol Light Lancers` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 12 | 520/223 |
| `Mongol Heavy Archers` | `cavalry/missile` | 28/2 | 12/0/8/7/2 | 18 | 628/259 |
| `Mongol Heavy Lancers` | `cavalry/heavy` | 28/2 | 9/6/11/7/3 | 18 | 699/283 |
| `Mongol Militia` | `infantry/light` | 68/2 | 4/0/0/2/2 | 8 | 220/125 |
| `Dismounted Light Lancers` | `infantry/spearmen` | 58/2 | 7/2/4/5/3 | 12 | 311/154 |
| `ME Peasants` | `infantry/light` | 68/2 | 6/1/0/2/0 | 8 | 232/129 |
| `Mongol Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/2 | 11 | 280/143 |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | 53/2 | 10/3/6/7/4 | 15 | 400/183 |
| `St Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Mongol Foot Archers` | `infantry/missile` | 63/2 | 6/0/0/3/2 | 9 | 340/165 |
| `Dismounted Archers` | `infantry/missile` | 58/2 | 9/0/2/5/2 | 14 | 418/189 |
| `Mongol Infantry` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 15 | 428/193 |
| `Semprefedeli` | `infantry/missile` | 48/2 | 14/0/6/10/2 | 16 | 598/249 |
| `Dismounted Heavy Archers` | `infantry/missile` | 48/2 | 14/0/6/10/2 | 15 | 598/249 |
| `Khan's Guard` | `cavalry/heavy` | 23/2 | 12/8/11/10/2 | 18 | 790/313 |
| `Mongol Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/11/4 | 23 | 1150/0 |
| `Naffatun` | `infantry/missile` | 20/2 | 20/0/2/5/0 | 12 | 498/216 |

</details>

<details><summary><code>moors</code>（21 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Granadine Jinetes` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Isl Light Cav` | `cavalry/light` | 38/2 | 5/2/2/3/4 | 9 | 470/208 |
| `Granadine CB Cav` | `cavalry/missile` | 33/2 | 9/0/5/5/0 | 12 | 498/216 |
| `Granadine Lancers` | `cavalry/heavy` | 28/2 | 9/6/8/7/4 | 15 | 670/273 |
| `ME Spear Militia` | `infantry/spearmen` | 63/2 | 5/1/0/3/4 | 9 | 270/142 |
| `BCahdath` | `infantry/light` | 58/2 | 7/2/2/5/2 | 10 | 280/143 |
| `ME Halberd Militia` | `infantry/spearmen` | 53/2 | 9/3/5/10/0 | 14 | 370/174 |
| `Saracen Militia` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 12 | 330/160 |
| `Urban Militia` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 13 | 360/170 |
| `ME Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelin Isl` | `infantry/missile` | 63/2 | 3/0/0/3/4 | 9 | 328/161 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/5/2 | 12 | 420/190 |
| `fanti pesanti nasridi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 20 | 500/217 |
| `Dismounted Christian Guard` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 15 | 490/213 |
| `Christian Guard` | `cavalry/heavy` | 23/2 | 12/6/6/10/5 | 17 | 750/300 |
| `cavalieri nasridi` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 20 | 780/310 |
| `Moors Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1190/0 |
| `Hashishim` | `infantry/light` | 48/2 | 15/4/6/11/0 | 16 | 560/237 |
| `Heavy Hashishim` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 16 | 580/243 |
| `Mounted Hashishim` | `cavalry/heavy` | 23/2 | 14/8/6/11/4 | 16 | 730/294 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |

</details>

<details><summary><code>nativeindian</code>（140 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hobilars` | `cavalry/light` | 38/2 | 5/2/2/3/0 | 9 | 430/195 |
| `Alan Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 11 | 470/208 |
| `Turkish Horse Archers` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 8 | 488/214 |
| `Mordvini` | `cavalry/light` | 38/2 | 7/2/2/3/0 | 9 | 370/175 |
| `Trapezitoi` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Monapire` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Bardaneri` | `cavalry/light` | 38/2 | 5/2/0/5/0 | 8 | 410/188 |
| `Akinjis` | `cavalry/missile` | 38/2 | 4/0/2/3/4 | 11 | 448/201 |
| `Horseboys` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 10 | 498/216 |
| `Lithuanian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Turkomans` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 10 | 526/225 |
| `Desert Cavalry` | `cavalry/missile` | 33/2 | 6/0/2/6/0 | 11 | 495/215 |
| `Arab Cavalry` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Turkopoles` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 12 | 538/229 |
| `Cavalleria kazara` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Mazowian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 14 | 560/237 |
| `Albanian Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 520/223 |
| `Cuman Horse Archers` | `cavalry/missile` | 28/2 | 12/0/12/7/4 | 11 | 689/279 |
| `Bulgarian Noble` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 14 | 588/246 |
| `Armenian Cavalry` | `cavalry/heavy` | 28/2 | 9/4/6/7/5 | 16 | 640/263 |
| `Black Hats` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `mount_lucsar` | `cavalry/missile` | 28/2 | 12/0/4/7/2 | 13 | 589/246 |
| `Famiglia Ducale` | `cavalry/heavy` | 23/2 | 12/8/15/10/4 | 16 | 848/332 |
| `Highland Rabble` | `infantry/light` | 68/2 | 2/0/0/2/0 | 8 | 180/112 |
| `Contado Militia` | `infantry/light` | 68/2 | 3/0/0/2/4 | 8 | 232/129 |
| `French Longspears` | `infantry/spearmen` | 68/2 | 4/0/0/2/0 | 8 | 200/118 |
| `Transilvanian Peasants` | `infantry/spearmen` | 63/2 | 5/1/2/3/0 | 9 | 251/133 |
| `Slav Mercenaries` | `infantry/light` | 63/2 | 5/1/0/3/4 | 8 | 270/142 |
| `Kazanchis` | `infantry/light` | 63/2 | 5/1/2/3/4 | 9 | 290/148 |
| `alAshair` | `infantry/light` | 63/2 | 5/1/2/3/2 | 8 | 270/142 |
| `Croat Axemen` | `infantry/light` | 58/2 | 11/2/4/5/0 | 12 | 325/158 |
| `Pavise Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Flemish Pikemen` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 13 | 300/150 |
| `turkoman infranty` | `infantry/light` | 58/2 | 9/2/4/5/4 | 12 | 320/160 |
| `Fanti Fiamminghi` | `infantry/heavy` | 58/2 | 7/2/4/5/0 | 12 | 280/143 |
| `Merc Sudovian Tribesmen` | `infantry/light` | 58/2 | 9/2/2/5/2 | 10 | 300/150 |
| `Kartlian` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 13 | 330/160 |
| `Viking Spears` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Andal Spearmen` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `guardia polotsk` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 19 | 360/170 |
| `Crimean Goths` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Fanti Boemi` | `infantry/spearmen` | 58/2 | 7/2/2/5/6 | 12 | 320/156 |
| `Berrovieri` | `infantry/light` | 58/2 | 7/2/4/4/3 | 11 | 325/158 |
| `Sudanese Tribesmen` | `infantry/light` | 58/2 | 9/2/0/5/4 | 12 | 300/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 11 | 330/160 |
| `Lotaringi` | `infantry/spearmen` | 58/2 | 7/2/6/5/5 | 13 | 350/167 |
| `NRW Huskarl` | `infantry/light` | 58/2 | 11/2/2/5/0 | 12 | 300/150 |
| `Galloglaich` | `infantry/heavy` | 58/2 | 11/2/7/6/0 | 14 | 360/170 |
| `Dismounted Arab Cavalry` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 12 | 340/163 |
| `syrian axemen` | `infantry/heavy` | 58/2 | 11/2/2/5/0 | 13 | 300/150 |
| `Highland Pikemen` | `infantry/spearmen` | 58/2 | 7/2/1/6/0 | 12 | 271/140 |
| `Dismounted lanceri kazari` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 15 | 390/180 |
| `Swabian Swordsmen` | `infantry/heavy` | 53/2 | 13/3/7/8/0 | 15 | 420/190 |
| `Zweihander` | `infantry/heavy` | 53/2 | 13/3/7/9/0 | 15 | 422/191 |
| `Greco Latin Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 490/213 |
| `fanti navarresi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 19 | 500/217 |
| `Balkan Archers` | `infantry/missile` | 68/2 | 2/0/4/2/0 | 8 | 280/145 |
| `EE Hunters` | `infantry/missile` | 63/2 | 5/0/2/3/0 | 9 | 334/163 |
| `Turingi` | `infantry/missile` | 63/2 | 5/0/2/3/2 | 8 | 350/168 |
| `Lithuanian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 12 | 398/183 |
| `Desert Archers` | `infantry/missile` | 58/2 | 6/0/1/5/2 | 9 | 370/172 |
| `Nubian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Armenian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Bulgarian Brigands` | `infantry/missile` | 58/2 | 9/0/6/5/2 | 12 | 443/199 |
| `turkoman foot archer` | `infantry/missile` | 58/2 | 8/0/4/5/2 | 12 | 398/183 |
| `Armenians of Celicia` | `infantry/missile` | 58/2 | 9/0/5/4/1 | 12 | 428/193 |
| `French Crossbowmen` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 12 | 419/190 |
| `Besteiros` | `infantry/missile` | 58/2 | 8/0/2/6/0 | 12 | 378/176 |
| `Irish Kerns` | `infantry/missile` | 58/2 | 5/0/0/5/2 | 12 | 348/166 |
| `navarra_light` | `infantry/missile` | 58/2 | 5/0/0/5/4 | 12 | 348/166 |
| `Almughavars` | `infantry/missile` | 53/2 | 7/0/4/7/3 | 15 | 442/198 |
| `venedi` | `infantry/missile` | 48/2 | 9/0/6/7/4 | 14 | 538/230 |
| `Andalusian Crossbowmen` | `infantry/missile` | 53/2 | 10/0/5/7/0 | 13 | 468/206 |
| `Briganti Inglesi` | `infantry/missile` | 53/2 | 11/0/3/8/0 | 15 | 485/210 |
| `Lusitanian Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/4 | 13 | 383/177 |
| `Sudanese Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 12 | 368/172 |
| `peltastoi` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 11 | 368/172 |
| `Lithuanian Warriors` | `infantry/missile` | 58/2 | 6/0/2/7/0 | 13 | 369/172 |
| `giavellottisti valacchi` | `infantry/missile` | 53/2 | 7/0/4/6/5 | 15 | 448/200 |
| `arcieri prussi` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 474/208 |
| `Sicilian Muslim Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 13 | 508/219 |
| `crossbow volinia` | `infantry/missile` | 48/2 | 14/0/5/11/0 | 15 | 564/239 |
| `kursi` | `infantry/missile` | 48/2 | 13/0/4/10/2 | 15 | 554/235 |
| `Heavy Norman Knights` | `cavalry/heavy` | 23/2 | 12/8/10/10/5 | 19 | 810/320 |
| `Pilgrims` | `infantry/light` | 68/2 | 5/0/2/2/2 | 11 | 155/102 |
| `Dismounted Tuareg` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 14 | 300/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 33/2 | 10/0/2/7/2 | 11 | 547/232 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 33/2 | 7/4/2/7/2 | 15 | 529/226 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 28/2 | 9/6/11/7/4 | 15 | 700/280 |
| `Elephants Mercs` | `cavalry/heavy` | 21/7 | 19/12/20/11/0 | 19 | 1300/450 |
| `teutons sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 570/240 |
| `Fanti Teutonici` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Teutonic Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 16 | 880/343 |
| `fitiyanCAV` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 760/304 |
| `fitiyanARC` | `cavalry/missile` | 23/2 | 15/0/7/10/2 | 14 | 778/309 |
| `ME Hand Gunners` | `infantry/missile` | 50/2 | 18/5/4/8/0 | 19 | 588/247 |
| `Mangonel` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1123/331 |
| `Ballista` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 905/276 |
| `Catapult` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1010/303 |
| `Trebuchet` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1041/310 |
| `Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1151/338 |
| `Grand Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1164/341 |
| `Mercenary Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2058/564 |
| `Mercenary Monster Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 20 | 2243/611 |
| `Mercenary Rocket Launcher` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2083/571 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 14 | 1370/507 |
| `Mercenary German Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 13 | 1370/507 |
| `Crusader Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 16 | 1360/503 |
| `Serbian Hussars` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 1320/490 |
| `Bedouin Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 12 | 1100/417 |
| `Mercenary Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 13 | 1590/580 |
| `Condottieri` | `cavalry/heavy` | 23/2 | 12/8/10/10/2 | 12 | 1580/577 |
| `Mutatawwi'a` | `infantry/light` | 68/2 | 6/1/0/5/0 | 13 | 920/357 |
| `Razziatori Gallesi` | `infantry/light` | 58/2 | 9/1/4/5/0 | 12 | 990/380 |
| `Welsh Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 12 | 1098/419 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 53/2 | 9/0/4/4/6 | 12 | 1168/436 |
| `Mercenary Crossbowmen` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 11 | 1090/413 |
| `Ghazis` | `infantry/light` | 58/2 | 8/2/2/5/2 | 11 | 990/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 15 | 1060/403 |
| `Mercenary Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 11 | 1040/397 |
| `Routiers` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 11 | 1040/397 |
| `Free Company Longbowmen` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 1198/450 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 53/2 | 9/3/6/7/5 | 13 | 1100/417 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 53/2 | 10/3/6/7/5 | 14 | 1111/420 |
| `Druzhina Spearmen` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 14 | 1090/413 |
| `Swiss Pikemen` | `infantry/spearmen` | 48/2 | 11/5/9/11/0 | 15 | 1160/437 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 11 | 1180/443 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 1210/453 |
| `baghlah` | `ship/light` | 60/1 | 21/0/0/27/0 | 17 | 1300/350 |
| `dhow` | `ship/light` | 30/1 | 5/0/0/6/0 | 17 | 470/150 |
| `lanternas` | `ship/light` | 50/1 | 18/0/0/18/0 | 11 | 970/275 |
| `war galley` | `ship/light` | 40/1 | 12/0/0/12/0 | 17 | 700/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Alchemist` | `handler/missile` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Witch` | `handler/spearmen` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Radhani_Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 341/163 |
| `Radhani_Archers` | `infantry/missile` | 58/2 | 9/0/3/6/0 | 12 | 409/186 |
| `Communio_Corp` | `infantry/heavy` | 58/2 | 10/2/5/5/4 | 14 | 1062/404 |

</details>

<details><summary><code>normans</code>（26 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Mailed Knights` | `cavalry/heavy` | 33/2 | 7/4/5/5/5 | 12 | 550/237 |
| `Latin Knights` | `cavalry/heavy` | 28/2 | 9/6/7/7/4 | 16 | 660/270 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Kingdom Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/4 | 13 | 320/157 |
| `Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/6/5/0 | 10 | 302/150 |
| `Latin Sergeants` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/164 |
| `Feudal MAA` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 15 | 350/167 |
| `caval antioch inf` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 16 | 415/189 |
| `Dismounted Latin Knights` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 15 | 415/189 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Dismounted Jerusalem Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 500/217 |
| `Jerusalem Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 18 | 780/310 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `lazzariti sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 11 | 560/237 |
| `Dismounted Lazzariti` | `infantry/heavy` | 48/2 | 13/4/6/9/5 | 15 | 570/240 |
| `Lazzariti Knights` | `cavalry/heavy` | 23/2 | 12/8/7/9/5 | 16 | 870/340 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |

</details>

<details><summary><code>northern_european</code>（141 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hobilars` | `cavalry/light` | 38/2 | 5/2/2/3/0 | 9 | 430/195 |
| `Alan Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 11 | 470/208 |
| `Turkish Horse Archers` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 8 | 488/214 |
| `Mordvini` | `cavalry/light` | 38/2 | 7/2/2/3/0 | 9 | 370/175 |
| `Trapezitoi` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Monapire` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Bardaneri` | `cavalry/light` | 38/2 | 5/2/0/5/0 | 8 | 410/188 |
| `Akinjis` | `cavalry/missile` | 38/2 | 4/0/2/3/4 | 11 | 448/201 |
| `Horseboys` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 10 | 498/216 |
| `Lithuanian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Turkomans` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 10 | 526/225 |
| `Desert Cavalry` | `cavalry/missile` | 33/2 | 6/0/2/6/0 | 11 | 495/215 |
| `Arab Cavalry` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Turkopoles` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 12 | 538/229 |
| `Cavalleria kazara` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Mazowian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 14 | 560/237 |
| `Albanian Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 520/223 |
| `Cuman Horse Archers` | `cavalry/missile` | 28/2 | 12/0/12/7/4 | 11 | 689/279 |
| `Bulgarian Noble` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 14 | 588/246 |
| `Armenian Cavalry` | `cavalry/heavy` | 28/2 | 9/4/6/7/5 | 16 | 640/263 |
| `Black Hats` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `mount_lucsar` | `cavalry/missile` | 28/2 | 12/0/4/7/2 | 13 | 589/246 |
| `Famiglia Ducale` | `cavalry/heavy` | 23/2 | 12/8/15/10/4 | 16 | 848/332 |
| `Highland Rabble` | `infantry/light` | 68/2 | 2/0/0/2/0 | 8 | 180/112 |
| `Contado Militia` | `infantry/light` | 68/2 | 3/0/0/2/4 | 8 | 232/129 |
| `French Longspears` | `infantry/spearmen` | 68/2 | 4/0/0/2/0 | 8 | 200/118 |
| `Transilvanian Peasants` | `infantry/spearmen` | 63/2 | 5/1/2/3/0 | 9 | 251/133 |
| `Slav Mercenaries` | `infantry/light` | 63/2 | 5/1/0/3/4 | 8 | 270/142 |
| `Kazanchis` | `infantry/light` | 63/2 | 5/1/2/3/4 | 9 | 290/148 |
| `alAshair` | `infantry/light` | 63/2 | 5/1/2/3/2 | 8 | 270/142 |
| `Croat Axemen` | `infantry/light` | 58/2 | 11/2/4/5/0 | 12 | 325/158 |
| `Pavise Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Flemish Pikemen` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 13 | 300/150 |
| `turkoman infranty` | `infantry/light` | 58/2 | 9/2/4/5/4 | 12 | 320/160 |
| `Fanti Fiamminghi` | `infantry/heavy` | 58/2 | 7/2/4/5/0 | 12 | 280/143 |
| `Merc Sudovian Tribesmen` | `infantry/light` | 58/2 | 9/2/2/5/2 | 10 | 300/150 |
| `Kartlian` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 13 | 330/160 |
| `Viking Spears` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Andal Spearmen` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `guardia polotsk` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 19 | 360/170 |
| `Crimean Goths` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Fanti Boemi` | `infantry/spearmen` | 58/2 | 7/2/2/5/6 | 12 | 320/156 |
| `Berrovieri` | `infantry/light` | 58/2 | 7/2/4/4/3 | 11 | 325/158 |
| `Sudanese Tribesmen` | `infantry/light` | 58/2 | 9/2/0/5/4 | 12 | 300/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 11 | 330/160 |
| `Lotaringi` | `infantry/spearmen` | 58/2 | 7/2/6/5/5 | 13 | 350/167 |
| `NRW Huskarl` | `infantry/light` | 58/2 | 11/2/2/5/0 | 12 | 300/150 |
| `Galloglaich` | `infantry/heavy` | 58/2 | 11/2/7/6/0 | 14 | 360/170 |
| `Dismounted Arab Cavalry` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 12 | 340/163 |
| `syrian axemen` | `infantry/heavy` | 58/2 | 11/2/2/5/0 | 13 | 300/150 |
| `Highland Pikemen` | `infantry/spearmen` | 58/2 | 7/2/1/6/0 | 12 | 271/140 |
| `Dismounted lanceri kazari` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 15 | 390/180 |
| `Swabian Swordsmen` | `infantry/heavy` | 53/2 | 13/3/7/8/0 | 15 | 420/190 |
| `Zweihander` | `infantry/heavy` | 53/2 | 13/3/7/9/0 | 15 | 422/191 |
| `Greco Latin Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 490/213 |
| `fanti navarresi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 19 | 500/217 |
| `Balkan Archers` | `infantry/missile` | 68/2 | 2/0/4/2/0 | 8 | 280/145 |
| `EE Hunters` | `infantry/missile` | 63/2 | 5/0/2/3/0 | 9 | 334/163 |
| `Turingi` | `infantry/missile` | 63/2 | 5/0/2/3/2 | 8 | 350/168 |
| `Lithuanian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 12 | 398/183 |
| `Desert Archers` | `infantry/missile` | 58/2 | 6/0/1/5/2 | 9 | 370/172 |
| `Nubian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Armenian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Bulgarian Brigands` | `infantry/missile` | 58/2 | 9/0/6/5/2 | 12 | 443/199 |
| `turkoman foot archer` | `infantry/missile` | 58/2 | 8/0/4/5/2 | 12 | 398/183 |
| `Armenians of Celicia` | `infantry/missile` | 58/2 | 9/0/5/4/1 | 12 | 428/193 |
| `French Crossbowmen` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 12 | 419/190 |
| `Besteiros` | `infantry/missile` | 58/2 | 8/0/2/6/0 | 12 | 378/176 |
| `Irish Kerns` | `infantry/missile` | 58/2 | 5/0/0/5/2 | 12 | 348/166 |
| `navarra_light` | `infantry/missile` | 58/2 | 5/0/0/5/4 | 12 | 348/166 |
| `Almughavars` | `infantry/missile` | 53/2 | 7/0/4/7/3 | 15 | 442/198 |
| `venedi` | `infantry/missile` | 48/2 | 9/0/6/7/4 | 14 | 538/230 |
| `Andalusian Crossbowmen` | `infantry/missile` | 53/2 | 10/0/5/7/0 | 13 | 468/206 |
| `Briganti Inglesi` | `infantry/missile` | 53/2 | 11/0/3/8/0 | 15 | 485/210 |
| `Lusitanian Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/4 | 13 | 383/177 |
| `Sudanese Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 12 | 368/172 |
| `peltastoi` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 11 | 368/172 |
| `Lithuanian Warriors` | `infantry/missile` | 58/2 | 6/0/2/7/0 | 13 | 369/172 |
| `giavellottisti valacchi` | `infantry/missile` | 53/2 | 7/0/4/6/5 | 15 | 448/200 |
| `arcieri prussi` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 474/208 |
| `Sicilian Muslim Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 13 | 508/219 |
| `crossbow volinia` | `infantry/missile` | 48/2 | 14/0/5/11/0 | 15 | 564/239 |
| `kursi` | `infantry/missile` | 48/2 | 13/0/4/10/2 | 15 | 554/235 |
| `Heavy Norman Knights` | `cavalry/heavy` | 23/2 | 12/8/10/10/5 | 19 | 810/320 |
| `Pilgrims` | `infantry/light` | 68/2 | 5/0/2/2/2 | 11 | 155/102 |
| `Great Cross` | `siege/light` | 58/2 | 7/2/5/5/5 | 18 | 390/190 |
| `Dismounted Tuareg` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 14 | 300/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 33/2 | 10/0/2/7/2 | 11 | 547/232 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 33/2 | 7/4/2/7/2 | 15 | 529/226 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 28/2 | 9/6/11/7/4 | 15 | 700/280 |
| `Elephants Mercs` | `cavalry/heavy` | 21/7 | 19/12/20/11/0 | 19 | 1300/450 |
| `teutons sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 570/240 |
| `Fanti Teutonici` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Teutonic Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 16 | 880/343 |
| `cavalierisepolcro` | `cavalry/heavy` | 23/2 | 14/8/7/10/5 | 16 | 740/297 |
| `guardianisepolcro` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `fitiyanCAV` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 760/304 |
| `fitiyanARC` | `cavalry/missile` | 23/2 | 15/0/7/10/2 | 14 | 778/309 |
| `Greek Firethrower` | `infantry/missile` | 20/2 | 20/0/6/5/0 | 12 | 528/226 |
| `Hand Gunners` | `infantry/missile` | 50/2 | 18/5/7/7/0 | 11 | 608/254 |
| `Mangonel` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1123/331 |
| `Ballista` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 905/276 |
| `Catapult` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1010/303 |
| `Trebuchet` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1041/310 |
| `Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1151/338 |
| `Grand Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1164/341 |
| `Mercenary Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2058/564 |
| `Mercenary Monster Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 20 | 2088/572 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 14 | 1370/507 |
| `Mercenary German Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 13 | 1370/507 |
| `Crusader Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 16 | 1360/503 |
| `Serbian Hussars` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 1320/490 |
| `Bedouin Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 12 | 1100/417 |
| `Mercenary Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 13 | 1590/580 |
| `Condottieri` | `cavalry/heavy` | 23/2 | 12/8/10/10/2 | 12 | 1580/577 |
| `Mutatawwi'a` | `infantry/light` | 68/2 | 6/1/0/5/0 | 13 | 920/357 |
| `Razziatori Gallesi` | `infantry/light` | 58/2 | 9/1/4/5/0 | 12 | 990/380 |
| `Welsh Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 12 | 1098/419 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 53/2 | 9/0/4/4/6 | 12 | 1168/436 |
| `Mercenary Crossbowmen` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 11 | 1090/413 |
| `Ghazis` | `infantry/light` | 58/2 | 8/2/2/5/2 | 11 | 990/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 15 | 1060/403 |
| `Mercenary Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 11 | 1040/397 |
| `Routiers` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 11 | 1040/397 |
| `Free Company Longbowmen` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 1198/450 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 53/2 | 9/3/6/7/5 | 13 | 1100/417 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 53/2 | 10/3/6/7/5 | 14 | 1111/420 |
| `Druzhina Spearmen` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 14 | 1090/413 |
| `Swiss Pikemen` | `infantry/spearmen` | 48/2 | 11/5/9/11/0 | 15 | 1160/437 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 11 | 1180/443 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 1210/453 |
| `carrack` | `ship/light` | 60/1 | 30/0/0/30/0 | 11 | 1500/350 |
| `gun holk` | `ship/light` | 40/1 | 16/0/0/16/0 | 11 | 800/275 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Alchemist` | `handler/missile` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Witch` | `handler/spearmen` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Radhani_Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 341/163 |
| `Radhani_Archers` | `infantry/missile` | 58/2 | 9/0/3/6/0 | 12 | 409/186 |
| `Communio_Corp` | `infantry/heavy` | 58/2 | 10/2/5/5/4 | 14 | 1062/404 |

</details>

<details><summary><code>novgorod</code>（27 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `EE Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 9 | 470/208 |
| `Druzhina` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 12 | 560/237 |
| `Boyar Sons` | `cavalry/heavy` | 28/2 | 9/6/6/7/4 | 15 | 650/267 |
| `Mounted Kopejshiky` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 16 | 770/306 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Jav Militia` | `infantry/missile` | 63/2 | 3/0/2/3/4 | 9 | 349/168 |
| `EE Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/0 | 11 | 280/143 |
| `Berdiche Axemen` | `infantry/heavy` | 53/2 | 13/3/7/7/0 | 15 | 400/183 |
| `Woodsmen` | `infantry/light` | 63/2 | 9/2/2/3/0 | 8 | 300/152 |
| `Dismounted Druchima` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 13 | 350/167 |
| `EE Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Dismounted Boyar Sons` | `infantry/heavy` | 53/2 | 13/3/6/7/4 | 13 | 430/193 |
| `EE Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `EE Crossbow Militia` | `infantry/missile` | 68/2 | 5/0/2/2/0 | 8 | 285/146 |
| `EE Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/2 | 12 | 390/180 |
| `Boyar CBMen` | `infantry/missile` | 53/2 | 11/0/6/7/0 | 15 | 490/213 |
| `Boyar Spears` | `infantry/spearmen` | 48/2 | 12/4/6/10/4 | 15 | 460/203 |
| `Tsars Guard` | `cavalry/heavy` | 23/2 | 12/8/11/10/5 | 16 | 820/323 |
| `EE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/10/5 | 20 | 1150/0 |
| `Kopejshiky` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 15 | 508/219 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `Crossbow novg` | `infantry/missile` | 58/2 | 9/1/6/5/0 | 10 | 1130/427 |
| `gun holk` | `ship/light` | 40/1 | 16/0/0/16/0 | 11 | 800/275 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |
| `ladya` | `ship/light` | 40/1 | 10/0/0/6/0 | 11 | 600/150 |
| `First_Pishalki` | `infantry/missile` | 50/2 | 19/5/5/8/0 | 12 | 615/256 |

</details>

<details><summary><code>papal_states</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Butteri` | `cavalry/light` | 38/2 | 5/2/2/3/2 | 9 | 450/202 |
| `Mailed Knights` | `cavalry/heavy` | 33/2 | 7/4/5/5/5 | 12 | 550/237 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 33/2 | 7/4/2/5/4 | 11 | 520/223 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Italian Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `MAA militia` | `infantry/heavy` | 58/2 | 9/2/4/4/4 | 12 | 329/160 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/6/5/0 | 10 | 302/150 |
| `Italian Spear Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/4 | 12 | 320/157 |
| `Bellatores` | `infantry/light` | 58/2 | 8/2/2/5/2 | 12 | 290/147 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 510/220 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/1 | 12 | 390/180 |
| `Pavise Crossbow Militia` | `infantry/missile` | 58/2 | 9/0/2/5/6 | 12 | 443/199 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Papal Guard` | `infantry/spearmen` | 48/2 | 12/4/7/10/4 | 13 | 470/207 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Italian MAA` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 16 | 830/327 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `Mortar` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1095/324 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |

</details>

<details><summary><code>pisa</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Butteri` | `cavalry/light` | 38/2 | 5/2/2/3/2 | 9 | 450/202 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 33/2 | 7/4/2/5/4 | 11 | 520/223 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Italian Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `MAA militia` | `infantry/heavy` | 58/2 | 9/2/4/4/4 | 12 | 329/160 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Italian Spear Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/4 | 12 | 320/157 |
| `Bellatores` | `infantry/light` | 58/2 | 8/2/2/5/2 | 12 | 290/147 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 510/220 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Pisan Archers` | `infantry/missile` | 58/2 | 9/0/7/5/0 | 12 | 443/199 |
| `Pavise Crossbow Militia` | `infantry/missile` | 58/2 | 9/0/2/5/6 | 12 | 443/199 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Papal Guard` | `infantry/spearmen` | 48/2 | 12/4/7/10/4 | 13 | 470/207 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Italian MAA` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 16 | 830/327 |
| `Feditori Pisani` | `cavalry/heavy` | 23/2 | 12/8/15/9/4 | 15 | 840/330 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `Fanti Damar` | `infantry/light` | 58/2 | 7/2/4/5/2 | 13 | 300/150 |
| `Carroccio Standard P` | `siege/light` | 58/2 | 7/2/5/5/4 | 17 | 380/187 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |

</details>

<details><summary><code>poland</code>（37 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Razziatori` | `cavalry/light` | 43/2 | 4/1/0/2/2 | 8 | 390/182 |
| `Polish Shooters` | `cavalry/missile` | 38/2 | 7/0/2/3/2 | 9 | 488/214 |
| `Polish Retainers` | `cavalry/heavy` | 28/2 | 9/6/6/7/4 | 16 | 650/267 |
| `Polish Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 17 | 790/313 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Jav Militia` | `infantry/missile` | 63/2 | 3/0/2/3/4 | 9 | 349/168 |
| `EE Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/0 | 11 | 280/143 |
| `Woodsmen` | `infantry/light` | 63/2 | 9/2/2/3/0 | 8 | 300/152 |
| `EE Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Polish Halbardiers` | `infantry/heavy` | 58/2 | 9/2/7/5/4 | 12 | 370/173 |
| `Nobili Baltici` | `infantry/light` | 58/2 | 9/2/6/5/5 | 12 | 370/173 |
| `Dismounted Polish Retainers` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 15 | 420/190 |
| `EE Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `EE Crossbow Militia` | `infantry/missile` | 68/2 | 5/0/2/2/0 | 8 | 285/146 |
| `Dismounted Polish Shooters` | `infantry/missile` | 63/2 | 6/0/2/3/2 | 9 | 378/178 |
| `EE Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/2 | 12 | 390/180 |
| `Dismounted Polish Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 15 | 510/220 |
| `Lancieri Corazzati` | `infantry/spearmen` | 48/2 | 12/4/9/9/6 | 19 | 500/216 |
| `Dismounted Polish Nobles` | `infantry/missile` | 48/2 | 10/0/6/9/4 | 14 | 548/233 |
| `samogizi` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 19 | 480/210 |
| `Polish Nobles` | `cavalry/missile` | 23/2 | 11/0/6/10/4 | 13 | 685/289 |
| `Polish Guard` | `cavalry/heavy` | 23/2 | 12/8/10/10/4 | 16 | 800/316 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `Great Cross` | `siege/light` | 58/2 | 7/2/5/5/5 | 18 | 390/190 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `cavalierisepolcro` | `cavalry/heavy` | 23/2 | 14/8/7/10/5 | 16 | 740/297 |
| `guardianisepolcro` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Serpentine` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1203/351 |
| `cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `gun holk` | `ship/light` | 40/1 | 16/0/0/16/0 | 11 | 800/275 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |
| `First_Pishalki` | `infantry/missile` | 50/2 | 19/5/5/8/0 | 12 | 615/256 |

</details>

<details><summary><code>portugal</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Jinetes` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Caballeros` | `cavalry/heavy` | 33/2 | 7/4/4/5/5 | 12 | 550/233 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Apellidos` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Espadachines` | `infantry/light` | 58/2 | 9/2/2/5/4 | 9 | 320/157 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelinmen` | `infantry/missile` | 63/2 | 3/0/2/3/2 | 9 | 328/161 |
| `Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/1 | 12 | 390/180 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Dismounted Portuguese Knights` | `infantry/heavy` | 48/2 | 16/4/9/10/0 | 15 | 490/213 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Portuguese Knights` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 17 | 830/327 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `Aviz sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 12 | 560/237 |
| `Dismounted Aviz` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 14 | 580/243 |
| `Knights of Aviz` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 860/337 |
| `Santiago sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 12 | 560/237 |
| `Dismounted Santiago` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 580/243 |
| `Knights of Santiago` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 870/340 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `caravel` | `ship/light` | 40/1 | 15/0/0/15/0 | 11 | 850/275 |
| `cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `grande carrack` | `ship/light` | 66/1 | 35/0/0/35/0 | 11 | 1900/350 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |

</details>

<details><summary><code>russia</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `EE Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 9 | 470/208 |
| `Kobluki` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 12 | 560/237 |
| `Boyar Sons` | `cavalry/heavy` | 28/2 | 9/6/6/7/4 | 15 | 650/267 |
| `Dvor Cavalry` | `cavalry/missile` | 28/2 | 12/0/11/7/4 | 15 | 678/276 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Jav Militia` | `infantry/missile` | 63/2 | 3/0/2/3/4 | 9 | 349/168 |
| `EE Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/0 | 11 | 280/143 |
| `Woodsmen` | `infantry/light` | 63/2 | 9/2/2/3/0 | 8 | 300/152 |
| `Dismounted Druchima` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 13 | 350/167 |
| `EE Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Dismounted Boyar Sons` | `infantry/heavy` | 53/2 | 13/3/6/7/4 | 13 | 430/193 |
| `EE Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `EE Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/2 | 12 | 390/180 |
| `Dismounted Dvor` | `infantry/missile` | 53/2 | 11/0/7/7/2 | 15 | 528/225 |
| `Boyar Spears` | `infantry/spearmen` | 48/2 | 12/4/6/10/4 | 15 | 460/203 |
| `Tsars Guard` | `cavalry/heavy` | 23/2 | 12/8/11/10/5 | 16 | 820/323 |
| `EE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/10/5 | 20 | 1150/0 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `gun holk` | `ship/light` | 40/1 | 16/0/0/16/0 | 11 | 800/275 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |
| `ladya` | `ship/light` | 40/1 | 10/0/0/6/0 | 11 | 600/150 |
| `First_Pishalki` | `infantry/missile` | 50/2 | 19/5/5/8/0 | 12 | 615/256 |

</details>

<details><summary><code>saxons</code>（36 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Scouts` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 11 | 520/223 |
| `Mounted Norse Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 13 | 580/243 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Militia Sergeants` | `infantry/light` | 58/2 | 9/2/5/5/0 | 14 | 313/155 |
| `Viking Raiders` | `infantry/light` | 58/2 | 9/2/2/5/4 | 15 | 320/157 |
| `Nobili Norv` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 14 | 360/170 |
| `Norse Swordsmen` | `infantry/heavy` | 58/2 | 9/2/6/5/5 | 13 | 370/173 |
| `Sami Axemen` | `infantry/heavy` | 58/2 | 11/2/8/6/0 | 12 | 370/173 |
| `dismounted atgeirmann` | `infantry/spearmen` | 58/2 | 8/2/5/5/0 | 13 | 300/150 |
| `Dismounted Danish Knights` | `infantry/heavy` | 53/2 | 11/3/6/7/5 | 15 | 430/193 |
| `Obudshaer` | `infantry/heavy` | 48/2 | 13/4/9/10/0 | 15 | 461/205 |
| `Gotland Footmen` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 15 | 482/211 |
| `EE Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Norse Archers` | `infantry/missile` | 58/2 | 7/0/5/4/3 | 12 | 418/189 |
| `Norse Axemen` | `infantry/heavy` | 48/2 | 16/4/8/11/0 | 16 | 490/213 |
| `Dismounted Huscarls` | `infantry/heavy` | 48/2 | 16/4/8/11/0 | 15 | 490/213 |
| `Dismounted Clergy` | `infantry/heavy` | 48/2 | 13/4/7/11/4 | 15 | 490/214 |
| `Huscarls` | `cavalry/heavy` | 23/2 | 13/4/7/11/4 | 15 | 690/290 |
| `Armored Clergy` | `cavalry/heavy` | 23/2 | 13/6/10/11/4 | 16 | 642/263 |
| `Danish Knights` | `cavalry/heavy` | 23/2 | 14/6/11/10/4 | 16 | 650/267 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `Hornet Throwers` | `infantry/missile` | 63/2 | 3/0/2/5/0 | 9 | 332/162 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |
| `dragon boat` | `ship/light` | 40/1 | 12/0/0/10/0 | 17 | 670/200 |
| `longboat` | `ship/light` | 30/1 | 8/0/0/5/0 | 17 | 500/150 |
| `Utvalgte` | `infantry/heavy` | 53/2 | 13/3/8/8/0 | 15 | 424/192 |

</details>

<details><summary><code>scotland</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Border Horse` | `cavalry/light` | 43/2 | 4/1/2/2/2 | 8 | 410/189 |
| `Mailed Knights` | `cavalry/heavy` | 33/2 | 7/4/5/5/5 | 12 | 550/237 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Scots Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Heavy Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/5/7/0 | 13 | 312/155 |
| `Highlanders` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `scottish spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 12 | 330/160 |
| `Feudal MAA` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 15 | 350/167 |
| `Noble Pikemen` | `infantry/spearmen` | 53/2 | 9/3/8/8/0 | 15 | 380/177 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Highland Archers` | `infantry/missile` | 58/2 | 6/0/2/4/2 | 11 | 370/173 |
| `Noble Highland Archers` | `infantry/missile` | 53/2 | 9/0/5/7/2 | 15 | 484/211 |
| `Noble Swordsmen` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 15 | 510/220 |
| `Highland Nobles` | `infantry/heavy` | 48/2 | 16/4/6/11/0 | 15 | 470/207 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `lazzariti sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 11 | 560/237 |
| `Dismounted Lazzariti` | `infantry/heavy` | 48/2 | 13/4/6/9/5 | 15 | 570/240 |
| `Lazzariti Knights` | `cavalry/heavy` | 23/2 | 12/8/7/9/5 | 16 | 870/340 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `holk` | `ship/light` | 40/1 | 10/0/0/12/0 | 17 | 670/200 |

</details>

<details><summary><code>sicily</code>（37 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `mount_familia` | `cavalry/heavy` | 33/2 | 7/2/5/5/5 | 12 | 556/235 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `Italian Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Halberd Militia` | `infantry/spearmen` | 58/2 | 7/2/6/5/0 | 10 | 302/150 |
| `Armored Sergeants` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `ghib_spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/6 | 12 | 350/167 |
| `Italian Spear Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/4 | 12 | 320/157 |
| `dism_familia` | `infantry/light` | 58/2 | 9/2/5/5/5 | 12 | 360/170 |
| `caval antioch inf` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 16 | 415/189 |
| `baruni` | `infantry/heavy` | 48/2 | 13/4/9/11/0 | 16 | 471/207 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/1 | 12 | 390/180 |
| `Pavise Crossbow Militia` | `infantry/missile` | 58/2 | 9/0/2/5/6 | 12 | 443/199 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `mount baruni` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 15 | 790/313 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `lazzariti sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 11 | 560/237 |
| `Dismounted Lazzariti` | `infantry/heavy` | 48/2 | 13/4/6/9/5 | 15 | 570/240 |
| `Lazzariti Knights` | `cavalry/heavy` | 23/2 | 12/8/7/9/5 | 16 | 870/340 |
| `Mortar` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1095/324 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |

</details>

<details><summary><code>slave</code>（80 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Border Horse` | `cavalry/light` | 43/2 | 4/1/2/2/2 | 8 | 410/189 |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Jinetes` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Polish Shooters` | `cavalry/missile` | 38/2 | 7/0/2/3/2 | 9 | 488/214 |
| `Granadine Jinetes` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Skythikon` | `cavalry/missile` | 38/2 | 8/0/2/3/0 | 8 | 498/218 |
| `Mailed Knights` | `cavalry/heavy` | 33/2 | 7/4/5/5/5 | 12 | 550/237 |
| `Mounted Berrovieri` | `cavalry/heavy` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Magyar Cavalry` | `cavalry/missile` | 33/2 | 10/0/2/6/0 | 9 | 498/217 |
| `Byzantine Lancers` | `cavalry/heavy` | 33/2 | 7/4/4/5/5 | 11 | 550/233 |
| `Byzantine Cavalry` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 9 | 538/229 |
| `Egriseli` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 8 | 538/229 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 33/2 | 7/4/2/5/4 | 11 | 520/223 |
| `mount_familia` | `cavalry/heavy` | 33/2 | 7/2/5/5/5 | 12 | 556/235 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mamluks` | `cavalry/heavy` | 28/2 | 9/6/8/7/4 | 16 | 670/273 |
| `Mamluk Archers` | `cavalry/missile` | 28/2 | 12/0/8/7/2 | 16 | 628/259 |
| `Mounted Norse Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 13 | 580/243 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `SE Town Militia` | `infantry/light` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `Italian Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `EE Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `Shubosani` | `infantry/spearmen` | 63/2 | 5/1/2/3/2 | 9 | 270/142 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `ME Spear Militia` | `infantry/spearmen` | 63/2 | 5/1/0/3/4 | 9 | 270/142 |
| `Byz Militia` | `infantry/light` | 63/2 | 7/1/2/3/2 | 9 | 290/148 |
| `MAA militia` | `infantry/heavy` | 58/2 | 9/2/4/4/4 | 12 | 329/160 |
| `BCahdath` | `infantry/light` | 58/2 | 7/2/2/5/2 | 10 | 280/143 |
| `Scots Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `semigalli` | `infantry/light` | 58/2 | 9/2/0/5/4 | 13 | 300/150 |
| `Byzantine Spearmen` | `infantry/spearmen` | 63/2 | 5/2/2/3/5 | 9 | 310/155 |
| `Jobbagy` | `infantry/light` | 63/2 | 7/2/3/3/2 | 9 | 310/155 |
| `Woodsmen` | `infantry/light` | 63/2 | 9/2/2/3/0 | 8 | 300/152 |
| `Highlanders` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `Armored Sergeants` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 340/163 |
| `Italian Spear Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/4 | 12 | 320/157 |
| `Viking Raiders` | `infantry/light` | 58/2 | 9/2/2/5/4 | 15 | 320/157 |
| `Saracen Militia` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 12 | 330/160 |
| `Bellatores` | `infantry/light` | 58/2 | 8/2/2/5/2 | 12 | 290/147 |
| `Norse Swordsmen` | `infantry/heavy` | 58/2 | 9/2/6/5/5 | 13 | 370/173 |
| `caval antioch inf` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 16 | 415/189 |
| `Khevsur` | `infantry/heavy` | 53/2 | 11/3/6/7/2 | 15 | 390/180 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 510/220 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `EE Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `ME Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `S Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `St Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `EE Crossbow Militia` | `infantry/missile` | 68/2 | 5/0/2/2/0 | 8 | 285/146 |
| `Javelinmen` | `infantry/missile` | 63/2 | 3/0/2/3/2 | 9 | 328/161 |
| `Crossbowmen` | `infantry/missile` | 63/2 | 6/0/4/3/0 | 8 | 378/178 |
| `Dismounted Polish Shooters` | `infantry/missile` | 63/2 | 6/0/2/3/2 | 9 | 378/178 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/5/2 | 12 | 420/190 |
| `Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 9 | 373/174 |
| `Highland Archers` | `infantry/missile` | 58/2 | 6/0/2/4/2 | 11 | 370/173 |
| `Trebizond Archers` | `infantry/missile` | 58/2 | 9/0/2/5/2 | 11 | 418/189 |
| `Pavise Crossbow Militia` | `infantry/missile` | 58/2 | 9/0/2/5/6 | 12 | 443/199 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Polish Nobles` | `cavalry/missile` | 23/2 | 11/0/6/10/4 | 13 | 685/289 |
| `Huscarls` | `cavalry/heavy` | 23/2 | 13/4/7/11/4 | 15 | 690/290 |
| `Italian MAA` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 16 | 830/327 |
| `Royal Mamluks` | `cavalry/heavy` | 23/2 | 12/8/11/10/2 | 17 | 790/313 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `EE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/10/5 | 20 | 1150/0 |
| `Greek Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1160/0 |
| `ME Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1190/0 |
| `Moors Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1190/0 |
| `Mongol Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/12/11/4 | 23 | 1150/0 |
| `Gasmouloi` | `infantry/missile` | 53/2 | 11/0/3/7/6 | 13 | 530/227 |
| `Carroccio Standard M` | `siege/light` | 58/2 | 7/2/5/5/4 | 17 | 380/177 |
| `Hornet Throwers` | `infantry/missile` | 63/2 | 3/0/2/5/0 | 9 | 332/162 |
| `Serbian Knights` | `cavalry/heavy` | 28/2 | 9/6/6/7/5 | 17 | 1460/537 |
| `Crossbow novg` | `infantry/missile` | 58/2 | 9/1/6/5/0 | 10 | 1130/427 |
| `Battlefield Assassins` | `infantry/light` | 58/2 | 11/2/1/6/4 | 14 | 1050/400 |
| `pirate ship` | `ship/light` | 30/1 | 10/0/0/10/0 | 17 | 470/150 |
| `Utvalgte` | `infantry/heavy` | 53/2 | 13/3/8/8/0 | 15 | 424/192 |

</details>

<details><summary><code>southern_european</code>（142 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Hobilars` | `cavalry/light` | 38/2 | 5/2/2/3/0 | 9 | 430/195 |
| `Alan Light Cavalry` | `cavalry/light` | 38/2 | 5/2/4/3/2 | 11 | 470/208 |
| `Turkish Horse Archers` | `cavalry/missile` | 38/2 | 8/0/4/3/2 | 8 | 488/214 |
| `Mordvini` | `cavalry/light` | 38/2 | 7/2/2/3/0 | 9 | 370/175 |
| `Trapezitoi` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Monapire` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Bardaneri` | `cavalry/light` | 38/2 | 5/2/0/5/0 | 8 | 410/188 |
| `Akinjis` | `cavalry/missile` | 38/2 | 4/0/2/3/4 | 11 | 448/201 |
| `Horseboys` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 10 | 498/216 |
| `Lithuanian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Turkomans` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 10 | 526/225 |
| `Desert Cavalry` | `cavalry/missile` | 33/2 | 6/0/2/6/0 | 11 | 495/215 |
| `Arab Cavalry` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Turkopoles` | `cavalry/missile` | 33/2 | 10/0/4/5/2 | 12 | 538/229 |
| `Cavalleria kazara` | `cavalry/light` | 33/2 | 7/4/5/5/4 | 14 | 550/233 |
| `Mazowian Cavalry` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 14 | 560/237 |
| `Albanian Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 520/223 |
| `Cuman Horse Archers` | `cavalry/missile` | 28/2 | 12/0/12/7/4 | 11 | 689/279 |
| `Bulgarian Noble` | `cavalry/missile` | 28/2 | 12/0/6/7/0 | 14 | 588/246 |
| `Armenian Cavalry` | `cavalry/heavy` | 28/2 | 9/4/6/7/5 | 16 | 640/263 |
| `Black Hats` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 16 | 608/253 |
| `mount_lucsar` | `cavalry/missile` | 28/2 | 12/0/4/7/2 | 13 | 589/246 |
| `Famiglia Ducale` | `cavalry/heavy` | 23/2 | 12/8/15/10/4 | 16 | 848/332 |
| `Highland Rabble` | `infantry/light` | 68/2 | 2/0/0/2/0 | 8 | 180/112 |
| `Contado Militia` | `infantry/light` | 68/2 | 3/0/0/2/4 | 8 | 232/129 |
| `French Longspears` | `infantry/spearmen` | 68/2 | 4/0/0/2/0 | 8 | 200/118 |
| `Transilvanian Peasants` | `infantry/spearmen` | 63/2 | 5/1/2/3/0 | 9 | 251/133 |
| `Slav Mercenaries` | `infantry/light` | 63/2 | 5/1/0/3/4 | 8 | 270/142 |
| `Kazanchis` | `infantry/light` | 63/2 | 5/1/2/3/4 | 9 | 290/148 |
| `alAshair` | `infantry/light` | 63/2 | 5/1/2/3/2 | 8 | 270/142 |
| `Croat Axemen` | `infantry/light` | 58/2 | 11/2/4/5/0 | 12 | 325/158 |
| `Pavise Spearmen` | `infantry/spearmen` | 58/2 | 7/2/4/5/6 | 12 | 340/163 |
| `Flemish Pikemen` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Nubian Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 13 | 300/150 |
| `turkoman infranty` | `infantry/light` | 58/2 | 9/2/4/5/4 | 12 | 320/160 |
| `Fanti Fiamminghi` | `infantry/heavy` | 58/2 | 7/2/4/5/0 | 12 | 280/143 |
| `Merc Sudovian Tribesmen` | `infantry/light` | 58/2 | 9/2/2/5/2 | 10 | 300/150 |
| `Kartlian` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 13 | 330/160 |
| `Viking Spears` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Andal Spearmen` | `infantry/light` | 58/2 | 7/2/0/5/4 | 10 | 280/143 |
| `guardia polotsk` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 19 | 360/170 |
| `Crimean Goths` | `infantry/light` | 58/2 | 9/2/6/5/4 | 12 | 360/170 |
| `Fanti Boemi` | `infantry/spearmen` | 58/2 | 7/2/2/5/6 | 12 | 320/156 |
| `Berrovieri` | `infantry/light` | 58/2 | 7/2/4/4/3 | 11 | 325/158 |
| `Sudanese Tribesmen` | `infantry/light` | 58/2 | 9/2/0/5/4 | 12 | 300/150 |
| `Andalusian Infantry` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 11 | 330/160 |
| `Lotaringi` | `infantry/spearmen` | 58/2 | 7/2/6/5/5 | 13 | 350/167 |
| `NRW Huskarl` | `infantry/light` | 58/2 | 11/2/2/5/0 | 12 | 300/150 |
| `Galloglaich` | `infantry/heavy` | 58/2 | 11/2/7/6/0 | 14 | 360/170 |
| `Dismounted Arab Cavalry` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 12 | 340/163 |
| `syrian axemen` | `infantry/heavy` | 58/2 | 11/2/2/5/0 | 13 | 300/150 |
| `Highland Pikemen` | `infantry/spearmen` | 58/2 | 7/2/1/6/0 | 12 | 271/140 |
| `Dismounted lanceri kazari` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 15 | 390/180 |
| `Swabian Swordsmen` | `infantry/heavy` | 53/2 | 13/3/7/8/0 | 15 | 420/190 |
| `Zweihander` | `infantry/heavy` | 53/2 | 13/3/7/9/0 | 15 | 422/191 |
| `Greco Latin Knights` | `infantry/heavy` | 48/2 | 14/4/7/10/4 | 16 | 490/213 |
| `fanti navarresi` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 19 | 500/217 |
| `Balkan Archers` | `infantry/missile` | 68/2 | 2/0/4/2/0 | 8 | 280/145 |
| `EE Hunters` | `infantry/missile` | 63/2 | 5/0/2/3/0 | 9 | 334/163 |
| `Turingi` | `infantry/missile` | 63/2 | 5/0/2/3/2 | 8 | 350/168 |
| `Lithuanian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 12 | 398/183 |
| `Desert Archers` | `infantry/missile` | 58/2 | 6/0/1/5/2 | 9 | 370/172 |
| `Nubian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Armenian Archers` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 9 | 398/183 |
| `Bulgarian Brigands` | `infantry/missile` | 58/2 | 9/0/6/5/2 | 12 | 443/199 |
| `turkoman foot archer` | `infantry/missile` | 58/2 | 8/0/4/5/2 | 12 | 398/183 |
| `Armenians of Celicia` | `infantry/missile` | 58/2 | 9/0/5/4/1 | 12 | 428/193 |
| `French Crossbowmen` | `infantry/missile` | 58/2 | 9/0/5/5/0 | 12 | 419/190 |
| `Besteiros` | `infantry/missile` | 58/2 | 8/0/2/6/0 | 12 | 378/176 |
| `Irish Kerns` | `infantry/missile` | 58/2 | 5/0/0/5/2 | 12 | 348/166 |
| `navarra_light` | `infantry/missile` | 58/2 | 5/0/0/5/4 | 12 | 348/166 |
| `Almughavars` | `infantry/missile` | 53/2 | 7/0/4/7/3 | 15 | 442/198 |
| `venedi` | `infantry/missile` | 48/2 | 9/0/6/7/4 | 14 | 538/230 |
| `Andalusian Crossbowmen` | `infantry/missile` | 53/2 | 10/0/5/7/0 | 13 | 468/206 |
| `Briganti Inglesi` | `infantry/missile` | 53/2 | 11/0/3/8/0 | 15 | 485/210 |
| `Lusitanian Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/4 | 13 | 383/177 |
| `Sudanese Javelinmen` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 12 | 368/172 |
| `peltastoi` | `infantry/missile` | 58/2 | 6/0/0/7/2 | 11 | 368/172 |
| `Lithuanian Warriors` | `infantry/missile` | 58/2 | 6/0/2/7/0 | 13 | 369/172 |
| `giavellottisti valacchi` | `infantry/missile` | 53/2 | 7/0/4/6/5 | 15 | 448/200 |
| `arcieri prussi` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 474/208 |
| `Sicilian Muslim Archers` | `infantry/missile` | 53/2 | 11/0/5/7/2 | 13 | 508/219 |
| `crossbow volinia` | `infantry/missile` | 48/2 | 14/0/5/11/0 | 15 | 564/239 |
| `kursi` | `infantry/missile` | 48/2 | 13/0/4/10/2 | 15 | 554/235 |
| `Heavy Norman Knights` | `cavalry/heavy` | 23/2 | 12/8/10/10/5 | 19 | 810/320 |
| `Pilgrims` | `infantry/light` | 68/2 | 5/0/2/2/2 | 11 | 155/102 |
| `Great Cross` | `siege/light` | 58/2 | 7/2/5/5/5 | 18 | 390/190 |
| `Dismounted Tuareg` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 14 | 300/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 33/2 | 10/0/2/7/2 | 11 | 547/232 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 33/2 | 7/4/2/7/2 | 15 | 529/226 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 28/2 | 9/6/11/7/4 | 15 | 700/280 |
| `Elephants Mercs` | `cavalry/heavy` | 21/7 | 19/12/20/11/0 | 19 | 1300/450 |
| `teutons sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 570/240 |
| `Fanti Teutonici` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `Teutonic Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 16 | 880/343 |
| `cavalierisepolcro` | `cavalry/heavy` | 23/2 | 14/8/7/10/5 | 16 | 740/297 |
| `guardianisepolcro` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 590/247 |
| `fitiyanCAV` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 760/304 |
| `fitiyanARC` | `cavalry/missile` | 23/2 | 15/0/7/10/2 | 14 | 778/309 |
| `Greek Firethrower` | `infantry/missile` | 20/2 | 20/0/6/5/0 | 12 | 528/226 |
| `Hand Gunners` | `infantry/missile` | 50/2 | 18/5/7/7/0 | 11 | 608/254 |
| `Mangonel` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1123/331 |
| `Ballista` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 905/276 |
| `Catapult` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1010/303 |
| `Trebuchet` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1041/310 |
| `Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1151/338 |
| `Grand Bombard` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1164/341 |
| `Mercenary Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 2058/564 |
| `Mercenary Monster Ribault` | `siege/missile` | 18/2 | 5/0/2/5/0 | 20 | 2088/572 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 14 | 1370/507 |
| `Mercenary German Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/5 | 13 | 1370/507 |
| `Crusader Knights` | `cavalry/heavy` | 33/2 | 7/4/6/5/4 | 16 | 1360/503 |
| `Serbian Hussars` | `cavalry/light` | 33/2 | 7/4/2/5/4 | 13 | 1320/490 |
| `Bedouin Cavalry` | `cavalry/light` | 33/2 | 7/4/2/5/2 | 12 | 1100/417 |
| `Mercenary Knights` | `cavalry/heavy` | 23/2 | 12/8/9/10/4 | 13 | 1590/580 |
| `Condottieri` | `cavalry/heavy` | 23/2 | 12/8/10/10/2 | 12 | 1580/577 |
| `Mutatawwi'a` | `infantry/light` | 68/2 | 6/1/0/5/0 | 13 | 920/357 |
| `Razziatori Gallesi` | `infantry/light` | 58/2 | 9/1/4/5/0 | 12 | 990/380 |
| `Welsh Longbowmen` | `infantry/missile` | 58/2 | 9/0/1/6/0 | 12 | 1098/419 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 53/2 | 9/0/4/4/6 | 12 | 1168/436 |
| `Mercenary Crossbowmen` | `infantry/missile` | 58/2 | 9/0/2/5/0 | 11 | 1090/413 |
| `Ghazis` | `infantry/light` | 58/2 | 8/2/2/5/2 | 11 | 990/380 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 58/2 | 9/2/6/5/4 | 15 | 1060/403 |
| `Mercenary Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 11 | 1040/397 |
| `Routiers` | `infantry/heavy` | 58/2 | 9/2/4/5/4 | 11 | 1040/397 |
| `Free Company Longbowmen` | `infantry/missile` | 53/2 | 9/0/4/7/2 | 12 | 1198/450 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 53/2 | 9/3/6/7/5 | 13 | 1100/417 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 53/2 | 10/3/6/7/5 | 14 | 1111/420 |
| `Druzhina Spearmen` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 14 | 1090/413 |
| `Swiss Pikemen` | `infantry/spearmen` | 48/2 | 11/5/9/11/0 | 15 | 1160/437 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/2 | 16/4/7/11/0 | 11 | 1180/443 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 1210/453 |
| `carrack` | `ship/light` | 60/1 | 30/0/0/30/0 | 11 | 1500/350 |
| `galleass` | `ship/light` | 50/1 | 26/0/0/20/0 | 11 | 1150/275 |
| `war galley` | `ship/light` | 40/1 | 12/0/0/12/0 | 17 | 700/200 |
| `Princess` | `handler/light` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Alchemist` | `handler/missile` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Witch` | `handler/spearmen` | 4/1 | 0/0/0/0/0 | 0 | 750/0 |
| `Radhani_Spearmen` | `infantry/spearmen` | 58/2 | 7/2/5/5/5 | 12 | 341/163 |
| `Radhani_Archers` | `infantry/missile` | 58/2 | 9/0/3/6/0 | 12 | 409/186 |
| `Communio_Corp` | `infantry/heavy` | 58/2 | 10/2/5/5/4 | 14 | 1062/404 |

</details>

<details><summary><code>spain</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Jinetes` | `cavalry/missile` | 38/2 | 4/0/2/3/2 | 9 | 438/198 |
| `Caballeros` | `cavalry/heavy` | 33/2 | 7/4/4/5/5 | 12 | 550/233 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Spear Militia` | `infantry/spearmen` | 68/2 | 4/0/0/2/4 | 8 | 240/132 |
| `E Urban Militia` | `infantry/light` | 63/2 | 5/1/4/3/0 | 9 | 275/143 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Apellidos` | `infantry/spearmen` | 58/2 | 7/2/2/5/4 | 12 | 300/150 |
| `Espadachines` | `infantry/light` | 58/2 | 9/2/2/5/4 | 9 | 320/157 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelinmen` | `infantry/missile` | 63/2 | 3/0/2/3/2 | 9 | 328/161 |
| `Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/1 | 12 | 390/180 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Armored Swordsmen` | `infantry/heavy` | 48/2 | 14/4/8/10/4 | 15 | 500/217 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Gendarmes` | `cavalry/heavy` | 23/2 | 12/8/15/10/0 | 18 | 810/320 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `Dismounted Calatrava` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 16 | 860/336 |
| `Calatrava Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 16 | 870/340 |
| `Dismounted Alcantara` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 580/243 |
| `Alcantara Knights` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 870/340 |
| `Santiago sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/10/5 | 12 | 560/237 |
| `Dismounted Santiago` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 580/243 |
| `Knights of Santiago` | `cavalry/heavy` | 23/2 | 12/8/7/10/4 | 15 | 870/340 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `Basilisk` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1223/356 |
| `caravel` | `ship/light` | 40/1 | 15/0/0/15/0 | 11 | 850/275 |
| `cog` | `ship/light` | 30/1 | 5/0/0/8/0 | 17 | 500/150 |
| `grande carrack` | `ship/light` | 66/1 | 35/0/0/35/0 | 11 | 1900/350 |

</details>

<details><summary><code>timurids</code>（28 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Isl HA Cav` | `cavalry/missile` | 38/2 | 8/0/0/3/0 | 9 | 448/201 |
| `Light Faris` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 10 | 540/230 |
| `iqtadar` | `cavalry/missile` | 33/2 | 10/0/6/5/2 | 12 | 548/233 |
| `Mamluks` | `cavalry/heavy` | 28/2 | 9/6/8/7/4 | 16 | 670/273 |
| `Mamluk Archers` | `cavalry/missile` | 28/2 | 12/0/8/7/2 | 16 | 628/259 |
| `Harafisha` | `infantry/light` | 68/2 | 5/0/2/2/0 | 9 | 233/129 |
| `ME Spear Militia` | `infantry/spearmen` | 63/2 | 5/1/0/3/4 | 9 | 270/142 |
| `BCahdath` | `infantry/light` | 58/2 | 7/2/2/5/2 | 10 | 280/143 |
| `ajnadabbasidi` | `infantry/spearmen` | 58/2 | 7/2/6/5/4 | 12 | 340/163 |
| `ME Halberd Militia` | `infantry/spearmen` | 53/2 | 9/3/5/10/0 | 14 | 370/174 |
| `ayarin` | `infantry/heavy` | 58/2 | 7/2/2/6/2 | 10 | 290/147 |
| `Ajnad` | `infantry/light` | 58/2 | 8/2/4/5/4 | 12 | 330/160 |
| `daylami` | `infantry/spearmen` | 58/2 | 7/2/7/5/4 | 13 | 350/167 |
| `guardiapalazzo` | `infantry/spearmen` | 53/2 | 9/3/6/8/4 | 15 | 400/183 |
| `ME Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelin Isl` | `infantry/missile` | 63/2 | 3/0/0/3/4 | 9 | 328/161 |
| `Arcieri Mamelucchi` | `infantry/missile` | 53/2 | 11/0/6/7/2 | 19 | 518/223 |
| `Tabardariyya` | `infantry/heavy` | 48/2 | 14/4/8/10/0 | 15 | 460/204 |
| `Sabadar Militia` | `infantry/missile` | 48/2 | 13/0/9/10/2 | 16 | 618/256 |
| `Dismounted Ghulam` | `infantry/spearmen` | 48/2 | 12/4/7/10/4 | 15 | 470/207 |
| `Ghulam` | `cavalry/heavy` | 23/2 | 12/6/9/10/5 | 16 | 775/307 |
| `askaris` | `cavalry/missile` | 23/2 | 15/0/8/10/2 | 16 | 680/287 |
| `persiani` | `cavalry/heavy` | 23/2 | 12/8/12/10/2 | 19 | 800/317 |
| `ME Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1190/0 |
| `Hashishim` | `infantry/light` | 48/2 | 15/4/6/11/0 | 16 | 560/237 |
| `Heavy Hashishim` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 16 | 580/243 |
| `Mounted Hashishim` | `cavalry/heavy` | 23/2 | 14/8/6/11/4 | 16 | 730/294 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |

</details>

<details><summary><code>turks</code>（25 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Isl HA Cav` | `cavalry/missile` | 38/2 | 8/0/0/3/0 | 9 | 448/201 |
| `Light Faris` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 10 | 540/230 |
| `Sipahis` | `cavalry/missile` | 28/2 | 12/0/6/7/2 | 13 | 608/253 |
| `Sipahi Lancers` | `cavalry/heavy` | 28/2 | 9/6/6/7/4 | 15 | 650/267 |
| `ME Spear Militia` | `infantry/spearmen` | 63/2 | 5/1/0/3/4 | 9 | 270/142 |
| `BCahdath` | `infantry/light` | 58/2 | 7/2/2/5/2 | 10 | 280/143 |
| `ME Halberd Militia` | `infantry/spearmen` | 53/2 | 9/3/5/10/0 | 14 | 370/174 |
| `Saracen Militia` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 12 | 330/160 |
| `Saracen Infantry` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 12 | 350/167 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 53/2 | 9/3/6/7/4 | 13 | 390/180 |
| `danishmentli` | `infantry/heavy` | 53/2 | 11/3/6/7/4 | 13 | 420/190 |
| `ME Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelin Isl` | `infantry/missile` | 63/2 | 3/0/0/3/4 | 9 | 328/161 |
| `Turkish Archers` | `infantry/missile` | 53/2 | 11/0/2/7/2 | 15 | 478/209 |
| `Ottoman Infantry` | `infantry/missile` | 53/2 | 11/0/4/7/0 | 15 | 478/209 |
| `Janissary Archers` | `infantry/missile` | 48/2 | 14/0/5/10/2 | 15 | 588/246 |
| `Janissary Heavy Inf` | `infantry/spearmen` | 48/2 | 11/4/7/12/0 | 16 | 441/197 |
| `Dismounted Ghulam` | `infantry/spearmen` | 48/2 | 12/4/7/10/4 | 15 | 470/207 |
| `Ghulam` | `cavalry/heavy` | 23/2 | 12/6/9/10/5 | 16 | 775/307 |
| `Quapukulu` | `cavalry/heavy` | 23/2 | 12/8/12/10/4 | 17 | 820/323 |
| `ME Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1190/0 |
| `Hashishim` | `infantry/light` | 48/2 | 15/4/6/11/0 | 16 | 560/237 |
| `Heavy Hashishim` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 16 | 580/243 |
| `Mounted Hashishim` | `cavalry/heavy` | 23/2 | 14/8/6/11/4 | 16 | 730/294 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |

</details>

<details><summary><code>venice</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mounted Sergeants` | `cavalry/light` | 38/2 | 5/2/2/3/5 | 9 | 480/213 |
| `Mounted Berrovieri` | `cavalry/heavy` | 33/2 | 7/4/4/5/4 | 11 | 540/230 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 33/2 | 7/4/2/5/4 | 11 | 520/223 |
| `Norman Knights` | `cavalry/heavy` | 28/2 | 9/6/7/10/5 | 18 | 705/285 |
| `Mounted Crossbowmen` | `cavalry/missile` | 28/2 | 12/0/5/8/0 | 12 | 568/239 |
| `Italian Militia` | `infantry/spearmen` | 68/2 | 4/0/2/1/4 | 8 | 260/138 |
| `MAA militia` | `infantry/heavy` | 58/2 | 9/2/4/4/4 | 12 | 329/160 |
| `Pike Militia` | `infantry/spearmen` | 58/2 | 7/2/2/6/0 | 12 | 275/140 |
| `Italian Spear Militia` | `infantry/spearmen` | 58/2 | 7/2/4/5/4 | 12 | 320/157 |
| `Bellatores` | `infantry/light` | 58/2 | 8/2/2/5/2 | 12 | 290/147 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/2 | 14/4/9/10/4 | 14 | 510/220 |
| `Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Medium Archers` | `infantry/missile` | 58/2 | 6/0/4/5/1 | 12 | 390/180 |
| `Pavise Crossbow Militia` | `infantry/missile` | 58/2 | 9/0/2/5/6 | 12 | 443/199 |
| `Pavise Crossbowmen` | `infantry/missile` | 58/2 | 9/0/4/3/6 | 11 | 445/200 |
| `Venetian Archers` | `infantry/missile` | 48/2 | 14/0/7/10/0 | 15 | 588/246 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 48/2 | 13/4/9/10/4 | 14 | 500/217 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/5 | 16 | 490/213 |
| `Dismounted Feudal Knights` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 15 | 480/210 |
| `Feudal Knights` | `cavalry/heavy` | 23/2 | 12/6/7/10/4 | 16 | 750/300 |
| `Italian MAA` | `cavalry/heavy` | 23/2 | 12/8/13/10/4 | 16 | 830/327 |
| `NE Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/9/10/5 | 25 | 1120/0 |
| `Arsenalotti` | `infantry/light` | 58/2 | 7/2/6/5/2 | 12 | 320/157 |
| `Carroccio Standard V` | `siege/light` | 58/1 | 7/2/5/5/4 | 17 | 380/177 |
| `templar sergeants` | `infantry/spearmen` | 48/2 | 13/4/5/10/5 | 12 | 570/240 |
| `templari appiedati` | `infantry/heavy` | 48/2 | 15/4/8/11/0 | 16 | 585/246 |
| `Knights Templar` | `cavalry/heavy` | 23/2 | 13/8/7/10/5 | 18 | 889/346 |
| `hospitaller sergeants` | `infantry/spearmen` | 48/2 | 12/4/5/11/5 | 12 | 590/246 |
| `ospitallieri appiedati` | `infantry/heavy` | 48/2 | 14/4/7/10/5 | 16 | 600/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 23/2 | 12/8/7/10/5 | 17 | 880/343 |
| `Mortar` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1095/324 |
| `Culverin` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1126/332 |
| `Serbian Knights` | `cavalry/heavy` | 28/2 | 9/6/6/7/5 | 17 | 1460/537 |
| `galley` | `ship/light` | 30/1 | 8/0/0/7/0 | 17 | 520/150 |

</details>

<details><summary><code>zenghids</code>（21 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Isl HA Cav` | `cavalry/missile` | 38/2 | 8/0/0/3/0 | 9 | 448/201 |
| `Light Faris` | `cavalry/light` | 33/2 | 7/4/4/5/4 | 10 | 540/230 |
| `iqtadar` | `cavalry/missile` | 33/2 | 10/0/6/5/2 | 12 | 548/233 |
| `ME Spear Militia` | `infantry/spearmen` | 63/2 | 5/1/0/3/4 | 9 | 270/142 |
| `BCahdath` | `infantry/light` | 58/2 | 7/2/2/5/2 | 10 | 280/143 |
| `ME Halberd Militia` | `infantry/spearmen` | 53/2 | 9/3/5/10/0 | 14 | 370/174 |
| `Saracen Militia` | `infantry/spearmen` | 58/2 | 7/2/5/5/4 | 12 | 330/160 |
| `Saracen Infantry` | `infantry/heavy` | 58/2 | 9/2/5/5/4 | 12 | 350/167 |
| `daylami` | `infantry/spearmen` | 58/2 | 7/2/7/5/4 | 13 | 350/167 |
| `ME Peasant Archers` | `infantry/missile` | 68/2 | 2/0/0/2/0 | 8 | 240/132 |
| `Javelin Isl` | `infantry/missile` | 63/2 | 3/0/0/3/4 | 9 | 328/161 |
| `syrian archers` | `infantry/missile` | 53/2 | 11/0/6/7/2 | 15 | 518/223 |
| `Dismounted Ghulam` | `infantry/spearmen` | 48/2 | 12/4/7/10/4 | 15 | 470/207 |
| `court guard` | `infantry/spearmen` | 48/2 | 12/4/7/10/5 | 15 | 480/210 |
| `Ghulam` | `cavalry/heavy` | 23/2 | 12/6/9/10/5 | 16 | 775/307 |
| `askaris` | `cavalry/missile` | 23/2 | 15/0/8/10/2 | 16 | 680/287 |
| `ME Bodyguard` | `cavalry/heavy` | 20/2 | 14/8/13/10/5 | 20 | 1190/0 |
| `Hashishim` | `infantry/light` | 48/2 | 15/4/6/11/0 | 16 | 560/237 |
| `Heavy Hashishim` | `infantry/heavy` | 48/2 | 14/4/6/10/4 | 16 | 580/243 |
| `Mounted Hashishim` | `cavalry/heavy` | 23/2 | 14/8/6/11/4 | 16 | 730/294 |
| `Cannon` | `siege/missile` | 18/2 | 5/0/2/5/0 | 19 | 1165/341 |

</details>
