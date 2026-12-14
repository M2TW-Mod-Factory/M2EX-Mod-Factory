# Sigh of Empire: Steam & Steel Edition

- **來源路徑**: `/tmp/m2ex_inbox_digest/sigh_of_empire_steam_steel_edition`
- **CAS 入庫狀態**: `sigh_of_empire@1.0`（100% 可還原；47,748 檔 / 24.32 GB / 去重省 16.29 GB / 驗證 21,514 物件 / 索引 `sigh_of_empire@1.0.json`）
- **檔案識別 (`slug`)**: `sigh_of_empire_steam_steel_edition`
- **規模概覽**: 勢力 **24** | 建築線 **64** | 兵種 **500** | `campaign_script` **4** 份（共 **214** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 4 份)
#### `soe/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **4253** | `monitor_event`: **169** | Counters: **3** | `historic_event`: **79** | `spawn_army`: **88** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (155), `PreFactionTurnStart` (5), `FactionTurnEnd` (3), `EventCounter` (3), `BuildingCompleted` (1)
- 歷史事件範例: `BATTLE_BANG_BO`, `BATTLE_DONG_DANG`, `BATTLE_FUZHOU`, `BATTLE_GIA_CUC`, `BATTLE_JIULIANCHENG`, `BATTLE_JIULIANCHENG_AFTERMATH`, `BATTLE_KEELUNG_TAMSUI`, `BATTLE_LANGFANG`, `BATTLE_LUSHUNKOU`, `BATTLE_LUSHUNKOU_MASSACRE`, `BATTLE_OF_FUJIAN`, `BATTLE_OF_INLONG_RIVER`, `BATTLE_PYONGYANG_AFTERMATH`, `BATTLE_TAKU_FORT`, `BATTLE_WEIHAIWEI`, `BATTLE_YINGKOU`, `CHINESE_EDUCATION_MISSION`, `CHINESE_EDUCATION_MISSION_FILM`, `CIXI_COUP`, `COURBET_DEATH`, `DEATH_LAI_WENGUANG`, `DEATH_ZHANG_GUOLIANG`, `DINGYUAN_ARRIVES`, `DINGYUAN_LAUNCHED_FILM`, `DINGYUAN_SUSPENDED` ... (+54)
- 計數器範例: `Suzhou`, `beijing`, `month`

#### `soe/data/world/maps/campaign/custom/revolution/campaign_script.txt`
- 行數: **65** | `monitor_event`: **3** | Counters: **1** | `historic_event`: **1** | `spawn_army`: **0** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (2), `FactionTurnEnd` (1)
- 歷史事件範例: `script_test`
- 計數器範例: `month`

#### `soe/data/world/maps/campaign/imperial_campaign/新建文件夹/campaign_script.txt`
- 行數: **1214** | `monitor_event`: **21** | Counters: **3** | `historic_event`: **3** | `spawn_army`: **23** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (10), `EventCounter` (4), `FactionTurnEnd` (3), `PreFactionTurnStart` (2)
- 歷史事件範例: `TOUMINGZHUANG`, `YUANMINGYUAN`, `script_test`
- 計數器範例: `Suzhou`, `beijing`, `month`

#### `soe/data/world/maps/campaign/custom/revolution/新建文件夹/campaign_script.txt`
- 行數: **1214** | `monitor_event`: **21** | Counters: **3** | `historic_event`: **3** | `spawn_army`: **23** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (10), `EventCounter` (4), `FactionTurnEnd` (3), `PreFactionTurnStart` (2)
- 歷史事件範例: `TOUMINGZHUANG`, `YUANMINGYUAN`, `script_test`
- 計數器範例: `Suzhou`, `beijing`, `month`

### 其他腳本與事件檔
- `descr_events.txt` (2): `soe/data/world/maps/campaign/imperial_campaign/descr_events.txt`, `soe/data/world/maps/campaign/custom/revolution/descr_events.txt`
- `.py` (5): `soe/data/animations/GOAT/GameObjectApplicationLibrary_v1_1.py`, `soe/data/animations/GOAT/GameObjectApplicationToolbox_v1_1.py`, `soe/data/animations/GOAT/animationlibrary.py`, `soe/data/animations/GOAT/animationutilities.py`, `soe/data/text/strings_bin_converter.py`

---

## 2. 勢力 (Factions)

來源：`soe/data/descr_sm_factions.txt`（共 **24** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `england, spawned_on_event` | `middle_eastern` | `orthodox` | True | True |
| `france, spawned_on_event` | `middle_eastern` | `orthodox` | True | True |
| `hre` | `northern_european` | `catholic` | False | True |
| `spain, spawned_on_event` | `northern_european` | `islam` | True | True |
| `venice` | `middle_eastern` | `orthodox` | False | True |
| `sicily, spawned_on_event` | `northern_european` | `islam` | True | True |
| `milan, spawned_on_event` | `eastern_european` | `catholic` | True | True |
| `scotland` | `greek` | `catholic` | True | True |
| `byzantium` | `southern_european` | `islam` | True | True |
| `russia, spawned_on_event` | `middle_eastern` | `orthodox` | True | True |
| `moors` | `southern_european` | `islam` | True | True |
| `turks` | `southern_european` | `islam` | True | True |
| `egypt` | `middle_eastern` | `islam` | False | True |
| `denmark` | `northern_european` | `catholic` | False | True |
| `portugal` | `southern_european` | `catholic` | False | True |
| `poland` | `eastern_european` | `catholic` | False | True |
| `hungary, spawned_on_event` | `middle_eastern` | `orthodox` | True | True |
| `papal_states` | `eastern_european` | `catholic` | True | False |
| `aztecs, spawned_on_event` | `mesoamerican` | `orthodox` | True | True |
| `mongols` | `southern_european` | `islam` | True | True |
| `timurids` | `mesoamerican` | `islam` | False | True |
| `normans` | `northern_european` | `catholic` | False | True |
| `saxons` | `northern_european` | `catholic` | False | True |
| `slave` | `greek` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `soe/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1855 summer` | 結束: `1949 winter` | 時間比例: `0.25`
- 可玩勢力 (10): `milan`, `moors`, `mongols`, `byzantium`, `turks`, `papal_states`, `scotland`, `france`, `england`, `russia`
- 不可玩勢力 (7): `slave`, `saxons`, `aztecs`, `sicily`, `portugal`, `spain`, `hungary`
- 初始城鎮數: `byzantium`:39, `slave`:27, `scotland`:14, `papal_states`:12, `turks`:10, `mongols`:9, `milan`:6, `moors`:3, `russia`:1, `england`:1, `france`:1, `saxons`:0, `aztecs`:0, `sicily`:0, `hungary`:0, `portugal`:0, `spain`:0

#### `soe/data/world/maps/campaign/custom/revolution/descr_strat.txt`
- 起始: `1910 summer` | 結束: `1949 winter` | 時間比例: `0.25`
- 可玩勢力 (8): `mongols`, `byzantium`, `aztecs`, `france`, `england`, `russia`, `sicily`, `spain`
- 不可玩勢力 (9): `milan`, `moors`, `slave`, `saxons`, `turks`, `papal_states`, `scotland`, `portugal`, `hungary`
- 初始城鎮數: `byzantium`:58, `slave`:26, `sicily`:14, `spain`:10, `mongols`:9, `aztecs`:3, `russia`:1, `england`:1, `france`:1, `saxons`:0, `hungary`:0, `papal_states`:0, `milan`:0, `portugal`:0, `moors`:0, `scotland`:0, `turks`:0

#### `soe/data/world/maps/campaign/imperial_campaign/新建文件夹/descr_strat.txt`
- 起始: `1855 summer` | 結束: `1949 winter` | 時間比例: `0.25`
- 可玩勢力 (9): `milan`, `moors`, `mongols`, `byzantium`, `turks`, `papal_states`, `scotland`, `france`, `england`
- 不可玩勢力 (3): `slave`, `saxons`, `aztecs`
- 初始城鎮數: `byzantium`:39, `slave`:27, `scotland`:14, `papal_states`:12, `turks`:10, `mongols`:10, `milan`:6, `moors`:3, `england`:1, `france`:1, `saxons`:0, `aztecs`:0

#### `soe/data/world/maps/campaign/custom/revolution/新建文件夹/descr_strat.txt`
- 起始: `1855 summer` | 結束: `1949 winter` | 時間比例: `0.25`
- 可玩勢力 (9): `milan`, `moors`, `mongols`, `byzantium`, `turks`, `papal_states`, `scotland`, `france`, `england`
- 不可玩勢力 (3): `slave`, `saxons`, `aztecs`
- 初始城鎮數: `byzantium`:39, `slave`:27, `scotland`:14, `papal_states`:12, `turks`:10, `mongols`:10, `milan`:6, `moors`:3, `england`:1, `france`:1, `saxons`:0, `aztecs`:0

---

## 3. 建築樹 (Building Tree)

來源：`soe/data/export_descr_buildings.txt`（共 **64** 條建築線，隱藏資源 **25** 個）

