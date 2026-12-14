# CRPFR 1

- **來源**: `/tmp/m2ex_inbox_digest/crpfr_1`
- **CAS 入庫狀態**: `crpfr@1.0`（100% 可還原；37,666 檔 / 9.09 GB / 去重省 4.00 GB / 驗證 24,331 物件 / 索引 `crpfr@1.0.json`）
- **檔案識別**: `crpfr_1`

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `CRPFR/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **4526** | `monitor_event`: **236** | Counters: **5** | `historic_event`: **101** | `spawn_army`: **68**
- 主要監聽事件: `FactionTurnStart` (142), `GuildUpgraded` (29), `BuildingDestroyed` (29), `PreFactionTurnStart` (12), `FactionAllianceDeclared` (4), `FactionBreakAlliance` (4), `EventCounter` (1), `MissionFinished` (1)
- 歷史事件範例: `2nd_mongol_invasion`, `2nd_prussian_uprising`, `3rd_mongol_invasion`, `3rd_swedish_crusade`, `ask_second_time`, `avignon_papacy`, `battle_of_kressenbrunn`, `battle_on_the_marchfeld`, `benedict_return`, `bohemia_lost_austria`, `boleslaw_attacks_bishop`, `boleslaw_humbles_himself`, `campaign_start`, `cracow_earthquake`, `crusaders_arrives`, `daniel_crowned`, `death_of_herkus_monte`, `death_of_louis_ix`, `delegation_to_pope`, `delegation_to_rome`, `dissolution_of_templars`, `eight_crusade`, `end_of_arpad_dynasty`, `end_of_interregnum`, `end_of_templars` ... (+76)
- 計數器範例: `crusader1_active`, `crusader2_active`, `crusader3_active`, `teutonic_lithuania_allied`, `teutonic_prussia_allied`

- 其他腳本/事件：`py`=1, `descr_events`=1

---

## 2. 勢力 (Factions)

來源：`CRPFR/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `poland` | `northern_european` | `catholic` | True | True |
| `portugal` | `northern_european` | `catholic` | True | True |
| `masovia` | `northern_european` | `catholic` | True | True |
| `scotland` | `northern_european` | `catholic` | True | True |
| `spain` | `northern_european` | `catholic` | True | True |
| `byzantium` | `northern_european` | `catholic` | True | True |
| `venice` | `northern_european` | `catholic` | True | True |
| `sicily` | `northern_european` | `catholic` | True | True |
| `hungary` | `northern_european` | `catholic` | True | True |
| `kalmar_union` | `northern_european` | `catholic` | True | True |
| `milan` | `northern_european` | `catholic` | True | True |
| `denmark` | `northern_european` | `catholic` | True | True |
| `norway` | `northern_european` | `catholic` | True | True |
| `england` | `northern_european` | `catholic` | True | True |
| `hre` | `northern_european` | `catholic` | True | True |
| `france` | `northern_european` | `catholic` | True | True |
| `teutonic_order` | `northern_european` | `catholic` | True | teutonic |
| `aztecs` | `northern_european` | `catholic` | True | teutonic |
| `lithuania` | `eastern_european` | `pagan` | True | True |
| `timurids` | `eastern_european` | `orthodox` | True | True |
| `papal_states` | `eastern_european` | `orthodox` | True | True |
| `novgorod` | `eastern_european` | `orthodox` | True | True |
| `prussia` | `eastern_european` | `pagan` | True | True |
| `normans` | `eastern_european` | `orthodox` | True | True |
| `egypt` | `eastern_european` | `orthodox` | True | True |
| `russia` | `eastern_european` | `orthodox` | True | True |
| `moors` | `eastern_european` | `orthodox` | True | True |
| `turks` | `eastern_european` | `orthodox` | True | True |
| `saxons` | `eastern_european` | `orthodox` | True | True |
| `mongols` | `middle_eastern` | `islam` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `CRPFR/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (30): `poland`, `portugal`, `masovia`, `scotland`, `spain`, `byzantium`, `venice`, `sicily`, `hungary`, `kalmar_union`, `milan`, `denmark`, `norway`, `england`, `hre`, `france`, `teutonic_order`, `aztecs`, `lithuania`, `timurids`, `papal_states`, `novgorod`, `normans`, `egypt`, `russia`, `moors`, `turks`, `saxons`, `mongols`, `prussia`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:24, `hre`:22, `denmark`:20, `aztecs`:20, `poland`:18, `lithuania`:18, `england`:16, `timurids`:16, `milan`:15, `novgorod`:15, `masovia`:13, `france`:13, `normans`:13, `turks`:13, `papal_states`:12

---

## 3. 建築樹 (Building Tree)

來源：`CRPFR/data/export_descr_buildings.txt`（共 **76** 條建築線，隱藏資源 **16** 個）

- `hidden_resources`: `sparta rome italy america atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin horde_target no_pirates no_brigands`

| 建築線 (`building`) | 分類 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `` | 5 |  | 0 |
| `core_castle_building` | `` | 5 |  | 0 |
| `tower` | `` | 2 |  | 0 |
| `castle_tower` | `` | 2 |  | 0 |
| `equestrian` | `` | 5 |  | 0 |
| `barracks` | `` | 7 |  | 0 |
| `castle_barracks` | `` | 5 |  | 0 |
| `professional_military` | `` | 2 |  | 0 |
| `missiles` | `` | 4 |  | 0 |
| `siege` | `` | 3 |  | 0 |
| `castle_siege` | `` | 3 |  | 0 |
| `cannon` | `` | 4 |  | 0 |
| `castle_cannon` | `` | 4 |  | 0 |
| `urban_equestrian` | `` | 2 |  | 0 |
| `smith` | `` | 6 |  | 0 |
| `castle_smith` | `` | 6 |  | 0 |
| `port` | `` | 4 |  | 0 |
| `castle_port` | `` | 4 |  | 0 |
| `sea_trade` | `` | 3 |  | 0 |
| `admiralty` | `` | 2 |  | 0 |
| `market` | `` | 5 |  | 0 |
| `hinterland_roads` | `` | 2 |  | 0 |
| `hinterland_castle_roads` | `` | 2 |  | 0 |
| `hinterland_farms` | `` | 4 |  | 0 |
| `hinterland_mines` | `` | 2 |  | 0 |
| `hinterland_castle_mines` | `` | 2 |  | 0 |
| `health` | `` | 2 |  | 0 |
| `hospital` | `` | 2 |  | 0 |
| `academic` | `` | 3 |  | 0 |
| `temple_dievas` | `` | 3 |  | 0 |
| `temple_dievas_castle` | `` | 1 |  | 0 |
| `temple_perkunas` | `` | 3 |  | 0 |
| `temple_perkunas_castle` | `` | 1 |  | 0 |
| `temple_giltine` | `` | 3 |  | 0 |
| `temple_giltine_castle` | `` | 1 |  | 0 |
| `temple_catholic` | `` | 5 |  | 0 |
| `temple_catholic_castle` | `` | 2 |  | 0 |
| `temple_orthodox` | `` | 5 |  | 0 |
| `temple_orthodox_castle` | `` | 2 |  | 0 |
| `temple_muslim` | `` | 5 |  | 0 |
| `temple_muslim_castle` | `` | 2 |  | 0 |
| `taverns` | `` | 5 |  | 0 |
| `city_hall` | `` | 4 |  | 0 |
| `art` | `` | 2 |  | 0 |
| `bullring` | `` | 1 |  | 0 |
| `bank` | `` | 2 |  | 0 |
| `paper` | `` | 2 |  | 0 |
| `icon_art` | `` | 2 |  | 0 |
| `music` | `` | 2 |  | 0 |
| `tourney` | `` | 2 |  | 0 |
| `castle_academic` | `` | 2 |  | 0 |
| `miechowici_chapter_house` | `` | 3 |  | 0 |
| `dobrzyn_chapter_house` | `` | 3 |  | 0 |
| `red_cross_chapter_house` | `` | 3 |  | 0 |
| `order_of_swan_chapter_house` | `` | 3 |  | 0 |
| `c_miechowici_chapter_house` | `` | 3 |  | 0 |
| `c_dobrzyn_chapter_house` | `` | 3 |  | 0 |
| `c_red_cross_chapter_house` | `` | 3 |  | 0 |
| `c_order_of_swan_chapter_house` | `` | 3 |  | 0 |
| `caravan` | `` | 2 |  | 0 |
| `guild_assassins_guild` | `` | 3 |  | 0 |
| `guild_assassins_muslim_guild` | `` | 3 |  | 0 |
| `guild_masons_guild` | `` | 3 |  | 0 |
| `guild_theologians_guild` | `` | 3 |  | 0 |
| `guild_merchants_guild` | `` | 3 |  | 0 |
| `guild_hanseatic_guild` | `` | 1 |  | 0 |
| `guild_alchemists_guild` | `` | 3 |  | 0 |
| `guild_thiefs_guild` | `` | 3 |  | 0 |
| `guild_explorers_guild` | `` | 3 |  | 0 |
| `guild_swordsmiths_guild` | `` | 3 |  | 0 |
| `templars_chapter_house` | `` | 3 |  | 0 |
| `st_johns_chapter_house` | `` | 3 |  | 0 |
| `guild_horse_breeders_guild` | `` | 3 |  | 0 |
| `convert_to_castle` | `` | 3 |  | 0 |
| `convert_to_city` | `` | 5 |  | 0 |
| `temple_pagan` | `` | 1 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`CRPFR/data/export_descr_unit.txt`（共 **505** 支兵種）

- 兵種分類統計: `infantry/heavy` (151), `cavalry/heavy` (103), `infantry/missile` (65), `infantry/light` (54), `infantry/spearmen` (46), `siege/missile` (34), `cavalry/light` (22), `cavalry/missile` (19), `ship/light` (10), `siege/light` (1)

### 各勢力兵種表

<details><summary><code>aztecs</code>（83 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Order Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burgher Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burgher Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sword Brethren` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Order Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Light Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Auxilary Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Order Pavise Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Secular Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Heavy Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Secular Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Order Sergeant` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Order Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Order Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Auxilary Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Halbbruder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Order Veteran Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgher Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Livonian Auxiliaries` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Christ Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knechten` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Halbbruder` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Veteran Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `TO Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `TO Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Adv Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Adv English Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv English Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv English Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted English Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Adv Levy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Adv Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Adv Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Adv French Generals Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted French Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Adv French Mounted Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Adv Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>byzantium</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Silesian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Opolean Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Silesian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Silesian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Opolean Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Silesian Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ratibor Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Silesian Mailed Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>denmark</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `dragon boat` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Huscarls` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Danish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Clergy` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scouts` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Scandinavian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Viking Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swordstaff Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Swordstaff Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swordstaff Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Scandinavian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Obudshaer` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Danish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zealand Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Norse Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Heavy Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Armoured Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Armored Clergy` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sami Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gotland Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>egypt</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>england</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `dragon boat` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Huscarls` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Swedish Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Swedish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Clergy` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Scandinavian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Viking Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swordstaff Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Swordstaff Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swordstaff Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Scandinavian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Obudshaer` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Swedish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Norse Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Heavy Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Armoured Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Armored Clergy` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sami Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gotland Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>france</code>（71 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gothic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order of the Swan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Reiters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Imperial Scouts` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Imperial Heavy Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Imperial Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gothic Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sergeant Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Imperial Auxiliary Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Imperial Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zweihander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Forlorn Hope` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Imperial Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mace Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Imperial Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gothic Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Gothic Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hre</code>（73 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gothic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order of the Swan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Reiters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Imperial Scouts` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Imperial Heavy Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Imperial Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gothic Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armoured Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sergeant Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Imperial Auxiliary Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Imperial Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zweihander` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Forlorn Hope` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Imperial Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mace Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Imperial Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gothic Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Gothic Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hungary</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sailors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pomeranian Light Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Light Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Pomeranian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pomeranian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ship Bodyguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pavise Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pomeranian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pomeranian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Auxilaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pomeranian Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>kalmar_union</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sailors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pomeranian Light Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Light Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Pomeranian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pomeranian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ship Bodyguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pavise Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pomeranian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pomeranian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Auxilaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pomeranian Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>lithuania</code>（73 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Followers of Perkunas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sudovian Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Estonian Rebels` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giltines Chosen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Szlachta` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dzukijan Horsemen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Baltic Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lettish Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lithuanian Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tartar Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dievas Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Szlachta` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `L Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Lithuanian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Baltic Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Lithuanian Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sudovian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sudovian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Samogitian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Samogitian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Baltic Berdiche Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lithuanian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lithuanian Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lithuanian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `L Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Merc Sudovian Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>masovia</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Masovian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Masovian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Mounted Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Pavise Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Masovian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Scouts` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Masovian Royal Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Plock Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>milan</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gothic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order of Redcross` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Bohemian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Moravian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bohemian Auxiliary Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bohemian Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bohemian Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sergeant Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moravian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bohemian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Bohemian Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bohemian Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moravian Volunteers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moravian Squires` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mace Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Imperial Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mongols</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `dhow` | `ship/light` | -/-/-/- | -/- | `` |
| `ME Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `ME Town Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ME Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ME Levy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mongol Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mongol Heavy Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Heavy Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khan's Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moors</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>normans</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>norway</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `dragon boat` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Huscarls` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norwegian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Clergy` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norwegian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Iceland Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Viking Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Swordstaff Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Swordstaff Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swordstaff Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Scandinavian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Obudshaer` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Norwegian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Norse Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Heavy Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Armoured Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Armored Clergy` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sami Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gotland Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Svenner` | `cavalry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>novgorod</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Novgorod Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Mercenaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>poland</code>（102 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Przemysl` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Heavy Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Przemysl` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Sandomierz Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lesser Poland Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wawel Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Court Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Armoured Axemens` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Noble Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sandomierz Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Polish Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Bohemian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hungarian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Polish Mounted Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pilgrims` | `infantry/light` | -/-/-/- | -/- | `` |
| `Flagellants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Eastern Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Polish Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Steppe Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Great Cross` | `siege/light` | -/-/-/- | -/- | `` |
| `Mercenary Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mercenary Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Merc Burgher Pikemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Merc Livonian Auxiliaries` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Merc Baltic Archers` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>portugal</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Poznan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Poznan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Greater Poland Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Poznan Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Greater Poland Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Poznan Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Poznan Cutthroats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>prussia</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `PR Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Followers of Perkunas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Giltines Chosen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dievas Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Baltic Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baltic Berdiche Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Prussian Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Baltic Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `P Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Prussian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Heavy Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Heavy Swordsmens` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Veterans` | `infantry/light` | -/-/-/- | -/- | `` |
| `Prussian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Noble Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prussian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Prussian Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `P Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prussian Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Prussian Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tribal Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tribal Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Prussian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>russia</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>saxons</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>scotland</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Masovian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Masovian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Mounted Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Pavise Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Masovian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Czersk Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Czersk Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Czersk Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>sicily</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Greater Poland Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Greater Poland Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kalisz Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kalisz Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kalisz Scouts` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kalisz Heavy Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Bohemian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（216 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `pirate ship` | `ship/light` | -/-/-/- | -/- | `` |
| `merc cog` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cracovian Heavy Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lesser Poland Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cracovian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wroclaw Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Silesian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Heavy Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Opolean Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pavise Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Silesian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Silesian Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ratibor Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Greater Poland Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Greater Poland Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Poznan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greater Poland Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Poznan Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kalisz Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Masovian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Mailed Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Masovian Mounted Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Pavise Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Masovian Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kujavian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kujavian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kujavian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Huscarls` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Danish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norwegian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Swedish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Polish Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Bohemian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Saxonian Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bavarian Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Prussian Spearmen Merc` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Prussian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Finnish Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Finnish Archers Merc` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hungarian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Polish Mounted Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bohemian Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Imperial Heavy Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bohemian Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norwegian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Viking Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sailors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Light Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Light Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pomeranian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pomeranian Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pomeranian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Mercenaries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pilgrims` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Flagellants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Poznan Cutthroats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Eastern Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pomeranian Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gothic Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sergeant Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swordstaff Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Light Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Scandinavian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scandinavian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Norwegian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Danish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Swedish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bohemian Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bohemian Heavy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Moravian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moravian Volunteers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Imperial Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moravian Squires` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imperial Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `German Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mace Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gothic Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Polish Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Steppe Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `ME Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `ME Town Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ME Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ME Levy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mongol Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ME Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mongol Infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hussites` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Cross` | `siege/light` | -/-/-/- | -/- | `` |
| `Mercenary Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mercenary Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mercenary Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burgher Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Light Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Auxilary Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Order Pavise Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Secular Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Heavy Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Secular Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Order Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Livonian Auxiliaries` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knechten` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Order Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merc Burgher Pikemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Merc Livonian Auxiliaries` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sudovian Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Estonian Rebels` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tartar Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dzukijan Horsemen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Baltic Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tartar Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Baltic Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lithuanian Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sudovian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sudovian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Samogitian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Samogitian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lithuanian Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Merc Sudovian Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Merc Baltic Archers` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>spain</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kujavian Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Kujavian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Kujavian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights With Hammers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kujavian Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kujavian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Inowroclaw Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>teutonic_order</code>（83 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Order Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Burgher Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Burgher Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sword Brethren` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Order Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Light Axemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Auxilary Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Order Pavise Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Secular Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Heavy Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Secular Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Pavise Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Order Sergeant` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Order Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Order Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Auxilary Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Halbbruder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Order Veteran Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Burgher Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Livonian Auxiliaries` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Christ Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knechten` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Halbbruder` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Heavy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Order Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Veteran Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `TO Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `TO Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `Adv Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Adv English Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv English Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv English Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted English Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Adv Levy Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Adv Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Adv Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Adv French Generals Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted French Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Adv French Mounted Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Adv Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Adv Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>timurids</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Galician Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galician Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>turks</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Boyar Servants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tsars Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palace Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Cavalry Militia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eastern Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazaks` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Boyar Sons` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dvor Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ruthenian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Eastern Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Prince's Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Kazaks` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slav Levies` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Halberd Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Eastern Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Swordsmen Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Druchima` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyar Sons` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eastern Light Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Palace Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Tsars Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Mace Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruthenian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ruthenian Heavy Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Dvor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mounted Skirmishers` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>venice</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `gun holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `Mailed Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Miechowici` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dobrzyn Brothers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wroclaw Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Silesian Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Silesian Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Halberdiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pavise Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Silesian Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Silesian Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Silesian Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silesian Mailed Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Polish Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Polish Retainers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Merchant Cavalry Militia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Polish Shooters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archer Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hand Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Polish Heavy Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Town Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Nobles` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mangonel` | `siege/missile` | -/-/-/- | -/- | `` |

</details>
