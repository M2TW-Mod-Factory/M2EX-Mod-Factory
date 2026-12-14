# Broken Crescent 1.05 Remastered (All-in-One)

- **來源路徑**: `/tmp/m2ex_inbox_digest/broken_crescent_1_05_remastered_all_in_one`
- **CAS 入庫狀態**: `broken_crescent_remastered@1.05`（100% 可還原；20,048 檔 / 3.48 GB / 去重省 1.41 GB / 驗證 9,109 物件 / 索引 `broken_crescent_remastered@1.05.json`）
- **檔案識別 (`slug`)**: `broken_crescent_1_05_remastered_all_in_one`
- **規模概覽**: 勢力 **24** | 建築線 **90** | 兵種 **461** | `campaign_script` **1** 份（共 **258** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `b_cres/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **3763** | `monitor_event`: **258** | Counters: **18** | `historic_event`: **0** | `spawn_army`: **53** | Parser 狀態: `OK`
- 主要監聽事件: `SettlementTurnStart` (174), `FactionTurnStart` (27), `EventCounter` (14), `CharacterTurnEnd` (13), `GeneralCaptureSettlement` (6), `GeneralDevastatesTile` (4)
- 計數器範例: `barbarossa`, `barbarossa_arrived`, `call_of_the_crusade`, `crusade_acre`, `crusade_jaffa`, `crusade_jerusalem`, `crusade_start`, `egypt_is_strong`, `fourth_crusade_arrives`, `frederick`, `frederick_arrived`, `leopold`, `leopold_arrived`, `louis`, `louis_arrived`, `mongol_invaded1`, `richard`, `richard_arrived`

### 其他腳本與事件檔
- `descr_events.txt` (1): `b_cres/data/world/maps/campaign/imperial_campaign/descr_events.txt`
- `.py` (1): `b_cres/data/unit_models/_units/turkoman/textures/texture_converter.py`

---

## 2. 勢力 (Factions)

來源：`b_cres/data/descr_sm_factions.txt`（共 **24** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `turks` | `middle_eastern` | `islam` | True | True |
| `byzantium` | `greek` | `orthodox` | True | True |
| `egypt` | `middle_eastern` | `islam` | True | True |
| `france` | `northern_european` | `catholic` | True | True |
| `poland` | `greek` | `orthodox` | True | True |
| `scotland` | `african` | `orthodox` | True | True |
| `england` | `greek` | `orthodox` | True | True |
| `portugal` | `eastern_european` | `pagan` | True | True |
| `moors` | `middle_eastern` | `islam` | True | True |
| `denmark` | `middle_eastern` | `islam` | True | True |
| `russia` | `middle_eastern` | `islam` | True | True |
| `spain` | `middle_eastern` | `islam` | True | True |
| `venice` | `middle_eastern` | `islam` | True | True |
| `milan` | `middle_eastern` | `islam` | True | True |
| `hungary` | `middle_eastern` | `islam` | True | True |
| `sicily` | `mesoamerican` | `hindu` | True | True |
| `aztecs` | `mesoamerican` | `hindu` | False | True |
| `mongols, spawned_on_event` | `eastern_european` | `pagan` | True | True |
| `timurids, spawned_on_event` | `southern_european` | `islam` | False | True |
| `normans` | `southern_european` | `islam` | False | True |
| `hre` | `northern_european` | `orthodox` | False | True |
| `papal_states` | `southern_european` | `orthodox` | False | False |
| `saxons` | `northern_european` | `orthodox` | False | True |
| `slave` | `middle_eastern` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `b_cres/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1174 summer` | 結束: `1400 winter` | 時間比例: `0.5`
- 可玩勢力 (16): `turks`, `byzantium`, `poland`, `england`, `france`, `moors`, `denmark`, `russia`, `milan`, `sicily`, `venice`, `portugal`, `egypt`, `spain`, `scotland`, `hungary`
- 不可玩勢力 (3): `slave`, `aztecs`, `mongols`
- 初始城鎮數: `slave`:114, `byzantium`:8, `egypt`:8, `france`:7, `russia`:7, `turks`:5, `england`:3, `poland`:3, `moors`:3, `spain`:3, `venice`:3, `portugal`:3, `denmark`:3, `milan`:2, `scotland`:2, `hungary`:2, `sicily`:1, `aztecs`:1, `mongols`:0

---

## 3. 建築樹 (Building Tree)

來源：`b_cres/data/export_descr_buildings.txt`（共 **90** 條建築線，隱藏資源 **50** 個）

- `hidden_resources`: `explorers_guild swordsmiths_guild woodsmens_guild crusade jihad horde_target no_pirates no_brigands af_levy in_levy md_levy me_levy egypt iraq palestine syria w_anatolia e_anatolia georgia cilicia medit steppe w_iran azeri e_iran arabia khorasan khwarezm afghan n_india india sindh punjab silkrd slavemarket1` ...

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 0 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 0 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `castle` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 91 |
| `barracks` | `city` | 7 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks → army_barracks → royal_armoury | 61 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 92 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 0 |
| `missiles` | `castle` | 4 | bowyer → practice_range → archery_range → marksmans_range | 48 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 3 |
| `castle_siege` | `castle` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 3 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 0 |
| `castle_cannon` | `castle` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 0 |
| `urban_equestrian` | `city` | 2 | racing_track → sultans_racing_track | 0 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 11 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 11 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 0 |
| `admiralty` | `city` | 2 | naval_academy → admiralty | 0 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 0 |
| `hinterland_roads` | `city` | 2 | roads → paved_roads | 0 |
| `hinterland_castle_roads` | `castle` | 2 | c_roads → c_paved_roads | 0 |
| `hinterland_farms` | `city` | 4 | farms → farms+1 → farms+2 → farms+3 | 0 |
| `hinterland_mines` | `city` | 2 | mines → mines+1 | 0 |
| `hinterland_castle_mines` | `castle` | 2 | c_mines → c_mines+1 | 0 |
| `health` | `city` | 2 | public_baths → aqueduct | 0 |
| `hospital` | `city` | 2 | bimaristan → great_bimaristan | 0 |
| `academic` | `city` | 3 | alchemists_lab → alchemy_school → university | 0 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 0 |
| `temple_catholic_castle` | `castle` | 2 | small_chapel → chapel | 0 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 0 |
| `temple_orthodox_castle` | `castle` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 2 |
| `temple_muslim_castle` | `castle` | 2 | c_small_masjid → c_masjid | 3 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 0 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 0 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 2 | printing_press → printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `tourney` | `castle` | 2 | jousting_lists → tourney_fields | 0 |
| `castle_academic` | `castle` | 2 | library → academy | 0 |
| `caravan` | `castle` | 2 | caravan_stop → caravanersary | 0 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_assassins_muslim_guild` | `city` | 3 | eastern_assassins_guild → m_eastern_assassins_guild → gm_eastern_assassins_guild | 0 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 0 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 0 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 0 |
| `guild_alchemists_guild` | `city` | 3 | alchemists_guild → m_alchemists_guild → gm_alchemists_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_swordsmiths_guild` | `city` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_templars_chapter_house` | `city` | 3 | templars_minor_ch → templars_major_ch → templars_hq | 0 |
| `guild_st_johns_chapter_house` | `city` | 3 | st_johns_minor_ch → st_johns_major_ch → st_johns_hq | 0 |
| `guild_teutonic_knights_chapter_house` | `city` | 3 | teutonic_knights_minor_ch → teutonic_knights_major_ch → teutonic_knights_hq | 0 |
| `guild_knights_of_santiago_chapter_house` | `city` | 3 | knights_of_santiago_minor_ch → knights_of_santiago_major_ch → knights_of_santiago_hq | 0 |
| `guild_woodsmens_guild` | `castle` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 0 |
| `guild_horse_breeders_guild` | `city` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `convert_to_castle` | `city` | 3 | village_to_wooden_castle → small_town_to_stone_keep → large_town_to_castle | 0 |
| `convert_to_city` | `castle` | 5 | wooden_castle_to_village → stone_keep_to_small_town → castle_to_large_town → large_castle_to_city → fortress_to_city | 0 |
| `temple_pagan` | `city` | 1 | high_temple | 0 |
| `madrassa` | `city` | 2 | madrassa1 → madrassa2 | 0 |
| `c_madrassa` | `castle` | 1 | c_madrassa1 | 0 |
| `silkroad` | `city` | 3 | sr1 → sr2 → sr3 | 0 |
| `slavemarket` | `city` | 4 | sm1 → sm2 → sm3 → sm4 | 18 |
| `c_slavemarket` | `castle` | 4 | c_sm1 → c_sm2 → c_sm3 → c_sm4 | 18 |
| `monastery` | `city` | 1 | monastery1 | 0 |
| `c_monastery` | `castle` | 2 | c_monastery1 → c_monastery2 | 0 |
| `hinterland_hagiasophia` | `city` | 1 | hagiasophia | 0 |
| `hinterland_kaaba` | `city` | 1 | kaaba | 0 |
| `nizamiyya` | `city` | 1 | nizamiyya | 0 |
| `mtrade` | `city` | 3 | mtrade1 → mtrade2 → mtrade3 | 0 |
| `itrade` | `city` | 3 | itrade1 → itrade2 → itrade3 | 0 |
| `hinterland_drock` | `city` | 1 | drock | 0 |
| `hinterland_sepulchre` | `city` | 1 | sepulchre | 0 |
| `hinterland_hwisdom` | `city` | 1 | hwisdom | 0 |
| `hinterland_umosque` | `city` | 1 | umosque | 0 |
| `vineyard` | `city` | 1 | vineyard | 0 |
| `hindu_temple` | `city` | 4 | rajput_shrine → rajput_temple_small → rajput_temple_medium → rajput_temple_large | 3 |
| `c_hindu_temple` | `castle` | 2 | c_rajput_shrine → c_rajput_temple_small | 1 |
| `crusade_city` | `city` | 1 | crusade_city | 0 |
| `crusade_castle` | `castle` | 1 | crusade_castle | 0 |
| `kyp_temp` | `city` | 4 | kyp_temp1 → kyp_temp2 → kyp_temp3 → kyp_temp4 | 0 |
| `c_kyp_temp` | `castle` | 2 | c_kyp_temp1 → c_kyp_temp2 | 0 |
| `steppetrade` | `city` | 3 | steppetrade1 → steppetrade2 → steppetrade3 | 0 |
| `bc_templar` | `castle` | 2 | bc_templar1 → bc_templar2 | 1 |
| `bc_hospitaller` | `city` | 2 | bc_hospitaller1 → bc_hospitaller2 | 1 |

---

## 4. 兵種樹 (Unit Tree)

來源：`b_cres/data/export_descr_unit.txt`（共 **461** 支兵種）

- 兵種分類統計: `infantry/missile` (96), `cavalry/heavy` (83), `infantry/heavy` (65), `infantry/spearmen` (58), `siege/missile` (48), `cavalry/missile` (36), `infantry/light` (34), `cavalry/light` (26), `ship/light` (11), `siege/light` (4)

### 各勢力兵種表