- `hidden_resources`: `sparta rome italy america atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin horde_target no_pirates no_brigands soe_horse soe_cannon soe_missiles soe_p_anhui soe_p_hunan soe_p_liangguang soe_c_beijing soe_c_changsha soe_p_mongols`

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 39 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 1 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `city` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 23 |
| `barracks` | `city` | 7 | town_watch → town_guard → city_watch → militia_drill_square → militia_barracks → army_barracks → royal_armoury | 32 |
| `castle_barracks` | `castle` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 57 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 11 |
| `missiles` | `city` | 4 | bowyer → practice_range → archery_range → marksmans_range | 9 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 8 |
| `castle_siege` | `castle` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 8 |
| `cannon` | `city` | 4 | gunsmith → cannon_maker → cannon_foundry → royal_arsenal | 33 |
| `castle_cannon` | `castle` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 34 |
| `urban_equestrian` | `city` | 2 | racing_track → sultans_racing_track | 4 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 13 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 13 |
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
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 2 |
| `temple_catholic_castle` | `castle` | 2 | small_chapel → chapel | 2 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 0 |
| `temple_orthodox_castle` | `castle` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 0 |
| `temple_muslim_castle` | `castle` | 2 | c_small_masjid → c_masjid | 0 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 8 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 0 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 2 | printing_press → printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `tourney` | `castle` | 2 | jousting_lists → tourney_fields | 0 |
| `castle_academic` | `castle` | 2 | library → academy | 0 |
| `caravan` | `city` | 2 | caravan_stop → caravanersary | 2 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_assassins_muslim_guild` | `city` | 3 | eastern_assassins_guild → m_eastern_assassins_guild → gm_eastern_assassins_guild | 1 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 1 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 0 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 0 |
| `guild_alchemists_guild` | `city` | 3 | alchemists_guild → m_alchemists_guild → gm_alchemists_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_swordsmiths_guild` | `city` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_templars_chapter_house` | `city` | 3 | templars_minor_ch → templars_major_ch → templars_hq | 1 |
| `guild_st_johns_chapter_house` | `city` | 3 | st_johns_minor_ch → st_johns_major_ch → st_johns_hq | 1 |
| `guild_teutonic_knights_chapter_house` | `city` | 3 | teutonic_knights_minor_ch → teutonic_knights_major_ch → teutonic_knights_hq | 1 |
| `guild_knights_of_santiago_chapter_house` | `city` | 3 | knights_of_santiago_minor_ch → knights_of_santiago_major_ch → knights_of_santiago_hq | 1 |
| `guild_woodsmens_guild` | `castle` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 0 |
| `guild_horse_breeders_guild` | `city` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `convert_to_castle` | `city` | 3 | village_to_wooden_castle → small_town_to_stone_keep → large_town_to_castle | 0 |
| `convert_to_city` | `castle` | 5 | wooden_castle_to_village → stone_keep_to_small_town → castle_to_large_town → large_castle_to_city → fortress_to_city | 0 |
| `temple_pagan` | `city` | 1 | high_temple | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`soe/data/export_descr_unit.txt`（共 **500** 支兵種）

- 兵種分類統計: `infantry/missile` (124), `cavalry/heavy` (82), `infantry/heavy` (63), `siege/missile` (58), `infantry/spearmen` (50), `cavalry/missile` (42), `infantry/light` (38), `cavalry/light` (21), `ship/light` (20), `siege/light` (2)

### 各勢力兵種表

<details><summary><code>aztecs</code>（25 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eagle Warriors` | `infantry/missile` | 30/1 | 10/5/4/7/0 | 8 | 850/170 |
| `Demi Lancers` | `cavalry/heavy` | 20/1 | 8/5/4/5/0 | 7 | 600/140 |
| `NE Cannon` | `siege/missile` | 20/1 | 9/3/3/5/0 | 8 | 1900/200 |
| `caravel` | `ship/light` | 35/1 | 18/0/0/15/0 | 5 | 850/275 |
| `carrack` | `ship/light` | 50/1 | 40/0/0/45/0 | 5 | 1100/350 |
| `grande carrack` | `ship/light` | 60/1 | 55/0/0/55/0 | 5 | 1500/350 |
| `ladya` | `ship/light` | 40/1 | 35/0/0/35/0 | 5 | 870/150 |
| `Aztec Peasants` | `infantry/light` | 60/1 | 7/1/0/1/3 | 3 | 180/90 |
| `Aztec Spearmen` | `infantry/spearmen` | 60/1 | 7/2/0/3/3 | 5 | 220/125 |
| `Aztec Archers` | `infantry/missile` | 60/1 | 5/1/4/1/3 | 3 | 370/125 |
| `Aztec Spear Throwers` | `infantry/missile` | 60/1 | 4/1/0/1/3 | 3 | 220/125 |
| `Jaguar Warriors` | `infantry/light` | 60/1 | 14/3/4/5/3 | 11 | 570/185 |
| `Cuahchiqueh` | `infantry/heavy` | 48/1 | 14/3/4/5/3 | 11 | 540/0 |
| `Coyote Priests` | `infantry/light` | 24/1 | 14/3/4/5/3 | 11 | 480/0 |
| `Arrow Warriors` | `infantry/missile` | 48/1 | 6/3/4/4/3 | 9 | 400/0 |
| `Aztec Bodyguard` | `infantry/heavy` | 16/2 | 14/3/4/5/3 | 11 | 410/0 |
| `NE Canno` | `siege/missile` | 20/1 | 9/3/3/5/0 | 8 | 1000/200 |
| `aztec warriorca` | `cavalry/missile` | 20/1 | 11/2/4/5/0 | 7 | 830/210 |
| `Aztec Warriors` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 8 | 750/200 |
| `japannave` | `infantry/missile` | 40/1 | 10/0/3/6/0 | 8 | 750/120 |
| `japanjying` | `infantry/missile` | 40/1 | 11/0/3/7/0 | 8 | 1050/250 |
| `JP qingbubing` | `infantry/missile` | 30/1 | 20/0/3/6/0 | 8 | 800/180 |
| `JP earybubing` | `infantry/missile` | 40/1 | 40/0/3/6/0 | 8 | 610/100 |
| `tianhuang` | `cavalry/heavy` | 4/1 | 11/6/4/6/0 | 12 | 800/200 |
| `japan_Ribault` | `siege/missile` | 20/1 | 8/1/3/5/0 | 8 | 1800/250 |

</details>

<details><summary><code>byzantium</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Skythikon` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `qing xianglan cav` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `qing xiangbai cav` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `qing xianghuang cav` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `Byzantine Cavalry` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `qing zhenglan cav` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `qing zhengbai cav` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `qing zhenghuang cav` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `Quapukulu` | `cavalry/heavy` | 100/1 | 8/3/4/5/0 | 8 | 650/100 |
| `lvying spear` | `infantry/spearmen` | 60/1 | 6/2/2/4/0 | 2 | 350/70 |
| `lvying sword` | `infantry/heavy` | 50/1 | 6/3/2/3/1 | 2 | 250/80 |
| `lvying archer` | `infantry/missile` | 48/1 | 5/2/2/4/0 | 2 | 200/100 |
| `Sipahi Lancers` | `cavalry/light` | 27/1 | 6/3/3/4/0 | 4 | 600/150 |
| `ME Grand Bombard` | `siege/missile` | 20/1 | 4/2/3/3/0 | 4 | 1400/200 |
| `NE Mortar` | `siege/missile` | 20/1 | 6/3/3/3/0 | 4 | 1600/210 |
| `ME Cannon` | `siege/missile` | 20/1 | 6/3/3/4/0 | 5 | 1650/250 |
| `ME Peasants` | `infantry/light` | 50/1 | 4/2/2/4/0 | 1 | 200/70 |
| `Janissary Musketeers` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 3 | 520/100 |
| `Varangian Guard` | `infantry/heavy` | 40/1 | 13/6/4/6/0 | 8 | 600/170 |
| `Dismounted Latinkon` | `infantry/heavy` | 40/1 | 8/7/3/6/4 | 7 | 600/170 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dromon` | `ship/light` | 30/1 | 20/0/0/20/0 | 8 | 600/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Kataphractoi` | `cavalry/heavy` | 32/1 | 10/6/8/5/3 | 9 | 790/250 |
| `Byzantine Lancers` | `cavalry/heavy` | 32/1 | 8/5/5/4/4 | 5 | 500/210 |
| `Latinkon` | `cavalry/heavy` | 32/1 | 10/8/7/4/4 | 9 | 730/250 |
| `Greek Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/7/6/4 | 11 | 820/250 |
| `Greek Militia Cavalry` | `cavalry/light` | 32/1 | 7/3/4/3/3 | 3 | 320/150 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 11/5/4/6/3 | 9 | 550/250 |
| `Vardariotai` | `cavalry/missile` | 32/1 | 9/3/5/9/3 | 11 | 800/250 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/180 |
| `S Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/3/0 | 3 | 250/100 |
| `Trebizond Archers` | `infantry/missile` | 48/1 | 9/2/0/4/3 | 5 | 460/150 |
| `Byzantine Guard Archers` | `infantry/missile` | 48/1 | 9/3/5/8/3 | 9 | 710/175 |
| `Southern Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `SE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/100 |
| `Byzantine Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/155 |
| `SE Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Dismounted Byzantine Lancers` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 5 | 440/150 |
| `Skythiko` | `infantry/missile` | 50/1 | 6/4/4/5/0 | 4 | 750/180 |
| `qingxianglancava` | `infantry/spearmen` | 50/1 | 7/4/5/4/0 | 3 | 500/150 |
| `baqiniaoqiangdui` | `infantry/missile` | 40/1 | 56/0/4/4/0 | 5 | 700/180 |
| `baqilianjun` | `infantry/missile` | 40/1 | 13/0/3/5/0 | 4 | 800/200 |
| `hunterarcher` | `infantry/spearmen` | 40/1 | 7/5/3/4/0 | 5 | 450/100 |
| `saidearcher` | `infantry/missile` | 40/1 | 6/4/5/3/0 | 5 | 450/50 |
| `tusi_xbow` | `infantry/missile` | 40/1 | 7/1/3/3/0 | 4 | 350/100 |
| `menggudaoqi` | `cavalry/light` | 25/1 | 8/2/4/6/0 | 5 | 550/300 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |
| `yihetanbigsword` | `infantry/light` | 50/1 | 8/7/3/5/0 | 6 | 500/200 |
| `yihetuanchangqiangbing` | `infantry/spearmen` | 80/1 | 6/4/3/4/0 | 5 | 440/140 |
| `hongdengzhao` | `infantry/light` | 20/1 | 6/3/2/3/0 | 5 | 400/200 |

</details>

