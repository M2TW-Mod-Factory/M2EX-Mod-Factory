# Broken Crescent Kingdoms 2.4

- **來源路徑**: `/tmp/m2ex_inbox_digest/broken_crescent_kingdoms2_4`
- **CAS 入庫狀態**: `broken_crescent_kingdoms@2.4`（100% 可還原；17,771 檔 / 6.27 GB / 去重省 3.14 GB / 驗證 7,491 物件 / 索引 `broken_crescent_kingdoms@2.4.json`）
- **檔案識別 (`slug`)**: `broken_crescent_kingdoms2_4`
- **規模概覽**: 勢力 **27** | 建築線 **100** | 兵種 **490** | `campaign_script` **2** 份（共 **671** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 2 份)
#### `Broken_Crescent_kingdoms2.4/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **5588** | `monitor_event`: **337** | Counters: **52** | `historic_event`: **10** | `spawn_army`: **78** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (80), `PreFactionTurnStart` (49), `GeneralCaptureSettlement` (13), `EventCounter` (10), `CharacterTurnStart` (8), `CharacterTurnEnd` (6), `BecomesFactionLeader` (1)
- 歷史事件範例: `beja_migration`, `beja_migration_accept_clicked`, `beja_migration_decline_clicked`, `khitan_conversion`, `khitan_conversion_accept_clicked`, `khitan_conversion_decline_clicked`, `sindh_conversion`, `sindh_conversion_accept_clicked`, `sindh_conversion_decline_clicked`, `sindh_converts`
- 計數器範例: `AndronikosCoup1`, `AndronikosCoup2`, `IsaacCyprus1`, `IsaacCyprus2`, `SaladinDamascus1`, `conquestAcre`, `conquestAleppo`, `conquestAlexandria`, `conquestAmasia`, `conquestAnkara`, `conquestAntioch`, `conquestAswan`, `conquestAttalia`, `conquestBilbeis`, `conquestConstantinople`, `conquestDamascus`, `conquestDamyut`, `conquestDorylaeum`, `conquestEdessa`, `conquestErzurum` ... (+32)

#### `Broken_Crescent_kingdoms2.4/data/world/maps/campaign/norman_prologue/campaign_script.txt`
- 行數: **5214** | `monitor_event`: **334** | Counters: **52** | `historic_event`: **10** | `spawn_army`: **65** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (88), `PreFactionTurnStart` (38), `GeneralCaptureSettlement` (13), `EventCounter` (10), `CharacterTurnStart` (8), `CharacterTurnEnd` (6), `BecomesFactionLeader` (1)
- 歷史事件範例: `beja_migration`, `beja_migration_accept_clicked`, `beja_migration_decline_clicked`, `khitan_conversion`, `khitan_conversion_accept_clicked`, `khitan_conversion_decline_clicked`, `sindh_conversion`, `sindh_conversion_accept_clicked`, `sindh_conversion_decline_clicked`, `sindh_converts`
- 計數器範例: `AndronikosCoup1`, `AndronikosCoup2`, `IsaacCyprus1`, `IsaacCyprus2`, `SaladinDamascus1`, `conquestAcre`, `conquestAleppo`, `conquestAlexandria`, `conquestAmasia`, `conquestAnkara`, `conquestAntioch`, `conquestAswan`, `conquestAttalia`, `conquestBilbeis`, `conquestConstantinople`, `conquestDamascus`, `conquestDamyut`, `conquestDorylaeum`, `conquestEdessa`, `conquestErzurum` ... (+32)

### 其他腳本與事件檔
- `descr_events.txt` (2): `Broken_Crescent_kingdoms2.4/data/world/maps/campaign/imperial_campaign/descr_events.txt`, `Broken_Crescent_kingdoms2.4/data/world/maps/campaign/norman_prologue/descr_events.txt`
- `.py` (1): `Broken_Crescent_kingdoms2.4/data/unit_models/Aura units/ansar archers/texture_converter.py`

---

## 2. 勢力 (Factions)

來源：`Broken_Crescent_kingdoms2.4/data/descr_sm_factions.txt`（共 **27** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `byzantium` | `greek` | `orthodox` | True | True |
| `turks` | `middle_eastern` | `islam` | True | True |
| `egypt` | `middle_eastern` | `islam` | True | True |
| `france` | `northern_european` | `catholic` | True | True |
| `poland` | `greek` | `orthodox` | True | True |
| `scotland` | `african` | `orthodox` | True | True |
| `england` | `greek` | `orthodox` | True | True |
| `portugal` | `eastern_european` | `pagan` | True | True |
| `moors` | `middle_eastern` | `islam` | True | True |
| `denmark` | `middle_eastern` | `ibadism` | True | True |
| `yemen` | `middle_eastern` | `shiism` | True | True |
| `kievan_rus` | `greek` | `orthodox` | True | True |
| `russia` | `middle_eastern` | `islam` | True | True |
| `spain` | `middle_eastern` | `islam` | True | True |
| `venice` | `middle_eastern` | `islam` | True | True |
| `milan` | `middle_eastern` | `islam` | True | True |
| `hungary` | `middle_eastern` | `shiism` | True | True |
| `sicily` | `mesoamerican` | `hindu` | True | True |
| `aztecs` | `mesoamerican` | `hindu` | True | True |
| `mongols, spawned_on_event` | `eastern_european` | `pagan` | True | True |
| `timurids` | `middle_eastern` | `islam` | True | True |
| `normans` | `middle_eastern` | `shiism` | True | True |
| `hre` | `middle_eastern` | `islam` | True | True |
| `papal_states` | `northern_european` | `catholic` | False | False |
| `saxons` | `eastern_european` | `eastern` | True | True |
| `cumans` | `middle_eastern` | `islam` | True | True |
| `slave` | `middle_eastern` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Broken_Crescent_kingdoms2.4/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1174 summer` | 結束: `1400 winter` | 時間比例: `0.5`
- 可玩勢力 (21): `byzantium`, `turks`, `egypt`, `france`, `poland`, `scotland`, `england`, `portugal`, `moors`, `denmark`, `yemen`, `spain`, `venice`, `milan`, `hungary`, `sicily`, `aztecs`, `timurids`, `normans`, `hre`, `saxons`
- 不可玩勢力 (5): `kievan_rus`, `russia`, `mongols`, `cumans`, `slave`
- 初始城鎮數: `slave`:103, `byzantium`:14, `egypt`:12, `france`:7, `milan`:7, `venice`:6, `turks`:5, `timurids`:5, `england`:4, `moors`:4, `poland`:3, `scotland`:3, `portugal`:3, `spain`:3, `yemen`:2, `hungary`:2, `aztecs`:2, `hre`:2, `saxons`:2, `cumans`:2

#### `Broken_Crescent_kingdoms2.4/data/world/maps/campaign/norman_prologue/descr_strat.txt`
- 起始: `1174 summer` | 結束: `1400 winter` | 時間比例: `0.5`
- 可玩勢力 (21): `byzantium`, `turks`, `egypt`, `france`, `poland`, `scotland`, `england`, `portugal`, `moors`, `denmark`, `yemen`, `spain`, `venice`, `milan`, `hungary`, `sicily`, `aztecs`, `timurids`, `normans`, `hre`, `saxons`
- 不可玩勢力 (5): `kievan_rus`, `russia`, `mongols`, `cumans`, `slave`
- 初始城鎮數: `slave`:103, `byzantium`:14, `egypt`:12, `france`:7, `milan`:7, `venice`:6, `turks`:5, `timurids`:5, `england`:4, `moors`:4, `poland`:3, `scotland`:3, `portugal`:3, `spain`:3, `yemen`:2, `hungary`:2, `aztecs`:2, `hre`:2, `saxons`:2, `cumans`:2

---

## 3. 建築樹 (Building Tree)

來源：`Broken_Crescent_kingdoms2.4/data/export_descr_buildings.txt`（共 **100** 條建築線，隱藏資源 **64** 個）

- `hidden_resources`: `crusade jihad no_pirates iraq syria e_anatolia cilicia medit steppe w_iran azeri e_iran arabia khorasan afghan india punjab silkrd slavemarket2 slavemarket3 nizam mtrade itrade africa persia crusade_call recruit_abbasid recruit_ere recruit_ayyubid recruit_turk recruit_koj recruit_armenia recruit_georgia recruit_makuria recruit_kyp` ...

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 0 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 13 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `castle` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 147 |
| `barracks` | `city` | 7 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks → army_barracks → royal_armoury | 87 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 79 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 0 |
| `missiles` | `castle` | 4 | bowyer → practice_range → archery_range → marksmans_range | 71 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 3 |
| `castle_siege` | `castle` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 3 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 0 |
| `castle_cannon` | `castle` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 0 |
| `urban_equestrian` | `city` | 2 | racing_track → sultans_racing_track | 0 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 10 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 10 |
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
| `academic` | `city` | 3 | alchemists_lab → alchemy_school → university | 1 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 1 |
| `temple_catholic_castle` | `castle` | 4 | small_chapel → chapel → c_abbey → c_cathedral | 1 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 6 |
| `temple_orthodox_castle` | `castle` | 4 | small_chapel_o → chapel_o → c_abbey_o → c_cathedral_o | 6 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 1 |
| `temple_muslim_castle` | `castle` | 4 | c_small_masjid → c_masjid → c_minareted_masjid → c_jama | 1 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 39 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 0 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 2 | printing_press → printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 99 |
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
| `guild_woodsmens_guild` | `castle` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 0 |
| `guild_horse_breeders_guild` | `city` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `temple_pagan` | `city` | 1 | high_temple | 0 |
| `madrassa` | `city` | 2 | madrassa1 → madrassa2 | 0 |
| `c_madrassa` | `castle` | 2 | c_madrassa1 → c_madrassa2 | 0 |
| `silkroad` | `city` | 3 | sr1 → sr2 → sr3 | 0 |
| `c_silkroad` | `castle` | 3 | c_sr1 → c_sr2 → c_sr3 | 0 |
| `slavemarket` | `city` | 4 | sm1 → sm2 → sm3 → sm4 | 12 |
| `c_slavemarket` | `castle` | 4 | c_sm1 → c_sm2 → c_sm3 → c_sm4 | 12 |
| `monastery` | `city` | 2 | monastery1 → monastery2 | 0 |
| `c_monastery` | `castle` | 2 | c_monastery1 → c_monastery2 | 0 |
| `hinterland_hagiasophia` | `city` | 1 | hagiasophia | 0 |
| `hinterland_kaaba` | `city` | 1 | kaaba | 0 |
| `nizamiyya` | `city` | 1 | nizamiyya | 0 |
| `mtrade` | `city` | 3 | mtrade1 → mtrade2 → mtrade3 | 0 |
| `itrade` | `city` | 3 | itrade1 → itrade2 → itrade3 | 0 |
| `hinterland_drock` | `city` | 1 | drock | 0 |
| `hinterland_sepulchre` | `city` | 1 | sepulchre | 2 |
| `hinterland_hwisdom` | `city` | 1 | hwisdom | 0 |
| `hinterland_umosque` | `city` | 1 | umosque | 0 |
| `vineyard` | `city` | 1 | vineyard | 0 |
| `c_vineyard` | `castle` | 1 | c_vineyard | 0 |
| `hindu_temple` | `city` | 4 | rajput_shrine → rajput_temple_small → rajput_temple_medium → rajput_temple_large | 5 |
| `c_hindu_temple` | `castle` | 3 | c_rajput_shrine → c_rajput_temple_small → c_rajput_temple_medium | 5 |
| `hinterland_crusade_city` | `city` | 1 | crusade_city | 0 |
| `hinterland_crusade_castle` | `castle` | 1 | crusade_castle | 0 |
| `kyp_temp` | `city` | 4 | kyp_temp1 → kyp_temp2 → kyp_temp3 → kyp_temp4 | 0 |
| `c_kyp_temp` | `castle` | 3 | c_kyp_temp1 → c_kyp_temp2 → c_kyp_temp3 | 0 |
| `steppetrade` | `city` | 3 | steppetrade1 → steppetrade2 → steppetrade3 | 0 |
| `bc_templar` | `castle` | 2 | bc_templar1 → bc_templar2 | 5 |
| `bc_templar_jerusalem` | `city` | 2 | bc_templar_jerusalem1 → bc_templar_jerusalem2 | 5 |
| `bc_hospitaller` | `city` | 2 | bc_hospitaller1 → bc_hospitaller2 | 5 |
| `buddhistmon` | `city` | 2 | buddhistmon1 → buddhistmon2 | 0 |
| `c_buddhistmon` | `castle` | 2 | c_buddhistmon1 → c_buddhistmon2 | 0 |
| `temple_shia` | `city` | 5 | small_masjid_shia → masjid_shia → minareted_masjid_shia → jama_shia → great_jama_shia | 0 |
| `temple_shia_castle` | `castle` | 4 | c_small_masjid_shia → c_masjid_shia → c_minareted_masjid_shia → c_jama_shia | 0 |
| `madrassa_shia` | `city` | 2 | madrassa1_shia → madrassa2_shia | 0 |
| `c_madrassa_shia` | `castle` | 2 | c_madrassa1_shia → c_madrassa2_shia | 0 |
| `temple_ibadi` | `city` | 5 | small_masjid_ibadi → masjid_ibadi → minareted_masjid_ibadi → jama_ibadi → great_jama_ibadi | 1 |
| `temple_ibadi_castle` | `castle` | 4 | c_small_masjid_ibadi → c_masjid_ibadi → c_minareted_masjid_ibadi → c_jama_ibadi | 1 |
| `madrassa_ibadi` | `city` | 2 | madrassa1_ibadi → madrassa2_ibadi | 0 |
| `c_madrassa_ibadi` | `castle` | 2 | c_madrassa1_ibadi → c_madrassa2_ibadi | 0 |
| `beja_camp` | `city` | 1 | beja_camp1 | 1 |
| `convert_to_castle` | `city` | 3 | village_to_wooden_castle → small_town_to_stone_keep → large_town_to_castle | 0 |
| `convert_to_city` | `castle` | 5 | wooden_castle_to_village → stone_keep_to_small_town → castle_to_large_town → large_castle_to_city → fortress_to_city | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Broken_Crescent_kingdoms2.4/data/export_descr_unit.txt`（共 **490** 支兵種）

- 兵種分類統計: `cavalry/heavy` (94), `infantry/missile` (87), `infantry/spearmen` (66), `cavalry/light` (62), `cavalry/missile` (58), `infantry/light` (55), `infantry/heavy` (53), `ship/light` (11), `siege/missile` (3), `siege/light` (1)

### 各勢力兵種表

<details><summary><code>all</code>（2 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `abbasid mounted tribal warrior mercs` | `cavalry/light` | 30/1 | 8/8/2/8/4 | 9 | 2813/656 |
| `turkoman light archer cavalry regular bow mercs` | `cavalry/missile` | 40/1 | 5/3/1/2/1 | 5 | 3000/800 |

</details>