<details><summary><code>aztecs</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard rajputs` | `cavalry/heavy` | 14/1 | 7/1/7/6/0 | 28 | 1860/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Aztec Peasants` | `infantry/light` | 60/1 | 7/1/0/1/3 | 3 | 160/80 |
| `Aztec Spearmen` | `infantry/spearmen` | 60/1 | 7/2/0/3/3 | 5 | 160/80 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 520/250 |
| `NE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/5 | 5 | 160/80 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 3/1/4/4/4 | 8 | 350/120 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/1/0 | 4 | 160/80 |
| `levy in archers` | `infantry/missile` | 56/1 | 6/1/4/1/0 | 8 | 240/80 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 8/1/0/1/3 | 6 | 160/80 |
| `levy in swordsmen` | `infantry/light` | 60/1 | 5/2/4/4/4 | 6 | 240/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `levy af archers` | `infantry/light` | 48/1 | 4/2/1/3/0 | 6 | 170/80 |
| `rajput elephant archers` | `cavalry/heavy` | 18/1 | 5/1/4/3/0 | 12 | 1080/380 |
| `rajput elephant javelins` | `cavalry/heavy` | 18/1 | 9/1/3/3/0 | 9 | 820/350 |
| `rajput elite elephant archers` | `cavalry/heavy` | 18/1 | 7/1/7/6/0 | 18 | 2060/760 |
| `rajput medium spearmen` | `infantry/spearmen` | 60/1 | 4/2/5/6/5 | 9 | 480/200 |
| `rajput medium axemen` | `infantry/heavy` | 48/1 | 13/3/5/4/0 | 10 | 680/230 |
| `rajput elite swordsmen` | `infantry/heavy` | 48/1 | 8/3/7/9/6 | 18 | 1060/450 |
| `rajput elite lancers` | `cavalry/heavy` | 20/1 | 7/12/9/8/5 | 18 | 1310/650 |
| `rajput javelinmen cavalry` | `cavalry/missile` | 32/1 | 8/3/1/3/3 | 8 | 510/150 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `rajput elephant javelins mercs` | `cavalry/heavy` | 18/1 | 9/1/2/3/0 | 9 | 720/200 |
| `levy in archers mercs` | `infantry/missile` | 56/1 | 6/1/4/1/0 | 7 | 240/80 |
| `rajput axemen cavalry mercs` | `cavalry/light` | 32/1 | 4/5/1/4/4 | 8 | 540/180 |

</details>

<details><summary><code>byzantium</code>（31 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ere` | `cavalry/heavy` | 6/2 | 8/10/16/6/7 | 16 | 820/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `ere light spearmen` | `infantry/light` | 60/1 | 2/1/2/4/2 | 7 | 290/120 |
| `ere pikemen` | `infantry/spearmen` | 60/1 | 1/0/2/0/0 | 2 | 290/120 |
| `ere medium spearmen` | `infantry/heavy` | 60/1 | 3/1/4/5/6 | 9 | 420/200 |
| `ere medium swordsmen` | `infantry/heavy` | 48/1 | 6/2/4/5/5 | 10 | 730/300 |
| `ere heavy swordsmen` | `infantry/heavy` | 48/1 | 8/3/7/6/6 | 11 | 1060/450 |
| `ere elite spearmen` | `infantry/heavy` | 48/1 | 7/2/8/7/6 | 14 | 1160/450 |
| `ere elite varangian axemen` | `infantry/heavy` | 48/1 | 16/4/7/9/2 | 13 | 1030/460 |
| `ere jav cav` | `cavalry/light` | 32/1 | 8/4/1/3/2 | 8 | 490/180 |
| `ere light lancer` | `cavalry/heavy` | 32/1 | 6/7/3/5/3 | 9 | 610/200 |
| `ere medium lancer` | `cavalry/heavy` | 24/1 | 6/9/6/4/5 | 11 | 910/350 |
| `ere kavalaroi` | `cavalry/heavy` | 20/1 | 5/13/9/6/6 | 12 | 1660/650 |
| `ere kataphractoi` | `cavalry/heavy` | 20/1 | 10/12/16/10/2 | 14 | 2160/650 |
| `ere proniarioi` | `cavalry/heavy` | 20/1 | 5/14/14/5/6 | 12 | 1680/450 |
| `ere archer` | `infantry/missile` | 60/1 | 3/1/3/2/0 | 4 | 200/80 |
| `ere jav` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `ere heavy jav` | `infantry/spearmen` | 48/1 | 9/2/4/4/5 | 10 | 570/250 |
| `ere varangians` | `infantry/heavy` | 48/1 | 14/4/7/7/2 | 11 | 830/300 |

</details>

<details><summary><code>denmark</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard oman` | `cavalry/heavy` | 8/2 | 5/13/5/6/6 | 14 | 1310/150 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 470/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `ayyubid ajnad crossbowmen` | `infantry/missile` | 48/1 | 6/1/3/4/0 | 7 | 330/140 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `makuria levy longbowmen` | `infantry/missile` | 60/1 | 5/1/1/2/0 | 6 | 280/120 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `oman light spearmen` | `infantry/spearmen` | 60/1 | 3/1/3/3/4 | 8 | 310/120 |
| `oman light archers` | `infantry/missile` | 52/1 | 4/1/3/2/0 | 8 | 310/120 |
| `oman javcav` | `cavalry/missile` | 20/1 | 9/5/3/4/4 | 10 | 760/300 |
| `oman dismounted javcav` | `infantry/missile` | 48/1 | 9/3/3/4/4 | 10 | 510/250 |
| `oman swordsmen` | `infantry/light` | 60/1 | 6/2/2/5/3 | 9 | 400/200 |
| `oman medium swordsmen` | `infantry/heavy` | 56/1 | 7/2/4/5/5 | 10 | 550/250 |
| `oman medium cavalry` | `cavalry/missile` | 32/1 | 5/2/4/4/0 | 10 | 750/300 |
| `oman medium archers` | `infantry/missile` | 48/1 | 5/2/3/5/4 | 12 | 620/300 |
| `oman light lancers` | `cavalry/light` | 32/1 | 3/10/2/5/4 | 8 | 570/190 |
| `oman medium lancers` | `cavalry/heavy` | 32/1 | 5/12/5/6/6 | 12 | 1030/450 |
| `oman medium spearmen` | `infantry/spearmen` | 48/1 | 6/1/5/8/6 | 12 | 680/300 |
| `oman heavy swordsmen` | `infantry/heavy` | 48/1 | 8/3/6/6/5 | 12 | 730/300 |
| `oman aceh spearmen` | `infantry/spearmen` | 60/1 | 5/2/1/4/3 | 8 | 340/150 |

</details>

<details><summary><code>eastern_european</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `EE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `EE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `EE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `EE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |

</details>

<details><summary><code>egypt</code>（50 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ayyubids` | `cavalry/heavy` | 8/2 | 7/12/11/6/6 | 14 | 1560/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/2/4/0 | 10 | 490/250 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 7/1/0/1/3 | 3 | 160/80 |
| `ME Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 160/80 |
| `Sudanese Gunners` | `infantry/missile` | 48/1 | 16/3/0/7/0 | 9 | 380/200 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 160/80 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 48/1 | 7/3/4/3/6 | 5 | 240/80 |
| `Tabardariyya` | `infantry/heavy` | 48/1 | 20/6/6/5/0 | 11 | 620/250 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `ME Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 13/3/0/5/3 | 5 | 160/80 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `abbasid nubian spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/3/4 | 7 | 250/160 |
| `abbasid nubian archers` | `infantry/missile` | 56/1 | 4/2/2/3/3 | 9 | 400/200 |
| `ayyubid askari cavalry` | `cavalry/heavy` | 32/1 | 7/9/5/6/6 | 10 | 870/350 |
| `ayyubid askari infantry` | `infantry/heavy` | 48/1 | 6/2/5/6/6 | 10 | 570/250 |
| `ayyubid tawashi cavalry` | `cavalry/heavy` | 20/1 | 7/10/10/5/6 | 11 | 1280/450 |
| `ayyubid tawashi infantry` | `infantry/heavy` | 48/1 | 6/3/7/6/5 | 12 | 830/300 |
| `ayyubid tawashi cavalry archer` | `cavalry/heavy` | 20/1 | 6/6/9/6/4 | 12 | 1230/450 |
| `ayyubid askari axemen` | `infantry/heavy` | 48/1 | 11/3/5/4/2 | 10 | 570/250 |
| `ayyubid ajnad spearmen` | `infantry/spearmen` | 60/1 | 3/1/3/3/5 | 6 | 310/120 |
| `ayyubid ajnad crossbowmen` | `infantry/missile` | 48/1 | 6/1/3/4/0 | 7 | 330/140 |
| `ayyubid ajnad macemen` | `infantry/light` | 60/1 | 3/2/3/3/3 | 6 | 230/120 |
| `ayyubid ajnad cavalry` | `cavalry/light` | 32/1 | 6/6/3/4/5 | 8 | 570/180 |
| `ayyubid mamluk cavalry` | `cavalry/heavy` | 20/1 | 6/14/10/6/6 | 14 | 1560/650 |
| `ayyubid mamluk cavalry archer` | `cavalry/heavy` | 20/1 | 6/7/10/6/6 | 14 | 1560/650 |
| `ayyubid mamluk archer` | `infantry/missile` | 48/1 | 7/1/8/6/6 | 12 | 730/200 |
| `ayyubid mamluk axemen` | `infantry/heavy` | 48/1 | 15/3/8/6/2 | 13 | 1160/450 |
| `ayyubid qara cavalry archer` | `cavalry/missile` | 36/1 | 4/5/4/5/0 | 8 | 800/300 |
| `ayyubid qara archer` | `infantry/missile` | 48/1 | 5/1/4/5/0 | 8 | 550/250 |
| `ghulam medium ha` | `cavalry/missile` | 32/1 | 5/3/6/3/4 | 11 | 1030/400 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |

</details>

<details><summary><code>england</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard georgia` | `cavalry/missile` | 8/2 | 7/7/11/7/3 | 14 | 1660/200 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `Irish Kerns Mercs` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 160/80 |
| `Welsh Spearmen Mercs` | `infantry/spearmen` | 60/1 | 7/3/0/3/3 | 5 | 160/80 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 470/250 |
| `georgian light spearmen` | `infantry/spearmen` | 60/1 | 4/1/1/3/3 | 8 | 280/120 |
| `georgian heavy spearmen` | `infantry/spearmen` | 60/1 | 4/1/5/6/5 | 11 | 570/250 |
| `georgian medium spearmen` | `infantry/spearmen` | 60/1 | 3/1/3/5/5 | 8 | 420/200 |
| `georgian light archer` | `infantry/missile` | 52/1 | 4/2/3/4/0 | 8 | 310/120 |
| `georgian heavy archer` | `infantry/missile` | 48/1 | 5/3/5/5/2 | 9 | 460/200 |
| `georgian heavy lancers` | `cavalry/heavy` | 20/1 | 8/11/8/7/6 | 14 | 1460/650 |
| `georgian dismounted heavy lancers` | `infantry/heavy` | 48/1 | 9/2/8/7/6 | 14 | 1160/450 |
| `georgian heavy horse archers` | `cavalry/missile` | 32/1 | 6/6/7/6/3 | 14 | 1360/550 |
| `georgian dismounted heavy horse archers` | `infantry/missile` | 48/1 | 6/3/7/6/3 | 14 | 1060/450 |
| `georgian medium lancers` | `cavalry/heavy` | 20/1 | 6/8/3/4/5 | 10 | 810/350 |
| `georgian dismounted medium lancers` | `infantry/heavy` | 48/1 | 7/2/7/6/6 | 12 | 930/300 |
| `georgian medium swordsmen` | `infantry/heavy` | 48/1 | 8/2/6/6/5 | 12 | 730/300 |
| `georgian medium swordsmen cavalry` | `cavalry/heavy` | 20/1 | 7/10/7/6/5 | 12 | 1080/450 |
| `georgian aznaur` | `infantry/heavy` | 48/1 | 7/3/7/8/5 | 14 | 1060/450 |
| `georgian mandaturi` | `infantry/light` | 52/1 | 7/2/5/5/4 | 12 | 730/300 |
| `georgian light horse archers` | `cavalry/missile` | 32/1 | 3/1/3/4/0 | 8 | 540/150 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `customlevy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `customlevy an archers` | `infantry/missile` | 48/1 | 3/1/3/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `turkoman northern light horse archer` | `cavalry/missile` | 36/1 | 3/3/1/4/2 | 8 | 390/150 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `georgian mandaturi mercs` | `infantry/light` | 48/1 | 7/2/6/6/4 | 12 | 730/300 |

</details>

<details><summary><code>france</code>（66 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard jerusalem` | `cavalry/heavy` | 8/2 | 5/14/11/6/6 | 14 | 1660/200 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 5 | 1150/275 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `Flemish Pikemen Mercs` | `infantry/spearmen` | 60/1 | 9/3/5/3/0 | 5 | 260/80 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 470/250 |
| `jerusalem spearmen` | `infantry/spearmen` | 60/1 | 6/3/3/4/0 | 5 | 200/80 |
| `jerusalem sergeant spearmen` | `infantry/spearmen` | 60/1 | 7/3/4/6/0 | 5 | 240/80 |
| `jerusalem armoured spearmen` | `infantry/spearmen` | 60/1 | 8/3/8/6/0 | 5 | 510/80 |
| `jerusalem dismounted lancers` | `infantry/spearmen` | 48/1 | 9/4/10/7/0 | 9 | 380/200 |
| `jerusalem lancers` | `cavalry/heavy` | 32/1 | 9/4/10/7/0 | 5 | 750/120 |
| `jerusalem men at arms` | `infantry/heavy` | 48/1 | 12/6/5/4/0 | 9 | 480/200 |
| `jerusalem crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 300/120 |
| `jerusalem longbowmen` | `infantry/missile` | 48/1 | 8/2/0/2/3 | 5 | 160/80 |
| `jerusalem cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 12 | 750/85 |
| `jerusalem turkopoles` | `cavalry/missile` | 32/1 | 6/1/4/3/3 | 3 | 430/120 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy md light spearmen` | `infantry/spearmen` | 60/1 | 1/1/2/1/4 | 5 | 180/80 |
| `levy md spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/1/3 | 6 | 310/120 |
| `levy md light archers` | `infantry/missile` | 48/1 | 3/1/2/1/0 | 4 | 220/120 |
| `levy md archers` | `infantry/missile` | 48/1 | 3/1/3/2/0 | 6 | 310/120 |
| `levy md crossbowmen` | `infantry/missile` | 48/1 | 6/1/4/3/0 | 5 | 450/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `koj sergeant spearmen` | `infantry/spearmen` | 60/1 | 4/1/3/5/5 | 8 | 310/120 |
| `koj mounted sergeants` | `cavalry/light` | 32/1 | 6/8/3/4/5 | 8 | 570/210 |
| `koj sergeant crossbowmen` | `infantry/missile` | 56/1 | 6/1/3/3/0 | 7 | 330/140 |
| `koj sergeant men at arms` | `infantry/light` | 48/1 | 5/2/3/5/4 | 9 | 420/200 |
| `koj sergeant voulgiers` | `infantry/light` | 48/1 | 9/2/3/3/0 | 6 | 420/200 |
| `koj armoured sergeants spearmen` | `infantry/spearmen` | 60/1 | 5/2/5/7/6 | 11 | 680/300 |
| `koj mounted armoured sergeants` | `cavalry/heavy` | 24/1 | 6/8/5/5/6 | 9 | 1030/450 |
| `koj armoured sergeants crossbowmen` | `infantry/missile` | 48/1 | 7/1/5/5/4 | 12 | 630/250 |
| `koj armoured men at arms` | `infantry/heavy` | 48/1 | 5/3/5/5/5 | 12 | 680/300 |
| `koj knights secular` | `cavalry/heavy` | 20/1 | 5/13/6/5/6 | 10 | 1080/450 |
| `koj knights dismounted secular` | `infantry/heavy` | 48/1 | 8/4/6/6/6 | 10 | 730/300 |
| `koj knights surcoat` | `cavalry/heavy` | 20/1 | 4/12/7/8/4 | 11 | 1460/650 |
| `koj knights dismounted surcoat` | `infantry/heavy` | 48/1 | 6/3/7/6/4 | 11 | 1060/450 |
| `koj knights jerusalem` | `cavalry/heavy` | 20/1 | 5/14/11/6/6 | 12 | 1660/650 |
| `koj knights dismounted jerusalem` | `infantry/heavy` | 52/1 | 6/1/7/6/6 | 12 | 1060/450 |
| `koj knights hospitaller` | `cavalry/heavy` | 20/1 | 5/13/6/7/7 | 14 | 1360/650 |
| `koj knights templar` | `cavalry/heavy` | 20/1 | 7/16/6/5/4 | 16 | 1360/650 |
| `koj knights dismounted templar` | `infantry/heavy` | 48/1 | 12/3/6/5/2 | 14 | 960/450 |
| `turkopole` | `cavalry/heavy` | 32/1 | 4/1/3/4/3 | 9 | 710/250 |
| `turkopole archer` | `infantry/missile` | 48/1 | 5/1/4/5/3 | 9 | 460/200 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turkopole mercs` | `cavalry/heavy` | 32/1 | 4/7/4/5/3 | 9 | 710/250 |
| `levy md axemen` | `infantry/heavy` | 48/1 | 3/2/4/2/4 | 6 | 580/180 |
| `koj knights secular mercs` | `cavalry/heavy` | 20/1 | 4/12/6/6/6 | 12 | 1080/450 |

</details>

<details><summary><code>greek</code>（8 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 600/150 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 8 | 700/200 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `GR Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `GR Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `GR Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `GR Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `levy md crossbowmen` | `infantry/missile` | 48/1 | 6/1/4/3/0 | 5 | 450/120 |

</details>

<details><summary><code>hre</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 470/250 |
| `Grand Master Ulrich` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 1100/350 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |

</details>

<details><summary><code>hungary</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard sindh` | `cavalry/heavy` | 8/2 | 7/10/9/6/2 | 14 | 1080/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/3/0 | 3 | 430/120 |
| `EE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `EE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `EE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `CE Wagon Fort` | `infantry/missile` | 48/1 | 16/3/4/8/0 | 9 | 420/160 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 470/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/5 | 5 | 160/80 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/1/0 | 4 | 160/80 |
| `levy in axemen` | `infantry/light` | 60/1 | 2/3/0/3/4 | 6 | 160/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `rajput dismounted noble swordsmen` | `infantry/heavy` | 48/1 | 7/2/7/6/5 | 12 | 730/300 |
| `rajput noble cavalry` | `cavalry/heavy` | 20/1 | 7/10/7/6/2 | 12 | 1080/450 |
| `rajput noble archer` | `infantry/missile` | 48/1 | 6/2/7/4/2 | 12 | 730/300 |
| `rajput noble cavalry archer` | `cavalry/missile` | 24/1 | 4/6/7/4/2 | 12 | 1030/400 |
| `rajput axemen cavalry` | `cavalry/light` | 32/1 | 4/5/1/4/4 | 8 | 540/180 |
| `punjab javelinmen` | `infantry/missile` | 48/1 | 9/1/1/3/2 | 8 | 280/120 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 7 | 290/120 |
| `punjab javelin cavalry` | `cavalry/light` | 32/1 | 9/1/1/3/2 | 8 | 490/180 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `sindh light maceman` | `infantry/light` | 52/1 | 4/2/3/4/3 | 10 | 280/120 |
| `sindh light spearman` | `infantry/spearmen` | 60/1 | 4/1/3/6/4 | 10 | 400/200 |
| `sindh light cavalry` | `cavalry/light` | 32/1 | 6/7/3/4/3 | 10 | 550/180 |
| `sindh medium infantry` | `infantry/missile` | 52/1 | 9/3/5/5/4 | 12 | 730/300 |
| `sindh medium cavalry` | `cavalry/heavy` | 32/1 | 9/6/5/5/4 | 12 | 880/400 |

</details>

<details><summary><code>milan</code>（64 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ghorids` | `cavalry/heavy` | 8/2 | 6/14/7/7/6 | 14 | 1460/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Carroccio Standard M` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/5 | 5 | 160/80 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/1/0 | 4 | 160/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `levy af axemen` | `infantry/light` | 48/1 | 9/3/1/3/0 | 6 | 170/80 |
| `levy af archers` | `infantry/light` | 48/1 | 4/2/1/3/0 | 6 | 170/80 |
| `levy af pashtun` | `infantry/light` | 60/1 | 5/2/2/3/4 | 7 | 290/120 |
| `rajput elephant archers` | `cavalry/heavy` | 18/1 | 5/1/4/3/0 | 12 | 1080/380 |
| `rajput elephant javelins` | `cavalry/heavy` | 18/1 | 9/1/3/3/0 | 9 | 820/350 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 8 | 290/120 |
| `punjab javelinmen` | `infantry/missile` | 48/1 | 9/1/1/3/2 | 8 | 280/120 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 7 | 290/120 |
| `ghazi ghorid` | `infantry/light` | 56/1 | 3/3/0/1/3 | 14 | 100/100 |
| `ghazi medium` | `infantry/heavy` | 48/1 | 8/3/4/5/5 | 14 | 700/320 |
| `ghazi heavy` | `infantry/heavy` | 48/1 | 12/4/7/5/0 | 14 | 350/100 |
| `levy af lashkar` | `infantry/heavy` | 56/1 | 7/2/4/4/4 | 9 | 460/200 |
| `levy af lashkar ambusher` | `infantry/heavy` | 24/1 | 8/2/4/4/5 | 9 | 460/200 |
| `levy af noble javelinman` | `infantry/missile` | 48/1 | 9/1/6/4/5 | 13 | 730/300 |
| `levy af noble javcav` | `cavalry/light` | 32/1 | 9/6/6/4/5 | 12 | 1080/450 |
| `turkoman eastern light horse archer` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `turkoman eastern light bowman` | `infantry/missile` | 48/1 | 5/1/1/4/2 | 8 | 280/120 |
| `levy af pashtun cavalry` | `cavalry/heavy` | 32/1 | 6/5/2/5/0 | 9 | 600/250 |
| `turkoman eastern light javelinman` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 8 | 280/120 |
| `turkoman eastern light javcav` | `cavalry/light` | 36/1 | 8/4/1/3/2 | 8 | 490/180 |
| `turkoman eastern medium horse archer` | `cavalry/missile` | 32/1 | 4/5/5/4/0 | 9 | 660/180 |
| `turkoman eastern medium bowman` | `infantry/missile` | 48/1 | 5/1/5/5/0 | 9 | 480/200 |
| `ghulams heavy` | `cavalry/heavy` | 20/1 | 6/13/7/5/5 | 14 | 1460/650 |
| `ghulam jihad dismounted` | `infantry/heavy` | 48/1 | 9/3/7/6/6 | 14 | 1160/450 |
| `ghulam jihad mounted` | `cavalry/heavy` | 20/1 | 6/13/7/6/6 | 14 | 1460/650 |
| `ghulam medium cavalry` | `cavalry/heavy` | 32/1 | 5/11/6/5/4 | 11 | 1360/650 |
| `ghulam medium ha` | `cavalry/missile` | 32/1 | 5/3/6/3/4 | 11 | 1030/400 |
| `ghulam junior cavalry` | `cavalry/heavy` | 32/1 | 6/8/4/4/4 | 9 | 730/250 |
| `ghulam junior ha` | `cavalry/missile` | 32/1 | 4/5/4/4/4 | 9 | 660/180 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turkoman eastern light horse archer mercs` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `levy af javelinmen mercs` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `rajput elephant javelins mercs` | `cavalry/heavy` | 18/1 | 9/1/2/3/0 | 9 | 720/200 |
| `levy af pashtun cavalry mercs` | `cavalry/heavy` | 32/1 | 6/5/2/5/0 | 9 | 600/250 |
| `punjabi spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 8 | 290/120 |

</details>

<details><summary><code>mongols</code>（35 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 160/80 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/2/4/0 | 10 | 490/250 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 160/80 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 160/80 |
| `ME Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 160/80 |
| `Mongol Horse Archers` | `cavalry/missile` | 40/1 | 6/3/0/6/0 | 10 | 510/180 |
| `Mongol Light Lancers` | `cavalry/light` | 36/1 | 5/13/4/5/3 | 12 | 770/250 |
| `Mongol Heavy Archers` | `cavalry/missile` | 32/1 | 8/3/5/7/3 | 9 | 740/180 |
| `Mongol Heavy Lancers` | `cavalry/heavy` | 32/1 | 6/12/12/6/3 | 12 | 1180/350 |
| `Khan's Guard` | `cavalry/heavy` | 20/1 | 6/14/16/8/3 | 14 | 1250/350 |
| `Mongol Foot Archers` | `infantry/missile` | 52/1 | 6/1/3/2/0 | 7 | 160/80 |
| `Mongol Infantry` | `infantry/missile` | 52/1 | 9/2/5/6/4 | 12 | 240/80 |
| `Mongol Bodyguard` | `cavalry/heavy` | 16/2 | 7/16/18/6/4 | 16 | 1250/350 |
| `Dismounted Archers` | `infantry/missile` | 48/1 | 7/3/3/4/0 | 9 | 380/200 |
| `Dismounted Light Lancers` | `infantry/spearmen` | 60/1 | 5/2/5/5/4 | 12 | 460/200 |
| `Dismounted Heavy Archers` | `infantry/missile` | 56/1 | 8/3/5/4/3 | 14 | 480/200 |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | 52/1 | 8/3/6/6/4 | 14 | 570/250 |
| `AS Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `AS Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `AS Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `AS Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |

</details>

<details><summary><code>moors</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard abbasids` | `cavalry/heavy` | 6/2 | 8/10/16/7/5 | 14 | 1610/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/2/4/0 | 10 | 490/250 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 480/200 |
| `Urban Militia` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 5 | 260/80 |
| `Dismounted Christian Guard` | `infantry/heavy` | 48/1 | 16/3/7/9/6 | 11 | 720/250 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `ME Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `abbasid tribal warrior` | `infantry/light` | 56/1 | 5/2/2/4/4 | 8 | 290/120 |
| `abbasid mounted tribal warrior` | `cavalry/light` | 32/1 | 6/5/2/4/4 | 8 | 550/180 |
| `abbasid bedouin warrior` | `infantry/spearmen` | 60/1 | 4/2/2/4/2 | 9 | 350/150 |
| `abbasid mounted bedouin warrior` | `cavalry/light` | 32/1 | 4/10/2/3/2 | 9 | 600/250 |
| `abbasid kurdish javelinmen` | `infantry/missile` | 48/1 | 8/1/2/2/3 | 8 | 290/120 |
| `abbasid faris axemen` | `infantry/heavy` | 48/1 | 5/2/5/4/5 | 10 | 620/250 |
| `abbasid faris archer` | `infantry/missile` | 48/1 | 6/2/4/5/5 | 10 | 550/250 |
| `abbasid mounted faris archer` | `cavalry/missile` | 20/1 | 5/5/4/5/5 | 10 | 800/300 |
| `abbasid abna spearmen` | `infantry/spearmen` | 60/1 | 5/2/7/7/5 | 12 | 830/300 |
| `abbasid abna infantry` | `infantry/missile` | 48/1 | 9/1/7/4/5 | 12 | 830/300 |
| `abbasid faris lancers` | `cavalry/heavy` | 20/1 | 5/13/6/4/4 | 12 | 1080/450 |
| `abbasid bedouin archers` | `infantry/missile` | 52/1 | 3/1/2/4/1 | 8 | 290/120 |
| `abbasid nubian spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/3/4 | 7 | 250/160 |
| `abbasid nubian archers` | `infantry/missile` | 56/1 | 4/2/2/3/3 | 9 | 400/200 |
| `abbasid dismounted caliphs guard` | `infantry/heavy` | 48/1 | 7/3/8/7/5 | 14 | 1160/450 |
| `abbasid caliphs guard` | `cavalry/heavy` | 20/1 | 7/9/16/7/5 | 14 | 1690/650 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 6/15/8/6/6 | 16 | 1660/680 |
| `ghulam medium cavalry` | `cavalry/heavy` | 32/1 | 5/11/6/5/4 | 11 | 1360/650 |
| `ghulam junior cavalry` | `cavalry/heavy` | 32/1 | 6/8/4/4/4 | 9 | 730/250 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `abbasid kurdish javelinmen mercs` | `infantry/missile` | 48/1 | 8/1/2/2/3 | 8 | 290/120 |
| `abbasid mounted tribal warrior mercs` | `cavalry/light` | 32/1 | 6/5/2/4/4 | 8 | 550/180 |
| `generic me swordsmen mercs` | `infantry/heavy` | 48/1 | 7/3/8/6/4 | 12 | 930/300 |

</details>

<details><summary><code>normans</code>（19 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `Norman Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 600/150 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |

</details>

<details><summary><code>papal_states</code>（21 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `Great Cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |

</details>

<details><summary><code>poland</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard armenia` | `cavalry/heavy` | 6/2 | 8/10/16/6/6 | 14 | 1510/200 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `EE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `EE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `EE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `CE Wagon Fort` | `infantry/missile` | 48/1 | 16/3/4/8/0 | 9 | 420/160 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 470/250 |
| `King Wladyslaw` | `cavalry/heavy` | 16/2 | 13/8/8/5/4 | 11 | 1120/350 |
| `armenia light jav cav` | `cavalry/light` | 32/1 | 8/1/1/3/2 | 8 | 490/180 |
| `armenia jav` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `armenian light spearmen` | `infantry/spearmen` | 60/1 | 3/1/4/4/5 | 8 | 350/120 |
| `armenian light axemen` | `infantry/light` | 48/1 | 9/2/3/2/0 | 6 | 310/120 |
| `armenian light archers` | `infantry/missile` | 56/1 | 4/1/2/4/2 | 6 | 290/120 |
| `armenian medium javinfantry` | `infantry/missile` | 48/1 | 9/1/5/4/4 | 9 | 530/250 |
| `armenian medium spearmen` | `infantry/spearmen` | 60/1 | 4/1/5/6/6 | 9 | 480/200 |
| `armenian medium infantry` | `infantry/heavy` | 48/1 | 3/2/5/4/5 | 9 | 480/200 |
| `armenian medium archers` | `infantry/missile` | 52/1 | 6/1/4/5/3 | 9 | 460/200 |
| `armenian medium horsearchers` | `cavalry/missile` | 32/1 | 4/5/5/4/3 | 10 | 710/300 |
| `armenian dismounted aspet` | `infantry/spearmen` | 60/1 | 4/1/4/4/6 | 10 | 550/250 |
| `armenian heavy infantry` | `infantry/heavy` | 56/1 | 6/2/6/5/4 | 10 | 680/300 |
| `armenian dismounted javcav` | `infantry/missile` | 48/1 | 9/3/6/5/6 | 11 | 730/300 |
| `armenian dismounted nakharar` | `infantry/heavy` | 48/1 | 7/3/8/6/6 | 12 | 1060/450 |
| `armenian javcav` | `cavalry/missile` | 24/1 | 9/6/6/5/6 | 11 | 1030/400 |
| `armenian nakharar` | `cavalry/heavy` | 20/1 | 8/11/13/5/6 | 13 | 1310/650 |
| `armenian aspet` | `cavalry/heavy` | 32/1 | 4/12/5/5/6 | 5 | 500/120 |
| `jerusalem templar swordsmen` | `infantry/heavy` | 60/1 | 11/2/5/8/0 | 5 | 260/80 |
| `jerusalem templar crossbowmen` | `infantry/missile` | 48/1 | 8/3/5/5/0 | 12 | 630/250 |
| `jerusalem templar spearmen` | `infantry/spearmen` | 60/1 | 8/3/8/6/0 | 5 | 510/80 |
| `jerusalem Dismounted hospitaller Knights` | `infantry/heavy` | 48/1 | 13/3/12/8/0 | 9 | 380/200 |
| `jerusalem hospitaller Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 870/250 |
| `jerusalem teutonic knights` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 12 | 1170/450 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy md light spearmen` | `infantry/spearmen` | 60/1 | 1/1/2/1/4 | 5 | 180/80 |
| `levy md spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/1/3 | 6 | 310/120 |
| `levy md light archers` | `infantry/missile` | 48/1 | 3/1/2/1/0 | 4 | 220/120 |
| `levy md archers` | `infantry/missile` | 48/1 | 3/1/3/2/0 | 6 | 310/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `customlevy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `customlevy an archers` | `infantry/missile` | 48/1 | 3/1/3/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `koj sergeant crossbowmen` | `infantry/missile` | 56/1 | 6/1/3/3/0 | 7 | 330/140 |
| `koj knights secular` | `cavalry/heavy` | 20/1 | 5/13/6/5/6 | 10 | 1080/450 |
| `turkopole` | `cavalry/heavy` | 32/1 | 4/1/3/4/3 | 9 | 710/250 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turkopole mercs` | `cavalry/heavy` | 32/1 | 4/7/4/5/3 | 9 | 710/250 |
| `armenian medium horsearchers mercs` | `cavalry/missile` | 32/1 | 4/5/5/4/3 | 10 | 710/300 |
| `armenian medium archers mercs` | `infantry/missile` | 52/1 | 6/1/4/5/3 | 9 | 460/200 |
| `koj knights secular mercs` | `cavalry/heavy` | 20/1 | 4/12/6/6/6 | 12 | 1080/450 |

</details>

<details><summary><code>portugal</code>（43 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard kypchaks` | `cavalry/heavy` | 28/2 | 8/7/8/7/0 | 14 | 1560/200 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `turkoman northern light horse archer` | `cavalry/missile` | 36/1 | 3/3/1/4/2 | 8 | 390/150 |
| `turkoman northern light bowman` | `infantry/missile` | 48/1 | 5/1/1/4/2 | 8 | 280/120 |
| `turkoman northern light javelinman` | `infantry/missile` | 48/1 | 8/1/1/4/2 | 8 | 280/120 |
| `turkoman northern light javcav` | `cavalry/light` | 36/1 | 8/4/1/4/2 | 8 | 390/180 |
| `kypchak medium horse archer` | `cavalry/missile` | 32/1 | 5/4/3/5/0 | 9 | 550/180 |
| `kypchak medium bowman` | `infantry/missile` | 48/1 | 6/1/3/5/0 | 9 | 420/200 |
| `kypchak medium lancers` | `cavalry/light` | 32/1 | 6/8/3/5/2 | 9 | 750/250 |
| `kypchak dismounted medium lancers` | `infantry/spearmen` | 52/1 | 3/2/3/4/2 | 6 | 290/130 |
| `kypchak heavy bowman` | `infantry/missile` | 48/1 | 5/3/6/4/5 | 12 | 730/300 |
| `kypchak heavy horse archer` | `cavalry/missile` | 28/1 | 5/6/6/4/5 | 11 | 1080/400 |
| `kypchak heavy axemen` | `infantry/heavy` | 48/1 | 5/3/6/4/5 | 11 | 730/300 |
| `kypchak heavy lancers` | `cavalry/heavy` | 24/1 | 7/10/6/4/5 | 11 | 1130/450 |
| `kypchak elite horse archer` | `cavalry/heavy` | 28/1 | 7/7/8/6/0 | 12 | 1280/450 |
| `kypchak elite lancers` | `cavalry/heavy` | 20/1 | 8/11/8/7/4 | 12 | 1560/650 |
| `kypchak slavs swordsmen` | `infantry/heavy` | 52/1 | 6/2/3/4/5 | 9 | 420/200 |
| `kypchak slavs spearmen` | `infantry/spearmen` | 60/1 | 4/3/3/6/5 | 9 | 420/200 |
| `kypchak slavs cavalry` | `cavalry/heavy` | 32/1 | 6/5/3/5/5 | 9 | 750/250 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turkoman northern light horse archer mercs` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `kypchak slavs swordsmen mercs` | `infantry/heavy` | 52/1 | 6/2/3/4/5 | 9 | 420/200 |
| `turkoman northern light javcav mercs` | `cavalry/light` | 32/1 | 8/4/1/4/2 | 8 | 490/180 |

</details>

<details><summary><code>russia</code>（39 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard seljuks` | `cavalry/missile` | 8/2 | 5/7/14/7/5 | 14 | 1510/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `EE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `EE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `EE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `turkoman light bowman` | `infantry/missile` | 48/1 | 4/1/1/3/2 | 8 | 280/120 |
| `turkoman medium bowman` | `infantry/missile` | 48/1 | 5/1/4/3/2 | 9 | 460/200 |
| `turkoman heavy bowman` | `infantry/missile` | 48/1 | 6/1/5/4/5 | 12 | 680/300 |
| `turkoman light maceman` | `infantry/light` | 48/1 | 3/2/1/3/2 | 8 | 280/120 |
| `turkoman medium swordsmen` | `infantry/light` | 48/1 | 5/2/4/3/2 | 9 | 460/200 |
| `turkoman heavy macemen` | `infantry/light` | 48/1 | 6/2/5/4/5 | 12 | 680/300 |
| `turkoman light swordsmen cavalry` | `cavalry/light` | 32/1 | 5/4/1/5/2 | 8 | 490/180 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 36/1 | 3/3/1/3/2 | 7 | 390/150 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 20/1 | 4/1/1/3/2 | 7 | 630/190 |
| `turkoman medium archer cavalry regular bow` | `cavalry/missile` | 32/1 | 5/4/3/4/5 | 10 | 650/250 |
| `turkoman medium archer cavalry close bow` | `cavalry/missile` | 20/1 | 5/5/3/4/5 | 10 | 830/280 |
| `turkoman heavy archer cavalry regular bow` | `cavalry/missile` | 32/1 | 5/6/5/5/5 | 12 | 930/400 |
| `azer swordsmen` | `infantry/heavy` | 48/1 | 7/2/7/5/6 | 12 | 830/300 |
| `azer spearmen` | `infantry/spearmen` | 60/1 | 5/2/7/7/6 | 12 | 830/300 |
| `azer swordsmen cavalry` | `cavalry/heavy` | 20/1 | 10/9/14/5/6 | 14 | 1610/650 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 6/15/8/6/6 | 16 | 1660/680 |
| `ghulams heavy` | `cavalry/heavy` | 20/1 | 6/13/7/5/5 | 14 | 1460/650 |
| `ghulam medium ha` | `cavalry/missile` | 32/1 | 5/3/6/3/4 | 11 | 1030/400 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turkoman light archer cavalry regular bow mercs` | `cavalry/missile` | 32/1 | 3/3/1/3/2 | 7 | 460/150 |

</details>

<details><summary><code>saxons</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Saxon Bodyguard` | `infantry/heavy` | 24/1 | 17/6/5/4/0 | 9 | 480/200 |

</details>

<details><summary><code>scotland</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard makuria` | `cavalry/heavy` | 8/2 | 5/12/9/6/6 | 14 | 1460/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 470/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `custommakuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `custommakuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 6 | 160/80 |
| `makuria levy longbowmen` | `infantry/missile` | 60/1 | 5/1/1/2/0 | 6 | 280/120 |
| `makuria padded spearmen` | `infantry/spearmen` | 60/1 | 4/1/3/6/5 | 12 | 510/250 |
| `makuria padded lancers` | `cavalry/light` | 32/1 | 4/11/3/5/5 | 10 | 810/350 |
| `makuria padded archers` | `infantry/missile` | 56/1 | 7/1/3/4/5 | 10 | 420/200 |
| `makuria tribal warriors` | `infantry/missile` | 48/1 | 8/1/1/4/3 | 8 | 280/120 |
| `makuria tribal cavalry` | `cavalry/light` | 32/1 | 8/4/1/4/3 | 8 | 490/180 |
| `makuria tribal macemen` | `infantry/heavy` | 48/1 | 9/3/1/4/0 | 8 | 480/250 |
| `makuria light spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/4 | 8 | 400/200 |
| `makuria light cavalry` | `cavalry/light` | 32/1 | 4/4/2/3/4 | 9 | 600/250 |
| `makuria light javelinmen` | `infantry/missile` | 52/1 | 9/1/2/3/4 | 9 | 400/200 |
| `makuria knights lancers` | `cavalry/heavy` | 20/1 | 4/12/6/6/6 | 11 | 1360/650 |
| `makuria knights swordsmen` | `infantry/heavy` | 48/1 | 12/2/6/8/0 | 10 | 960/450 |
| `makuria beja cavalry` | `cavalry/heavy` | 32/1 | 7/11/4/5/4 | 10 | 960/450 |
| `makuria beja swordsmen` | `infantry/heavy` | 52/1 | 6/2/4/5/4 | 10 | 660/300 |
| `makuria tribal cavalry mercs` | `cavalry/light` | 32/1 | 8/4/1/4/3 | 8 | 490/180 |
| `makuria mercs` | `infantry/missile` | 48/1 | 8/1/2/3/4 | 9 | 400/200 |

</details>