<details><summary><code>denmark</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dragon boat` | `ship/light` | 45/1 | 28/0/0/35/0 | 8 | 670/200 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 8 | 500/150 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 930/250 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 11/4/5/7/4 | 9 | 690/210 |
| `Armored Clergy` | `cavalry/heavy` | 32/1 | 10/4/8/7/4 | 9 | 750/250 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Scouts` | `cavalry/light` | 32/1 | 7/3/4/3/4 | 3 | 410/150 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Norse Archers` | `infantry/missile` | 48/1 | 7/2/4/6/6 | 5 | 480/125 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Viking Raiders` | `infantry/light` | 60/1 | 9/2/0/3/6 | 5 | 480/155 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Swordstaff Militia` | `infantry/heavy` | 48/1 | 7/3/7/3/0 | 5 | 550/150 |
| `Norse Swordsmen` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 5 | 400/150 |
| `Norse Axemen` | `infantry/heavy` | 48/1 | 17/6/7/4/0 | 9 | 700/150 |
| `Obudshaer` | `infantry/heavy` | 48/1 | 9/4/8/4/0 | 9 | 720/150 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/225 |
| `Dismounted Huscarls` | `infantry/heavy` | 48/1 | 11/3/5/4/6 | 9 | 690/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 570/55 |

</details>

<details><summary><code>eastern_european</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `EE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `EE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `EE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `EE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1200/250 |

</details>

<details><summary><code>egypt</code>（26 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Peasants` | `infantry/light` | 50/1 | 4/2/2/4/0 | 1 | 200/70 |
| `Sudanese Gunners` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 800/150 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 8/2/0/5/3 | 5 | 540/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 32/1 | 8/2/0/7/3 | 5 | 630/300 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 510/175 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 8/3/5/7/3 | 9 | 900/210 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 11/5/6/6/3 | 9 | 820/210 |
| `Royal Mamluks` | `cavalry/heavy` | 32/1 | 14/5/6/7/4 | 11 | 1050/250 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 29/1 | 10/6/8/5/0 | 9 | 750/300 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/9/6/4 | 11 | 1070/250 |
| `Desert Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/100 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 7/1/0/1/3 | 3 | 470/125 |
| `ME Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Kurdish Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/5/6 | 3 | 400/125 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 48/1 | 7/3/4/3/6 | 5 | 430/150 |
| `ME Halberd Militia` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Tabardariyya` | `infantry/heavy` | 48/1 | 20/6/6/5/0 | 11 | 490/175 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1200/250 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 13/3/0/5/3 | 5 | 300/155 |
| `Saladin` | `cavalry/heavy` | 16/2 | 14/5/8/7/4 | 11 | 870/250 |

</details>

<details><summary><code>england</code>（52 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `EE Cannon` | `siege/missile` | 20/1 | 8/2/3/6/0 | 6 | 1900/200 |
| `Feudal Knights` | `cavalry/heavy` | 4/1 | 10/6/4/8/0 | 10 | 200/140 |
| `Archer Militia` | `infantry/missile` | 40/1 | 30/0/3/6/0 | 7 | 800/200 |
| `caravel` | `ship/light` | 35/1 | 18/0/0/15/0 | 5 | 850/275 |
| `carrack` | `ship/light` | 50/1 | 40/0/0/45/0 | 5 | 1100/350 |
| `dhow` | `ship/light` | 40/1 | 25/0/0/26/0 | 8 | 470/150 |
| `dragon boat` | `ship/light` | 45/1 | 28/0/0/35/0 | 8 | 670/200 |
| `grande carrack` | `ship/light` | 60/1 | 55/0/0/55/0 | 5 | 1500/350 |
| `gun holk` | `ship/light` | 60/1 | 65/0/0/65/0 | 5 | 1800/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `ladya` | `ship/light` | 40/1 | 35/0/0/35/0 | 5 | 870/150 |
| `English Knights` | `cavalry/heavy` | 32/1 | 10/8/8/4/4 | 9 | 860/250 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Hobilars` | `cavalry/light` | 32/1 | 7/3/4/3/0 | 3 | 280/150 |
| `Mounted Longbowmen` | `cavalry/missile` | 32/1 | 7/2/5/5/0 | 5 | 770/210 |
| `Longbowmen` | `infantry/missile` | 48/1 | 6/1/0/1/3 | 3 | 560/150 |
| `Yeoman Archers` | `infantry/missile` | 48/1 | 8/2/0/2/3 | 5 | 650/150 |
| `Sherwood Archers` | `infantry/missile` | 24/2 | 13/3/0/9/0 | 11 | 510/250 |
| `Dismounted Longbowmen` | `infantry/missile` | 48/1 | 8/2/5/6/3 | 5 | 710/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/150 |
| `Billmen` | `infantry/heavy` | 48/1 | 15/5/0/3/0 | 5 | 230/125 |
| `Heavy Billmen` | `infantry/heavy` | 48/1 | 15/5/7/3/0 | 5 | 300/150 |
| `Bill Militia` | `infantry/heavy` | 48/1 | 13/4/0/1/0 | 3 | 170/100 |
| `Heavy Bill Militia` | `infantry/heavy` | 48/1 | 15/5/7/3/0 | 5 | 300/150 |
| `Dismounted English Knights` | `infantry/heavy` | 48/1 | 21/6/8/5/0 | 11 | 530/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `Irish Kerns Mercs` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 250/125 |
| `Welsh Spearmen Mercs` | `infantry/spearmen` | 60/1 | 7/3/0/3/3 | 5 | 340/150 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 570/55 |
| `King Henry` | `infantry/heavy` | 24/2 | 16/3/9/9/3 | 11 | 780/375 |
| `King Richard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `Sudanese Gun` | `infantry/missile` | 30/1 | 37/0/3/6/0 | 7 | 950/200 |
| `US Milice Est` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 6 | 700/130 |
| `Archer Militi` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 1150/200 |
| `Feudal cavalry` | `cavalry/light` | 24/1 | 9/6/4/6/0 | 9 | 600/130 |
| `Enxike_Light_Lancer` | `cavalry/light` | 24/1 | 8/8/4/6/0 | 9 | 650/100 |
| `madelasi_gunners` | `infantry/missile` | 40/1 | 22/0/3/6/0 | 6 | 1050/120 |
| `scotlandgunman` | `infantry/missile` | 40/1 | 30/0/3/7/0 | 9 | 850/200 |
| `huayongy_gunners` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 6 | 1000/160 |
| `yingguonavys` | `infantry/missile` | 40/1 | 13/0/3/7/0 | 8 | 1000/200 |
| `ying_Ribault` | `siege/missile` | 20/1 | 8/1/3/5/0 | 6 | 1800/250 |
| `ying Canno` | `siege/missile` | 20/1 | 8/2/3/6/0 | 6 | 1600/200 |

</details>

<details><summary><code>france</code>（58 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `S Peasant Archers` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 8 | 700/150 |
| `caravel` | `ship/light` | 35/1 | 18/0/0/15/0 | 5 | 850/275 |
| `carrack` | `ship/light` | 50/1 | 40/0/0/45/0 | 5 | 1100/350 |
| `dhow` | `ship/light` | 40/1 | 25/0/0/26/0 | 8 | 470/150 |
| `dragon boat` | `ship/light` | 45/1 | 28/0/0/35/0 | 8 | 670/200 |
| `grande carrack` | `ship/light` | 60/1 | 55/0/0/55/0 | 5 | 1500/350 |
| `gun holk` | `ship/light` | 60/1 | 65/0/0/65/0 | 5 | 1800/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `ladya` | `ship/light` | 40/1 | 35/0/0/35/0 | 5 | 870/150 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 930/250 |
| `Noble Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 930/320 |
| `Lancers` | `cavalry/heavy` | 32/1 | 13/8/11/5/0 | 11 | 930/320 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 10/8/11/4/0 | 9 | 770/320 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `French Mounted Archers` | `cavalry/missile` | 32/1 | 7/3/6/8/0 | 9 | 1030/210 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Aventurier` | `infantry/missile` | 48/1 | 14/3/7/8/0 | 9 | 690/175 |
| `Scots Guard` | `infantry/missile` | 48/1 | 9/3/8/9/0 | 11 | 800/175 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Dismounted French Archers` | `infantry/missile` | 48/1 | 8/3/6/8/0 | 9 | 750/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Pikemen` | `infantry/spearmen` | 60/1 | 9/3/0/3/0 | 5 | 240/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Voulgier` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Partisan Militia` | `infantry/heavy` | 48/1 | 5/2/5/1/0 | 3 | 390/150 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/225 |
| `Dismounted Noble Knights` | `infantry/heavy` | 48/1 | 21/6/8/5/0 | 11 | 530/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `Flemish Pikemen Mercs` | `infantry/spearmen` | 60/1 | 9/3/5/3/0 | 5 | 340/185 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 60/1 | 14/4/0/5/0 | 11 | 470/225 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 570/55 |
| `King Francis` | `cavalry/heavy` | 16/2 | 13/8/10/5/3 | 11 | 910/250 |
| `King Guy` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `Bohemond of Taranto` | `cavalry/heavy` | 16/2 | 13/6/5/6/4 | 11 | 770/250 |
| `ing xiangbai cav` | `cavalry/missile` | 24/1 | 13/2/4/5/0 | 8 | 750/210 |
| `US Zouaves` | `infantry/missile` | 30/1 | 37/0/3/5/0 | 6 | 800/200 |
| `EE Canno` | `siege/missile` | 20/1 | 8/2/3/6/0 | 6 | 1600/200 |
| `f Peasant Archers` | `infantry/missile` | 40/1 | 20/0/3/6/0 | 7 | 850/150 |
| `francejiangjun` | `cavalry/heavy` | 4/1 | 10/6/4/7/0 | 9 | 850/200 |
| `francenave` | `infantry/missile` | 40/1 | 37/0/3/7/0 | 8 | 800/130 |
| `franceyuenan` | `infantry/missile` | 40/1 | 20/0/3/5/0 | 5 | 550/100 |
| `franceblackman` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 7 | 650/100 |
| `franceluzhandui` | `infantry/missile` | 40/1 | 13/0/3/7/0 | 8 | 1200/200 |
| `gesakelancer` | `cavalry/heavy` | 24/1 | 7/8/4/6/0 | 8 | 1200/120 |
| `fran_Ribault` | `siege/missile` | 20/1 | 8/1/3/5/0 | 6 | 1800/250 |
| `frzhong Cannon` | `siege/missile` | 20/1 | 8/2/3/6/0 | 6 | 1800/200 |

</details>

<details><summary><code>greek</code>（6 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 8 | 700/200 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `GR Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `GR Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `GR Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `GR Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |

</details>

<details><summary><code>hre</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `Imperial Knights` | `cavalry/heavy` | 32/1 | 10/8/8/4/4 | 9 | 750/250 |
| `Gothic Knights` | `cavalry/heavy` | 32/1 | 13/8/10/5/0 | 11 | 1000/320 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Teutonic Knights` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 950/250 |
| `Reiters` | `cavalry/missile` | 32/1 | 20/3/7/6/0 | 9 | 920/250 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 60/1 | 11/4/0/4/0 | 9 | 350/225 |
| `Zweihander` | `infantry/heavy` | 48/1 | 14/6/7/4/0 | 9 | 680/150 |
| `Forlorn Hope` | `infantry/heavy` | 24/1 | 17/6/7/5/0 | 11 | 620/250 |
| `Dismounted Imperial Knights` | `infantry/heavy` | 48/1 | 9/3/8/3/6 | 5 | 540/225 |
| `Dismounted Gothic Knights` | `infantry/heavy` | 48/1 | 14/6/10/4/0 | 9 | 810/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1400/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 570/55 |
| `Grand Master Ulrich` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |

</details>