<details><summary><code>aztecs</code>（83 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard rajputs` | `cavalry/heavy` | 10/1 | 10/14/7/22/0 | 21 | 2750/550 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `clevy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 850/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `clevy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `rajput medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/15/4 | 12 | 1400/350 |
| `rajput medium axemen` | `infantry/heavy` | 40/1 | 6/4/5/13/0 | 16 | 1500/375 |
| `rajput elite swordsmen` | `infantry/heavy` | 40/1 | 13/4/7/15/4 | 18 | 1750/375 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `clevy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `clevy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `levy in archers` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 12 | 1500/375 |
| `rajput javelinmen cavalry` | `cavalry/missile` | 40/1 | 11/4/1/4/3 | 6 | 1500/450 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `crajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `rajput elephant javelins` | `cavalry/heavy` | 22/1 | 11/3/3/7/0 | 12 | 2500/690 |
| `rajput elite elephant archers` | `cavalry/heavy` | 22/1 | 5/14/7/20/0 | 24 | 3100/950 |
| `rajput elite lancers` | `cavalry/heavy` | 20/1 | 11/14/9/16/4 | 19 | 2000/525 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `rajput elephant javelins mercs` | `cavalry/light` | 22/1 | 11/3/2/5/0 | 12 | 3750/1125 |
| `rajput axemen cavalry mercs` | `cavalry/light` | 30/1 | 5/6/3/5/2 | 10 | 2200/600 |
| `cparam light cav` | `cavalry/light` | 30/1 | 6/9/4/12/2 | 13 | 2100/500 |
| `levy in archers mercs` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 12 | 1800/500 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>byzantium</code>（81 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ere` | `cavalry/heavy` | 10/1 | 10/14/10/18/4 | 15 | 1500/300 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `ere light spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 4 | 750/250 |
| `ere pikemen` | `infantry/spearmen` | 60/1 | 2/1/2/2/0 | 7 | 1000/300 |
| `ere medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/13/6 | 10 | 1250/300 |
| `ere medium swordsmen` | `infantry/light` | 50/1 | 7/2/4/10/6 | 10 | 1500/300 |
| `ere heavy swordsmen` | `infantry/heavy` | 40/1 | 9/4/6/12/6 | 16 | 1500/300 |
| `ere elite spearmen` | `infantry/spearmen` | 40/1 | 7/2/8/15/4 | 16 | 1600/375 |
| `ere elite varangian axemen` | `infantry/heavy` | 30/1 | 21/5/9/20/5 | 17 | 1600/375 |
| `ere archer` | `infantry/missile` | 60/1 | 5/1/3/3/0 | 3 | 1000/300 |
| `ere jav` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 3 | 850/250 |
| `ere heavy jav` | `infantry/spearmen` | 50/1 | 11/2/4/15/4 | 10 | 1500/375 |
| `ere jav cav` | `cavalry/light` | 30/1 | 11/5/2/3/1 | 7 | 1875/450 |
| `ere light ha` | `cavalry/missile` | 40/1 | 5/6/3/5/4 | 7 | 2250/675 |
| `ere medium lancer` | `cavalry/heavy` | 30/1 | 6/10/6/12/4 | 11 | 2100/450 |
| `ere kavalaroi` | `cavalry/heavy` | 26/1 | 8/13/9/13/5 | 16 | 2300/518 |
| `ere kataphractoi` | `cavalry/heavy` | 26/1 | 12/14/12/17/1 | 18 | 2300/604 |
| `ere proniarioi` | `cavalry/heavy` | 26/1 | 10/14/10/16/4 | 17 | 2300/604 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `ere varangians` | `infantry/heavy` | 40/1 | 20/4/7/18/4 | 17 | 2500/750 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african spearmen` | `infantry/spearmen` | 50/1 | 4/2/5/15/4 | 11 | 1300/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>cumans</code>（82 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `kypchak slavs swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/14/4 | 13 | 1563/281 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `cum druz han cav` | `cavalry/heavy` | 20/1 | 8/14/9/15/4 | 20 | 2000/525 |
| `cum druz bek` | `infantry/missile` | 40/1 | 5/2/5/9/3 | 13 | 1500/375 |
| `cum militia` | `infantry/missile` | 50/1 | 5/3/3/4/2 | 9 | 1250/320 |
| `cum kosog axe` | `infantry/light` | 60/1 | 2/2/2/4/3 | 6 | 750/225 |
| `cum druz han` | `infantry/spearmen` | 30/1 | 6/2/7/13/6 | 16 | 1500/350 |
| `sib junior militia` | `infantry/missile` | 50/1 | 5/2/7/9/0 | 13 | 1500/400 |
| `sib senior militia` | `infantry/spearmen` | 50/1 | 3/2/8/13/0 | 13 | 1350/320 |
| `cum militia cav` | `cavalry/missile` | 40/1 | 5/3/6/6/3 | 9 | 2100/450 |
| `cum druz bek cav` | `cavalry/missile` | 40/1 | 5/7/5/11/3 | 13 | 2600/456 |
| `cum bodyguard kog cav` | `cavalry/heavy` | 10/1 | 10/14/10/18/4 | 17 | 1500/300 |
| `bulgar militia senior` | `infantry/spearmen` | 60/1 | 3/2/3/9/3 | 11 | 1500/350 |
| `bulgar militia cav senior` | `cavalry/light` | 30/1 | 6/9/4/9/3 | 12 | 1850/500 |
| `Armored Horsearchers` | `cavalry/missile` | 20/1 | 5/5/9/15/4 | 18 | 2300/700 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 20/1 | 10/16/9/15/5 | 18 | 2000/600 |
| `Persian Archers` | `infantry/missile` | 30/1 | 5/2/6/12/4 | 16 | 1350/350 |
| `bodyguard bolghars` | `cavalry/missile` | 15/1 | 5/4/10/16/4 | 17 | 2000/450 |

</details>

<details><summary><code>denmark</code>（84 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard oman` | `cavalry/heavy` | 10/1 | 10/16/6/15/6 | 15 | 1500/300 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `oman light spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/5/6 | 8 | 1125/225 |
| `oman aceh spearmen` | `infantry/spearmen` | 60/1 | 3/1/0/6/4 | 5 | 750/200 |
| `oman swordsmen` | `infantry/light` | 50/1 | 9/2/2/10/4 | 11 | 1250/265 |
| `oman medium swordsmen` | `infantry/light` | 40/1 | 11/2/4/12/4 | 15 | 1500/300 |
| `oman medium spearmen` | `infantry/spearmen` | 40/1 | 5/2/5/13/6 | 15 | 1500/300 |
| `oman heavy swordsmen` | `infantry/heavy` | 40/1 | 13/4/7/15/4 | 17 | 1750/375 |
| `oman light archers` | `infantry/missile` | 60/1 | 5/1/3/3/0 | 4 | 1000/300 |
| `oman dismounted javcav` | `infantry/missile` | 60/1 | 11/1/3/5/4 | 7 | 900/250 |
| `oman medium archers` | `infantry/missile` | 50/1 | 5/2/3/12/4 | 11 | 1200/400 |
| `oman light lancers` | `cavalry/light` | 30/1 | 4/10/2/6/4 | 9 | 1575/470 |
| `oman javcav` | `cavalry/missile` | 40/1 | 11/7/3/12/4 | 12 | 1875/563 |
| `oman medium cavalry` | `cavalry/missile` | 40/1 | 5/4/4/10/0 | 11 | 1700/675 |
| `oman medium lancers` | `cavalry/light` | 26/1 | 8/13/5/10/8 | 16 | 2000/518 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `makuria levy longbowmen` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 7 | 1300/380 |
| `ayyubid ajnad crossbowmen` | `infantry/missile` | 60/1 | 9/1/3/4/0 | 7 | 1500/460 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>egypt</code>（92 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ayyubids` | `cavalry/heavy` | 10/1 | 10/15/9/18/4 | 15 | 2000/250 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam medium ha` | `cavalry/missile` | 30/1 | 5/5/6/12/4 | 18 | 3125/656 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `Naffatun` | `infantry/missile` | 20/1 | 18/1/2/4/0 | 8 | 900/300 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `abbasid nubian spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/4 | 8 | 1000/250 |
| `abbasid nubian archers` | `infantry/missile` | 60/1 | 5/1/2/4/1 | 7 | 1000/350 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `ayyubid ajnad spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/13/6 | 11 | 1500/320 |
| `ayyubid ajnad macemen` | `infantry/light` | 60/1 | 7/1/3/5/4 | 8 | 1500/300 |
| `ayyubid askari infantry` | `infantry/light` | 50/1 | 9/2/5/12/4 | 11 | 1500/400 |
| `ayyubid askari axemen` | `infantry/heavy` | 50/1 | 16/4/6/17/0 | 11 | 1900/500 |
| `ayyubid tawashi infantry` | `infantry/heavy` | 40/1 | 6/3/7/13/5 | 15 | 1500/375 |
| `ayyubid mamluk axemen` | `infantry/heavy` | 30/1 | 20/5/8/20/2 | 17 | 1900/300 |
| `ayyubid ajnad crossbowmen` | `infantry/missile` | 60/1 | 9/1/3/4/0 | 7 | 1500/460 |
| `ayyubid qara archer` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 11 | 2200/375 |
| `ayyubid mamluk archer` | `infantry/missile` | 40/1 | 5/2/8/12/4 | 15 | 2000/375 |
| `ayyubid ajnad cavalry` | `cavalry/light` | 30/1 | 4/10/3/3/6 | 6 | 1875/375 |
| `ayyubid qara cavalry archer` | `cavalry/missile` | 40/1 | 5/6/4/8/0 | 8 | 3000/650 |
| `ayyubid askari cavalry` | `cavalry/light` | 30/1 | 6/12/5/12/4 | 12 | 2200/650 |
| `ayyubid tawashi cavalry` | `cavalry/heavy` | 26/1 | 9/12/9/15/4 | 16 | 2300/604 |
| `ayyubid tawashi cavalry archer` | `cavalry/heavy` | 26/1 | 5/12/9/15/4 | 16 | 2300/690 |
| `ayyubid mamluk cavalry` | `cavalry/heavy` | 20/1 | 11/15/10/16/4 | 18 | 2500/450 |
| `ayyubid mamluk cavalry archer` | `cavalry/heavy` | 20/1 | 5/15/10/16/4 | 18 | 2500/525 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>england</code>（83 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard georgia` | `cavalry/missile` | 15/1 | 5/6/10/16/4 | 17 | 2000/400 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 1500/300 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 1500/300 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `customlevy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 750/150 |
| `customlevy an archers` | `infantry/missile` | 60/1 | 5/1/3/4/0 | 9 | 950/250 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `georgian heavy spearmen` | `infantry/spearmen` | 50/1 | 3/2/5/15/4 | 13 | 1500/375 |
| `georgian mandaturi` | `infantry/light` | 50/1 | 9/2/5/12/4 | 13 | 1500/375 |
| `georgian medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1500/350 |
| `georgian medium swordsmen` | `infantry/heavy` | 50/1 | 9/3/5/15/4 | 16 | 1875/450 |
| `georgian dismounted heavy lancers` | `infantry/heavy` | 30/1 | 13/4/8/16/5 | 19 | 1500/280 |
| `georgian light archer` | `infantry/missile` | 60/1 | 5/1/3/5/0 | 6 | 1000/300 |
| `georgian heavy archer` | `infantry/missile` | 60/1 | 5/1/4/9/4 | 9 | 1600/450 |
| `georgian dismounted heavy horse archers` | `infantry/missile` | 50/1 | 5/2/7/12/4 | 15 | 1875/563 |
| `georgian light horse archers` | `cavalry/missile` | 40/1 | 5/6/3/3/0 | 7 | 1875/675 |
| `georgian medium lancers` | `cavalry/heavy` | 30/1 | 6/10/3/14/4 | 14 | 2100/470 |
| `georgian medium swordsmen cavalry` | `cavalry/heavy` | 26/1 | 8/13/7/14/4 | 18 | 2500/600 |
| `georgian heavy lancers` | `cavalry/heavy` | 20/1 | 10/16/10/15/4 | 20 | 2000/600 |
| `georgian heavy horse archers` | `cavalry/missile` | 30/1 | 5/7/7/12/4 | 18 | 2500/750 |
| `turkoman northern light horse archer` | `cavalry/missile` | 40/1 | 5/3/1/3/1 | 9 | 1500/450 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `georgian mandaturi mercs` | `infantry/light` | 40/1 | 11/2/6/12/4 | 13 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african spearmen` | `infantry/spearmen` | 50/1 | 4/2/5/15/4 | 11 | 1300/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>france</code>（102 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard jerusalem` | `cavalry/heavy` | 10/1 | 11/16/8/17/6 | 18 | 1500/300 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 1500/300 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 5 | 3000/500 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `jerusalem cross` | `siege/light` | 26/1 | 5/2/5/10/4 | 15 | 2000/250 |
| `koj sergeant spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/5/6 | 11 | 1125/338 |
| `koj sergeant men at arms` | `infantry/light` | 60/1 | 8/1/3/5/4 | 11 | 1500/300 |
| `koj sergeant voulgiers` | `infantry/light` | 60/1 | 14/2/4/6/0 | 11 | 1500/300 |
| `koj armoured sergeants spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/12/6 | 14 | 1500/300 |
| `koj armoured men at arms` | `infantry/heavy` | 50/1 | 5/4/4/12/6 | 15 | 1750/350 |
| `koj templar brothers` | `infantry/spearmen` | 50/1 | 3/2/3/13/6 | 14 | 1600/350 |
| `koj knights dismounted secular` | `infantry/heavy` | 26/1 | 14/3/5/17/6 | 18 | 1500/350 |
| `koj knights dismounted surcoat` | `infantry/heavy` | 26/1 | 10/4/6/19/5 | 18 | 1500/350 |
| `koj knights dismounted jerusalem` | `infantry/spearmen` | 26/1 | 6/2/6/18/6 | 18 | 1500/350 |
| `koj dismounted templar` | `infantry/heavy` | 26/1 | 14/3/6/17/6 | 18 | 2000/400 |
| `koj knights dismounted templar` | `infantry/heavy` | 20/1 | 22/5/8/27/2 | 20 | 2000/450 |
| `koj knights dismounted hospitaler` | `infantry/heavy` | 26/1 | 14/3/5/17/6 | 18 | 2000/400 |
| `koj teutonic foot` | `infantry/heavy` | 20/1 | 10/5/7/20/6 | 20 | 2000/450 |
| `late knights hospitaller foot` | `infantry/heavy` | 20/1 | 16/4/5/22/3 | 20 | 2000/450 |
| `koj sergeant crossbowmen` | `infantry/missile` | 60/1 | 9/1/2/6/0 | 10 | 1125/500 |
| `turkopole archer` | `infantry/missile` | 60/1 | 5/1/3/5/3 | 7 | 1125/500 |
| `koj armoured sergeants crossbowmen` | `infantry/missile` | 50/1 | 11/2/3/12/4 | 14 | 1500/500 |
| `koj mounted sergeants` | `cavalry/light` | 30/1 | 4/9/3/6/4 | 12 | 1700/300 |
| `turkopole` | `cavalry/light` | 30/1 | 5/10/2/6/3 | 9 | 1875/563 |
| `koj mounted armoured sergeants` | `cavalry/light` | 30/1 | 4/9/4/3/6 | 12 | 1875/469 |
| `koj mounted hospitaler brothers` | `cavalry/light` | 30/1 | 4/9/3/3/6 | 12 | 1500/420 |
| `koj knights secular` | `cavalry/heavy` | 30/1 | 7/11/7/12/6 | 15 | 2500/556 |
| `koj knights surcoat` | `cavalry/heavy` | 26/1 | 9/13/8/14/4 | 16 | 2000/430 |
| `koj knights jerusalem` | `cavalry/heavy` | 20/1 | 12/16/9/15/8 | 21 | 2000/525 |
| `koj knights hospitaller` | `cavalry/heavy` | 26/1 | 9/14/6/15/4 | 19 | 2300/518 |
| `koj templars` | `cavalry/heavy` | 26/1 | 10/14/5/13/4 | 19 | 2300/518 |
| `koj knights templar` | `cavalry/heavy` | 20/1 | 12/16/9/17/4 | 21 | 2000/525 |
| `koj teutonic` | `cavalry/heavy` | 20/1 | 12/17/7/16/4 | 21 | 2000/525 |
| `late knights hospitaller` | `cavalry/heavy` | 20/1 | 12/17/7/16/4 | 21 | 2000/525 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `koj knights secular mercs` | `cavalry/heavy` | 26/1 | 9/14/6/13/6 | 19 | 2875/800 |
| `turkopole mercs` | `cavalry/missile` | 40/1 | 5/4/3/5/3 | 10 | 2700/900 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux knights cav` | `cavalry/heavy` | 20/1 | 12/17/9/16/4 | 21 | 2000/525 |
| `aux christ religion inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african spearmen` | `infantry/spearmen` | 50/1 | 4/2/5/15/4 | 11 | 1300/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>greek</code>（3 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 1500/300 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 8 | 3000/500 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |

</details>

<details><summary><code>hre</code>（98 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `turkoman medium swordsmen` | `infantry/light` | 60/1 | 7/1/4/4/1 | 10 | 1000/280 |
| `turkoman heavy macemen` | `infantry/light` | 50/1 | 4/2/5/12/4 | 13 | 1560/375 |
| `turkoman light swordsmen cavalry` | `cavalry/light` | 30/1 | 5/3/1/3/1 | 10 | 1550/470 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman medium archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman medium archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman heavy archer cavalry regular bow` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/563 |
| `turks janissary infantry` | `infantry/heavy` | 50/1 | 9/3/4/13/4 | 16 | 1875/450 |
| `turkish spearmen` | `infantry/spearmen` | 60/1 | 3/1/7/15/4 | 17 | 850/225 |
| `daylami heavy` | `infantry/heavy` | 30/1 | 11/4/7/13/6 | 18 | 1125/281 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `daylami infantry` | `infantry/heavy` | 40/1 | 11/3/5/12/6 | 16 | 1500/375 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `daylami tribal spearmen mercs` | `infantry/spearmen` | 60/1 | 3/1/2/8/2 | 9 | 1500/350 |
| `daylami tribesmen` | `infantry/missile` | 50/1 | 11/2/3/11/5 | 12 | 1800/500 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `Seljuk Bg lance` | `cavalry/heavy` | 15/1 | 5/5/8/14/4 | 18 | 2000/330 |
| `Seljuk Bg` | `cavalry/missile` | 26/1 | 5/5/7/15/4 | 16 | 2875/604 |
| `turks horse archers` | `cavalry/missile` | 40/1 | 5/6/3/6/2 | 10 | 2100/600 |
| `turkoman tribal swordsmen` | `infantry/light` | 50/1 | 7/1/5/3/3 | 8 | 1000/275 |
| `dismounted steppe archers` | `infantry/missile` | 50/1 | 5/6/4/9/3 | 11 | 1300/400 |
| `Anatolian Infantry` | `infantry/missile` | 60/1 | 5/1/4/5/3 | 8 | 1500/375 |
| `mounted steppe archers` | `cavalry/missile` | 40/1 | 5/6/4/11/3 | 11 | 2400/675 |
| `mushat al daylam` | `infantry/light` | 60/1 | 11/1/3/6/3 | 7 | 850/225 |
| `azeri swordsmen` | `infantry/heavy` | 30/1 | 9/3/6/12/4 | 16 | 1125/300 |
| `azeri cavalry` | `cavalry/heavy` | 26/1 | 10/6/8/14/4 | 16 | 2400/650 |
| `zaidi taberstanis` | `infantry/light` | 60/1 | 11/1/2/5/2 | 9 | 950/225 |
| `mounted zaidi taberstanis` | `cavalry/light` | 30/1 | 11/2/3/9/2 | 12 | 1800/500 |
| `seljuk ghulam lance` | `cavalry/heavy` | 26/1 | 8/12/6/14/4 | 18 | 2900/500 |

</details>

<details><summary><code>hungary</code>（84 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard sindh` | `cavalry/heavy` | 10/1 | 10/14/7/18/3 | 16 | 1500/300 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 1500/300 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `cpunjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/200 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `clevy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh light maceman` | `infantry/light` | 50/1 | 4/2/4/11/2 | 12 | 1200/250 |
| `sindh light spearman` | `infantry/spearmen` | 60/1 | 3/2/4/7/4 | 9 | 800/225 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `csindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `rajput dismounted noble swordsmen` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 16 | 1500/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `cpunjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble archer` | `infantry/missile` | 50/1 | 5/2/7/13/1 | 15 | 1700/470 |
| `punjab javelin cavalry` | `cavalry/light` | 30/1 | 11/3/1/4/4 | 9 | 1250/469 |
| `rajput axemen cavalry` | `cavalry/light` | 30/1 | 6/6/1/5/4 | 10 | 1250/469 |
| `sindh light cavalry` | `cavalry/light` | 30/1 | 6/8/4/7/4 | 10 | 1500/450 |
| `sindh medium cavalry` | `cavalry/light` | 30/1 | 11/8/5/12/4 | 13 | 1700/470 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `crajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `rajput noble cavalry` | `cavalry/heavy` | 26/1 | 8/11/7/14/4 | 17 | 2300/650 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>kievan_rus</code>（74 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `rus nov bodyguard cav sp` | `cavalry/heavy` | 10/1 | 10/16/8/17/4 | 17 | 1500/300 |
| `rus armored sp` | `infantry/spearmen` | 50/1 | 4/2/6/14/4 | 13 | 1500/375 |
| `rus suz militia junior` | `infantry/missile` | 60/1 | 5/1/3/4/0 | 9 | 1000/300 |
| `rus suz militia junior axe` | `infantry/light` | 60/1 | 3/2/3/6/1 | 9 | 750/225 |
| `suz militia senior` | `infantry/heavy` | 50/1 | 7/2/7/13/5 | 14 | 1500/300 |
| `rostov boyars` | `infantry/heavy` | 30/1 | 20/5/8/20/2 | 17 | 1500/330 |
| `rus suz vitjaz cav` | `cavalry/heavy` | 26/1 | 11/16/10/15/4 | 19 | 2400/600 |
| `rus suz militia senior` | `infantry/spearmen` | 60/1 | 3/2/3/9/4 | 10 | 1000/250 |
| `rus suz bodyguard` | `infantry/heavy` | 30/1 | 6/3/9/17/4 | 18 | 1600/375 |
| `rus suz druz junior` | `infantry/missile` | 40/1 | 5/7/6/16/3 | 15 | 1500/450 |
| `rus suz druz junior cav` | `cavalry/missile` | 30/1 | 5/7/6/16/3 | 16 | 2500/700 |
| `rus monahi` | `cavalry/heavy` | 30/1 | 6/9/6/11/4 | 12 | 2200/500 |

</details>

<details><summary><code>milan</code>（99 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ghorids` | `cavalry/heavy` | 10/1 | 10/16/9/17/4 | 16 | 2000/300 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 10/14/10/15/4 | 20 | 2500/450 |
| `ghulams elite ha` | `cavalry/heavy` | 20/1 | 5/14/10/15/4 | 20 | 2500/525 |
| `ghulams heavy` | `cavalry/heavy` | 26/1 | 8/11/8/14/4 | 18 | 2875/517 |
| `ghulam jihad dismounted` | `infantry/heavy` | 20/1 | 15/4/7/22/4 | 19 | 1000/225 |
| `ghulam jihad mounted` | `cavalry/heavy` | 20/1 | 11/14/7/15/4 | 20 | 2500/450 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam medium ha` | `cavalry/missile` | 30/1 | 5/5/6/12/4 | 18 | 3125/656 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/6/4 | 6 | 750/225 |
| `levy af pashtun` | `infantry/light` | 60/1 | 7/1/2/5/4 | 9 | 750/250 |
| `levy af lashkar` | `infantry/light` | 50/1 | 9/2/4/12/4 | 12 | 1250/300 |
| `ghazi ghorid` | `infantry/light` | 60/1 | 2/2/0/4/3 | 6 | 750/225 |
| `ghazi medium` | `infantry/light` | 50/1 | 9/2/4/12/4 | 15 | 2000/375 |
| `ghazi heavy` | `infantry/heavy` | 26/1 | 20/4/7/23/0 | 16 | 1800/400 |
| `levy af noble javelinman` | `infantry/missile` | 50/1 | 11/2/6/12/4 | 12 | 1550/375 |
| `turkoman eastern light bowman` | `infantry/missile` | 60/1 | 5/1/1/4/1 | 8 | 850/300 |
| `turkoman eastern light javelinman` | `infantry/missile` | 60/1 | 11/1/1/4/1 | 8 | 750/225 |
| `turkoman eastern medium bowman` | `infantry/missile` | 50/1 | 5/2/5/11/0 | 12 | 1500/375 |
| `levy af lashkar ambusher` | `infantry/light` | 40/1 | 5/2/4/12/4 | 15 | 1500/350 |
| `turkoman eastern light horse archer` | `cavalry/missile` | 40/1 | 5/3/1/2/2 | 5 | 1700/550 |
| `turkoman eastern light javcav` | `cavalry/light` | 30/1 | 11/7/1/4/1 | 9 | 1500/450 |
| `levy af pashtun cavalry` | `cavalry/light` | 30/1 | 5/7/2/4/0 | 9 | 1500/450 |
| `turkoman eastern medium horse archer` | `cavalry/missile` | 40/1 | 5/7/5/12/0 | 13 | 2500/650 |
| `levy af noble javcav` | `cavalry/light` | 26/1 | 11/13/6/11/5 | 17 | 2013/518 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `rajput elephant javelins mercs` | `cavalry/light` | 22/1 | 11/3/2/5/0 | 12 | 3750/1125 |
| `turkoman eastern light horse archer mercs` | `cavalry/missile` | 40/1 | 5/1/1/3/2 | 9 | 3000/800 |
| `levy af pashtun cavalry mercs` | `cavalry/light` | 30/1 | 6/7/3/7/0 | 9 | 2200/600 |
| `levy af javelinmen mercs` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 1250/350 |
| `punjabi spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/4 | 9 | 1500/350 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>mongols</code>（74 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mongol Bodyguard` | `cavalry/heavy` | 20/1 | 10/11/7/17/3 | 20 | 1000/150 |
| `Khan's Guard` | `cavalry/heavy` | 30/1 | 5/8/7/17/3 | 18 | 1000/0 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `Naffatun` | `infantry/missile` | 20/1 | 18/1/2/4/0 | 8 | 900/300 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `Mongol Inf Archer` | `infantry/missile` | 60/1 | 5/1/3/4/1 | 12 | 350/0 |
| `Mongol Comon Horse Archers` | `cavalry/missile` | 60/1 | 5/4/5/10/0 | 15 | 500/0 |
| `Mongol Hwy Inf Archer` | `infantry/heavy` | 40/1 | 5/3/6/13/2 | 18 | 400/0 |
| `Mongol Hwy Horse Archers` | `cavalry/heavy` | 40/1 | 5/10/6/12/0 | 18 | 450/0 |
| `Mongol Dismaunted Guards` | `infantry/heavy` | 30/1 | 5/4/7/14/2 | 19 | 400/0 |
| `Mongol Heavy Cavalry` | `cavalry/heavy` | 40/1 | 10/11/8/15/3 | 19 | 600/0 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>moors</code>（92 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard abbasids` | `cavalry/heavy` | 10/1 | 10/14/10/18/4 | 15 | 2000/250 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 10/14/10/15/4 | 20 | 2500/450 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam medium ha` | `cavalry/missile` | 30/1 | 5/5/6/12/4 | 18 | 3125/656 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `Naffatun` | `infantry/missile` | 20/1 | 18/1/2/4/0 | 8 | 900/300 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `abbasid nubian spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/4 | 8 | 1000/250 |
| `abbasid bedouin warrior` | `infantry/spearmen` | 60/1 | 3/1/2/6/1 | 8 | 1000/250 |
| `abbasid tribal warrior` | `infantry/light` | 60/1 | 7/1/2/5/4 | 8 | 1000/250 |
| `abbasid faris axemen` | `infantry/heavy` | 40/1 | 6/4/5/14/4 | 15 | 1750/350 |
| `abbasid abna spearmen` | `infantry/spearmen` | 40/1 | 5/2/7/15/4 | 15 | 1750/350 |
| `abbasid abna infantry` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 15 | 1750/350 |
| `abbasid dismounted caliphs guard` | `infantry/heavy` | 30/1 | 7/4/8/15/4 | 17 | 1500/225 |
| `abbasid bedouin archers` | `infantry/missile` | 60/1 | 5/1/2/4/1 | 7 | 1000/350 |
| `abbasid nubian archers` | `infantry/missile` | 60/1 | 5/1/2/4/1 | 7 | 1000/350 |
| `abbasid kurdish javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 750/225 |
| `abbasid faris archer` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 11 | 1575/375 |
| `abbasid mounted tribal warrior` | `cavalry/light` | 30/1 | 5/10/2/6/4 | 9 | 1500/281 |
| `abbasid mounted bedouin warrior` | `cavalry/light` | 30/1 | 4/7/2/4/1 | 8 | 1500/281 |
| `abbasid mounted faris archer` | `cavalry/missile` | 40/1 | 5/7/4/12/4 | 12 | 2625/675 |
| `abbasid faris lancers` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 16 | 2300/431 |
| `abbasid caliphs guard` | `cavalry/heavy` | 20/1 | 11/14/9/16/4 | 18 | 2500/450 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `abbasid kurdish javelinmen mercs` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 1400/400 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>normans</code>（81 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `al ramahah` | `infantry/spearmen` | 60/1 | 2/1/4/6/6 | 8 | 1000/250 |
| `al jund` | `infantry/light` | 60/1 | 8/2/3/9/5 | 8 | 1500/350 |
| `al haras` | `infantry/spearmen` | 50/1 | 3/5/8/8/5 | 11 | 1500/350 |
| `dismounted ayunid amirs` | `infantry/heavy` | 20/1 | 13/5/6/18/4 | 19 | 1800/300 |
| `al mushat` | `infantry/light` | 50/1 | 11/2/5/10/4 | 8 | 750/250 |
| `al rumat` | `infantry/missile` | 60/1 | 5/2/3/10/0 | 11 | 1550/400 |
| `bodyguard ayunid amirs` | `cavalry/heavy` | 15/1 | 9/10/12/10/4 | 16 | 2000/350 |
| `ayunid amirs` | `cavalry/light` | 30/1 | 7/10/4/8/6 | 11 | 1900/400 |
| `ayunid nobles` | `cavalry/light` | 30/1 | 8/11/6/10/3 | 16 | 2500/550 |
| `mounted al mushat` | `cavalry/light` | 40/1 | 11/2/4/7/4 | 9 | 1875/563 |
| `mounted al ramahah` | `cavalry/light` | 30/1 | 7/10/4/6/4 | 9 | 1875/563 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>poland</code>（90 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard armenia` | `cavalry/heavy` | 10/1 | 10/13/10/18/4 | 16 | 1500/300 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 1500/300 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 1500/300 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `customlevy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 750/150 |
| `customlevy an archers` | `infantry/missile` | 60/1 | 5/1/3/4/0 | 9 | 950/250 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `koj sergeant crossbowmen` | `infantry/missile` | 60/1 | 9/1/2/6/0 | 10 | 1125/500 |
| `turkopole` | `cavalry/light` | 30/1 | 5/10/2/6/3 | 9 | 1875/563 |
| `koj knights secular` | `cavalry/heavy` | 30/1 | 7/11/7/12/6 | 15 | 2500/556 |
| `armenian light spearmen` | `infantry/spearmen` | 60/1 | 2/1/4/7/4 | 9 | 850/200 |
| `armenian light axemen` | `infantry/light` | 60/1 | 12/2/3/5/0 | 6 | 1200/250 |
| `armenian medium javinfantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1500/375 |
| `armenian medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/5/15/4 | 12 | 1500/375 |
| `armenian dismounted aspet` | `infantry/spearmen` | 40/1 | 4/2/4/15/4 | 16 | 1500/375 |
| `armenian heavy infantry` | `infantry/heavy` | 40/1 | 11/5/6/14/4 | 16 | 1500/375 |
| `armenian dismounted javcav` | `infantry/heavy` | 40/1 | 11/3/6/14/4 | 16 | 1500/375 |
| `armenian dismounted nakharar` | `infantry/heavy` | 30/1 | 7/4/8/15/4 | 18 | 1125/280 |
| `armenia jav` | `infantry/missile` | 60/1 | 11/1/1/5/4 | 8 | 750/250 |
| `armenian light archers` | `infantry/missile` | 60/1 | 5/1/2/3/1 | 5 | 850/300 |
| `armenian medium archers` | `infantry/missile` | 60/1 | 5/1/4/7/4 | 8 | 1500/350 |
| `armenia light jav cav` | `cavalry/light` | 30/1 | 11/4/1/3/1 | 9 | 1500/450 |
| `armenian medium horsearchers` | `cavalry/missile` | 40/1 | 5/3/5/11/4 | 12 | 2300/650 |
| `armenian javcav` | `cavalry/missile` | 40/1 | 11/6/6/12/4 | 13 | 2000/600 |
| `armenian nakharar` | `cavalry/heavy` | 20/1 | 11/15/10/15/4 | 19 | 2000/600 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `koj knights secular mercs` | `cavalry/heavy` | 26/1 | 9/14/6/13/6 | 19 | 2875/800 |
| `turkopole mercs` | `cavalry/missile` | 40/1 | 5/4/3/5/3 | 10 | 2700/900 |
| `armenian medium horsearchers mercs` | `cavalry/missile` | 40/1 | 5/3/5/11/4 | 12 | 2800/900 |
| `armenian medium archers mercs` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 12 | 2100/600 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african spearmen` | `infantry/spearmen` | 50/1 | 4/2/5/15/4 | 11 | 1300/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>portugal</code>（86 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard kypchaks` | `cavalry/missile` | 15/1 | 5/8/7/15/4 | 17 | 1750/400 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 1500/300 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `kypchak dismounted medium lancers` | `infantry/spearmen` | 60/1 | 2/1/3/6/2 | 10 | 750/225 |
| `kypchak heavy axemen` | `infantry/heavy` | 40/1 | 6/4/6/14/4 | 17 | 1500/300 |
| `kypchak slavs swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/14/4 | 13 | 1563/281 |
| `kypchak slavs spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1563/281 |
| `turkoman northern light bowman` | `infantry/missile` | 60/1 | 5/1/1/3/1 | 6 | 1000/380 |
| `turkoman northern light javelinman` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 850/225 |
| `kypchak medium bowman` | `infantry/missile` | 50/1 | 5/2/3/11/0 | 13 | 1350/400 |
| `kypchak heavy bowman` | `infantry/missile` | 50/1 | 5/2/6/12/4 | 15 | 1800/450 |
| `turkoman northern light horse archer` | `cavalry/missile` | 40/1 | 5/3/1/3/1 | 9 | 1500/450 |
| `turkoman northern light javcav` | `cavalry/light` | 30/1 | 11/5/1/2/1 | 7 | 1350/375 |
| `kypchak medium horse archer` | `cavalry/missile` | 40/1 | 5/3/3/9/0 | 9 | 1875/563 |
| `kypchak medium lancers` | `cavalry/light` | 30/1 | 5/10/3/11/1 | 14 | 1500/420 |
| `kypchak heavy horse archer` | `cavalry/missile` | 30/1 | 5/7/6/12/4 | 18 | 2200/600 |
| `kypchak heavy lancers` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 18 | 2000/500 |
| `kypchak elite horse archer` | `cavalry/heavy` | 20/1 | 6/16/8/14/0 | 20 | 2000/525 |
| `kypchak elite lancers` | `cavalry/heavy` | 20/1 | 11/16/9/15/4 | 20 | 2000/450 |
| `kypchak slavs cavalry` | `cavalry/heavy` | 30/1 | 6/10/3/14/4 | 14 | 2100/450 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `kypchak slavs swordsmen mercs` | `infantry/heavy` | 50/1 | 9/3/3/14/4 | 13 | 2200/550 |
| `turkoman northern light javcav mercs` | `cavalry/light` | 30/1 | 11/3/1/2/1 | 7 | 2500/600 |
| `turkoman northern light horse archer mercs` | `cavalry/missile` | 40/1 | 5/1/1/2/1 | 6 | 3000/800 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>russia</code>（88 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard seljuks` | `cavalry/missile` | 15/1 | 5/4/10/16/4 | 17 | 2500/400 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 10/14/10/15/4 | 20 | 2500/450 |
| `ghulams elite ha` | `cavalry/heavy` | 20/1 | 5/14/10/15/4 | 20 | 2500/525 |
| `ghulams heavy` | `cavalry/heavy` | 26/1 | 8/11/8/14/4 | 18 | 2875/517 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `turkoman light maceman` | `infantry/light` | 60/1 | 6/1/1/3/1 | 7 | 750/225 |
| `turkoman medium swordsmen` | `infantry/light` | 60/1 | 7/1/4/4/1 | 10 | 1000/280 |
| `turkoman heavy macemen` | `infantry/light` | 50/1 | 4/2/5/12/4 | 13 | 1560/375 |
| `azer swordsmen` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 17 | 1500/375 |
| `azer spearmen` | `infantry/spearmen` | 40/1 | 4/2/7/15/4 | 17 | 1500/375 |
| `turkoman light bowman` | `infantry/missile` | 60/1 | 5/1/1/3/1 | 6 | 850/350 |
| `turkoman medium bowman` | `infantry/missile` | 50/1 | 5/1/5/7/3 | 10 | 1300/375 |
| `turkoman heavy bowman` | `infantry/missile` | 50/1 | 5/2/5/12/4 | 15 | 1550/375 |
| `turkoman light swordsmen cavalry` | `cavalry/light` | 30/1 | 5/3/1/3/1 | 10 | 1550/470 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman medium archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman medium archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman heavy archer cavalry regular bow` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/563 |
| `azer swordsmen cavalry` | `cavalry/heavy` | 20/1 | 9/12/10/16/4 | 20 | 2000/525 |
| `turks janissary infantry` | `infantry/heavy` | 50/1 | 9/3/4/13/4 | 16 | 1875/450 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>saxons</code>（84 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `Khitan Bodyguard` | `cavalry/heavy` | 10/1 | 11/16/9/15/1 | 16 | 1500/300 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `ckara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `cmounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Liao Spearmen` | `infantry/spearmen` | 30/1 | 7/3/9/14/6 | 18 | 1500/350 |
| `Khitan Camel Cavalry` | `cavalry/light` | 30/1 | 6/11/5/12/2 | 13 | 2200/480 |
| `Khitan Infantry` | `infantry/spearmen` | 60/1 | 2/1/3/7/1 | 7 | 750/225 |
| `Uyghur Infantry` | `infantry/spearmen` | 50/1 | 3/2/4/13/3 | 12 | 1500/350 |
| `Uighur_Aux` | `cavalry/light` | 30/1 | 11/2/3/6/4 | 9 | 1500/400 |
| `naiman horse archers` | `cavalry/missile` | 40/1 | 5/3/5/9/3 | 12 | 2200/580 |
| `naiman archers` | `infantry/missile` | 50/1 | 5/2/5/9/3 | 12 | 1550/350 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `cUighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Kara mounted warriors` | `cavalry/heavy` | 20/1 | 8/13/6/14/4 | 18 | 2000/525 |
| `Kara light warriors` | `infantry/spearmen` | 50/1 | 3/1/5/10/4 | 13 | 1500/350 |
| `Kara light mounted warriors` | `cavalry/light` | 30/1 | 6/11/4/13/4 | 13 | 2200/470 |
| `Khitan Horse Heavy Archers` | `cavalry/missile` | 30/1 | 5/9/8/16/1 | 17 | 2300/700 |
| `Khitan Noblemen` | `cavalry/heavy` | 30/1 | 11/16/9/16/1 | 18 | 2300/600 |
| `khitan crossbowmen` | `infantry/missile` | 40/1 | 9/1/4/9/0 | 13 | 1300/400 |
| `Khitan dism nobles` | `infantry/heavy` | 30/1 | 8/4/6/15/4 | 17 | 1300/300 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `cTibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>scotland</code>（86 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard makuria` | `cavalry/heavy` | 10/1 | 10/13/8/16/6 | 18 | 1500/300 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 1500/300 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `custommakuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `makuria tribal warriors` | `infantry/missile` | 60/1 | 11/1/0/4/3 | 7 | 650/225 |
| `makuria light spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 11 | 850/225 |
| `makuria padded spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/15/4 | 14 | 1250/280 |
| `makuria tribal macemen` | `infantry/light` | 50/1 | 16/3/1/11/0 | 14 | 1250/281 |
| `makuria beja swordsmen` | `infantry/heavy` | 40/1 | 11/3/4/14/4 | 16 | 1500/300 |
| `makuria knights swordsmen` | `infantry/heavy` | 30/1 | 22/6/6/21/0 | 20 | 1250/300 |
| `makuria levy longbowmen` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 7 | 1300/380 |
| `makuria light javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 7 | 1200/225 |
| `makuria padded archers` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 16 | 1600/400 |
| `makuria tribal cavalry` | `cavalry/light` | 30/1 | 11/2/0/3/3 | 8 | 1250/450 |
| `makuria light cavalry` | `cavalry/light` | 30/1 | 4/2/2/4/4 | 11 | 1550/470 |
| `makuria padded lancers` | `cavalry/light` | 30/1 | 6/10/4/12/4 | 15 | 2100/500 |
| `makuria beja cavalry` | `cavalry/light` | 26/1 | 8/5/4/11/4 | 18 | 2013/518 |
| `makuria knights lancers` | `cavalry/heavy` | 20/1 | 11/13/6/16/4 | 21 | 2000/525 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `makuria tribal cavalry mercs` | `cavalry/light` | 30/1 | 11/2/1/4/3 | 11 | 2500/750 |
| `makuria mercs` | `infantry/missile` | 50/1 | 11/2/2/12/4 | 14 | 2300/600 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african spearmen` | `infantry/spearmen` | 50/1 | 4/2/5/15/4 | 11 | 1300/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>sicily</code>（82 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard paramaras` | `cavalry/heavy` | 10/1 | 11/14/7/22/0 | 21 | 2750/525 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `clevy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `clevy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `clevy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput javelinmen cavalry` | `cavalry/missile` | 40/1 | 11/4/1/4/3 | 6 | 1500/450 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `rajput elephant javelins` | `cavalry/heavy` | 22/1 | 11/3/3/7/0 | 12 | 2500/690 |
| `param scale archers` | `infantry/missile` | 50/1 | 5/2/4/11/2 | 12 | 1600/450 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `cparam spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `caux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/2 | 13 | 2200/500 |
| `caux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3000/800 |
| `param champ hwy inf` | `infantry/light` | 40/1 | 7/3/7/12/3 | 16 | 1500/375 |
| `param champ hwy cav` | `cavalry/heavy` | 20/1 | 10/14/7/16/3 | 19 | 2200/525 |
| `param champ eleph archer` | `cavalry/heavy` | 22/1 | 5/11/7/18/0 | 22 | 3000/850 |
| `param swordsmen` | `infantry/light` | 50/1 | 7/3/3/12/4 | 12 | 1600/375 |
| `rajput elephant javelins mercs` | `cavalry/light` | 22/1 | 11/3/2/5/0 | 12 | 3750/1125 |
| `rajput axemen cavalry mercs` | `cavalry/light` | 30/1 | 5/6/3/5/2 | 10 | 2200/600 |
| `levy in archers mercs` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 12 | 1800/500 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>slave</code>（441 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard rebel` | `cavalry/heavy` | 10/1 | 10/16/8/17/4 | 15 | 1500/375 |
| `bodyguard yemen` | `cavalry/heavy` | 10/1 | 10/13/10/10/8 | 18 | 1500/300 |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 8 | 570/150 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 3000/600 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 10/14/10/15/4 | 20 | 2500/450 |
| `ghulams elite ha` | `cavalry/heavy` | 20/1 | 5/14/10/15/4 | 20 | 2500/525 |
| `ghulams heavy` | `cavalry/heavy` | 26/1 | 8/11/8/14/4 | 18 | 2875/517 |
| `ghulam jihad dismounted` | `infantry/heavy` | 20/1 | 15/4/7/22/4 | 19 | 1000/225 |
| `ghulam jihad mounted` | `cavalry/heavy` | 20/1 | 11/14/7/15/4 | 20 | 2500/450 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam medium ha` | `cavalry/missile` | 30/1 | 5/5/6/12/4 | 18 | 3125/656 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `Naffatun` | `infantry/missile` | 20/1 | 18/1/2/4/0 | 8 | 900/300 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `custommakuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 750/225 |
| `abbasid nubian spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/4 | 8 | 1000/250 |
| `abbasid bedouin warrior` | `infantry/spearmen` | 60/1 | 3/1/2/6/1 | 8 | 1000/250 |
| `abbasid tribal warrior` | `infantry/light` | 60/1 | 7/1/2/5/4 | 8 | 1000/250 |
| `abbasid faris axemen` | `infantry/heavy` | 40/1 | 6/4/5/14/4 | 15 | 1750/350 |
| `abbasid abna spearmen` | `infantry/spearmen` | 40/1 | 5/2/7/15/4 | 15 | 1750/350 |
| `abbasid abna infantry` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 15 | 1750/350 |
| `abbasid dismounted caliphs guard` | `infantry/heavy` | 30/1 | 7/4/8/15/4 | 17 | 1500/225 |
| `abbasid bedouin archers` | `infantry/missile` | 60/1 | 5/1/2/4/1 | 7 | 1000/350 |
| `abbasid nubian archers` | `infantry/missile` | 60/1 | 5/1/2/4/1 | 7 | 1000/350 |
| `abbasid kurdish javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 750/225 |
| `abbasid faris archer` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 11 | 1575/375 |
| `abbasid mounted tribal warrior` | `cavalry/light` | 30/1 | 5/10/2/6/4 | 9 | 1500/281 |
| `abbasid mounted bedouin warrior` | `cavalry/light` | 30/1 | 4/7/2/4/1 | 8 | 1500/281 |
| `abbasid mounted faris archer` | `cavalry/missile` | 40/1 | 5/7/4/12/4 | 12 | 2625/675 |
| `abbasid faris lancers` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 16 | 2300/431 |
| `abbasid caliphs guard` | `cavalry/heavy` | 20/1 | 11/14/9/16/4 | 18 | 2500/450 |
| `turkoman light maceman` | `infantry/light` | 60/1 | 6/1/1/3/1 | 7 | 750/225 |
| `turkoman medium swordsmen` | `infantry/light` | 60/1 | 7/1/4/4/1 | 10 | 1000/280 |
| `turkoman heavy macemen` | `infantry/light` | 50/1 | 4/2/5/12/4 | 13 | 1560/375 |
| `azer swordsmen` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 17 | 1500/375 |
| `azer spearmen` | `infantry/spearmen` | 40/1 | 4/2/7/15/4 | 17 | 1500/375 |
| `turkoman light bowman` | `infantry/missile` | 60/1 | 5/1/1/3/1 | 6 | 850/350 |
| `turkoman medium bowman` | `infantry/missile` | 50/1 | 5/1/5/7/3 | 10 | 1300/375 |
| `turkoman heavy bowman` | `infantry/missile` | 50/1 | 5/2/5/12/4 | 15 | 1550/375 |
| `turkoman light swordsmen cavalry` | `cavalry/light` | 30/1 | 5/3/1/3/1 | 10 | 1550/470 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman medium archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman medium archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman heavy archer cavalry regular bow` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/563 |
| `azer swordsmen cavalry` | `cavalry/heavy` | 20/1 | 9/12/10/16/4 | 20 | 2000/525 |
| `turks ghazis` | `infantry/light` | 60/1 | 1/2/1/5/4 | 10 | 850/225 |
| `turks janissary infantry` | `infantry/heavy` | 50/1 | 9/3/4/13/4 | 16 | 1875/450 |
| `turkish spearmen` | `infantry/spearmen` | 60/1 | 3/1/7/15/4 | 17 | 850/225 |
| `turks medium javelinmen` | `infantry/missile` | 60/1 | 11/1/3/5/4 | 9 | 850/225 |
| `turks azabs` | `infantry/missile` | 60/1 | 11/1/1/5/4 | 9 | 850/225 |
| `turkoman medium crossbowman` | `infantry/missile` | 50/1 | 9/2/4/11/1 | 13 | 1250/375 |
| `turks medium javcav` | `cavalry/light` | 30/1 | 11/8/3/12/4 | 14 | 1550/470 |
| `turks sipahi horse archers` | `cavalry/missile` | 40/1 | 5/5/10/11/0 | 16 | 2600/550 |
| `turks timariot lancers` | `cavalry/light` | 30/1 | 4/6/3/5/4 | 13 | 2200/500 |
| `persian spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/11/4 | 12 | 1250/280 |
| `persian swordsmen` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 16 | 1250/375 |
| `daylami heavy` | `infantry/heavy` | 30/1 | 11/4/7/13/6 | 18 | 1125/281 |
| `daylami assault` | `infantry/heavy` | 30/1 | 20/5/8/20/0 | 18 | 1500/330 |
| `persian archer` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 12 | 1550/470 |
| `persian lancers` | `cavalry/light` | 30/1 | 6/12/6/13/4 | 13 | 1875/563 |
| `khwarezm heavy lancers` | `cavalry/heavy` | 20/1 | 11/14/10/16/4 | 19 | 2500/450 |
| `khwarezm heavy cavalry` | `cavalry/heavy` | 20/1 | 6/14/10/17/0 | 20 | 2500/525 |
| `khwarezm fullcat lancer` | `cavalry/heavy` | 20/1 | 11/14/10/18/4 | 20 | 2600/500 |
| `oman light spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/5/6 | 8 | 1125/225 |
| `oman aceh spearmen` | `infantry/spearmen` | 60/1 | 3/1/0/6/4 | 5 | 750/200 |
| `oman swordsmen` | `infantry/light` | 50/1 | 9/2/2/10/4 | 11 | 1250/265 |
| `oman medium swordsmen` | `infantry/light` | 40/1 | 11/2/4/12/4 | 15 | 1500/300 |
| `oman medium spearmen` | `infantry/spearmen` | 40/1 | 5/2/5/13/6 | 15 | 1500/300 |
| `oman heavy swordsmen` | `infantry/heavy` | 40/1 | 13/4/7/15/4 | 17 | 1750/375 |
| `oman light archers` | `infantry/missile` | 60/1 | 5/1/3/3/0 | 4 | 1000/300 |
| `oman dismounted javcav` | `infantry/missile` | 60/1 | 11/1/3/5/4 | 7 | 900/250 |
| `oman medium archers` | `infantry/missile` | 50/1 | 5/2/3/12/4 | 11 | 1200/400 |
| `oman light lancers` | `cavalry/light` | 30/1 | 4/10/2/6/4 | 9 | 1575/470 |
| `oman javcav` | `cavalry/missile` | 40/1 | 11/7/3/12/4 | 12 | 1875/563 |
| `oman medium cavalry` | `cavalry/missile` | 40/1 | 5/4/4/10/0 | 11 | 1700/675 |
| `oman medium lancers` | `cavalry/light` | 26/1 | 8/13/5/10/8 | 16 | 2000/518 |
| `imamah infantry` | `infantry/spearmen` | 60/1 | 2/1/1/6/3 | 7 | 1500/338 |
| `imamah heavy infantry` | `infantry/spearmen` | 40/1 | 4/3/4/10/4 | 15 | 1875/450 |
| `al rajalah` | `infantry/light` | 40/1 | 11/2/4/12/4 | 15 | 1250/375 |
| `tihami warriors` | `infantry/light` | 50/1 | 9/2/2/8/0 | 11 | 850/200 |
| `kindah` | `infantry/light` | 60/1 | 6/2/0/8/0 | 6 | 1000/200 |
| `mathahj` | `infantry/missile` | 60/1 | 11/1/3/5/4 | 9 | 1000/325 |
| `yafea` | `infantry/missile` | 60/1 | 5/1/3/3/0 | 4 | 750/350 |
| `al ahbash` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1600/225 |
| `zubaid` | `cavalry/light` | 30/1 | 6/10/4/6/6 | 9 | 1500/470 |
| `yemeni nobles` | `cavalry/light` | 26/1 | 10/13/10/10/8 | 16 | 2300/550 |
| `al fursan` | `cavalry/light` | 26/1 | 6/12/5/9/4 | 13 | 2000/480 |
| `hamadan` | `cavalry/light` | 30/1 | 6/10/4/8/6 | 9 | 1600/469 |
| `khawalan` | `cavalry/missile` | 30/1 | 11/3/6/8/0 | 9 | 1450/400 |
| `nahid` | `cavalry/missile` | 40/1 | 5/4/5/10/3 | 13 | 2000/675 |
| `al mahrah` | `cavalry/missile` | 40/1 | 5/4/5/8/0 | 9 | 1875/500 |
| `al ramahah` | `infantry/spearmen` | 60/1 | 2/1/4/6/6 | 8 | 1000/250 |
| `al jund` | `infantry/light` | 60/1 | 8/2/3/9/5 | 8 | 1500/350 |
| `al haras` | `infantry/spearmen` | 50/1 | 3/5/8/8/5 | 11 | 1500/350 |
| `dismounted ayunid amirs` | `infantry/heavy` | 20/1 | 13/5/6/18/4 | 19 | 1800/300 |
| `al mushat` | `infantry/light` | 50/1 | 11/2/5/10/4 | 8 | 750/250 |
| `al rumat` | `infantry/missile` | 60/1 | 5/2/3/10/0 | 11 | 1550/400 |
| `bodyguard ayunid amirs` | `cavalry/heavy` | 15/1 | 9/10/12/10/4 | 16 | 2000/350 |
| `ayunid amirs` | `cavalry/light` | 30/1 | 7/10/4/8/6 | 11 | 1900/400 |
| `ayunid nobles` | `cavalry/light` | 30/1 | 8/11/6/10/3 | 16 | 2500/550 |
| `mounted al mushat` | `cavalry/light` | 40/1 | 11/2/4/7/4 | 9 | 1875/563 |
| `mounted al ramahah` | `cavalry/light` | 30/1 | 7/10/4/6/4 | 9 | 1875/563 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `cpunjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/200 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `clevy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh light maceman` | `infantry/light` | 50/1 | 4/2/4/11/2 | 12 | 1200/250 |
| `sindh light spearman` | `infantry/spearmen` | 60/1 | 3/2/4/7/4 | 9 | 800/225 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `csindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `rajput dismounted noble swordsmen` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 16 | 1500/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `cpunjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble archer` | `infantry/missile` | 50/1 | 5/2/7/13/1 | 15 | 1700/470 |
| `punjab javelin cavalry` | `cavalry/light` | 30/1 | 11/3/1/4/4 | 9 | 1250/469 |
| `rajput axemen cavalry` | `cavalry/light` | 30/1 | 6/6/1/5/4 | 10 | 1250/469 |
| `sindh light cavalry` | `cavalry/light` | 30/1 | 6/8/4/7/4 | 10 | 1500/450 |
| `sindh medium cavalry` | `cavalry/light` | 30/1 | 11/8/5/12/4 | 13 | 1700/470 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `crajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `rajput noble cavalry` | `cavalry/heavy` | 26/1 | 8/11/7/14/4 | 17 | 2300/650 |
| `jerusalem cross` | `siege/light` | 26/1 | 5/2/5/10/4 | 15 | 2000/250 |
| `koj sergeant spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/5/6 | 11 | 1125/338 |
| `koj sergeant men at arms` | `infantry/light` | 60/1 | 8/1/3/5/4 | 11 | 1500/300 |
| `koj sergeant voulgiers` | `infantry/light` | 60/1 | 14/2/4/6/0 | 11 | 1500/300 |
| `koj armoured sergeants spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/12/6 | 14 | 1500/300 |
| `koj armoured men at arms` | `infantry/heavy` | 50/1 | 5/4/4/12/6 | 15 | 1750/350 |
| `koj templar brothers` | `infantry/spearmen` | 50/1 | 3/2/3/13/6 | 14 | 1600/350 |
| `koj knights dismounted secular` | `infantry/heavy` | 26/1 | 14/3/5/17/6 | 18 | 1500/350 |
| `koj knights dismounted surcoat` | `infantry/heavy` | 26/1 | 10/4/6/19/5 | 18 | 1500/350 |
| `koj knights dismounted jerusalem` | `infantry/spearmen` | 26/1 | 6/2/6/18/6 | 18 | 1500/350 |
| `koj dismounted templar` | `infantry/heavy` | 26/1 | 14/3/6/17/6 | 18 | 2000/400 |
| `koj knights dismounted templar` | `infantry/heavy` | 20/1 | 22/5/8/27/2 | 20 | 2000/450 |
| `koj knights dismounted hospitaler` | `infantry/heavy` | 26/1 | 14/3/5/17/6 | 18 | 2000/400 |
| `koj teutonic foot` | `infantry/heavy` | 20/1 | 10/5/7/20/6 | 20 | 2000/450 |
| `late knights hospitaller foot` | `infantry/heavy` | 20/1 | 16/4/5/22/3 | 20 | 2000/450 |
| `koj sergeant crossbowmen` | `infantry/missile` | 60/1 | 9/1/2/6/0 | 10 | 1125/500 |
| `turkopole archer` | `infantry/missile` | 60/1 | 5/1/3/5/3 | 7 | 1125/500 |
| `koj armoured sergeants crossbowmen` | `infantry/missile` | 50/1 | 11/2/3/12/4 | 14 | 1500/500 |
| `koj mounted sergeants` | `cavalry/light` | 30/1 | 4/9/3/6/4 | 12 | 1700/300 |
| `turkopole` | `cavalry/light` | 30/1 | 5/10/2/6/3 | 9 | 1875/563 |
| `koj mounted armoured sergeants` | `cavalry/light` | 30/1 | 4/9/4/3/6 | 12 | 1875/469 |
| `koj mounted hospitaler brothers` | `cavalry/light` | 30/1 | 4/9/3/3/6 | 12 | 1500/420 |
| `koj knights secular` | `cavalry/heavy` | 30/1 | 7/11/7/12/6 | 15 | 2500/556 |
| `koj knights surcoat` | `cavalry/heavy` | 26/1 | 9/13/8/14/4 | 16 | 2000/430 |
| `koj knights jerusalem` | `cavalry/heavy` | 20/1 | 12/16/9/15/8 | 21 | 2000/525 |
| `koj knights hospitaller` | `cavalry/heavy` | 26/1 | 9/14/6/15/4 | 19 | 2300/518 |
| `koj templars` | `cavalry/heavy` | 26/1 | 10/14/5/13/4 | 19 | 2300/518 |
| `koj knights templar` | `cavalry/heavy` | 20/1 | 12/16/9/17/4 | 21 | 2000/525 |
| `koj teutonic` | `cavalry/heavy` | 20/1 | 12/17/7/16/4 | 21 | 2000/525 |
| `late knights hospitaller` | `cavalry/heavy` | 20/1 | 12/17/7/16/4 | 21 | 2000/525 |
| `ere light spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 4 | 750/250 |
| `ere pikemen` | `infantry/spearmen` | 60/1 | 2/1/2/2/0 | 7 | 1000/300 |
| `ere medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/13/6 | 10 | 1250/300 |
| `ere medium swordsmen` | `infantry/light` | 50/1 | 7/2/4/10/6 | 10 | 1500/300 |
| `ere heavy swordsmen` | `infantry/heavy` | 40/1 | 9/4/6/12/6 | 16 | 1500/300 |
| `ere elite spearmen` | `infantry/spearmen` | 40/1 | 7/2/8/15/4 | 16 | 1600/375 |
| `ere elite varangian axemen` | `infantry/heavy` | 30/1 | 21/5/9/20/5 | 17 | 1600/375 |
| `ere archer` | `infantry/missile` | 60/1 | 5/1/3/3/0 | 3 | 1000/300 |
| `ere jav` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 3 | 850/250 |
| `ere heavy jav` | `infantry/spearmen` | 50/1 | 11/2/4/15/4 | 10 | 1500/375 |
| `ere jav cav` | `cavalry/light` | 30/1 | 11/5/2/3/1 | 7 | 1875/450 |
| `ere light ha` | `cavalry/missile` | 40/1 | 5/6/3/5/4 | 7 | 2250/675 |
| `ere medium lancer` | `cavalry/heavy` | 30/1 | 6/10/6/12/4 | 11 | 2100/450 |
| `ere kavalaroi` | `cavalry/heavy` | 26/1 | 8/13/9/13/5 | 16 | 2300/518 |
| `ere kataphractoi` | `cavalry/heavy` | 26/1 | 12/14/12/17/1 | 18 | 2300/604 |
| `ere proniarioi` | `cavalry/heavy` | 26/1 | 10/14/10/16/4 | 17 | 2300/604 |
| `armenian light spearmen` | `infantry/spearmen` | 60/1 | 2/1/4/7/4 | 9 | 850/200 |
| `armenian light axemen` | `infantry/light` | 60/1 | 12/2/3/5/0 | 6 | 1200/250 |
| `armenian medium javinfantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1500/375 |
| `armenian medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/5/15/4 | 12 | 1500/375 |
| `armenian dismounted aspet` | `infantry/spearmen` | 40/1 | 4/2/4/15/4 | 16 | 1500/375 |
| `armenian heavy infantry` | `infantry/heavy` | 40/1 | 11/5/6/14/4 | 16 | 1500/375 |
| `armenian dismounted javcav` | `infantry/heavy` | 40/1 | 11/3/6/14/4 | 16 | 1500/375 |
| `armenian dismounted nakharar` | `infantry/heavy` | 30/1 | 7/4/8/15/4 | 18 | 1125/280 |
| `armenia jav` | `infantry/missile` | 60/1 | 11/1/1/5/4 | 8 | 750/250 |
| `armenian light archers` | `infantry/missile` | 60/1 | 5/1/2/3/1 | 5 | 850/300 |
| `armenian medium archers` | `infantry/missile` | 60/1 | 5/1/4/7/4 | 8 | 1500/350 |
| `armenia light jav cav` | `cavalry/light` | 30/1 | 11/4/1/3/1 | 9 | 1500/450 |
| `armenian javcav` | `cavalry/missile` | 40/1 | 11/6/6/12/4 | 13 | 2000/600 |
| `armenian nakharar` | `cavalry/heavy` | 20/1 | 11/15/10/15/4 | 19 | 2000/600 |
| `georgian heavy spearmen` | `infantry/spearmen` | 50/1 | 3/2/5/15/4 | 13 | 1500/375 |
| `georgian mandaturi` | `infantry/light` | 50/1 | 9/2/5/12/4 | 13 | 1500/375 |
| `georgian medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1500/350 |
| `georgian medium swordsmen` | `infantry/heavy` | 50/1 | 9/3/5/15/4 | 16 | 1875/450 |
| `georgian dismounted heavy lancers` | `infantry/heavy` | 30/1 | 13/4/8/16/5 | 19 | 1500/280 |
| `georgian light archer` | `infantry/missile` | 60/1 | 5/1/3/5/0 | 6 | 1000/300 |
| `georgian heavy archer` | `infantry/missile` | 60/1 | 5/1/4/9/4 | 9 | 1600/450 |
| `georgian dismounted heavy horse archers` | `infantry/missile` | 50/1 | 5/2/7/12/4 | 15 | 1875/563 |
| `georgian light horse archers` | `cavalry/missile` | 40/1 | 5/6/3/3/0 | 7 | 1875/675 |
| `georgian medium lancers` | `cavalry/heavy` | 30/1 | 6/10/3/14/4 | 14 | 2100/470 |
| `georgian medium swordsmen cavalry` | `cavalry/heavy` | 26/1 | 8/13/7/14/4 | 18 | 2500/600 |
| `georgian heavy lancers` | `cavalry/heavy` | 20/1 | 10/16/10/15/4 | 20 | 2000/600 |
| `georgian heavy horse archers` | `cavalry/missile` | 30/1 | 5/7/7/12/4 | 18 | 2500/750 |
| `makuria tribal warriors` | `infantry/missile` | 60/1 | 11/1/0/4/3 | 7 | 650/225 |
| `makuria light spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 11 | 850/225 |
| `makuria padded spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/15/4 | 14 | 1250/280 |
| `makuria tribal macemen` | `infantry/light` | 50/1 | 16/3/1/11/0 | 14 | 1250/281 |
| `makuria beja swordsmen` | `infantry/heavy` | 40/1 | 11/3/4/14/4 | 16 | 1500/300 |
| `makuria knights swordsmen` | `infantry/heavy` | 30/1 | 22/6/6/21/0 | 20 | 1250/300 |
| `makuria levy longbowmen` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 7 | 1300/380 |
| `makuria light javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 7 | 1200/225 |
| `makuria padded archers` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 16 | 1600/400 |
| `makuria tribal cavalry` | `cavalry/light` | 30/1 | 11/2/0/3/3 | 8 | 1250/450 |
| `makuria light cavalry` | `cavalry/light` | 30/1 | 4/2/2/4/4 | 11 | 1550/470 |
| `makuria padded lancers` | `cavalry/light` | 30/1 | 6/10/4/12/4 | 15 | 2100/500 |
| `makuria beja cavalry` | `cavalry/light` | 26/1 | 8/5/4/11/4 | 18 | 2013/518 |
| `ayyubid ajnad spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/13/6 | 11 | 1500/320 |
| `ayyubid ajnad macemen` | `infantry/light` | 60/1 | 7/1/3/5/4 | 8 | 1500/300 |
| `ayyubid askari infantry` | `infantry/light` | 50/1 | 9/2/5/12/4 | 11 | 1500/400 |
| `ayyubid askari axemen` | `infantry/heavy` | 50/1 | 16/4/6/17/0 | 11 | 1900/500 |
| `ayyubid tawashi infantry` | `infantry/heavy` | 40/1 | 6/3/7/13/5 | 15 | 1500/375 |
| `ayyubid mamluk axemen` | `infantry/heavy` | 30/1 | 20/5/8/20/2 | 17 | 1900/300 |
| `ayyubid ajnad crossbowmen` | `infantry/missile` | 60/1 | 9/1/3/4/0 | 7 | 1500/460 |
| `ayyubid qara archer` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 11 | 2200/375 |
| `ayyubid mamluk archer` | `infantry/missile` | 40/1 | 5/2/8/12/4 | 15 | 2000/375 |
| `ayyubid ajnad cavalry` | `cavalry/light` | 30/1 | 4/10/3/3/6 | 6 | 1875/375 |
| `ayyubid qara cavalry archer` | `cavalry/missile` | 40/1 | 5/6/4/8/0 | 8 | 3000/650 |
| `ayyubid askari cavalry` | `cavalry/light` | 30/1 | 6/12/5/12/4 | 12 | 2200/650 |
| `ayyubid tawashi cavalry` | `cavalry/heavy` | 26/1 | 9/12/9/15/4 | 16 | 2300/604 |
| `ayyubid tawashi cavalry archer` | `cavalry/heavy` | 26/1 | 5/12/9/15/4 | 16 | 2300/690 |
| `ayyubid mamluk cavalry` | `cavalry/heavy` | 20/1 | 11/15/10/16/4 | 18 | 2500/450 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/6/4 | 6 | 750/225 |
| `ghazni spearmen` | `infantry/spearmen` | 60/1 | 4/1/4/7/4 | 9 | 1000/225 |
| `ghulam spearmen` | `infantry/spearmen` | 50/1 | 3/2/5/15/4 | 12 | 1650/280 |
| `daylami infantry` | `infantry/heavy` | 40/1 | 11/3/5/12/6 | 16 | 1500/375 |
| `daylami spearmen` | `infantry/spearmen` | 40/1 | 4/2/7/13/6 | 16 | 1500/375 |
| `ghazni archers` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 12 | 1550/470 |
| `ghulam heavy archer` | `infantry/heavy` | 40/1 | 5/3/6/13/5 | 16 | 2000/375 |
| `ghazni cavalry` | `cavalry/heavy` | 30/1 | 5/10/5/15/4 | 13 | 2300/500 |
| `ghulam mounted spearmen` | `cavalry/light` | 30/1 | 6/12/5/13/4 | 13 | 2800/470 |
| `ghulam mounted heavy archer` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 17 | 2800/600 |
| `levy af pashtun` | `infantry/light` | 60/1 | 7/1/2/5/4 | 9 | 750/250 |
| `levy af lashkar` | `infantry/light` | 50/1 | 9/2/4/12/4 | 12 | 1250/300 |
| `ghazi ghorid` | `infantry/light` | 60/1 | 2/2/0/4/3 | 6 | 750/225 |
| `ghazi medium` | `infantry/light` | 50/1 | 9/2/4/12/4 | 15 | 2000/375 |
| `ghazi heavy` | `infantry/heavy` | 26/1 | 20/4/7/23/0 | 16 | 1800/400 |
| `levy af noble javelinman` | `infantry/missile` | 50/1 | 11/2/6/12/4 | 12 | 1550/375 |
| `turkoman eastern light bowman` | `infantry/missile` | 60/1 | 5/1/1/4/1 | 8 | 850/300 |
| `turkoman eastern light javelinman` | `infantry/missile` | 60/1 | 11/1/1/4/1 | 8 | 750/225 |
| `turkoman eastern medium bowman` | `infantry/missile` | 50/1 | 5/2/5/11/0 | 12 | 1500/375 |
| `levy af lashkar ambusher` | `infantry/light` | 40/1 | 5/2/4/12/4 | 15 | 1500/350 |
| `turkoman eastern light horse archer` | `cavalry/missile` | 40/1 | 5/3/1/2/2 | 5 | 1700/550 |
| `turkoman eastern light javcav` | `cavalry/light` | 30/1 | 11/7/1/4/1 | 9 | 1500/450 |
| `levy af pashtun cavalry` | `cavalry/light` | 30/1 | 5/7/2/4/0 | 9 | 1500/450 |
| `turkoman eastern medium horse archer` | `cavalry/missile` | 40/1 | 5/7/5/12/0 | 13 | 2500/650 |
| `levy af noble javcav` | `cavalry/light` | 26/1 | 11/13/6/11/5 | 17 | 2013/518 |
| `kypchak dismounted medium lancers` | `infantry/spearmen` | 60/1 | 2/1/3/6/2 | 10 | 750/225 |
| `kypchak heavy axemen` | `infantry/heavy` | 40/1 | 6/4/6/14/4 | 17 | 1500/300 |
| `kypchak slavs swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/14/4 | 13 | 1563/281 |
| `kypchak slavs spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1563/281 |
| `turkoman northern light bowman` | `infantry/missile` | 60/1 | 5/1/1/3/1 | 6 | 1000/380 |
| `turkoman northern light javelinman` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 850/225 |
| `kypchak medium bowman` | `infantry/missile` | 50/1 | 5/2/3/11/0 | 13 | 1350/400 |
| `kypchak heavy bowman` | `infantry/missile` | 50/1 | 5/2/6/12/4 | 15 | 1800/450 |
| `turkoman northern light horse archer` | `cavalry/missile` | 40/1 | 5/3/1/3/1 | 9 | 1500/450 |
| `turkoman northern light javcav` | `cavalry/light` | 30/1 | 11/5/1/2/1 | 7 | 1350/375 |
| `kypchak medium horse archer` | `cavalry/missile` | 40/1 | 5/3/3/9/0 | 9 | 1875/563 |
| `kypchak medium lancers` | `cavalry/light` | 30/1 | 5/10/3/11/1 | 14 | 1500/420 |
| `kypchak heavy horse archer` | `cavalry/missile` | 30/1 | 5/7/6/12/4 | 18 | 2200/600 |
| `kypchak heavy lancers` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 18 | 2000/500 |
| `kypchak elite horse archer` | `cavalry/heavy` | 20/1 | 6/16/8/14/0 | 20 | 2000/525 |
| `kypchak elite lancers` | `cavalry/heavy` | 20/1 | 11/16/9/15/4 | 20 | 2000/450 |
| `kypchak slavs cavalry` | `cavalry/heavy` | 30/1 | 6/10/3/14/4 | 14 | 2100/450 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `clevy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 850/225 |
| `clevy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `clevy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `rajput medium spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/15/4 | 12 | 1400/350 |
| `rajput medium axemen` | `infantry/heavy` | 40/1 | 6/4/5/13/0 | 16 | 1500/375 |
| `rajput elite swordsmen` | `infantry/heavy` | 40/1 | 13/4/7/15/4 | 18 | 1750/375 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `clevy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `clevy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `levy in archers` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 12 | 1500/375 |
| `rajput javelinmen cavalry` | `cavalry/missile` | 40/1 | 11/4/1/4/3 | 6 | 1500/450 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `crajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `rajput elephant javelins` | `cavalry/heavy` | 22/1 | 11/3/3/7/0 | 12 | 2500/690 |
| `rajput elite elephant archers` | `cavalry/heavy` | 22/1 | 5/14/7/20/0 | 24 | 3100/950 |
| `rajput elite lancers` | `cavalry/heavy` | 20/1 | 11/14/9/16/4 | 19 | 2000/525 |
| `param scale archers` | `infantry/missile` | 50/1 | 5/2/4/11/2 | 12 | 1600/450 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `cparam spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `caux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/2 | 13 | 2200/500 |
| `caux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3000/800 |
| `param champ hwy inf` | `infantry/light` | 40/1 | 7/3/7/12/3 | 16 | 1500/375 |
| `param champ hwy cav` | `cavalry/heavy` | 20/1 | 10/14/7/16/3 | 19 | 2200/525 |
| `param champ eleph archer` | `cavalry/heavy` | 22/1 | 5/11/7/18/0 | 22 | 3000/850 |
| `param swordsmen` | `infantry/light` | 50/1 | 7/3/3/12/4 | 12 | 1600/375 |
| `koj knights secular mercs` | `cavalry/heavy` | 26/1 | 9/14/6/13/6 | 19 | 2875/800 |
| `turkopole mercs` | `cavalry/missile` | 40/1 | 5/4/3/5/3 | 10 | 2700/900 |
| `armenian medium archers mercs` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 12 | 2100/600 |
| `kypchak slavs swordsmen mercs` | `infantry/heavy` | 50/1 | 9/3/3/14/4 | 13 | 2200/550 |
| `georgian mandaturi mercs` | `infantry/light` | 40/1 | 11/2/6/12/4 | 13 | 2000/525 |
| `ere varangians` | `infantry/heavy` | 40/1 | 20/4/7/18/4 | 17 | 2500/750 |
| `rajput elephant javelins mercs` | `cavalry/light` | 22/1 | 11/3/2/5/0 | 12 | 3750/1125 |
| `turkoman eastern light horse archer mercs` | `cavalry/missile` | 40/1 | 5/1/1/3/2 | 9 | 3000/800 |
| `punjab javelin cavalry mercs` | `cavalry/light` | 30/1 | 11/3/1/3/4 | 6 | 2500/650 |
| `rajput axemen cavalry mercs` | `cavalry/light` | 30/1 | 5/6/3/5/2 | 10 | 2200/600 |
| `levy af pashtun cavalry mercs` | `cavalry/light` | 30/1 | 6/7/3/7/0 | 9 | 2200/600 |
| `cparam light cav` | `cavalry/light` | 30/1 | 6/9/4/12/2 | 13 | 2100/500 |
| `ghazi light` | `infantry/light` | 60/1 | 2/2/0/5/3 | 9 | 1500/300 |
| `daylami tribal spearmen mercs` | `infantry/spearmen` | 60/1 | 3/1/2/8/2 | 9 | 1500/350 |
| `levy af javelinmen mercs` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 1250/350 |
| `levy in archers mercs` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 12 | 1800/500 |
| `daylami tribesmen` | `infantry/missile` | 50/1 | 11/2/3/11/5 | 12 | 1800/500 |
| `levy in axemen mercs` | `infantry/light` | 60/1 | 2/2/0/4/4 | 6 | 1000/300 |
| `bado camels` | `cavalry/missile` | 40/1 | 5/4/4/10/0 | 11 | 3000/850 |
| `turkoman northern light javcav mercs` | `cavalry/light` | 30/1 | 11/3/1/2/1 | 7 | 2500/600 |
| `turkoman northern light horse archer mercs` | `cavalry/missile` | 40/1 | 5/1/1/2/1 | 6 | 3000/800 |
| `abbasid kurdish javelinmen mercs` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 1400/400 |
| `oman swordsmen mercs` | `infantry/light` | 50/1 | 9/2/2/12/3 | 11 | 2000/550 |
| `punjabi spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/4 | 9 | 1500/350 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux knights cav` | `cavalry/heavy` | 20/1 | 12/17/9/16/4 | 21 | 2000/525 |
| `aux christ religion inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african spearmen` | `infantry/spearmen` | 50/1 | 4/2/5/15/4 | 11 | 1300/350 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Liao Spearmen` | `infantry/spearmen` | 30/1 | 7/3/9/14/6 | 18 | 1500/350 |
| `Khitan Camel Cavalry` | `cavalry/light` | 30/1 | 6/11/5/12/2 | 13 | 2200/480 |
| `Khitan Infantry` | `infantry/spearmen` | 60/1 | 2/1/3/7/1 | 7 | 750/225 |
| `Uyghur Infantry` | `infantry/spearmen` | 50/1 | 3/2/4/13/3 | 12 | 1500/350 |
| `Uighur_Aux` | `cavalry/light` | 30/1 | 11/2/3/6/4 | 9 | 1500/400 |
| `naiman horse archers` | `cavalry/missile` | 40/1 | 5/3/5/9/3 | 12 | 2200/580 |
| `naiman archers` | `infantry/missile` | 50/1 | 5/2/5/9/3 | 12 | 1550/350 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Kara mounted warriors` | `cavalry/heavy` | 20/1 | 8/13/6/14/4 | 18 | 2000/525 |
| `Kara light warriors` | `infantry/spearmen` | 50/1 | 3/1/5/10/4 | 13 | 1500/350 |
| `Kara light mounted warriors` | `cavalry/light` | 30/1 | 6/11/4/13/4 | 13 | 2200/470 |
| `Khitan Horse Heavy Archers` | `cavalry/missile` | 30/1 | 5/9/8/16/1 | 17 | 2300/700 |
| `Khitan Noblemen` | `cavalry/heavy` | 30/1 | 11/16/9/16/1 | 18 | 2300/600 |
| `khitan crossbowmen` | `infantry/missile` | 40/1 | 9/1/4/9/0 | 13 | 1300/400 |
| `Khitan dism nobles` | `infantry/heavy` | 30/1 | 8/4/6/15/4 | 17 | 1300/300 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `cTibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `Seljuk Bg lance` | `cavalry/heavy` | 15/1 | 5/5/8/14/4 | 18 | 2000/330 |
| `Seljuk Bg` | `cavalry/missile` | 26/1 | 5/5/7/15/4 | 16 | 2875/604 |
| `turks horse archers` | `cavalry/missile` | 40/1 | 5/6/3/6/2 | 10 | 2100/600 |
| `turkoman tribal swordsmen` | `infantry/light` | 50/1 | 7/1/5/3/3 | 8 | 1000/275 |
| `dismounted steppe archers` | `infantry/missile` | 50/1 | 5/6/4/9/3 | 11 | 1300/400 |
| `Anatolian Infantry` | `infantry/missile` | 60/1 | 5/1/4/5/3 | 8 | 1500/375 |
| `mounted steppe archers` | `cavalry/missile` | 40/1 | 5/6/4/11/3 | 11 | 2400/675 |
| `mushat al daylam` | `infantry/light` | 60/1 | 11/1/3/6/3 | 7 | 850/225 |
| `fursan el arab` | `infantry/light` | 50/1 | 3/1/4/9/3 | 10 | 1250/300 |
| `mounted fursan el arab` | `cavalry/light` | 30/1 | 4/10/4/9/3 | 10 | 1900/500 |
| `ansar warriors` | `infantry/heavy` | 30/1 | 9/3/5/15/5 | 16 | 1300/300 |
| `ansar archers` | `infantry/missile` | 40/1 | 5/5/4/10/4 | 15 | 2000/375 |
| `mounted ansar warriors` | `cavalry/heavy` | 20/1 | 10/8/8/14/4 | 16 | 2000/525 |
| `al ashir` | `infantry/missile` | 50/1 | 5/2/3/9/0 | 9 | 1300/400 |
| `kurdish swordsmen` | `infantry/heavy` | 50/1 | 9/3/6/14/3 | 12 | 1600/400 |
| `azeri swordsmen` | `infantry/heavy` | 30/1 | 9/3/6/12/4 | 16 | 1125/300 |
| `azeri cavalry` | `cavalry/heavy` | 26/1 | 10/6/8/14/4 | 16 | 2400/650 |
| `zaidi taberstanis` | `infantry/light` | 60/1 | 11/1/2/5/2 | 9 | 950/225 |
| `mounted zaidi taberstanis` | `cavalry/light` | 30/1 | 11/2/3/9/2 | 12 | 1800/500 |
| `seljuk ghulam lance` | `cavalry/heavy` | 26/1 | 8/12/6/14/4 | 18 | 2900/500 |
| `seljuk rum lancers` | `cavalry/heavy` | 20/1 | 7/14/8/14/4 | 18 | 2000/525 |
| `rus nov bodyguard cav sp` | `cavalry/heavy` | 10/1 | 10/16/8/17/4 | 17 | 1500/300 |
| `rus armored sp` | `infantry/spearmen` | 50/1 | 4/2/6/14/4 | 13 | 1500/375 |
| `rus suz militia junior` | `infantry/missile` | 60/1 | 5/1/3/4/0 | 9 | 1000/300 |
| `rus suz militia junior axe` | `infantry/light` | 60/1 | 3/2/3/6/1 | 9 | 750/225 |
| `suz militia senior` | `infantry/heavy` | 50/1 | 7/2/7/13/5 | 14 | 1500/300 |
| `rostov boyars` | `infantry/heavy` | 30/1 | 20/5/8/20/2 | 17 | 1500/330 |
| `rus suz vitjaz cav` | `cavalry/heavy` | 26/1 | 11/16/10/15/4 | 19 | 2400/600 |
| `rus suz militia senior` | `infantry/spearmen` | 60/1 | 3/2/3/9/4 | 10 | 1000/250 |
| `rus suz bodyguard` | `infantry/heavy` | 30/1 | 6/3/9/17/4 | 18 | 1600/375 |
| `rus suz druz junior` | `infantry/missile` | 40/1 | 5/7/6/16/3 | 15 | 1500/450 |
| `rus suz druz junior cav` | `cavalry/missile` | 30/1 | 5/7/6/16/3 | 16 | 2500/700 |
| `rus monahi` | `cavalry/heavy` | 30/1 | 6/9/6/11/4 | 12 | 2200/500 |
| `alan druzhina aldarov` | `cavalry/missile` | 26/1 | 5/5/6/14/4 | 17 | 2300/600 |
| `alan aldary` | `cavalry/light` | 30/1 | 6/12/5/13/4 | 13 | 2200/570 |
| `cum druz han cav` | `cavalry/heavy` | 20/1 | 8/14/9/15/4 | 20 | 2000/525 |
| `cum druz bek` | `infantry/missile` | 40/1 | 5/2/5/9/3 | 13 | 1500/375 |
| `cum militia` | `infantry/missile` | 50/1 | 5/3/3/4/2 | 9 | 1250/320 |
| `cum kosog axe` | `infantry/light` | 60/1 | 2/2/2/4/3 | 6 | 750/225 |
| `cum druz han` | `infantry/spearmen` | 30/1 | 6/2/7/13/6 | 16 | 1500/350 |
| `sib junior militia` | `infantry/missile` | 50/1 | 5/2/7/9/0 | 13 | 1500/400 |
| `sib senior militia` | `infantry/spearmen` | 50/1 | 3/2/8/13/0 | 13 | 1350/320 |
| `cum militia cav` | `cavalry/missile` | 40/1 | 5/3/6/6/3 | 9 | 2100/450 |
| `cum druz bek cav` | `cavalry/missile` | 40/1 | 5/7/5/11/3 | 13 | 2600/456 |
| `cum bodyguard kog cav` | `cavalry/heavy` | 10/1 | 10/14/10/18/4 | 17 | 1500/300 |
| `bulgar militia senior` | `infantry/spearmen` | 60/1 | 3/2/3/9/3 | 11 | 1500/350 |
| `bulgar militia cav senior` | `cavalry/light` | 30/1 | 6/9/4/9/3 | 12 | 1850/500 |
| `Armored Horsearchers` | `cavalry/missile` | 20/1 | 5/5/9/15/4 | 18 | 2300/700 |
| `Kwarezmian Cavalry` | `cavalry/heavy` | 20/1 | 10/16/9/15/5 | 18 | 2000/600 |
| `Persian Archers` | `infantry/missile` | 30/1 | 5/2/6/12/4 | 16 | 1350/350 |
| `bodyguard bolghars` | `cavalry/missile` | 15/1 | 5/4/10/16/4 | 17 | 2000/450 |

</details>

<details><summary><code>spain</code>（88 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard khwarezm` | `cavalry/missile` | 15/1 | 5/6/10/17/1 | 17 | 2500/400 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 1500/300 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `turkoman light bowman` | `infantry/missile` | 60/1 | 5/1/1/3/1 | 6 | 850/350 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `persian spearmen` | `infantry/spearmen` | 50/1 | 3/2/4/11/4 | 12 | 1250/280 |
| `persian swordsmen` | `infantry/heavy` | 40/1 | 11/3/7/14/4 | 16 | 1250/375 |
| `daylami heavy` | `infantry/heavy` | 30/1 | 11/4/7/13/6 | 18 | 1125/281 |
| `daylami assault` | `infantry/heavy` | 30/1 | 20/5/8/20/0 | 18 | 1500/330 |
| `persian archer` | `infantry/missile` | 50/1 | 5/2/4/11/0 | 12 | 1550/470 |
| `persian lancers` | `cavalry/light` | 30/1 | 6/12/6/13/4 | 13 | 1875/563 |
| `khwarezm heavy lancers` | `cavalry/heavy` | 20/1 | 11/14/10/16/4 | 19 | 2500/450 |
| `khwarezm heavy cavalry` | `cavalry/heavy` | 20/1 | 6/14/10/17/0 | 20 | 2500/525 |
| `khwarezm fullcat lancer` | `cavalry/heavy` | 20/1 | 11/14/10/18/4 | 20 | 2600/500 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/6/4 | 6 | 750/225 |
| `daylami infantry` | `infantry/heavy` | 40/1 | 11/3/5/12/6 | 16 | 1500/375 |
| `turkoman eastern medium bowman` | `infantry/missile` | 50/1 | 5/2/5/11/0 | 12 | 1500/375 |
| `turkoman eastern medium horse archer` | `cavalry/missile` | 40/1 | 5/7/5/12/0 | 13 | 2500/650 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `daylami tribal spearmen mercs` | `infantry/spearmen` | 60/1 | 3/1/2/8/2 | 9 | 1500/350 |
| `levy af javelinmen mercs` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 1250/350 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>timurids</code>（88 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `turkoman heavy macemen` | `infantry/light` | 50/1 | 4/2/5/12/4 | 13 | 1560/375 |
| `turkoman heavy archer cavalry regular bow` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/563 |
| `turks janissary infantry` | `infantry/heavy` | 50/1 | 9/3/4/13/4 | 16 | 1875/450 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `ayyubid askari infantry` | `infantry/light` | 50/1 | 9/2/5/12/4 | 11 | 1500/400 |
| `ayyubid askari cavalry` | `cavalry/light` | 30/1 | 6/12/5/12/4 | 12 | 2200/650 |
| `ayyubid tawashi cavalry` | `cavalry/heavy` | 26/1 | 9/12/9/15/4 | 16 | 2300/604 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `Seljuk Bg lance` | `cavalry/heavy` | 15/1 | 5/5/8/14/4 | 18 | 2000/330 |
| `Seljuk Bg` | `cavalry/missile` | 26/1 | 5/5/7/15/4 | 16 | 2875/604 |
| `turks horse archers` | `cavalry/missile` | 40/1 | 5/6/3/6/2 | 10 | 2100/600 |
| `mushat al daylam` | `infantry/light` | 60/1 | 11/1/3/6/3 | 7 | 850/225 |
| `fursan el arab` | `infantry/light` | 50/1 | 3/1/4/9/3 | 10 | 1250/300 |
| `mounted fursan el arab` | `cavalry/light` | 30/1 | 4/10/4/9/3 | 10 | 1900/500 |
| `ansar warriors` | `infantry/heavy` | 30/1 | 9/3/5/15/5 | 16 | 1300/300 |
| `ansar archers` | `infantry/missile` | 40/1 | 5/5/4/10/4 | 15 | 2000/375 |
| `mounted ansar warriors` | `cavalry/heavy` | 20/1 | 10/8/8/14/4 | 16 | 2000/525 |
| `al ashir` | `infantry/missile` | 50/1 | 5/2/3/9/0 | 9 | 1300/400 |
| `kurdish swordsmen` | `infantry/heavy` | 50/1 | 9/3/6/14/3 | 12 | 1600/400 |