<details><summary><code>sicily</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard rajputs` | `cavalry/heavy` | 14/1 | 7/1/7/6/0 | 28 | 1860/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/5 | 5 | 160/80 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 3/1/4/4/4 | 8 | 350/120 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/1/0 | 4 | 160/80 |
| `levy in archers` | `infantry/missile` | 56/1 | 6/1/4/1/0 | 8 | 240/80 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 8/1/0/1/3 | 6 | 160/80 |
| `levy in swordsmen` | `infantry/light` | 60/1 | 5/2/4/4/4 | 6 | 240/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `levy af archers` | `infantry/light` | 48/1 | 4/2/1/3/0 | 6 | 170/80 |
| `rajput elephant archers` | `cavalry/heavy` | 18/1 | 5/1/4/3/0 | 12 | 1080/380 |
| `rajput elephant javelins` | `cavalry/heavy` | 18/1 | 9/1/3/3/0 | 9 | 820/350 |
| `rajput elite elephant archers` | `cavalry/heavy` | 18/1 | 7/1/7/6/0 | 18 | 2060/760 |
| `rajput medium spearmen` | `infantry/spearmen` | 60/1 | 4/2/5/6/5 | 9 | 480/200 |
| `rajput medium axemen` | `infantry/heavy` | 48/1 | 13/3/5/4/0 | 10 | 680/230 |
| `rajput elite swordsmen` | `infantry/heavy` | 48/1 | 8/3/7/9/6 | 18 | 1060/450 |
| `rajput elite lancers` | `cavalry/heavy` | 20/1 | 7/12/9/8/5 | 18 | 1310/650 |
| `rajput javelinmen cavalry` | `cavalry/missile` | 32/1 | 8/3/1/3/3 | 8 | 510/150 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `rajput elephant javelins mercs` | `cavalry/heavy` | 18/1 | 9/1/2/3/0 | 9 | 720/200 |
| `levy in archers mercs` | `infantry/missile` | 56/1 | 6/1/4/1/0 | 7 | 240/80 |
| `rajput axemen cavalry mercs` | `cavalry/light` | 32/1 | 4/5/1/4/4 | 8 | 540/180 |

</details>

<details><summary><code>slave</code>（356 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ere` | `cavalry/heavy` | 6/2 | 8/10/16/6/7 | 16 | 820/250 |
| `bodyguard sindh` | `cavalry/heavy` | 8/2 | 7/10/9/6/2 | 14 | 1080/200 |
| `bodyguard oman` | `cavalry/heavy` | 8/2 | 5/13/5/6/6 | 14 | 1310/150 |
| `bodyguard turks` | `cavalry/heavy` | 6/2 | 8/10/16/6/6 | 14 | 1760/200 |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 8 | 570/150 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/180 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/180 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/3/0 | 3 | 430/120 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 160/80 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/2/4/0 | 10 | 490/250 |
| `Desert Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 160/80 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 7/1/0/1/3 | 3 | 160/80 |
| `Armenian Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 160/80 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 160/80 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 160/80 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 160/80 |
| `ME Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 160/80 |
| `Sudanese Tribesmen` | `infantry/light` | 48/1 | 11/2/0/7/3 | 5 | 160/80 |
| `Ghazis` | `infantry/light` | 48/1 | 10/3/0/1/6 | 9 | 380/200 |
| `Mutatawwi'a` | `infantry/light` | 48/1 | 13/6/0/1/0 | 9 | 380/200 |
| `Saracen Militia` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 260/80 |
| `Aztec Peasants` | `infantry/light` | 60/1 | 7/1/0/1/3 | 3 | 160/80 |
| `Aztec Spearmen` | `infantry/spearmen` | 60/1 | 7/2/0/3/3 | 5 | 160/80 |
| `Tlaxcalan Archers` | `infantry/missile` | 48/1 | 5/1/4/1/3 | 3 | 240/80 |
| `Native Mercenaries` | `infantry/light` | 60/1 | 9/2/0/3/3 | 5 | 160/80 |
| `Native Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 160/80 |
| `CE Wagon Fort` | `infantry/missile` | 48/1 | 16/3/4/8/0 | 9 | 420/160 |
| `Hussites` | `infantry/missile` | 48/1 | 15/3/5/9/0 | 11 | 500/180 |
| `Great Cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 160/80 |
| `Bulgarian Brigands Mercs` | `infantry/missile` | 48/1 | 7/1/4/5/3 | 3 | 240/80 |
| `Irish Kerns Mercs` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 160/80 |
| `Welsh Spearmen Mercs` | `infantry/spearmen` | 60/1 | 7/3/0/3/3 | 5 | 160/80 |
| `Flemish Pikemen Mercs` | `infantry/spearmen` | 60/1 | 9/3/5/3/0 | 5 | 260/80 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 350/120 |
| `Elephants Mercs` | `cavalry/heavy` | 18/1 | 16/3/16/7/0 | 9 | 830/250 |
| `Elephant Artillery Mercs` | `cavalry/heavy` | 12/1 | 28/3/16/7/0 | 9 | 930/250 |
| `Afghan Javelinmen Mercs` | `infantry/missile` | 48/1 | 10/3/0/8/6 | 9 | 380/200 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 13/3/0/5/3 | 5 | 160/80 |
| `Elephant Rocketeer` | `cavalry/heavy` | 12/1 | 63/3/16/7/0 | 9 | 1030/250 |
| `Mercenary Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `Mercenary Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Mercenary Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |
| `Mercenary Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 48/1 | 16/3/7/9/6 | 11 | 720/250 |
| `georgian light spearmen` | `infantry/spearmen` | 60/1 | 4/1/1/3/3 | 8 | 280/120 |
| `georgian heavy spearmen` | `infantry/spearmen` | 60/1 | 4/1/5/6/5 | 11 | 570/250 |
| `georgian medium spearmen` | `infantry/spearmen` | 60/1 | 3/1/3/5/5 | 8 | 420/200 |
| `georgian light archer` | `infantry/missile` | 52/1 | 4/2/3/4/0 | 8 | 310/120 |
| `georgian heavy archer` | `infantry/missile` | 48/1 | 5/3/5/5/2 | 9 | 460/200 |
| `georgian heavy lancers` | `cavalry/heavy` | 20/1 | 8/11/8/7/6 | 14 | 1460/650 |
| `georgian dismounted heavy lancers` | `infantry/heavy` | 48/1 | 9/2/8/7/6 | 14 | 1160/450 |
| `georgian heavy horse archers` | `cavalry/missile` | 32/1 | 6/6/7/6/3 | 14 | 1360/550 |
| `georgian dismounted heavy horse archers` | `infantry/missile` | 48/1 | 6/3/7/6/3 | 14 | 1060/450 |
| `georgian medium lancers` | `cavalry/heavy` | 20/1 | 6/8/3/4/5 | 10 | 810/350 |
| `georgian dismounted medium lancers` | `infantry/heavy` | 48/1 | 7/2/7/6/6 | 12 | 930/300 |
| `georgian medium swordsmen` | `infantry/heavy` | 48/1 | 8/2/6/6/5 | 12 | 730/300 |
| `georgian medium swordsmen cavalry` | `cavalry/heavy` | 20/1 | 7/10/7/6/5 | 12 | 1080/450 |
| `georgian aznaur` | `infantry/heavy` | 48/1 | 7/3/7/8/5 | 14 | 1060/450 |
| `georgian mandaturi` | `infantry/light` | 52/1 | 7/2/5/5/4 | 12 | 730/300 |
| `georgian light horse archers` | `cavalry/missile` | 32/1 | 3/1/3/4/0 | 8 | 540/150 |
| `armenia light jav cav` | `cavalry/light` | 32/1 | 8/1/1/3/2 | 8 | 490/180 |
| `armenia jav` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `armenian light spearmen` | `infantry/spearmen` | 60/1 | 3/1/4/4/5 | 8 | 350/120 |
| `armenian light axemen` | `infantry/light` | 48/1 | 9/2/3/2/0 | 6 | 310/120 |
| `armenian light archers` | `infantry/missile` | 56/1 | 4/1/2/4/2 | 6 | 290/120 |
| `armenian medium javinfantry` | `infantry/missile` | 48/1 | 9/1/5/4/4 | 9 | 530/250 |
| `armenian medium spearmen` | `infantry/spearmen` | 60/1 | 4/1/5/6/6 | 9 | 480/200 |
| `armenian medium infantry` | `infantry/heavy` | 48/1 | 3/2/5/4/5 | 9 | 480/200 |
| `armenian medium archers` | `infantry/missile` | 52/1 | 6/1/4/5/3 | 9 | 460/200 |
| `armenian dismounted aspet` | `infantry/spearmen` | 60/1 | 4/1/4/4/6 | 10 | 550/250 |
| `armenian heavy infantry` | `infantry/heavy` | 56/1 | 6/2/6/5/4 | 10 | 680/300 |
| `armenian dismounted javcav` | `infantry/missile` | 48/1 | 9/3/6/5/6 | 11 | 730/300 |
| `armenian dismounted nakharar` | `infantry/heavy` | 48/1 | 7/3/8/6/6 | 12 | 1060/450 |
| `armenian javcav` | `cavalry/missile` | 24/1 | 9/6/6/5/6 | 11 | 1030/400 |
| `armenian nakharar` | `cavalry/heavy` | 20/1 | 8/11/13/5/6 | 13 | 1310/650 |
| `armenian aspet` | `cavalry/heavy` | 32/1 | 4/12/5/5/6 | 5 | 500/120 |
| `jerusalem spearmen` | `infantry/spearmen` | 60/1 | 6/3/3/4/0 | 5 | 200/80 |
| `jerusalem sergeant spearmen` | `infantry/spearmen` | 60/1 | 7/3/4/6/0 | 5 | 240/80 |
| `jerusalem armoured spearmen` | `infantry/spearmen` | 60/1 | 8/3/8/6/0 | 5 | 510/80 |
| `jerusalem dismounted lancers` | `infantry/spearmen` | 48/1 | 9/4/10/7/0 | 9 | 380/200 |
| `jerusalem lancers` | `cavalry/heavy` | 32/1 | 9/4/10/7/0 | 5 | 750/120 |
| `jerusalem men at arms` | `infantry/heavy` | 48/1 | 12/6/5/4/0 | 9 | 480/200 |
| `jerusalem crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 300/120 |
| `jerusalem longbowmen` | `infantry/missile` | 48/1 | 8/2/0/2/3 | 5 | 160/80 |
| `jerusalem templar swordsmen` | `infantry/heavy` | 60/1 | 11/2/5/8/0 | 5 | 260/80 |
| `jerusalem templar crossbowmen` | `infantry/missile` | 48/1 | 8/3/5/5/0 | 12 | 630/250 |
| `jerusalem templar spearmen` | `infantry/spearmen` | 60/1 | 8/3/8/6/0 | 5 | 510/80 |
| `jerusalem Dismounted hospitaller Knights` | `infantry/heavy` | 48/1 | 13/3/12/8/0 | 9 | 380/200 |
| `jerusalem hospitaller Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 870/250 |
| `jerusalem cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 12 | 750/85 |
| `jerusalem teutonic knights` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 12 | 1170/450 |
| `jerusalem turkopoles` | `cavalry/missile` | 32/1 | 6/1/4/3/3 | 3 | 430/120 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy md light spearmen` | `infantry/spearmen` | 60/1 | 1/1/2/1/4 | 5 | 180/80 |
| `levy md spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/1/3 | 6 | 310/120 |
| `levy md light archers` | `infantry/missile` | 48/1 | 3/1/2/1/0 | 4 | 220/120 |
| `levy md archers` | `infantry/missile` | 48/1 | 3/1/3/2/0 | 6 | 310/120 |
| `levy md crossbowmen` | `infantry/missile` | 48/1 | 6/1/4/3/0 | 5 | 450/120 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/5 | 5 | 160/80 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 3/1/4/4/4 | 8 | 350/120 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/1/0 | 4 | 160/80 |
| `levy in archers` | `infantry/missile` | 56/1 | 6/1/4/1/0 | 8 | 240/80 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 8/1/0/1/3 | 6 | 160/80 |
| `levy in axemen` | `infantry/light` | 60/1 | 2/3/0/3/4 | 6 | 160/80 |
| `levy in swordsmen` | `infantry/light` | 60/1 | 5/2/4/4/4 | 6 | 240/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `levy af axemen` | `infantry/light` | 48/1 | 9/3/1/3/0 | 6 | 170/80 |
| `levy af archers` | `infantry/light` | 48/1 | 4/2/1/3/0 | 6 | 170/80 |
| `levy af pashtun` | `infantry/light` | 60/1 | 5/2/2/3/4 | 7 | 290/120 |
| `abbasid tribal warrior` | `infantry/light` | 56/1 | 5/2/2/4/4 | 8 | 290/120 |
| `abbasid mounted tribal warrior` | `cavalry/light` | 32/1 | 6/5/2/4/4 | 8 | 550/180 |
| `abbasid bedouin warrior` | `infantry/spearmen` | 60/1 | 4/2/2/4/2 | 9 | 350/150 |
| `abbasid mounted bedouin warrior` | `cavalry/light` | 32/1 | 4/10/2/3/2 | 9 | 600/250 |
| `abbasid kurdish javelinmen` | `infantry/missile` | 48/1 | 8/1/2/2/3 | 8 | 290/120 |
| `abbasid faris axemen` | `infantry/heavy` | 48/1 | 5/2/5/4/5 | 10 | 620/250 |
| `abbasid faris archer` | `infantry/missile` | 48/1 | 6/2/4/5/5 | 10 | 550/250 |
| `abbasid mounted faris archer` | `cavalry/missile` | 20/1 | 5/5/4/5/5 | 10 | 800/300 |
| `abbasid abna spearmen` | `infantry/spearmen` | 60/1 | 5/2/7/7/5 | 12 | 830/300 |
| `abbasid abna infantry` | `infantry/missile` | 48/1 | 9/1/7/4/5 | 12 | 830/300 |
| `abbasid faris lancers` | `cavalry/heavy` | 20/1 | 5/13/6/4/4 | 12 | 1080/450 |
| `abbasid bedouin archers` | `infantry/missile` | 52/1 | 3/1/2/4/1 | 8 | 290/120 |
| `abbasid nubian spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/3/4 | 7 | 250/160 |
| `abbasid nubian archers` | `infantry/missile` | 56/1 | 4/2/2/3/3 | 9 | 400/200 |
| `abbasid dismounted caliphs guard` | `infantry/heavy` | 48/1 | 7/3/8/7/5 | 14 | 1160/450 |
| `abbasid caliphs guard` | `cavalry/heavy` | 20/1 | 7/9/16/7/5 | 14 | 1690/650 |
| `rajput elephant archers` | `cavalry/heavy` | 18/1 | 5/1/4/3/0 | 12 | 1080/380 |
| `rajput elephant javelins` | `cavalry/heavy` | 18/1 | 9/1/3/3/0 | 9 | 820/350 |
| `rajput elite elephant archers` | `cavalry/heavy` | 18/1 | 7/1/7/6/0 | 18 | 2060/760 |
| `rajput dismounted noble swordsmen` | `infantry/heavy` | 48/1 | 7/2/7/6/5 | 12 | 730/300 |
| `rajput noble cavalry` | `cavalry/heavy` | 20/1 | 7/10/7/6/2 | 12 | 1080/450 |
| `rajput noble archer` | `infantry/missile` | 48/1 | 6/2/7/4/2 | 12 | 730/300 |
| `rajput noble cavalry archer` | `cavalry/missile` | 24/1 | 4/6/7/4/2 | 12 | 1030/400 |
| `rajput medium spearmen` | `infantry/spearmen` | 60/1 | 4/2/5/6/5 | 9 | 480/200 |
| `rajput medium axemen` | `infantry/heavy` | 48/1 | 13/3/5/4/0 | 10 | 680/230 |
| `rajput elite swordsmen` | `infantry/heavy` | 48/1 | 8/3/7/9/6 | 18 | 1060/450 |
| `rajput elite lancers` | `cavalry/heavy` | 20/1 | 7/12/9/8/5 | 18 | 1310/650 |
| `rajput axemen cavalry` | `cavalry/light` | 32/1 | 4/5/1/4/4 | 8 | 540/180 |
| `rajput javelinmen cavalry` | `cavalry/missile` | 32/1 | 8/3/1/3/3 | 8 | 510/150 |
| `turkoman light bowman` | `infantry/missile` | 48/1 | 4/1/1/3/2 | 8 | 280/120 |
| `turkoman medium bowman` | `infantry/missile` | 48/1 | 5/1/4/3/2 | 9 | 460/200 |
| `turkoman medium crossbowman` | `infantry/missile` | 48/1 | 6/1/4/3/2 | 9 | 420/160 |
| `turkoman heavy bowman` | `infantry/missile` | 48/1 | 6/1/5/4/5 | 12 | 680/300 |
| `turkoman light maceman` | `infantry/light` | 48/1 | 3/2/1/3/2 | 8 | 280/120 |
| `turkoman medium swordsmen` | `infantry/light` | 48/1 | 5/2/4/3/2 | 9 | 460/200 |
| `turkoman heavy macemen` | `infantry/light` | 48/1 | 6/2/5/4/5 | 12 | 680/300 |
| `turkoman light swordsmen cavalry` | `cavalry/light` | 32/1 | 5/4/1/5/2 | 8 | 490/180 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 36/1 | 3/3/1/3/2 | 7 | 390/150 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 20/1 | 4/1/1/3/2 | 7 | 630/190 |
| `turkoman medium archer cavalry regular bow` | `cavalry/missile` | 32/1 | 5/4/3/4/5 | 10 | 650/250 |
| `turkoman medium archer cavalry close bow` | `cavalry/missile` | 20/1 | 5/5/3/4/5 | 10 | 830/280 |
| `turkoman heavy archer cavalry regular bow` | `cavalry/missile` | 32/1 | 5/6/5/5/5 | 12 | 930/400 |
| `azer swordsmen` | `infantry/heavy` | 48/1 | 7/2/7/5/6 | 12 | 830/300 |
| `azer spearmen` | `infantry/spearmen` | 60/1 | 5/2/7/7/6 | 12 | 830/300 |
| `azer swordsmen cavalry` | `cavalry/heavy` | 20/1 | 10/9/14/5/6 | 14 | 1610/650 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 8 | 290/120 |
| `daylami infantry` | `infantry/heavy` | 48/1 | 10/1/5/6/5 | 12 | 570/250 |
| `daylami heavy` | `infantry/heavy` | 48/1 | 11/1/7/7/5 | 14 | 830/300 |
| `daylami spearmen` | `infantry/spearmen` | 56/1 | 5/2/7/7/6 | 11 | 830/300 |
| `daylami assault` | `infantry/heavy` | 48/1 | 13/3/7/7/1 | 10 | 830/300 |
| `persian spearmen` | `infantry/spearmen` | 60/1 | 4/1/4/5/6 | 9 | 460/200 |
| `persian swordsmen` | `infantry/heavy` | 48/1 | 7/2/7/6/3 | 12 | 830/300 |
| `persian archer` | `infantry/missile` | 56/1 | 6/2/4/3/0 | 8 | 460/200 |
| `khwarezm heavy cavalry` | `cavalry/heavy` | 20/1 | 7/1/16/6/0 | 14 | 2160/650 |
| `khwarezm fullcat lancer` | `cavalry/heavy` | 20/1 | 8/11/16/6/6 | 14 | 2160/650 |
| `khwarezm heavy lancers` | `cavalry/heavy` | 24/1 | 7/10/14/6/6 | 12 | 1680/450 |
| `kara archers` | `infantry/missile` | 48/1 | 4/1/2/3/0 | 9 | 400/200 |
| `persian lancers` | `cavalry/heavy` | 32/1 | 7/8/6/5/6 | 10 | 920/350 |
| `ghazni spearmen` | `infantry/spearmen` | 60/1 | 6/2/4/5/5 | 9 | 550/250 |
| `ghazni archers` | `infantry/missile` | 52/1 | 5/2/4/4/5 | 9 | 530/220 |
| `ghazni cavalry` | `cavalry/heavy` | 32/1 | 4/5/5/4/4 | 7 | 580/250 |
| `punjab javelinmen` | `infantry/missile` | 48/1 | 9/1/1/3/2 | 8 | 280/120 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 7 | 290/120 |
| `punjab javelin cavalry` | `cavalry/light` | 32/1 | 9/1/1/3/2 | 8 | 490/180 |
| `ghazi ghorid` | `infantry/light` | 56/1 | 3/3/0/1/3 | 14 | 100/100 |
| `ghazi medium` | `infantry/heavy` | 48/1 | 8/3/4/5/5 | 14 | 700/320 |
| `ghazi heavy` | `infantry/heavy` | 48/1 | 12/4/7/5/0 | 14 | 350/100 |
| `levy af lashkar` | `infantry/heavy` | 56/1 | 7/2/4/4/4 | 9 | 460/200 |
| `levy af lashkar ambusher` | `infantry/heavy` | 24/1 | 8/2/4/4/5 | 9 | 460/200 |
| `levy af noble javelinman` | `infantry/missile` | 48/1 | 9/1/6/4/5 | 13 | 730/300 |
| `levy af noble javcav` | `cavalry/light` | 32/1 | 9/6/6/4/5 | 12 | 1080/450 |
| `turkoman eastern light horse archer` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `turkoman eastern light bowman` | `infantry/missile` | 48/1 | 5/1/1/4/2 | 8 | 280/120 |
| `levy af pashtun cavalry` | `cavalry/heavy` | 32/1 | 6/5/2/5/0 | 9 | 600/250 |
| `turkoman eastern light javelinman` | `infantry/missile` | 60/1 | 8/1/1/3/2 | 8 | 280/120 |
| `turkoman eastern light javcav` | `cavalry/light` | 36/1 | 8/4/1/3/2 | 8 | 490/180 |
| `turkoman eastern medium horse archer` | `cavalry/missile` | 32/1 | 4/5/5/4/0 | 9 | 660/180 |
| `turkoman eastern medium bowman` | `infantry/missile` | 48/1 | 5/1/5/5/0 | 9 | 480/200 |
| `turkoman northern light horse archer` | `cavalry/missile` | 36/1 | 3/3/1/4/2 | 8 | 390/150 |
| `turkoman northern light bowman` | `infantry/missile` | 48/1 | 5/1/1/4/2 | 8 | 280/120 |
| `turkoman northern light javelinman` | `infantry/missile` | 48/1 | 8/1/1/4/2 | 8 | 280/120 |
| `turkoman northern light javcav` | `cavalry/light` | 36/1 | 8/4/1/4/2 | 8 | 390/180 |
| `kypchak medium horse archer` | `cavalry/missile` | 32/1 | 5/4/3/5/0 | 9 | 550/180 |
| `kypchak medium bowman` | `infantry/missile` | 48/1 | 6/1/3/5/0 | 9 | 420/200 |
| `kypchak medium lancers` | `cavalry/light` | 32/1 | 6/8/3/5/2 | 9 | 750/250 |
| `kypchak dismounted medium lancers` | `infantry/spearmen` | 52/1 | 3/2/3/4/2 | 6 | 290/130 |
| `kypchak heavy bowman` | `infantry/missile` | 48/1 | 5/3/6/4/5 | 12 | 730/300 |
| `kypchak heavy horse archer` | `cavalry/missile` | 28/1 | 5/6/6/4/5 | 11 | 1080/400 |
| `kypchak heavy axemen` | `infantry/heavy` | 48/1 | 5/3/6/4/5 | 11 | 730/300 |
| `kypchak heavy lancers` | `cavalry/heavy` | 24/1 | 7/10/6/4/5 | 11 | 1130/450 |
| `kypchak elite horse archer` | `cavalry/heavy` | 28/1 | 7/7/8/6/0 | 12 | 1280/450 |
| `kypchak elite lancers` | `cavalry/heavy` | 20/1 | 8/11/8/7/4 | 12 | 1560/650 |
| `kypchak slavs swordsmen` | `infantry/heavy` | 52/1 | 6/2/3/4/5 | 9 | 420/200 |
| `kypchak slavs spearmen` | `infantry/spearmen` | 60/1 | 4/3/3/6/5 | 9 | 420/200 |
| `kypchak slavs cavalry` | `cavalry/heavy` | 32/1 | 6/5/3/5/5 | 9 | 750/250 |
| `koj sergeant spearmen` | `infantry/spearmen` | 60/1 | 4/1/3/5/5 | 8 | 310/120 |
| `koj mounted sergeants` | `cavalry/light` | 32/1 | 6/8/3/4/5 | 8 | 570/210 |
| `koj sergeant crossbowmen` | `infantry/missile` | 56/1 | 6/1/3/3/0 | 7 | 330/140 |
| `koj sergeant men at arms` | `infantry/light` | 48/1 | 5/2/3/5/4 | 9 | 420/200 |
| `koj sergeant voulgiers` | `infantry/light` | 48/1 | 9/2/3/3/0 | 6 | 420/200 |
| `koj armoured sergeants spearmen` | `infantry/spearmen` | 60/1 | 5/2/5/7/6 | 11 | 680/300 |
| `koj mounted armoured sergeants` | `cavalry/heavy` | 24/1 | 6/8/5/5/6 | 9 | 1030/450 |
| `koj armoured sergeants crossbowmen` | `infantry/missile` | 48/1 | 7/1/5/5/4 | 12 | 630/250 |
| `koj armoured men at arms` | `infantry/heavy` | 48/1 | 5/3/5/5/5 | 12 | 680/300 |
| `koj knights secular` | `cavalry/heavy` | 20/1 | 5/13/6/5/6 | 10 | 1080/450 |
| `koj knights dismounted secular` | `infantry/heavy` | 48/1 | 8/4/6/6/6 | 10 | 730/300 |
| `koj knights surcoat` | `cavalry/heavy` | 20/1 | 4/12/7/8/4 | 11 | 1460/650 |
| `koj knights dismounted surcoat` | `infantry/heavy` | 48/1 | 6/3/7/6/4 | 11 | 1060/450 |
| `koj knights jerusalem` | `cavalry/heavy` | 20/1 | 5/14/11/6/6 | 12 | 1660/650 |
| `koj knights dismounted jerusalem` | `infantry/heavy` | 52/1 | 6/1/7/6/6 | 12 | 1060/450 |
| `koj knights hospitaller` | `cavalry/heavy` | 20/1 | 5/13/6/7/7 | 14 | 1360/650 |
| `koj knights templar` | `cavalry/heavy` | 20/1 | 7/16/6/5/4 | 16 | 1360/650 |
| `koj knights dismounted templar` | `infantry/heavy` | 48/1 | 12/3/6/5/2 | 14 | 960/450 |
| `ayyubid askari cavalry` | `cavalry/heavy` | 32/1 | 7/9/5/6/6 | 10 | 870/350 |
| `ayyubid askari infantry` | `infantry/heavy` | 48/1 | 6/2/5/6/6 | 10 | 570/250 |
| `ayyubid tawashi cavalry` | `cavalry/heavy` | 20/1 | 7/10/10/5/6 | 11 | 1280/450 |
| `ayyubid tawashi infantry` | `infantry/heavy` | 48/1 | 6/3/7/6/5 | 12 | 830/300 |
| `ayyubid tawashi cavalry archer` | `cavalry/heavy` | 20/1 | 6/6/9/6/4 | 12 | 1230/450 |
| `ayyubid askari axemen` | `infantry/heavy` | 48/1 | 11/3/5/4/2 | 10 | 570/250 |
| `ayyubid ajnad spearmen` | `infantry/spearmen` | 60/1 | 3/1/3/3/5 | 6 | 310/120 |
| `ayyubid ajnad crossbowmen` | `infantry/missile` | 48/1 | 6/1/3/4/0 | 7 | 330/140 |
| `ayyubid ajnad macemen` | `infantry/light` | 60/1 | 3/2/3/3/3 | 6 | 230/120 |
| `ayyubid ajnad cavalry` | `cavalry/light` | 32/1 | 6/6/3/4/5 | 8 | 570/180 |
| `ayyubid mamluk cavalry` | `cavalry/heavy` | 20/1 | 6/14/10/6/6 | 14 | 1560/650 |
| `ayyubid mamluk archer` | `infantry/missile` | 48/1 | 7/1/8/6/6 | 12 | 730/200 |
| `ayyubid mamluk axemen` | `infantry/heavy` | 48/1 | 15/3/8/6/2 | 13 | 1160/450 |
| `ayyubid qara cavalry archer` | `cavalry/missile` | 36/1 | 4/5/4/5/0 | 8 | 800/300 |
| `ayyubid qara archer` | `infantry/missile` | 48/1 | 5/1/4/5/0 | 8 | 550/250 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 6/15/8/6/6 | 16 | 1660/680 |
| `ghulams elite ha` | `cavalry/heavy` | 20/1 | 7/8/8/6/6 | 14 | 1560/650 |
| `ghulams heavy` | `cavalry/heavy` | 20/1 | 6/13/7/5/5 | 14 | 1460/650 |
| `ghulam spearmen` | `infantry/spearmen` | 60/1 | 4/2/5/7/5 | 12 | 680/300 |
| `ghulam mounted spearmen` | `cavalry/heavy` | 20/1 | 6/9/5/5/5 | 12 | 1030/450 |
| `ghulam jihad dismounted` | `infantry/heavy` | 48/1 | 9/3/7/6/6 | 14 | 1160/450 |
| `ghulam jihad mounted` | `cavalry/heavy` | 20/1 | 6/13/7/6/6 | 14 | 1460/650 |
| `ghulam medium cavalry` | `cavalry/heavy` | 32/1 | 5/11/6/5/4 | 11 | 1360/650 |
| `ghulam medium ha` | `cavalry/missile` | 32/1 | 5/3/6/3/4 | 11 | 1030/400 |
| `ghulam heavy archer` | `infantry/missile` | 48/1 | 6/2/6/5/5 | 12 | 680/250 |
| `ghulam mounted heavy archer` | `cavalry/heavy` | 32/1 | 5/6/6/5/5 | 10 | 920/350 |
| `ghulam junior cavalry` | `cavalry/heavy` | 32/1 | 6/8/4/4/4 | 9 | 730/250 |
| `ghulam junior ha` | `cavalry/missile` | 32/1 | 4/5/4/4/4 | 9 | 660/180 |
| `turkopole` | `cavalry/heavy` | 32/1 | 4/1/3/4/3 | 9 | 710/250 |
| `turkopole archer` | `infantry/missile` | 48/1 | 5/1/4/5/3 | 9 | 460/200 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `custommakuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 6 | 160/80 |
| `makuria levy longbowmen` | `infantry/missile` | 60/1 | 5/1/1/2/0 | 6 | 280/120 |
| `makuria padded spearmen` | `infantry/spearmen` | 60/1 | 4/1/3/6/5 | 12 | 510/250 |
| `makuria padded lancers` | `cavalry/light` | 32/1 | 4/11/3/5/5 | 10 | 810/350 |
| `makuria padded archers` | `infantry/missile` | 56/1 | 7/1/3/4/5 | 10 | 420/200 |
| `makuria tribal warriors` | `infantry/missile` | 48/1 | 8/1/1/4/3 | 8 | 280/120 |
| `makuria tribal cavalry` | `cavalry/light` | 32/1 | 8/4/1/4/3 | 8 | 490/180 |
| `makuria tribal macemen` | `infantry/heavy` | 48/1 | 9/3/1/4/0 | 8 | 480/250 |
| `makuria light spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/4 | 8 | 400/200 |
| `makuria light cavalry` | `cavalry/light` | 32/1 | 4/4/2/3/4 | 9 | 600/250 |
| `makuria light javelinmen` | `infantry/missile` | 52/1 | 9/1/2/3/4 | 9 | 400/200 |
| `makuria knights swordsmen` | `infantry/heavy` | 48/1 | 12/2/6/8/0 | 10 | 960/450 |
| `makuria beja cavalry` | `cavalry/heavy` | 32/1 | 7/11/4/5/4 | 10 | 960/450 |
| `makuria beja swordsmen` | `infantry/heavy` | 52/1 | 6/2/4/5/4 | 10 | 660/300 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turks ghazis` | `infantry/light` | 52/1 | 2/3/1/2/3 | 12 | 280/120 |
| `turks azabs` | `infantry/missile` | 60/1 | 8/1/1/3/3 | 6 | 280/120 |
| `turks medium javelinmen` | `infantry/missile` | 48/1 | 9/1/3/4/4 | 9 | 420/200 |
| `turks medium javcav` | `cavalry/light` | 32/1 | 8/5/3/4/4 | 9 | 670/250 |
| `turks janissary infantry` | `infantry/heavy` | 48/1 | 8/2/4/5/5 | 12 | 660/300 |
| `turks janissary archers` | `infantry/missile` | 48/1 | 5/1/4/5/0 | 12 | 660/300 |
| `turks timariot lancers` | `cavalry/light` | 32/1 | 3/11/3/6/4 | 9 | 810/350 |
| `turks sipahi lancers` | `cavalry/heavy` | 20/1 | 5/12/7/6/5 | 11 | 1460/650 |
| `turks sipahi horse archers` | `cavalry/missile` | 20/1 | 6/6/7/6/0 | 12 | 1130/400 |
| `turks sipahi infantry` | `infantry/heavy` | 48/1 | 6/3/7/6/5 | 14 | 1060/450 |
| `turks janissary heavy` | `infantry/heavy` | 48/1 | 9/3/6/5/3 | 14 | 1060/450 |
| `turks timariot axemen` | `infantry/heavy` | 48/1 | 11/3/4/4/0 | 9 | 570/250 |
| `oman light spearmen` | `infantry/spearmen` | 60/1 | 3/1/3/3/4 | 8 | 310/120 |
| `oman light archers` | `infantry/missile` | 52/1 | 4/1/3/2/0 | 8 | 310/120 |
| `oman javcav` | `cavalry/missile` | 20/1 | 9/5/3/4/4 | 10 | 760/300 |
| `oman dismounted javcav` | `infantry/missile` | 48/1 | 9/3/3/4/4 | 10 | 510/250 |
| `oman swordsmen` | `infantry/light` | 60/1 | 6/2/2/5/3 | 9 | 400/200 |
| `oman medium swordsmen` | `infantry/heavy` | 56/1 | 7/2/4/5/5 | 10 | 550/250 |
| `oman medium cavalry` | `cavalry/missile` | 32/1 | 5/2/4/4/0 | 10 | 750/300 |
| `oman medium archers` | `infantry/missile` | 48/1 | 5/2/3/5/4 | 12 | 620/300 |
| `oman light lancers` | `cavalry/light` | 32/1 | 3/10/2/5/4 | 8 | 570/190 |
| `oman medium lancers` | `cavalry/heavy` | 32/1 | 5/12/5/6/6 | 12 | 1030/450 |
| `oman medium spearmen` | `infantry/spearmen` | 48/1 | 6/1/5/8/6 | 12 | 680/300 |
| `oman heavy swordsmen` | `infantry/heavy` | 48/1 | 8/3/6/6/5 | 12 | 730/300 |
| `oman aceh spearmen` | `infantry/spearmen` | 60/1 | 5/2/1/4/3 | 8 | 340/150 |
| `sindh light maceman` | `infantry/light` | 52/1 | 4/2/3/4/3 | 10 | 280/120 |
| `sindh light spearman` | `infantry/spearmen` | 60/1 | 4/1/3/6/4 | 10 | 400/200 |
| `sindh light cavalry` | `cavalry/light` | 32/1 | 6/7/3/4/3 | 10 | 550/180 |
| `sindh medium infantry` | `infantry/missile` | 52/1 | 9/3/5/5/4 | 12 | 730/300 |
| `sindh medium cavalry` | `cavalry/heavy` | 32/1 | 9/6/5/5/4 | 12 | 880/400 |
| `ere light spearmen` | `infantry/light` | 60/1 | 2/1/2/4/2 | 7 | 290/120 |
| `ere pikemen` | `infantry/spearmen` | 60/1 | 1/0/2/0/0 | 2 | 290/120 |
| `ere medium spearmen` | `infantry/heavy` | 60/1 | 3/1/4/5/6 | 9 | 420/200 |
| `ere medium swordsmen` | `infantry/heavy` | 48/1 | 6/2/4/5/5 | 10 | 730/300 |
| `ere heavy swordsmen` | `infantry/heavy` | 48/1 | 8/3/7/6/6 | 11 | 1060/450 |
| `ere elite spearmen` | `infantry/heavy` | 48/1 | 7/2/8/7/6 | 14 | 1160/450 |
| `ere elite varangian axemen` | `infantry/heavy` | 48/1 | 16/4/7/9/2 | 13 | 1030/460 |
| `ere jav cav` | `cavalry/light` | 32/1 | 8/4/1/3/2 | 8 | 490/180 |
| `ere light lancer` | `cavalry/heavy` | 32/1 | 6/7/3/5/3 | 9 | 610/200 |
| `ere medium lancer` | `cavalry/heavy` | 24/1 | 6/9/6/4/5 | 11 | 910/350 |
| `ere kavalaroi` | `cavalry/heavy` | 20/1 | 5/13/9/6/6 | 12 | 1660/650 |
| `ere kataphractoi` | `cavalry/heavy` | 20/1 | 10/12/16/10/2 | 14 | 2160/650 |
| `ere proniarioi` | `cavalry/heavy` | 20/1 | 5/14/14/5/6 | 12 | 1680/450 |
| `ere archer` | `infantry/missile` | 60/1 | 3/1/3/2/0 | 4 | 200/80 |
| `ere jav` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `ere heavy jav` | `infantry/spearmen` | 48/1 | 9/2/4/4/5 | 10 | 570/250 |
| `levy in axemen mercs` | `infantry/light` | 60/1 | 2/2/0/3/4 | 6 | 160/80 |
| `bado camels` | `cavalry/missile` | 32/1 | 5/4/4/4/0 | 10 | 750/300 |
| `oman swordsmen mercs` | `infantry/light` | 60/1 | 6/2/2/5/3 | 9 | 400/200 |
| `ere varangians` | `infantry/heavy` | 48/1 | 14/4/7/7/2 | 11 | 830/300 |
| `daylami tribesmen` | `infantry/missile` | 52/1 | 9/1/3/4/5 | 10 | 420/200 |
| `turkoman light archer cavalry regular bow mercs` | `cavalry/missile` | 32/1 | 3/3/1/3/2 | 7 | 460/150 |
| `turkoman northern light horse archer mercs` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `turkoman eastern light horse archer mercs` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `levy af javelinmen mercs` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `turkopole mercs` | `cavalry/heavy` | 32/1 | 4/7/4/5/3 | 9 | 710/250 |
| `kypchak slavs swordsmen mercs` | `infantry/heavy` | 52/1 | 6/2/3/4/5 | 9 | 420/200 |
| `abbasid kurdish javelinmen mercs` | `infantry/missile` | 48/1 | 8/1/2/2/3 | 8 | 290/120 |
| `rajput elephant javelins mercs` | `cavalry/heavy` | 18/1 | 9/1/2/3/0 | 9 | 720/200 |
| `georgian mandaturi mercs` | `infantry/light` | 48/1 | 7/2/6/6/4 | 12 | 730/300 |
| `armenian medium archers mercs` | `infantry/missile` | 52/1 | 6/1/4/5/3 | 9 | 460/200 |
| `punjab javelin cavalry mercs` | `cavalry/light` | 32/1 | 9/1/1/3/2 | 8 | 490/180 |
| `levy in archers mercs` | `infantry/missile` | 56/1 | 6/1/4/1/0 | 7 | 240/80 |
| `rajput axemen cavalry mercs` | `cavalry/light` | 32/1 | 4/5/1/4/4 | 8 | 540/180 |
| `levy af pashtun cavalry mercs` | `cavalry/heavy` | 32/1 | 6/5/2/5/0 | 9 | 600/250 |
| `abbasid mounted tribal warrior mercs` | `cavalry/light` | 32/1 | 6/5/2/4/4 | 8 | 550/180 |
| `levy me axemen` | `infantry/light` | 48/1 | 2/3/1/1/3 | 8 | 280/120 |
| `ghazi light` | `infantry/light` | 48/1 | 2/3/0/1/3 | 14 | 100/100 |
| `turkoman northern light javcav mercs` | `cavalry/light` | 32/1 | 8/4/1/4/2 | 8 | 490/180 |
| `daylami tribal spearmen mercs` | `infantry/spearmen` | 60/1 | 3/1/2/3/2 | 8 | 290/120 |
| `levy md axemen` | `infantry/heavy` | 48/1 | 3/2/4/2/4 | 6 | 580/180 |
| `koj knights secular mercs` | `cavalry/heavy` | 20/1 | 4/12/6/6/6 | 12 | 1080/450 |
| `generic me swordsmen mercs` | `infantry/heavy` | 48/1 | 7/3/8/6/4 | 12 | 930/300 |
| `punjabi spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 8 | 290/120 |
| `mounted kara archers` | `cavalry/missile` | 32/1 | 4/4/2/3/0 | 9 | 530/180 |
| `generic me swordsmen` | `infantry/heavy` | 48/1 | 7/3/8/6/4 | 12 | 930/300 |

</details>

<details><summary><code>spain</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard khwarezm` | `cavalry/heavy` | 12/2 | 7/12/16/6/0 | 14 | 2160/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/5 | 5 | 160/80 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/1/0 | 4 | 160/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `levy af archers` | `infantry/light` | 48/1 | 4/2/1/3/0 | 6 | 170/80 |
| `turkoman light bowman` | `infantry/missile` | 48/1 | 4/1/1/3/2 | 8 | 280/120 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 36/1 | 3/3/1/3/2 | 7 | 390/150 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 20/1 | 4/1/1/3/2 | 7 | 630/190 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 8 | 290/120 |
| `daylami infantry` | `infantry/heavy` | 48/1 | 10/1/5/6/5 | 12 | 570/250 |
| `daylami heavy` | `infantry/heavy` | 48/1 | 11/1/7/7/5 | 14 | 830/300 |
| `daylami assault` | `infantry/heavy` | 48/1 | 13/3/7/7/1 | 10 | 830/300 |
| `persian spearmen` | `infantry/spearmen` | 60/1 | 4/1/4/5/6 | 9 | 460/200 |
| `persian swordsmen` | `infantry/heavy` | 48/1 | 7/2/7/6/3 | 12 | 830/300 |
| `persian archer` | `infantry/missile` | 56/1 | 6/2/4/3/0 | 8 | 460/200 |
| `khwarezm heavy cavalry` | `cavalry/heavy` | 20/1 | 7/1/16/6/0 | 14 | 2160/650 |
| `khwarezm fullcat lancer` | `cavalry/heavy` | 20/1 | 8/11/16/6/6 | 14 | 2160/650 |
| `khwarezm heavy lancers` | `cavalry/heavy` | 24/1 | 7/10/14/6/6 | 12 | 1680/450 |
| `persian lancers` | `cavalry/heavy` | 32/1 | 7/8/6/5/6 | 10 | 920/350 |
| `turkoman eastern medium horse archer` | `cavalry/missile` | 32/1 | 4/5/5/4/0 | 9 | 660/180 |
| `turkoman eastern medium bowman` | `infantry/missile` | 48/1 | 5/1/5/5/0 | 9 | 480/200 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turkoman light archer cavalry regular bow mercs` | `cavalry/missile` | 32/1 | 3/3/1/3/2 | 7 | 460/150 |
| `levy af javelinmen mercs` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `daylami tribal spearmen mercs` | `infantry/spearmen` | 60/1 | 3/1/2/3/2 | 8 | 290/120 |
| `mounted kara archers` | `cavalry/missile` | 32/1 | 4/4/2/3/0 | 9 | 530/180 |

</details>

<details><summary><code>timurids</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 160/80 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/2/4/0 | 10 | 490/250 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 480/200 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 160/80 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 160/80 |
| `Afghan Javelinmen` | `infantry/missile` | 48/1 | 10/3/0/8/6 | 9 | 380/200 |
| `ME Halberd Militia` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 260/80 |
| `Mongol Heavy Archers` | `cavalry/missile` | 32/1 | 8/3/5/7/3 | 9 | 740/180 |
| `Mongol Heavy Lancers` | `cavalry/heavy` | 32/1 | 6/12/12/6/3 | 12 | 1180/350 |
| `Khan's Guard` | `cavalry/heavy` | 20/1 | 6/14/16/8/3 | 14 | 1250/350 |
| `Sabadar Militia` | `infantry/missile` | 48/1 | 9/3/5/4/6 | 9 | 480/200 |
| `Mongol Bodyguard` | `cavalry/heavy` | 16/2 | 7/16/18/6/4 | 16 | 1250/350 |
| `Dismounted Heavy Archers` | `infantry/missile` | 56/1 | 8/3/5/4/3 | 14 | 480/200 |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | 52/1 | 8/3/6/6/4 | 14 | 570/250 |
| `AS Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `AS Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `AS Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `AS Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |
| `AS Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `AS Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `AS Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |

</details>

<details><summary><code>turks</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard turks` | `cavalry/heavy` | 6/2 | 8/10/16/6/6 | 14 | 1760/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Janissary Musketeers` | `infantry/missile` | 48/1 | 17/3/5/9/0 | 11 | 570/250 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/2/4/0 | 10 | 490/250 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 480/200 |
| `Armenian Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 160/80 |
| `Azabs` | `infantry/light` | 48/1 | 5/2/0/1/3 | 3 | 160/80 |
| `Janissary Heavy Inf` | `infantry/heavy` | 48/1 | 6/4/5/5/0 | 12 | 680/300 |
| `Hashishim` | `infantry/heavy` | 24/2 | 16/3/6/9/6 | 11 | 620/250 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 48/1 | 6/1/7/4/6 | 12 | 830/300 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `ME Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `ME Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |
| `Afghan Javelinmen Mercs` | `infantry/missile` | 48/1 | 10/3/0/8/6 | 9 | 380/200 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `customlevy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `turkoman medium crossbowman` | `infantry/missile` | 48/1 | 6/1/4/3/2 | 9 | 420/160 |
| `turkoman light swordsmen cavalry` | `cavalry/light` | 32/1 | 5/4/1/5/2 | 8 | 490/180 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 36/1 | 3/3/1/3/2 | 7 | 390/150 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 20/1 | 4/1/1/3/2 | 7 | 630/190 |
| `turkoman medium archer cavalry regular bow` | `cavalry/missile` | 32/1 | 5/4/3/4/5 | 10 | 650/250 |
| `turkoman medium archer cavalry close bow` | `cavalry/missile` | 20/1 | 5/5/3/4/5 | 10 | 830/280 |
| `ghulams heavy` | `cavalry/heavy` | 20/1 | 6/13/7/5/5 | 14 | 1460/650 |
| `ghulam medium cavalry` | `cavalry/heavy` | 32/1 | 5/11/6/5/4 | 11 | 1360/650 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `turks ghazis` | `infantry/light` | 52/1 | 2/3/1/2/3 | 12 | 280/120 |
| `turks azabs` | `infantry/missile` | 60/1 | 8/1/1/3/3 | 6 | 280/120 |
| `turks medium javelinmen` | `infantry/missile` | 48/1 | 9/1/3/4/4 | 9 | 420/200 |
| `turks medium javcav` | `cavalry/light` | 32/1 | 8/5/3/4/4 | 9 | 670/250 |
| `turks janissary infantry` | `infantry/heavy` | 48/1 | 8/2/4/5/5 | 12 | 660/300 |
| `turks janissary archers` | `infantry/missile` | 48/1 | 5/1/4/5/0 | 12 | 660/300 |
| `turks timariot lancers` | `cavalry/light` | 32/1 | 3/11/3/6/4 | 9 | 810/350 |
| `turks sipahi lancers` | `cavalry/heavy` | 20/1 | 5/12/7/6/5 | 11 | 1460/650 |
| `turks sipahi horse archers` | `cavalry/missile` | 20/1 | 6/6/7/6/0 | 12 | 1130/400 |
| `turks sipahi infantry` | `infantry/heavy` | 48/1 | 6/3/7/6/5 | 14 | 1060/450 |
| `turks janissary heavy` | `infantry/heavy` | 48/1 | 9/3/6/5/3 | 14 | 1060/450 |
| `turks timariot axemen` | `infantry/heavy` | 48/1 | 11/3/4/4/0 | 9 | 570/250 |
| `turkoman light archer cavalry regular bow mercs` | `cavalry/missile` | 32/1 | 3/3/1/3/2 | 7 | 460/150 |
| `levy me axemen` | `infantry/light` | 48/1 | 2/3/1/1/3 | 8 | 280/120 |
| `generic me swordsmen mercs` | `infantry/heavy` | 48/1 | 7/3/8/6/4 | 12 | 930/300 |

</details>

<details><summary><code>venice</code>（54 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ghazni` | `cavalry/heavy` | 8/2 | 8/11/10/6/6 | 14 | 1660/200 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Carroccio Standard V` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |
| `levy me light spearmen` | `infantry/spearmen` | 60/1 | 1/1/1/1/3 | 4 | 170/80 |
| `levy me spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/2/3 | 5 | 290/120 |
| `levy me light archers` | `infantry/missile` | 48/1 | 2/1/1/1/0 | 5 | 170/80 |
| `levy me archers` | `infantry/missile` | 48/1 | 6/1/1/2/0 | 7 | 280/120 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/5 | 5 | 160/80 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/1/0 | 4 | 160/80 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/3/4 | 6 | 180/80 |
| `levy an archers` | `infantry/missile` | 48/1 | 3/1/2/2/0 | 6 | 200/80 |
| `levy pe javelinmen` | `infantry/missile` | 48/1 | 8/1/1/2/3 | 6 | 170/80 |
| `levy pe archers` | `infantry/light` | 60/1 | 3/2/1/2/0 | 4 | 170/80 |
| `levy af javelinmen` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `levy af hillmen` | `infantry/light` | 48/1 | 4/3/1/3/3 | 6 | 170/80 |
| `levy af archers` | `infantry/light` | 48/1 | 4/2/1/3/0 | 6 | 170/80 |
| `rajput elephant archers` | `cavalry/heavy` | 18/1 | 5/1/4/3/0 | 12 | 1080/380 |
| `rajput elephant javelins` | `cavalry/heavy` | 18/1 | 9/1/3/3/0 | 9 | 820/350 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 8 | 290/120 |
| `daylami infantry` | `infantry/heavy` | 48/1 | 10/1/5/6/5 | 12 | 570/250 |
| `daylami spearmen` | `infantry/spearmen` | 56/1 | 5/2/7/7/6 | 11 | 830/300 |
| `ghazni spearmen` | `infantry/spearmen` | 60/1 | 6/2/4/5/5 | 9 | 550/250 |
| `ghazni archers` | `infantry/missile` | 52/1 | 5/2/4/4/5 | 9 | 530/220 |
| `ghazni cavalry` | `cavalry/heavy` | 32/1 | 4/5/5/4/4 | 7 | 580/250 |
| `ghazni heavy lancer` | `cavalry/heavy` | 20/1 | 8/11/10/6/6 | 14 | 1660/650 |
| `ghazni heavy spearmen` | `infantry/heavy` | 48/1 | 8/2/8/9/6 | 14 | 1160/450 |
| `turkoman eastern light horse archer` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `turkoman eastern light bowman` | `infantry/missile` | 48/1 | 5/1/1/4/2 | 8 | 280/120 |
| `ghulam spearmen` | `infantry/spearmen` | 60/1 | 4/2/5/7/5 | 12 | 680/300 |
| `ghulam mounted spearmen` | `cavalry/heavy` | 20/1 | 6/9/5/5/5 | 12 | 1030/450 |
| `ghulam heavy archer` | `infantry/missile` | 48/1 | 6/2/6/5/5 | 12 | 680/250 |
| `ghulam mounted heavy archer` | `cavalry/heavy` | 32/1 | 5/6/6/5/5 | 10 | 920/350 |
| `ghulam junior cavalry` | `cavalry/heavy` | 32/1 | 6/8/4/4/4 | 9 | 730/250 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/2/4 | 4 | 160/80 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 6/1/0/2/0 | 4 | 160/80 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 370/150 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 400/150 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 430/250 |
| `daylami tribesmen` | `infantry/missile` | 52/1 | 9/1/3/4/5 | 10 | 420/200 |
| `turkoman eastern light horse archer mercs` | `cavalry/missile` | 32/1 | 4/4/1/4/2 | 8 | 460/150 |
| `levy af javelinmen mercs` | `infantry/missile` | 48/1 | 8/1/1/3/3 | 6 | 170/80 |
| `rajput elephant javelins mercs` | `cavalry/heavy` | 18/1 | 9/1/2/3/0 | 9 | 720/200 |
| `daylami tribal spearmen mercs` | `infantry/spearmen` | 60/1 | 3/1/2/3/2 | 8 | 290/120 |
| `punjabi spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/4/2 | 8 | 290/120 |

</details>