<details><summary><code>hungary</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Musketeers` | `infantry/missile` | 40/1 | 11/0/3/6/0 | 7 | 420/100 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 880/250 |
| `Royal Banderium` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 790/320 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Hussars` | `cavalry/light` | 32/1 | 13/6/5/6/4 | 11 | 750/210 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/3/0 | 3 | 400/175 |
| `Hungarian Nobles` | `cavalry/missile` | 12/1 | 13/2/4/6/0 | 9 | 750/210 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Bosnian Archers` | `infantry/missile` | 48/1 | 5/1/0/3/6 | 3 | 300/125 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Slav Levies` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 210/100 |
| `Croat Axemen` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 1100/150 |
| `Transilvanian Peasants` | `infantry/light` | 48/1 | 5/2/0/1/0 | 3 | 270/100 |
| `EE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/3 | 3 | 160/100 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Pavise Spearmen` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/155 |
| `Berdiche Axemen` | `infantry/missile` | 40/1 | 20/0/3/6/0 | 6 | 700/300 |
| `Battlefield Assassins` | `infantry/missile` | 40/1 | 9/0/3/6/0 | 8 | 1150/150 |
| `Dismounted Druchima` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 8 | 1050/300 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 48/1 | 13/3/8/8/3 | 9 | 590/225 |
| `EE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `EE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `EE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `CE Wagon Fort` | `infantry/missile` | 48/1 | 16/3/4/8/0 | 9 | 1250/150 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 570/55 |
| `Cavalerie Carolineer` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 1200/160 |
| `Hand canno` | `siege/missile` | 20/1 | 7/3/3/5/0 | 6 | 2000/320 |
| `Archer Militi` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 1150/200 |
| `f Peasant Archers` | `infantry/missile` | 40/1 | 20/0/3/6/0 | 7 | 850/150 |
| `japannave` | `infantry/missile` | 40/1 | 10/0/3/6/0 | 8 | 750/120 |
| `japanjying` | `infantry/missile` | 40/1 | 11/0/3/7/0 | 8 | 1050/250 |
| `franceyuenan` | `infantry/missile` | 40/1 | 20/0/3/5/0 | 5 | 550/100 |
| `madelasi_gunners` | `infantry/missile` | 40/1 | 22/0/3/6/0 | 6 | 1050/120 |
| `huayongy_gunners` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 6 | 1000/160 |
| `yingguonavys` | `infantry/missile` | 40/1 | 13/0/3/7/0 | 8 | 1000/200 |
| `francehuatou` | `infantry/missile` | 40/1 | 11/0/3/7/0 | 7 | 600/160 |
| `franceluzhandui` | `infantry/missile` | 40/1 | 13/0/3/7/0 | 8 | 1200/200 |
| `changshengcanno` | `siege/missile` | 20/1 | 8/3/3/6/0 | 7 | 1800/200 |
| `knights_templar` | `infantry/missile` | 40/1 | 14/0/3/6/0 | 8 | 1200/200 |
| `gesakelancer` | `cavalry/heavy` | 24/1 | 7/8/4/6/0 | 8 | 1200/120 |
| `ying_Ribault` | `siege/missile` | 20/1 | 8/1/3/5/0 | 6 | 1800/250 |
| `meiguoxibuniuzai` | `cavalry/missile` | 24/1 | 13/2/4/5/0 | 7 | 1050/210 |

</details>

<details><summary><code>milan</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `TaiPing Religion Peasants` | `infantry/light` | 60/1 | 5/5/1/2/0 | 3 | 100/50 |
| `Taiping Recruit Spearmen` | `infantry/spearmen` | 60/1 | 7/2/2/5/0 | 3 | 220/60 |
| `Mailed Knights` | `cavalry/heavy` | 27/1 | 7/4/6/5/0 | 6 | 680/250 |
| `Italian Militia` | `infantry/light` | 40/1 | 8/4/2/5/0 | 5 | 250/100 |
| `shidaikai Archers` | `infantry/missile` | 48/1 | 5/4/3/3/0 | 3 | 300/170 |
| `shidaka Sergeants` | `cavalry/light` | 27/1 | 7/4/4/4/0 | 6 | 470/175 |
| `Arquebusiers` | `infantry/missile` | 40/1 | 36/6/5/5/0 | 8 | 800/200 |
| `shidakai Spearmen` | `infantry/spearmen` | 60/1 | 8/3/3/5/0 | 6 | 420/120 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 9/4/6/5/0 | 9 | 500/150 |
| `Dismounted Italian MAA` | `infantry/heavy` | 50/1 | 10/5/5/5/3 | 8 | 550/170 |
| `shidaikais Broken Lances` | `infantry/light` | 50/1 | 8/4/3/5/0 | 5 | 450/120 |
| `SD Bombard` | `siege/missile` | 20/1 | 6/2/3/4/0 | 5 | 1600/200 |
| `Dismounted Feudal Knights` | `infantry/light` | 20/1 | 7/3/3/4/0 | 5 | 640/200 |
| `shibomer` | `infantry/missile` | 35/1 | 10/5/3/5/0 | 6 | 600/180 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dromon` | `ship/light` | 30/1 | 20/0/0/20/0 | 8 | 600/150 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 10/8/9/4/0 | 9 | 730/320 |
| `Famiglia Ducale` | `cavalry/heavy` | 32/1 | 13/8/9/5/0 | 11 | 880/320 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Genoese Crossbowmen` | `infantry/missile` | 48/1 | 14/2/6/4/6 | 5 | 600/125 |
| `Genoese Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/6/3/6 | 3 | 570/100 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1400/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Carroccio Standard M` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |
| `tiandihui` | `infantry/heavy` | 55/1 | 9/4/4/5/3 | 8 | 550/170 |
| `Dismounted Broken Lance` | `infantry/heavy` | 30/1 | 15/6/4/7/0 | 10 | 600/170 |
| `shidakaguners` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 6 | 720/130 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 8/4/8/6/0 | 8 | 800/200 |
| `xiaodaohuisword` | `infantry/heavy` | 30/1 | 9/2/2/6/0 | 12 | 500/100 |
| `saidearcher` | `infantry/missile` | 40/1 | 6/4/5/3/0 | 5 | 450/50 |
| `tusi_xbow` | `infantry/missile` | 40/1 | 7/1/3/3/0 | 4 | 350/100 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |

</details>

<details><summary><code>mongols</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `lvying spear` | `infantry/spearmen` | 60/1 | 6/2/2/4/0 | 2 | 350/70 |
| `lvying sword` | `infantry/heavy` | 50/1 | 6/3/2/3/1 | 2 | 250/80 |
| `lvying archer` | `infantry/missile` | 48/1 | 5/2/2/4/0 | 2 | 200/100 |
| `Janissary Musketeers` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 3 | 520/100 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 29/1 | 10/6/8/5/0 | 9 | 750/300 |
| `AS Catapult` | `siege/missile` | 30/1 | 6/3/4/4/0 | 9 | 400/150 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |
| `ME Peasan` | `infantry/light` | 50/1 | 5/2/2/4/2 | 2 | 150/50 |
| `ME Levy Spearmen` | `infantry/spearmen` | 60/1 | 6/2/3/3/2 | 3 | 310/55 |
| `ME Town Militia` | `infantry/spearmen` | 48/1 | 7/2/4/4/3 | 6 | 450/80 |
| `Mongol Light Lancers` | `cavalry/heavy` | 27/1 | 7/4/6/4/2 | 7 | 790/120 |
| `Mongol Foot Archers` | `infantry/missile` | 50/1 | 6/1/4/3/2 | 4 | 450/90 |
| `Khan's Guard` | `cavalry/heavy` | 27/1 | 7/4/7/5/2 | 7 | 950/180 |
| `Mongol Bodyguard` | `cavalry/heavy` | 100/1 | 9/3/5/6/0 | 9 | 860/220 |
| `Dismounted Heavy Archers` | `infantry/heavy` | 48/1 | 6/4/5/4/0 | 6 | 710/150 |
| `Mongol Heavy Archers` | `cavalry/missile` | 27/1 | 6/3/5/4/0 | 7 | 750/200 |
| `Mongol Infantry` | `cavalry/missile` | 27/1 | 6/3/4/6/0 | 8 | 850/200 |
| `Mongol Heavy Lancers` | `cavalry/light` | 27/1 | 5/4/3/5/0 | 6 | 650/180 |
| `Mongol Light Lancer` | `cavalry/light` | 27/1 | 6/3/3/5/2 | 5 | 550/120 |
| `MongolbaqiArchers` | `cavalry/missile` | 27/1 | 6/3/4/4/0 | 6 | 650/150 |
| `Dismounted Light Lancers` | `infantry/heavy` | 50/1 | 9/5/5/4/0 | 12 | 500/150 |
| `Dismounted Heavy Lancers` | `infantry/heavy` | 48/1 | 9/3/5/6/0 | 8 | 640/170 |
| `Mongol Horse Archers` | `cavalry/missile` | 27/1 | 6/3/2/5/0 | 5 | 450/100 |
| `Dismounted Archers` | `cavalry/missile` | 27/1 | 6/5/4/5/0 | 6 | 500/100 |
| `hunterarcher` | `infantry/spearmen` | 40/1 | 7/5/3/4/0 | 5 | 450/100 |
| `AS Trebuchet` | `siege/missile` | 25/1 | 6/2/4/3/2 | 4 | 430/100 |
| `AS Ballista` | `siege/missile` | 30/1 | 6/2/4/3/2 | 4 | 470/150 |
| `menggudaoqi` | `cavalry/light` | 25/1 | 8/2/4/6/0 | 5 | 550/300 |
| `AS Bombard` | `siege/missile` | 20/1 | 6/3/3/4/0 | 3 | 1300/250 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |

</details>