</details>

<details><summary><code>turks</code>（98 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard turks` | `cavalry/heavy` | 10/1 | 8/14/10/18/4 | 17 | 1500/300 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulams elite` | `cavalry/heavy` | 20/1 | 10/14/10/15/4 | 20 | 2500/450 |
| `ghulams elite ha` | `cavalry/heavy` | 20/1 | 5/14/10/15/4 | 20 | 2500/525 |
| `ghulams heavy` | `cavalry/heavy` | 26/1 | 8/11/8/14/4 | 18 | 2875/517 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam medium ha` | `cavalry/missile` | 30/1 | 5/5/6/12/4 | 18 | 3125/656 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `Naffatun` | `infantry/missile` | 20/1 | 18/1/2/4/0 | 8 | 900/300 |
| `customlevy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 750/150 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `turkoman medium swordsmen` | `infantry/light` | 60/1 | 7/1/4/4/1 | 10 | 1000/280 |
| `turkoman heavy macemen` | `infantry/light` | 50/1 | 4/2/5/12/4 | 13 | 1560/375 |
| `turkoman medium bowman` | `infantry/missile` | 50/1 | 5/1/5/7/3 | 10 | 1300/375 |
| `turkoman heavy bowman` | `infantry/missile` | 50/1 | 5/2/5/12/4 | 15 | 1550/375 |
| `turkoman light swordsmen cavalry` | `cavalry/light` | 30/1 | 5/3/1/3/1 | 10 | 1550/470 |
| `turkoman light archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman light archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 1875/563 |
| `turkoman medium archer cavalry regular bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman medium archer cavalry close bow` | `cavalry/missile` | 40/1 | 5/2/3/12/4 | 13 | 2625/563 |
| `turkoman heavy archer cavalry regular bow` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/563 |
| `turks ghazis` | `infantry/light` | 60/1 | 1/2/1/5/4 | 10 | 850/225 |
| `turks janissary infantry` | `infantry/heavy` | 50/1 | 9/3/4/13/4 | 16 | 1875/450 |
| `turkish spearmen` | `infantry/spearmen` | 60/1 | 3/1/7/15/4 | 17 | 850/225 |
| `turks medium javelinmen` | `infantry/missile` | 60/1 | 11/1/3/5/4 | 9 | 850/225 |
| `turks azabs` | `infantry/missile` | 60/1 | 11/1/1/5/4 | 9 | 850/225 |
| `turkoman medium crossbowman` | `infantry/missile` | 50/1 | 9/2/4/11/1 | 13 | 1250/375 |
| `turks medium javcav` | `cavalry/light` | 30/1 | 11/8/3/12/4 | 14 | 1550/470 |
| `turks sipahi horse archers` | `cavalry/missile` | 40/1 | 5/5/10/11/0 | 16 | 2600/550 |
| `turks timariot lancers` | `cavalry/light` | 30/1 | 4/6/3/5/4 | 13 | 2200/500 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |
| `seljuk rum lancers` | `cavalry/heavy` | 20/1 | 7/14/8/14/4 | 18 | 2000/525 |

</details>

<details><summary><code>venice</code>（93 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard ghazni` | `cavalry/heavy` | 10/1 | 10/16/9/17/4 | 16 | 2000/250 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `ghulam medium cavalry` | `cavalry/heavy` | 26/1 | 8/11/6/14/4 | 18 | 2875/518 |
| `ghulam medium ha` | `cavalry/missile` | 30/1 | 5/5/6/12/4 | 18 | 3125/656 |
| `ghulam junior cavalry` | `cavalry/light` | 30/1 | 6/8/4/13/4 | 14 | 2812/563 |
| `ghulam junior ha` | `cavalry/missile` | 40/1 | 5/5/4/13/4 | 14 | 3375/675 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `daylami tribal spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/6/4 | 6 | 750/225 |
| `ghazni spearmen` | `infantry/spearmen` | 60/1 | 4/1/4/7/4 | 9 | 1000/225 |
| `ghulam spearmen` | `infantry/spearmen` | 50/1 | 3/2/5/15/4 | 12 | 1650/280 |
| `daylami infantry` | `infantry/heavy` | 40/1 | 11/3/5/12/6 | 16 | 1500/375 |
| `daylami spearmen` | `infantry/spearmen` | 40/1 | 4/2/7/13/6 | 16 | 1500/375 |
| `ghazni heavy spearmen` | `infantry/spearmen` | 30/1 | 7/3/6/15/4 | 18 | 1500/300 |
| `ghazni archers` | `infantry/missile` | 50/1 | 5/2/4/12/4 | 12 | 1550/470 |
| `ghulam heavy archer` | `infantry/heavy` | 40/1 | 5/3/6/13/5 | 16 | 2000/375 |
| `ghazni cavalry` | `cavalry/heavy` | 30/1 | 5/10/5/15/4 | 13 | 2300/500 |
| `ghulam mounted spearmen` | `cavalry/light` | 30/1 | 6/12/5/13/4 | 13 | 2800/470 |
| `ghulam mounted heavy archer` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 17 | 2800/600 |
| `ghazni heavy lancer` | `cavalry/heavy` | 20/1 | 11/16/10/15/4 | 19 | 2000/525 |
| `turkoman eastern light bowman` | `infantry/missile` | 60/1 | 5/1/1/4/1 | 8 | 850/300 |
| `turkoman eastern light horse archer` | `cavalry/missile` | 40/1 | 5/3/1/2/2 | 5 | 1700/550 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `rajput elephant javelins mercs` | `cavalry/light` | 22/1 | 11/3/2/5/0 | 12 | 3750/1125 |
| `turkoman eastern light horse archer mercs` | `cavalry/missile` | 40/1 | 5/1/1/3/2 | 9 | 3000/800 |
| `daylami tribal spearmen mercs` | `infantry/spearmen` | 60/1 | 3/1/2/8/2 | 9 | 1500/350 |
| `levy af javelinmen mercs` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 1250/350 |
| `daylami tribesmen` | `infantry/missile` | 50/1 | 11/2/3/11/5 | 12 | 1800/500 |
| `punjabi spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/4 | 9 | 1500/350 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `aux arab relig inf` | `infantry/spearmen` | 40/1 | 5/2/5/13/4 | 15 | 1600/400 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `aor african swords` | `infantry/light` | 50/1 | 11/2/5/12/4 | 11 | 1600/350 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>