<details><summary><code>moors</code>（56 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Bodyguard` | `cavalry/heavy` | 8/1 | 9/5/6/6/0 | 9 | 1120/280 |
| `Byzantine Infantry` | `infantry/heavy` | 50/1 | 7/3/3/5/0 | 4 | 450/120 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 6/4/3/4/0 | 4 | 420/100 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/4/2/5/0 | 3 | 350/110 |
| `Sipahi Lancers` | `cavalry/light` | 27/1 | 6/3/3/4/0 | 4 | 600/150 |
| `ME Cannon` | `siege/missile` | 20/1 | 6/3/3/4/0 | 5 | 1650/250 |
| `ME Peasants` | `infantry/light` | 50/1 | 4/2/2/4/0 | 1 | 200/70 |
| `Sudanese Gunners` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 800/150 |
| `Saracen Militia` | `infantry/spearmen` | 50/1 | 8/2/4/6/0 | 7 | 600/150 |
| `Azabs` | `infantry/light` | 50/1 | 6/3/2/4/0 | 3 | 300/100 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `caravel` | `ship/light` | 35/1 | 18/0/0/15/0 | 5 | 850/275 |
| `carrack` | `ship/light` | 50/1 | 40/0/0/45/0 | 5 | 1100/350 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dromon` | `ship/light` | 30/1 | 20/0/0/20/0 | 8 | 600/150 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `grande carrack` | `ship/light` | 60/1 | 55/0/0/55/0 | 5 | 1500/350 |
| `ladya` | `ship/light` | 40/1 | 35/0/0/35/0 | 5 | 870/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 8/2/0/5/3 | 5 | 540/150 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 510/175 |
| `Granadine Lancers` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 750/250 |
| `Christian Guard` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 970/250 |
| `Granadine CB Cav` | `cavalry/missile` | 32/1 | 7/2/5/4/0 | 5 | 580/175 |
| `Camel Gunners` | `cavalry/missile` | 32/1 | 16/3/0/6/0 | 9 | 1180/300 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 11/5/0/6/4 | 9 | 600/300 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/9/6/4 | 11 | 1070/250 |
| `Desert Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/100 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 850/150 |
| `Sudanese Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/6 | 3 | 350/100 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 48/1 | 12/1/0/4/0 | 3 | 400/100 |
| `ME Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/100 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `Berber Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 60/1 | 9/4/0/4/6 | 9 | 580/185 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 48/1 | 7/3/4/3/6 | 5 | 430/150 |
| `Dismounted Tuareg` | `infantry/spearmen` | 48/1 | 9/4/0/4/6 | 9 | 510/150 |
| `Urban Militia` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 5 | 400/125 |
| `Dismounted Christian Guard` | `infantry/heavy` | 48/1 | 16/3/7/9/6 | 11 | 690/175 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1200/250 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 13/3/0/5/3 | 5 | 300/155 |
| `Hand canno` | `siege/missile` | 20/1 | 7/3/3/5/0 | 6 | 2000/320 |
| `Hand Gunnmen` | `cavalry/missile` | 26/1 | 13/2/3/5/0 | 5 | 850/210 |
| `huaijunnavy` | `infantry/missile` | 30/1 | 25/0/3/5/0 | 7 | 800/180 |
| `yongying_gunners` | `infantry/missile` | 40/1 | 40/0/3/4/0 | 5 | 600/100 |
| `yongyingkuai_gunners` | `infantry/missile` | 40/1 | 30/0/3/4/0 | 6 | 700/130 |
| `gedeng_gunners` | `infantry/missile` | 40/1 | 30/0/3/7/0 | 8 | 850/200 |
| `chananajun` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 6 | 820/180 |
| `saidearcher` | `infantry/missile` | 40/1 | 6/4/5/3/0 | 5 | 450/50 |
| `tusi_xbow` | `infantry/missile` | 40/1 | 7/1/3/3/0 | 4 | 350/100 |
| `huai_Ribault` | `siege/missile` | 20/1 | 8/1/3/5/0 | 5 | 1800/250 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |

</details>

<details><summary><code>normans</code>（8 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `Duke William` | `cavalry/heavy` | 16/2 | 13/6/5/6/4 | 11 | 770/250 |
| `Rufus` | `cavalry/heavy` | 16/2 | 13/6/5/6/4 | 11 | 770/250 |

</details>

<details><summary><code>papal_states</code>（48 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `TaiPing Religion Peasants` | `infantry/light` | 60/1 | 5/5/1/2/0 | 3 | 100/50 |
| `Taiping Recruit Spearmen` | `infantry/spearmen` | 60/1 | 7/2/2/5/0 | 3 | 220/60 |
| `Mailed Knights` | `cavalry/heavy` | 27/1 | 7/4/6/5/0 | 6 | 680/250 |
| `Italian Militia` | `infantry/light` | 40/1 | 8/4/2/5/0 | 5 | 250/100 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/4/3/3/0 | 2 | 300/170 |
| `Mounted Sergeants` | `cavalry/light` | 27/1 | 6/4/4/4/0 | 5 | 450/175 |
| `Arquebusiers` | `infantry/missile` | 40/1 | 36/6/5/5/0 | 8 | 800/200 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/3/4/0 | 5 | 420/120 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 9/4/6/5/0 | 9 | 500/150 |
| `Dismounted Italian MAA` | `infantry/heavy` | 50/1 | 10/5/5/5/3 | 8 | 550/170 |
| `Dismounted Broken Lances` | `infantry/light` | 50/1 | 7/4/3/5/0 | 4 | 450/120 |
| `NE Bombard` | `siege/missile` | 20/1 | 6/2/3/5/0 | 5 | 1600/200 |
| `Dismounted Feudal Knights` | `infantry/light` | 20/1 | 7/3/3/4/0 | 5 | 640/200 |
| `Naffatun` | `infantry/missile` | 35/1 | 10/5/3/5/0 | 5 | 600/180 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dromon` | `ship/light` | 30/1 | 20/0/0/20/0 | 8 | 600/150 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 10/8/9/4/0 | 9 | 730/320 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Papal Guard` | `infantry/spearmen` | 60/1 | 12/4/5/5/6 | 11 | 740/215 |
| `Swiss Guard` | `infantry/heavy` | 48/1 | 12/4/7/5/0 | 11 | 890/175 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `Great Cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |
| `tiandihui` | `infantry/heavy` | 55/1 | 9/4/4/5/3 | 8 | 550/170 |
| `taipingguners` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 6 | 720/130 |
| `womenarcher` | `infantry/missile` | 30/1 | 5/4/3/4/0 | 3 | 700/110 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 8/4/8/6/0 | 8 | 800/200 |
| `xiaodaohuisword` | `infantry/heavy` | 30/1 | 9/2/2/6/0 | 12 | 500/100 |
| `saidearcher` | `infantry/missile` | 40/1 | 6/4/5/3/0 | 5 | 450/50 |
| `tusi_xbow` | `infantry/missile` | 40/1 | 7/1/3/3/0 | 4 | 350/100 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |

</details>

<details><summary><code>poland</code>（28 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `Polish Nobles` | `cavalry/missile` | 32/1 | 10/3/5/8/4 | 9 | 800/210 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 840/250 |
| `Polish Guard` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 840/320 |
| `Polish Retainers` | `cavalry/heavy` | 32/1 | 10/8/6/4/4 | 9 | 650/175 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Hussars` | `cavalry/light` | 32/1 | 13/6/5/6/4 | 11 | 750/210 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 6/2/0/7/4 | 5 | 500/175 |
| `Polish Shooters` | `cavalry/missile` | 32/1 | 5/1/4/4/4 | 3 | 510/175 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/4/3/0 | 3 | 300/100 |
| `Lithuanian Archers` | `infantry/missile` | 48/1 | 5/1/0/3/6 | 3 | 430/125 |
| `Dismounted Lithuanian Cavalry` | `infantry/missile` | 48/1 | 7/2/0/6/6 | 5 | 420/150 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Woodsmen` | `infantry/light` | 48/1 | 13/4/0/1/0 | 3 | 170/70 |
| `EE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/3 | 3 | 160/100 |
| `Slav Mercenaries` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/150 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `EE Spearmen` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 500/125 |
| `Dismounted Polish Knights` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/225 |
| `Dismounted Polish Nobles` | `infantry/spearmen` | 48/1 | 7/3/5/3/6 | 5 | 410/150 |
| `EE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `EE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `CE Wagon Fort` | `infantry/missile` | 48/1 | 16/3/4/8/0 | 9 | 1250/150 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 570/55 |
| `King Wladyslaw` | `cavalry/heavy` | 16/2 | 13/8/8/5/4 | 11 | 870/250 |

</details>

<details><summary><code>portugal</code>（29 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `grande carrack` | `ship/light` | 60/1 | 55/0/0/55/0 | 5 | 1500/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Portuguese Knights` | `cavalry/heavy` | 32/1 | 10/8/8/4/4 | 9 | 700/250 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights of Santiago` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/2/4/7/4 | 5 | 520/175 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Portuguese Arquebusiers` | `infantry/missile` | 48/1 | 16/3/5/8/0 | 9 | 760/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Lusitanian Javelinmen` | `infantry/missile` | 48/1 | 8/2/0/4/3 | 5 | 330/100 |
| `Almughavars` | `infantry/missile` | 48/1 | 13/3/0/5/3 | 11 | 640/150 |
| `Swordsmen Militia` | `infantry/light` | 48/1 | 11/2/5/7/6 | 5 | 400/100 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Aventuros` | `infantry/spearmen` | 60/1 | 14/4/5/5/0 | 11 | 610/185 |
| `Dismounted Conquistadores` | `infantry/heavy` | 48/1 | 16/3/7/9/6 | 11 | 690/150 |
| `Dismounted Portuguese Knights` | `infantry/heavy` | 48/1 | 21/6/8/5/0 | 11 | 530/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1400/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |

</details>

<details><summary><code>russia</code>（27 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `ladya` | `ship/light` | 40/1 | 35/0/0/35/0 | 5 | 870/150 |
| `Druzhina` | `cavalry/heavy` | 4/1 | 9/6/4/6/0 | 8 | 900/300 |
| `Tsars Guard` | `cavalry/heavy` | 26/1 | 8/6/4/5/0 | 6 | 800/270 |
| `EE Cavalry Militia` | `cavalry/heavy` | 32/1 | 7/3/4/3/4 | 3 | 350/150 |
| `EE Bodyguard` | `cavalry/heavy` | 16/2 | 14/5/7/7/4 | 11 | 820/250 |
| `EE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/4 | 11 | 910/250 |
| `Kazaks` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/150 |
| `Boyar Sons` | `cavalry/missile` | 32/1 | 8/2/5/5/4 | 5 | 800/300 |
| `Dvor Cavalry` | `cavalry/missile` | 32/1 | 10/3/5/7/4 | 9 | 800/250 |
| `Cossack Cavalry` | `cavalry/missile` | 32/1 | 8/3/0/8/3 | 9 | 700/150 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Cossack Musketeers` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 8 | 1050/310 |
| `EE Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/4/3/0 | 3 | 300/100 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Woodsmen` | `infantry/light` | 48/1 | 13/4/0/1/0 | 3 | 170/70 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `EE Spearmen` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 500/125 |
| `Berdiche Axemen` | `infantry/missile` | 40/1 | 20/0/3/6/0 | 6 | 700/300 |
| `Dismounted Druchima` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 8 | 1050/300 |
| `Dismounted Boyar Sons` | `infantry/heavy` | 48/1 | 11/3/5/4/6 | 9 | 900/300 |
| `Dismounted Dvor` | `infantry/missile` | 48/1 | 11/3/5/4/6 | 9 | 770/225 |
| `EE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1400/250 |
| `EE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `Gulay Gorod` | `siege/missile` | 20/1 | 8/2/3/6/0 | 6 | 800/200 |
| `francenave` | `infantry/missile` | 40/1 | 37/0/3/7/0 | 8 | 800/130 |

</details>

<details><summary><code>saxons</code>（6 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Peasant Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `English Huscarls` | `infantry/heavy` | 48/1 | 17/6/5/4/0 | 9 | 380/175 |
| `Theigns` | `infantry/spearmen` | 48/1 | 9/4/5/4/6 | 9 | 610/150 |
| `Saxon Bodyguard` | `infantry/heavy` | 24/1 | 17/6/5/4/0 | 9 | 410/85 |
| `King Harold` | `infantry/heavy` | 24/2 | 20/6/5/5/6 | 11 | 880/375 |

</details>

<details><summary><code>scotland</code>（36 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Merchant Cavalry Militia` | `cavalry/light` | 40/1 | 7/2/3/5/0 | 4 | 450/150 |
| `Highland Nobles` | `infantry/heavy` | 40/1 | 12/5/3/6/0 | 8 | 580/200 |
| `Highland Rabble` | `infantry/heavy` | 40/1 | 9/3/3/5/3 | 8 | 450/170 |
| `Highlanders` | `infantry/heavy` | 40/1 | 10/3/3/6/0 | 8 | 600/140 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Noble Highland Archers` | `infantry/missile` | 48/1 | 7/3/5/4/3 | 9 | 600/175 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Scots Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Heavy Pike Militia` | `infantry/spearmen` | 60/1 | 9/3/8/3/0 | 5 | 410/185 |
| `Noble Pikemen` | `infantry/spearmen` | 60/1 | 11/4/8/4/0 | 9 | 570/215 |
| `Noble Swordsmen` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/175 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `Galloglaich Mercs` | `infantry/heavy` | 48/1 | 17/6/5/4/0 | 9 | 380/180 |
| `Dismounted NE Bodyguard` | `infantry/heavy` | 16/2 | 16/3/9/9/3 | 11 | 570/55 |
| `tiandihui` | `infantry/heavy` | 55/1 | 9/4/4/5/3 | 8 | 550/170 |
| `Dali javelimen` | `infantry/missile` | 42/1 | 7/3/4/4/2 | 6 | 400/90 |
| `huiminspear` | `infantry/spearmen` | 40/1 | 7/3/3/5/0 | 4 | 450/100 |
| `xiaodaohuisword` | `infantry/heavy` | 30/1 | 9/2/2/6/0 | 12 | 500/100 |
| `saidearcher` | `infantry/missile` | 40/1 | 6/4/5/3/0 | 5 | 450/50 |
| `tusi_xbow` | `infantry/missile` | 40/1 | 7/1/3/3/0 | 4 | 350/100 |
| `nian Bombard` | `siege/missile` | 20/1 | 6/3/3/4/0 | 5 | 1400/250 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |
| `Border Horse` | `cavalry/light` | 40/1 | 8/3/4/5/2 | 8 | 400/150 |
| `Granadine Jinetes` | `cavalry/missile` | 40/1 | 8/2/4/4/2 | 4 | 450/175 |
| `Highland Archers` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 5 | 320/100 |
| `Highland Pikemen` | `infantry/spearmen` | 60/1 | 1/2/2/2/0 | 3 | 400/125 |

</details>

<details><summary><code>sicily</code>（26 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Norman Knights` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 930/250 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 8/7/9/3/3 | 5 | 520/400 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Sicilian Muslim Archers` | `infantry/missile` | 48/1 | 9/2/4/6/0 | 5 | 550/125 |
| `Southern Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Sword and Buckler Men` | `infantry/light` | 48/1 | 13/3/5/8/6 | 9 | 540/150 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/1 | 13/3/7/8/6 | 9 | 570/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `Hand canno` | `siege/missile` | 20/1 | 7/3/3/5/0 | 6 | 2000/320 |
| `Hand Gunnmen` | `cavalry/missile` | 26/1 | 13/2/3/5/0 | 5 | 850/210 |
| `Hand Gunners` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 8 | 1200/400 |
| `huizuqibing` | `cavalry/light` | 4/1 | 9/2/4/6/0 | 10 | 400/110 |
| `huai_Ribault` | `siege/missile` | 20/1 | 8/1/3/5/0 | 5 | 1800/250 |

</details>