<details><summary><code>yemen</code>（82 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `bodyguard yemen` | `cavalry/heavy` | 10/1 | 10/13/10/10/8 | 18 | 1500/300 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 15 | 2500/500 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 1500/300 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 2000/400 |
| `bc ballista` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 1500/375 |
| `bc catapult` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 2500/425 |
| `bc trebuchet` | `siege/missile` | 16/1 | 1/1/1/1/0 | 6 | 3500/525 |
| `makuria levy spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/7/4 | 11 | 750/225 |
| `imamah infantry` | `infantry/spearmen` | 60/1 | 2/1/1/6/3 | 7 | 1500/338 |
| `imamah heavy infantry` | `infantry/spearmen` | 40/1 | 4/3/4/10/4 | 15 | 1875/450 |
| `al rajalah` | `infantry/light` | 40/1 | 11/2/4/12/4 | 15 | 1250/375 |
| `tihami warriors` | `infantry/light` | 50/1 | 9/2/2/8/0 | 11 | 850/200 |
| `kindah` | `infantry/light` | 60/1 | 6/2/0/8/0 | 6 | 1000/200 |
| `mathahj` | `infantry/missile` | 60/1 | 11/1/3/5/4 | 9 | 1000/325 |
| `yafea` | `infantry/missile` | 60/1 | 5/1/3/3/0 | 4 | 750/350 |
| `al ahbash` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1600/225 |
| `zubaid` | `cavalry/light` | 30/1 | 6/10/4/6/6 | 9 | 1500/470 |
| `yemeni nobles` | `cavalry/light` | 26/1 | 10/13/10/10/8 | 16 | 2300/550 |
| `al fursan` | `cavalry/light` | 26/1 | 6/12/5/9/4 | 13 | 2000/480 |
| `hamadan` | `cavalry/light` | 30/1 | 6/10/4/8/6 | 9 | 1600/469 |
| `khawalan` | `cavalry/missile` | 30/1 | 11/3/6/8/0 | 9 | 1450/400 |
| `nahid` | `cavalry/missile` | 40/1 | 5/4/5/10/3 | 13 | 2000/675 |
| `al mahrah` | `cavalry/missile` | 40/1 | 5/4/5/8/0 | 9 | 1875/500 |
| `punjab sindh spearmen` | `infantry/spearmen` | 60/1 | 2/1/1/6/4 | 6 | 850/250 |
| `levy in axemen` | `infantry/light` | 60/1 | 1/2/0/5/4 | 9 | 850/250 |
| `sindh medium infantry` | `infantry/light` | 50/1 | 11/2/5/12/4 | 12 | 1250/375 |
| `punjab javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 850/250 |
| `rajput noble cavalry archer` | `cavalry/missile` | 40/1 | 5/5/7/11/1 | 15 | 2900/800 |
| `levy in light spearmen` | `infantry/spearmen` | 60/1 | 2/1/0/4/6 | 6 | 750/225 |
| `levy in spearmen` | `infantry/spearmen` | 60/1 | 2/1/3/7/4 | 9 | 950/250 |
| `levy in swordsmen` | `infantry/light` | 50/1 | 9/2/3/12/4 | 12 | 1500/350 |
| `levy in light archers` | `infantry/missile` | 60/1 | 5/1/0/3/0 | 5 | 750/275 |
| `levy in javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/2 | 5 | 750/225 |
| `rajput elephant archers` | `cavalry/heavy` | 22/1 | 5/5/4/14/0 | 15 | 3000/850 |
| `param spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 12 | 1250/300 |
| `param light cav` | `cavalry/light` | 30/1 | 6/8/4/11/2 | 13 | 2100/450 |
| `aux arabreligios` | `cavalry/heavy` | 20/1 | 10/14/8/15/4 | 18 | 2000/525 |
| `aux n ind noble cav` | `cavalry/light` | 30/1 | 6/8/5/11/1 | 13 | 2500/600 |
| `aux south ind eleph archer` | `cavalry/heavy` | 22/1 | 5/8/7/14/0 | 19 | 3100/900 |
| `levy an spearmen` | `infantry/spearmen` | 60/1 | 2/1/2/7/4 | 10 | 800/250 |
| `aor anatolian horsearcher` | `cavalry/missile` | 40/1 | 5/1/1/3/1 | 9 | 2000/500 |
| `aor anatolian axmen` | `infantry/light` | 50/1 | 4/3/3/11/2 | 13 | 1300/350 |
| `aor anatolian nobles` | `cavalry/missile` | 30/1 | 5/2/5/11/4 | 17 | 2500/650 |
| `ere light lancer` | `cavalry/heavy` | 30/1 | 8/13/5/13/4 | 15 | 2500/650 |
| `aor armenian axmen` | `infantry/light` | 60/1 | 3/2/2/5/2 | 9 | 750/225 |
| `levy an archers` | `infantry/missile` | 60/1 | 5/1/2/4/0 | 9 | 950/250 |
| `aor armenian swordsmen` | `infantry/heavy` | 50/1 | 9/3/3/12/2 | 12 | 1600/450 |
| `aor armenian nobles` | `cavalry/missile` | 30/1 | 5/6/5/12/3 | 17 | 2500/750 |
| `aor steppe horsearcher` | `cavalry/missile` | 40/1 | 5/1/3/7/1 | 9 | 2250/800 |
| `aor steppe cav` | `cavalry/light` | 30/1 | 6/10/3/11/1 | 14 | 1900/560 |
| `aor steppe nobles` | `cavalry/heavy` | 26/1 | 5/13/8/14/3 | 18 | 2300/700 |
| `aor trasc javelin` | `infantry/missile` | 60/1 | 11/1/1/3/1 | 6 | 950/300 |
| `aor trans archer` | `infantry/missile` | 60/1 | 5/1/3/6/0 | 9 | 1300/350 |
| `aor trasc spearmen` | `infantry/spearmen` | 50/1 | 3/2/3/15/4 | 13 | 1800/470 |
| `aor trans nobles` | `cavalry/heavy` | 26/1 | 5/13/6/14/4 | 18 | 2300/700 |
| `aux arab spearmen` | `infantry/spearmen` | 60/1 | 3/1/2/7/3 | 7 | 750/225 |
| `aux arab archer` | `infantry/missile` | 60/1 | 5/1/3/3/2 | 5 | 1000/325 |
| `aux arab clubmen` | `infantry/light` | 60/1 | 7/1/3/8/3 | 9 | 1200/350 |
| `aux arab lcav` | `cavalry/light` | 30/1 | 6/12/3/12/4 | 12 | 2000/550 |
| `aor syrian nobles` | `cavalry/light` | 26/1 | 7/13/3/12/4 | 16 | 2300/600 |
| `aor iraq javelinmen` | `infantry/missile` | 60/1 | 11/1/2/4/4 | 4 | 900/250 |
| `aux arab swordsmen` | `infantry/heavy` | 50/1 | 9/3/8/14/4 | 12 | 1800/480 |
| `aor iraq nobles` | `cavalry/heavy` | 26/1 | 9/10/5/14/4 | 17 | 2300/600 |
| `aor arabian camelriders` | `cavalry/light` | 30/1 | 6/9/2/10/1 | 11 | 1850/520 |
| `aor arabian nobles` | `cavalry/light` | 26/1 | 12/13/3/12/4 | 16 | 2200/600 |
| `levy af javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/3 | 5 | 900/225 |
| `levy pe archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af hillmen` | `infantry/light` | 60/1 | 2/2/1/5/4 | 9 | 750/225 |
| `aor iranian archers` | `cavalry/missile` | 40/1 | 5/4/2/11/2 | 12 | 2250/750 |
| `aor iranian nobles` | `cavalry/heavy` | 26/1 | 8/13/6/14/4 | 17 | 2400/650 |
| `levy pe javelinmen` | `infantry/missile` | 60/1 | 11/1/1/4/4 | 5 | 900/250 |
| `levy af archers` | `infantry/missile` | 60/1 | 5/1/1/4/0 | 8 | 1000/300 |
| `levy af axemen` | `infantry/light` | 60/1 | 14/2/1/7/0 | 9 | 1300/250 |
| `aor khorosan swordsmen` | `infantry/light` | 50/1 | 9/2/2/12/4 | 12 | 1600/350 |
| `aor khorasan nobles` | `cavalry/heavy` | 26/1 | 8/10/5/14/4 | 17 | 2200/650 |
| `makuria levy javelinmen` | `infantry/missile` | 60/1 | 11/1/0/3/0 | 7 | 850/225 |
| `indian noble cavalry archer` | `cavalry/missile` | 30/1 | 5/5/7/11/1 | 17 | 2600/750 |
| `sindh javelin infantry` | `infantry/heavy` | 50/1 | 11/3/5/14/4 | 12 | 1600/375 |
| `kara archers` | `infantry/missile` | 60/1 | 5/2/3/6/0 | 9 | 900/300 |
| `mounted kara archers` | `cavalry/missile` | 40/1 | 5/4/2/6/0 | 10 | 1600/480 |
| `Uighur infantry` | `infantry/light` | 60/1 | 11/2/3/6/4 | 9 | 900/225 |
| `Tibetan Heavy Cav` | `cavalry/heavy` | 20/1 | 9/12/6/15/6 | 18 | 2200/525 |

</details>