<details><summary><code>slave</code>（229 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Skythikon` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `qing xianglan cav` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `qing xiangbai cav` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `qing xianghuang cav` | `cavalry/missile` | 27/1 | 6/4/7/4/0 | 5 | 700/100 |
| `Byzantine Cavalry` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `qing zhenglan cav` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `qing zhengbai cav` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `qing zhenghuang cav` | `cavalry/heavy` | 27/1 | 5/4/8/5/0 | 6 | 700/100 |
| `Quapukulu` | `cavalry/heavy` | 100/1 | 8/3/4/5/0 | 8 | 650/100 |
| `ME Bodyguard` | `cavalry/heavy` | 8/1 | 9/5/6/6/0 | 9 | 1120/280 |
| `Byzantine Infantry` | `infantry/heavy` | 50/1 | 7/3/3/5/0 | 4 | 450/120 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 6/4/3/4/0 | 4 | 420/100 |
| `lvying spear` | `infantry/spearmen` | 60/1 | 6/2/2/4/0 | 2 | 350/70 |
| `lvying sword` | `infantry/heavy` | 50/1 | 6/3/2/3/1 | 2 | 250/80 |
| `lvying archer` | `infantry/missile` | 48/1 | 5/2/2/4/0 | 2 | 200/100 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/4/2/5/0 | 3 | 350/110 |
| `ME Peasants` | `infantry/light` | 50/1 | 4/2/2/4/0 | 1 | 200/70 |
| `Saracen Militia` | `infantry/spearmen` | 50/1 | 8/2/4/6/0 | 7 | 600/150 |
| `Janissary Musketeers` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 3 | 520/100 |
| `Azabs` | `infantry/light` | 50/1 | 6/3/2/4/0 | 3 | 300/100 |
| `TaiPing Religion Peasants` | `infantry/light` | 60/1 | 5/5/1/2/0 | 3 | 100/50 |
| `Taiping Recruit Spearmen` | `infantry/spearmen` | 60/1 | 7/2/2/5/0 | 3 | 220/60 |
| `Mailed Knights` | `cavalry/heavy` | 27/1 | 7/4/6/5/0 | 6 | 680/250 |
| `Italian Militia` | `infantry/light` | 40/1 | 8/4/2/5/0 | 5 | 250/100 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/4/3/3/0 | 2 | 300/170 |
| `shidaikai Archers` | `infantry/missile` | 48/1 | 5/4/3/3/0 | 3 | 300/170 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/3/4/0 | 5 | 420/120 |
| `shidakai Spearmen` | `infantry/spearmen` | 60/1 | 8/3/3/5/0 | 6 | 420/120 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 9/4/6/5/0 | 9 | 500/150 |
| `Dismounted Italian MAA` | `infantry/heavy` | 50/1 | 10/5/5/5/3 | 8 | 550/170 |
| `Dismounted Broken Lances` | `infantry/light` | 50/1 | 7/4/3/5/0 | 4 | 450/120 |
| `shidaikais Broken Lances` | `infantry/light` | 50/1 | 8/4/3/5/0 | 5 | 450/120 |
| `Feudal Knights` | `cavalry/heavy` | 4/1 | 10/6/4/8/0 | 10 | 200/140 |
| `Archer Militia` | `infantry/missile` | 40/1 | 30/0/3/6/0 | 7 | 800/200 |
| `Merchant Cavalry Militia` | `cavalry/light` | 40/1 | 7/2/3/5/0 | 4 | 450/150 |
| `Highland Nobles` | `infantry/heavy` | 40/1 | 12/5/3/6/0 | 8 | 580/200 |
| `Highland Rabble` | `infantry/heavy` | 40/1 | 9/3/3/5/3 | 8 | 450/170 |
| `Highlanders` | `infantry/heavy` | 40/1 | 10/3/3/6/0 | 8 | 600/140 |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 8 | 570/150 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/180 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/180 |
| `Norman Knights` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `English Knights` | `cavalry/heavy` | 32/1 | 10/8/8/4/4 | 9 | 860/250 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 930/250 |
| `Imperial Knights` | `cavalry/heavy` | 32/1 | 10/8/8/4/4 | 9 | 750/250 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Byzantine Lancers` | `cavalry/heavy` | 32/1 | 8/5/5/4/4 | 5 | 500/210 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 880/250 |
| `Polish Nobles` | `cavalry/missile` | 32/1 | 10/3/5/8/4 | 9 | 800/210 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 840/250 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 11/4/5/7/4 | 9 | 690/210 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/300 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 8/7/9/3/4 | 5 | 670/300 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/300 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 8/7/9/3/3 | 5 | 520/400 |
| `Serbian Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 880/300 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/300 |
| `Hobilars` | `cavalry/light` | 32/1 | 7/3/4/3/0 | 3 | 280/150 |
| `Albanian Cavalry` | `cavalry/light` | 32/1 | 11/5/4/6/0 | 9 | 610/210 |
| `Serbian Hussars` | `cavalry/light` | 32/1 | 13/6/5/6/4 | 11 | 830/250 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 11/5/4/6/3 | 9 | 550/250 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/2/4/7/4 | 5 | 520/175 |
| `Kazaks` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/150 |
| `Boyar Sons` | `cavalry/missile` | 32/1 | 8/2/5/5/4 | 5 | 800/300 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/3/0 | 3 | 400/175 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 6/2/0/7/4 | 5 | 500/175 |
| `Polish Shooters` | `cavalry/missile` | 32/1 | 5/1/4/4/4 | 3 | 510/175 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/180 |
| `S Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/3/0 | 3 | 250/100 |
| `Longbowmen` | `infantry/missile` | 48/1 | 6/1/0/1/3 | 3 | 560/150 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Sicilian Muslim Archers` | `infantry/missile` | 48/1 | 9/2/4/6/0 | 5 | 550/125 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/4/3/0 | 3 | 300/100 |
| `Trebizond Archers` | `infantry/missile` | 48/1 | 9/2/0/4/3 | 5 | 460/150 |
| `Lithuanian Archers` | `infantry/missile` | 48/1 | 5/1/0/3/6 | 3 | 430/125 |
| `Welsh Longbowmen` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 490/150 |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/6/3/6 | 3 | 570/180 |
| `Mercenary Arquebusiers` | `infantry/missile` | 48/1 | 14/1/5/3/0 | 3 | 610/180 |
| `Free Company Longbowmen` | `infantry/missile` | 48/1 | 6/1/5/3/0 | 3 | 590/180 |
| `Bulgarian Brigands` | `infantry/missile` | 48/1 | 7/1/4/5/3 | 3 | 490/100 |
| `Mercenary Crossbowmen` | `infantry/missile` | 48/1 | 12/1/4/3/0 | 3 | 430/180 |
| `Balkan Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/120 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Southern Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/3 | 3 | 270/100 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Woodsmen` | `infantry/light` | 48/1 | 13/4/0/1/0 | 3 | 170/70 |
| `SE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/100 |
| `Slav Levies` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 210/100 |
| `Croat Axemen` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 1100/150 |
| `Transilvanian Peasants` | `infantry/light` | 48/1 | 5/2/0/1/0 | 3 | 270/100 |
| `Viking Raiders` | `infantry/light` | 60/1 | 9/2/0/3/6 | 5 | 480/155 |
| `Irish Kerns` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 250/100 |
| `Catalans` | `infantry/missile` | 48/1 | 13/3/4/5/3 | 11 | 720/180 |
| `Slav Mercenaries` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/150 |
| `Pilgrims` | `infantry/light` | 60/1 | 2/1/0/1/0 | 3 | 120/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Flagellants` | `infantry/light` | 48/1 | 10/4/0/1/3 | 9 | 410/70 |
| `Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Scots Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Byzantine Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/155 |
| `SE Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Welsh Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/3 | 5 | 340/125 |
| `Flemish Pikemen` | `infantry/spearmen` | 60/1 | 9/3/5/3/0 | 5 | 340/155 |
| `Swiss Pikemen` | `infantry/spearmen` | 60/1 | 14/4/0/5/0 | 11 | 470/185 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 60/1 | 11/4/0/4/0 | 9 | 350/225 |
| `Mercenary Spearmen` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/185 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/185 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/150 |
| `Norse Swordsmen` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 5 | 400/150 |
| `Galloglaich` | `infantry/heavy` | 48/1 | 17/6/5/4/0 | 9 | 600/150 |
| `Free Company Men at Arms` | `infantry/heavy` | 48/1 | 16/5/8/3/0 | 5 | 330/180 |
| `Dismounted Frankish Knights` | `infantry/spearmen` | 48/1 | 9/4/7/4/6 | 9 | 670/270 |
| `Dismounted Mercenary Knights` | `infantry/heavy` | 48/1 | 13/3/9/8/6 | 9 | 640/270 |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | 48/1 | 9/3/8/3/6 | 5 | 580/270 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 510/150 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 8/2/0/5/3 | 5 | 540/150 |
| `Bedouin Cavalry` | `cavalry/light` | 32/1 | 9/4/0/5/4 | 5 | 430/180 |
| `Bedouin Camel Riders` | `cavalry/missile` | 32/1 | 8/2/0/7/3 | 5 | 630/300 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 510/175 |
| `Mamluk Archers` | `cavalry/missile` | 32/1 | 8/3/5/7/3 | 9 | 900/210 |
| `Mamluks` | `cavalry/heavy` | 32/1 | 11/5/6/6/3 | 9 | 820/210 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 11/5/0/6/4 | 9 | 600/300 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 29/1 | 10/6/8/5/0 | 9 | 750/300 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 800/300 |
| `Turkopoles` | `cavalry/missile` | 32/1 | 6/1/4/3/3 | 3 | 530/210 |
| `Akinjis` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 420/150 |
| `Desert Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/100 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 7/1/0/1/3 | 3 | 470/125 |
| `Sudanese Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/6 | 3 | 350/100 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 48/1 | 12/1/0/4/0 | 3 | 400/100 |
| `Armenian Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/150 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `Sudanese Tribesmen` | `infantry/light` | 48/1 | 11/2/0/7/3 | 5 | 260/100 |
| `Ghazis` | `infantry/light` | 48/1 | 10/3/0/1/6 | 9 | 490/70 |
| `Mutatawwi'a` | `infantry/light` | 48/1 | 13/6/0/1/0 | 9 | 160/70 |
| `Aztec Peasants` | `infantry/light` | 60/1 | 7/1/0/1/3 | 3 | 180/90 |
| `Aztec Spearmen` | `infantry/spearmen` | 60/1 | 7/2/0/3/3 | 5 | 220/125 |
| `Aztec Archers` | `infantry/missile` | 60/1 | 5/1/4/1/3 | 3 | 370/125 |
| `Aztec Spear Throwers` | `infantry/missile` | 60/1 | 4/1/0/1/3 | 3 | 220/125 |
| `Jaguar Warriors` | `infantry/light` | 60/1 | 14/3/4/5/3 | 11 | 570/185 |
| `Tlaxcalan Mercenaries` | `infantry/light` | 48/1 | 9/2/4/3/3 | 5 | 310/125 |
| `Tlaxcalan Archers` | `infantry/missile` | 48/1 | 5/1/4/1/3 | 3 | 340/100 |
| `Native Mercenaries` | `infantry/light` | 60/1 | 9/2/0/3/3 | 5 | 280/155 |
| `Native Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 250/100 |
| `Native Warriors` | `infantry/light` | 60/1 | 8/2/0/3/3 | 5 | 270/125 |
| `CE Wagon Fort` | `infantry/missile` | 48/1 | 16/3/4/8/0 | 9 | 1250/150 |
| `Hussites` | `infantry/missile` | 48/1 | 15/3/5/9/0 | 11 | 1250/150 |
| `Great Cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |
| `Welsh Longbowmen Mercs` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 490/180 |
| `Bulgarian Brigands Mercs` | `infantry/missile` | 48/1 | 7/1/4/5/3 | 3 | 490/150 |
| `Irish Kerns Mercs` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 250/125 |
| `Welsh Spearmen Mercs` | `infantry/spearmen` | 60/1 | 7/3/0/3/3 | 5 | 340/150 |
| `Flemish Pikemen Mercs` | `infantry/spearmen` | 60/1 | 9/3/5/3/0 | 5 | 340/185 |
| `Swiss Pikemen Mercs` | `infantry/spearmen` | 60/1 | 14/4/0/5/0 | 11 | 470/225 |
| `Galloglaich Mercs` | `infantry/heavy` | 48/1 | 17/6/5/4/0 | 9 | 380/180 |
| `Turkomans Mercs` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 510/180 |
| `Elephants Mercs` | `cavalry/heavy` | 18/1 | 16/3/16/7/0 | 9 | 2090/350 |
| `Elephant Artillery Mercs` | `cavalry/heavy` | 12/1 | 28/3/16/7/0 | 9 | 2750/350 |
| `Afghan Javelinmen Mercs` | `infantry/missile` | 48/1 | 10/3/0/8/6 | 9 | 640/150 |
| `Sudanese Tribesmen Mercs` | `infantry/light` | 60/1 | 13/3/0/5/3 | 5 | 300/155 |
| `Elephant Rocketeer` | `cavalry/heavy` | 12/1 | 63/3/16/7/0 | 9 | 2500/350 |
| `Mercenary Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `Mercenary Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Mercenary Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |
| `Mercenary Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |
| `Dismounted Crusader Knights` | `infantry/heavy` | 48/1 | 16/3/7/9/6 | 11 | 690/270 |
| `tiandihui` | `infantry/heavy` | 55/1 | 9/4/4/5/3 | 8 | 550/170 |
| `Cavalerie Carolineer` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 1200/160 |
| `US Zouaves` | `infantry/missile` | 30/1 | 37/0/3/5/0 | 6 | 800/200 |
| `Skythiko` | `infantry/missile` | 50/1 | 6/4/4/5/0 | 4 | 750/180 |
| `qingxianglancava` | `infantry/spearmen` | 50/1 | 7/4/5/4/0 | 3 | 500/150 |
| `US Milice Est` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 6 | 700/130 |
| `Aztec Warriors` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 8 | 750/200 |
| `ME Peasan` | `infantry/light` | 50/1 | 5/2/2/4/2 | 2 | 150/50 |
| `Dali javelimen` | `infantry/missile` | 42/1 | 7/3/4/4/2 | 6 | 400/90 |
| `Enxike_Light_Lancer` | `cavalry/light` | 24/1 | 8/8/4/6/0 | 9 | 650/100 |
| `JP qingbubing` | `infantry/missile` | 30/1 | 20/0/3/6/0 | 8 | 800/180 |
| `JP earybubing` | `infantry/missile` | 40/1 | 40/0/3/6/0 | 8 | 610/100 |
| `taipingguners` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 6 | 720/130 |
| `shidakaguners` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 6 | 720/130 |
| `francejiangjun` | `cavalry/heavy` | 4/1 | 10/6/4/7/0 | 9 | 850/200 |
| `franceyuenan` | `infantry/missile` | 40/1 | 20/0/3/5/0 | 5 | 550/100 |
| `franceblackman` | `infantry/missile` | 40/1 | 37/0/3/6/0 | 7 | 650/100 |
| `ME Levy Spearmen` | `infantry/spearmen` | 60/1 | 6/2/3/3/2 | 3 | 310/55 |
| `ME Town Militia` | `infantry/spearmen` | 48/1 | 7/2/4/4/3 | 6 | 450/80 |
| `madelasi_gunners` | `infantry/missile` | 40/1 | 22/0/3/6/0 | 6 | 1050/120 |
| `SE Bodyguard` | `cavalry/heavy` | 12/1 | 8/4/8/6/0 | 8 | 800/200 |
| `Mongol Light Lancers` | `cavalry/heavy` | 27/1 | 7/4/6/4/2 | 7 | 790/120 |
| `Mongol Foot Archers` | `infantry/missile` | 50/1 | 6/1/4/3/2 | 4 | 450/90 |
| `Khan's Guard` | `cavalry/heavy` | 27/1 | 7/4/7/5/2 | 7 | 950/180 |
| `Mongol Heavy Archers` | `cavalry/missile` | 27/1 | 6/3/5/4/0 | 7 | 750/200 |
| `Mongol Heavy Lancers` | `cavalry/light` | 27/1 | 5/4/3/5/0 | 6 | 650/180 |
| `Mongol Light Lancer` | `cavalry/light` | 27/1 | 6/3/3/5/2 | 5 | 550/120 |
| `MongolbaqiArchers` | `cavalry/missile` | 27/1 | 6/3/4/4/0 | 6 | 650/150 |
| `Dismounted Light Lancers` | `infantry/heavy` | 50/1 | 9/5/5/4/0 | 12 | 500/150 |
| `Mongol Horse Archers` | `cavalry/missile` | 27/1 | 6/3/2/5/0 | 5 | 450/100 |
| `Dismounted Archers` | `cavalry/missile` | 27/1 | 6/5/4/5/0 | 6 | 500/100 |
| `huayongy_gunners` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 6 | 1000/160 |
| `yingguonavys` | `infantry/missile` | 40/1 | 13/0/3/7/0 | 8 | 1000/200 |
| `francehuatou` | `infantry/missile` | 40/1 | 11/0/3/7/0 | 7 | 600/160 |
| `chuyongbiaoqiang` | `infantry/missile` | 42/1 | 8/3/3/4/1 | 5 | 300/90 |
| `chunyongchazi` | `infantry/spearmen` | 48/1 | 7/3/3/4/2 | 5 | 400/140 |
| `huizuqibing` | `cavalry/light` | 4/1 | 9/2/4/6/0 | 10 | 400/110 |
| `hunterarcher` | `infantry/spearmen` | 40/1 | 7/5/3/4/0 | 5 | 450/100 |
| `huiminspear` | `infantry/spearmen` | 40/1 | 7/3/3/5/0 | 4 | 450/100 |
| `xiaodaohuisword` | `infantry/heavy` | 30/1 | 9/2/2/6/0 | 12 | 500/100 |
| `saidearcher` | `infantry/missile` | 40/1 | 6/4/5/3/0 | 5 | 450/50 |
| `tusi_xbow` | `infantry/missile` | 40/1 | 7/1/3/3/0 | 4 | 350/100 |
| `menggudaoqi` | `cavalry/light` | 25/1 | 8/2/4/6/0 | 5 | 550/300 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |
| `yihetanbigsword` | `infantry/light` | 50/1 | 8/7/3/5/0 | 6 | 500/200 |
| `hongdengzhao` | `infantry/light` | 20/1 | 6/3/2/3/0 | 5 | 400/200 |
| `Border Horse` | `cavalry/light` | 40/1 | 8/3/4/5/2 | 8 | 400/150 |
| `Granadine Jinetes` | `cavalry/missile` | 40/1 | 8/2/4/4/2 | 4 | 450/175 |
| `Highland Archers` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 5 | 320/100 |
| `Highland Pikemen` | `infantry/spearmen` | 60/1 | 1/2/2/2/0 | 3 | 400/125 |

</details>

<details><summary><code>spain</code>（37 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `grande carrack` | `ship/light` | 60/1 | 55/0/0/55/0 | 5 | 1500/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 930/250 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 10/8/11/4/0 | 9 | 770/320 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights of Santiago` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/2/4/7/4 | 5 | 520/175 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/3 | 3 | 270/100 |
| `Almughavars` | `infantry/missile` | 48/1 | 13/3/0/5/3 | 11 | 640/150 |
| `Sword and Buckler Men` | `infantry/light` | 48/1 | 13/3/5/8/6 | 9 | 540/150 |
| `Swordsmen Militia` | `infantry/light` | 48/1 | 11/2/5/7/6 | 5 | 400/100 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Tercio Pikemen` | `infantry/spearmen` | 60/1 | 11/4/0/4/0 | 9 | 350/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Dismounted Chivalric Knights` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/225 |
| `Dismounted Conquistadores` | `infantry/heavy` | 48/1 | 16/3/7/9/6 | 11 | 690/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1400/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |
| `Hernan Cortes` | `cavalry/heavy` | 16/1 | 13/6/8/6/4 | 11 | 580/250 |
| `Hand canno` | `siege/missile` | 20/1 | 7/3/3/5/0 | 6 | 2000/320 |
| `Hand Gunnmen` | `cavalry/missile` | 26/1 | 13/2/3/5/0 | 5 | 850/210 |
| `Hand Gunners` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 8 | 1200/400 |
| `huizuqibing` | `cavalry/light` | 4/1 | 9/2/4/6/0 | 10 | 400/110 |
| `changshengcanno` | `siege/missile` | 20/1 | 8/3/3/6/0 | 7 | 1800/200 |
| `huai_Ribault` | `siege/missile` | 20/1 | 8/1/3/5/0 | 5 | 1800/250 |

</details>

<details><summary><code>timurids</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Peasants` | `infantry/light` | 50/1 | 4/2/2/4/0 | 1 | 200/70 |
| `Turkish Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 420/150 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 510/150 |
| `Elephants` | `cavalry/heavy` | 18/1 | 16/3/5/7/0 | 9 | 2090/0 |
| `Elephant Artillery` | `cavalry/heavy` | 12/1 | 28/3/5/7/0 | 9 | 2750/0 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 29/1 | 10/6/8/5/0 | 9 | 750/300 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 850/150 |
| `Afghan Javelinmen` | `infantry/missile` | 48/1 | 10/3/0/8/6 | 9 | 640/125 |
| `ME Halberd Militia` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Sabadar Militia` | `infantry/missile` | 48/1 | 9/3/5/4/6 | 9 | 780/0 |
| `AS Catapult` | `siege/missile` | 30/1 | 6/3/4/4/0 | 9 | 400/150 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |
| `AS Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1400/250 |
| `AS Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1600/250 |
| `AS Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |
| `AS Trebuchet` | `siege/missile` | 25/1 | 6/2/4/3/2 | 4 | 430/100 |
| `AS Ballista` | `siege/missile` | 30/1 | 6/2/4/3/2 | 4 | 470/150 |
| `AS Bombard` | `siege/missile` | 20/1 | 6/3/3/4/0 | 3 | 1300/250 |

</details>

<details><summary><code>turks</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `ME Bodyguard` | `cavalry/heavy` | 8/1 | 9/5/6/6/0 | 9 | 1120/280 |
| `Byzantine Infantry` | `infantry/heavy` | 50/1 | 7/3/3/5/0 | 4 | 450/120 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 6/4/3/4/0 | 4 | 420/100 |
| `Hashishim` | `infantry/heavy` | 60/1 | 8/3/4/5/2 | 6 | 600/140 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/4/2/5/0 | 3 | 350/110 |
| `Sipahi Lancers` | `cavalry/light` | 27/1 | 6/3/3/4/0 | 4 | 600/150 |
| `Janissary Heavy Inf` | `infantry/heavy` | 12/1 | 12/6/8/6/0 | 10 | 900/200 |
| `ME Grand Bombard` | `siege/missile` | 20/1 | 4/2/3/3/0 | 4 | 1400/200 |
| `NE Mortar` | `siege/missile` | 20/1 | 6/3/3/3/0 | 4 | 1600/210 |
| `ME Peasants` | `infantry/light` | 50/1 | 4/2/2/4/0 | 1 | 200/70 |
| `qing plate cav` | `cavalry/light` | 27/1 | 8/2/6/3/2 | 7 | 750/200 |
| `Saracen Militia` | `infantry/spearmen` | 50/1 | 8/2/4/6/0 | 7 | 600/150 |
| `Janissary Musketeers` | `infantry/missile` | 40/1 | 42/0/3/4/0 | 3 | 520/100 |
| `Turkish Archers` | `infantry/missile` | 52/1 | 6/4/5/5/0 | 8 | 700/130 |
| `Turkish Javelinmen` | `infantry/heavy` | 40/1 | 8/2/5/7/0 | 9 | 800/200 |
| `Halberd Militia` | `infantry/heavy` | 50/1 | 12/5/4/5/0 | 6 | 650/170 |
| `Azabs` | `infantry/light` | 50/1 | 6/3/2/4/0 | 3 | 300/100 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `dromon` | `ship/light` | 30/1 | 20/0/0/20/0 | 8 | 600/150 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Alan Light Cavalry` | `cavalry/light` | 32/1 | 11/5/4/6/3 | 9 | 550/250 |
| `Turkish Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 420/150 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 510/150 |
| `Sipahis` | `cavalry/missile` | 32/1 | 8/2/5/7/3 | 5 | 760/175 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 29/1 | 10/6/8/5/0 | 9 | 750/300 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/9/6/4 | 11 | 1070/250 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 800/300 |
| `Ottoman Infantry` | `infantry/missile` | 48/1 | 9/2/5/6/6 | 5 | 670/150 |
| `Janissary Archers` | `infantry/missile` | 48/1 | 10/3/5/8/0 | 11 | 780/175 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 850/150 |
| `Armenian Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/150 |
| `ME Halberd Militia` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 48/1 | 9/4/5/4/6 | 9 | 630/175 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `ME Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1200/250 |
| `ME Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |
| `Afghan Javelinmen Mercs` | `infantry/missile` | 48/1 | 10/3/0/8/6 | 9 | 640/150 |
| `Qilich Arslan` | `cavalry/heavy` | 16/2 | 14/5/7/7/4 | 11 | 820/250 |
| `yongying_gunners` | `infantry/missile` | 40/1 | 40/0/3/4/0 | 5 | 600/100 |
| `chuyongbiaoqiang` | `infantry/missile` | 42/1 | 8/3/3/4/1 | 5 | 300/90 |
| `chunyongchazi` | `infantry/spearmen` | 48/1 | 7/3/3/4/2 | 5 | 400/140 |
| `saidearcher` | `infantry/missile` | 40/1 | 6/4/5/3/0 | 5 | 450/50 |
| `tusi_xbow` | `infantry/missile` | 40/1 | 7/1/3/3/0 | 4 | 350/100 |
| `Korea_monk_cudgel` | `infantry/light` | 10/1 | 10/8/3/10/0 | 10 | 250/30 |

</details>

<details><summary><code>venice</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 5 | 1150/275 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 10/8/9/4/0 | 9 | 730/320 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Stradiots` | `cavalry/missile` | 32/1 | 14/2/5/5/0 | 14 | 750/210 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Venetian Archers` | `infantry/missile` | 40/1 | 13/0/3/6/0 | 7 | 850/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Venetian Heavy Infantry` | `infantry/missile` | 40/1 | 10/0/3/6/0 | 8 | 850/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Catapult` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/150 |
| `NE Trebuchet` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 430/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Carroccio Standard V` | `siege/missile` | 24/1 | 6/2/3/3/0 | 6 | 1600/200 |

</details>
