# Hyrule Total War 1.1

- **來源**: `/tmp/m2ex_inbox_digest/hyrule_11`
- **CAS 入庫狀態**: `hyrule@11.0`（100% 可還原；19,240 檔 / 6.62 GB / 去重省 5.12 GB / 驗證 10,353 物件 / 索引 `hyrule@11.0.json`）
- **檔案識別**: `hyrule_11`

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 4 份)
#### `Hyrule/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **128448** | `monitor_event`: **3434** | Counters: **1** | `historic_event`: **113** | `spawn_army`: **2406**
- 主要監聽事件: `FactionTurnStart` (1236), `UnitTrained` (505), `FactionTurnEnd` (425), `BuildingCompleted` (296), `EventCounter` (161), `PreFactionTurnStart` (122), `PostBattle` (119), `CharacterTurnStart` (116)
- 歷史事件範例: `ask_midna_surrender`, `ask_zant_surrender`, `darknut_horonjoin`, `darknut_huskusjoin`, `darknut_subrosianjoin`, `darknut_tokayjoin`, `darknut_zunajoin`, `deku_horonjoin`, `deku_huskusjoin`, `deku_subrosianjoin`, `deku_tokayjoin`, `deku_zunajoin`, `fairy_horonjoin`, `fairy_huskusjoin`, `fairy_subrosianjoin`, `fairy_tokayjoin`, `fairy_zunajoin`, `gerudo_horonjoin`, `gerudo_huskusjoin`, `gerudo_subrosianjoin`, `gerudo_tokayjoin`, `gerudo_zunajoin`, `gohma_horonjoin`, `gohma_huskusjoin`, `gohma_subrosianjoin` ... (+88)
- 計數器範例: `speedup`

#### `Hyrule/data/world/maps/campaign/custom/Hyrule_Historia_Locked_Alliances/campaign_script.txt`
- 行數: **128504** | `monitor_event`: **3435** | Counters: **1** | `historic_event`: **113** | `spawn_army`: **2408**
- 主要監聽事件: `FactionTurnStart` (1237), `UnitTrained` (505), `FactionTurnEnd` (425), `BuildingCompleted` (296), `EventCounter` (161), `PreFactionTurnStart` (122), `PostBattle` (119), `CharacterTurnStart` (116)
- 歷史事件範例: `ask_midna_surrender`, `ask_zant_surrender`, `darknut_horonjoin`, `darknut_huskusjoin`, `darknut_subrosianjoin`, `darknut_tokayjoin`, `darknut_zunajoin`, `deku_horonjoin`, `deku_huskusjoin`, `deku_subrosianjoin`, `deku_tokayjoin`, `deku_zunajoin`, `fairy_horonjoin`, `fairy_huskusjoin`, `fairy_subrosianjoin`, `fairy_tokayjoin`, `fairy_zunajoin`, `gerudo_horonjoin`, `gerudo_huskusjoin`, `gerudo_subrosianjoin`, `gerudo_tokayjoin`, `gerudo_zunajoin`, `gohma_horonjoin`, `gohma_huskusjoin`, `gohma_subrosianjoin` ... (+88)
- 計數器範例: `speedup`

#### `Hyrule/data/world/maps/campaign/custom/Hyrule_Historia_Free_Alliances/campaign_script.txt`
- 行數: **128491** | `monitor_event`: **3435** | Counters: **1** | `historic_event`: **113** | `spawn_army`: **2408**
- 主要監聽事件: `FactionTurnStart` (1237), `UnitTrained` (505), `FactionTurnEnd` (425), `BuildingCompleted` (296), `EventCounter` (161), `PreFactionTurnStart` (122), `PostBattle` (119), `CharacterTurnStart` (116)
- 歷史事件範例: `ask_midna_surrender`, `ask_zant_surrender`, `darknut_horonjoin`, `darknut_huskusjoin`, `darknut_subrosianjoin`, `darknut_tokayjoin`, `darknut_zunajoin`, `deku_horonjoin`, `deku_huskusjoin`, `deku_subrosianjoin`, `deku_tokayjoin`, `deku_zunajoin`, `fairy_horonjoin`, `fairy_huskusjoin`, `fairy_subrosianjoin`, `fairy_tokayjoin`, `fairy_zunajoin`, `gerudo_horonjoin`, `gerudo_huskusjoin`, `gerudo_subrosianjoin`, `gerudo_tokayjoin`, `gerudo_zunajoin`, `gohma_horonjoin`, `gohma_huskusjoin`, `gohma_subrosianjoin` ... (+88)
- 計數器範例: `speedup`

#### `Hyrule/data/world/maps/campaign/custom/Freeform_Campaign_Locked Alliances/campaign_script.txt`
- 行數: **128461** | `monitor_event`: **3434** | Counters: **1** | `historic_event`: **113** | `spawn_army`: **2406**
- 主要監聽事件: `FactionTurnStart` (1236), `UnitTrained` (505), `FactionTurnEnd` (425), `BuildingCompleted` (296), `EventCounter` (161), `PreFactionTurnStart` (122), `PostBattle` (119), `CharacterTurnStart` (116)
- 歷史事件範例: `ask_midna_surrender`, `ask_zant_surrender`, `darknut_horonjoin`, `darknut_huskusjoin`, `darknut_subrosianjoin`, `darknut_tokayjoin`, `darknut_zunajoin`, `deku_horonjoin`, `deku_huskusjoin`, `deku_subrosianjoin`, `deku_tokayjoin`, `deku_zunajoin`, `fairy_horonjoin`, `fairy_huskusjoin`, `fairy_subrosianjoin`, `fairy_tokayjoin`, `fairy_zunajoin`, `gerudo_horonjoin`, `gerudo_huskusjoin`, `gerudo_subrosianjoin`, `gerudo_tokayjoin`, `gerudo_zunajoin`, `gohma_horonjoin`, `gohma_huskusjoin`, `gohma_subrosianjoin` ... (+88)
- 計數器範例: `speedup`

- 其他腳本/事件：`py`=2, `descr_events`=4

---

## 2. 勢力 (Factions)

來源：`Hyrule/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `hylian` | `northern_european` | `catholic` | True | False |
| `gerudo` | `darknutish` | `catholic` | True | False |
| `goron` | `barbari_european` | `catholic` | True | False |
| `zora` | `northern_european` | `catholic` | True | False |
| `kokiri` | `southern_european` | `catholic` | True | False |
| `gohma` | `middle_eastern` | `islam` | True | False |
| `ordona` | `northern_european` | `catholic` | True | False |
| `lanayru` | `northern_european` | `catholic` | True | False |
| `deku` | `southern_european` | `lesser` | True | False |
| `moblin` | `barbari_european` | `lesser` | True | False |
| `darknut` | `darknutish` | `idols` | True | False |
| `lizalfos` | `barbari_european` | `pantheon` | True | False |
| `labrynna` | `northern_european` | `pagan` | True | False |
| `fairy` | `southern_european` | `nature` | True | False |
| `stalfos` | `vreek` | `islam` | True | False |
| `sheikah` | `vreek` | `catholic` | True | False |
| `ikana` | `vreek` | `heretic` | True | False |
| `twili` | `mesoamerican` | `heretic` | True | False |
| `zanti` | `mesoamerican` | `heretic` | True | False |
| `wizzrobe` | `northern_european` | `wizzrobe_inf` | True | False |
| `zola, spawned_on_event` | `barbari_european` | `lesser` | True | False |
| `zuna` | `darknutish` | `idols` | True | False |
| `subrosian` | `barbari_european` | `idols` | True | False |
| `tokay` | `barbari_european` | `idols` | True | False |
| `huskus` | `southern_european` | `catholic` | True | False |
| `horon` | `southern_european` | `nature` | True | False |
| `papal_states` | `southern_european` | `catholic` | True | False |
| `majora` | `mesoamerican` | `heretic` | True | False |
| `saxons` | `southern_european` | `pagan` | True | False |
| `herooftime` | `northern_european` | `catholic` | True | False |
| `slave` | `northern_european` | `pagan` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Hyrule/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (6): `hylian`, `gerudo`, `goron`, `zora`, `kokiri`, `gohma`
- 可解鎖勢力 (22): `ordona`, `lanayru`, `deku`, `moblin`, `darknut`, `lizalfos`, `labrynna`, `fairy`, `stalfos`, `sheikah`, `ikana`, `twili`, `wizzrobe`, `zola`, `zanti`, `majora`, `papal_states`, `zuna`, `subrosian`, `tokay`, `huskus`, `horon`
- 不可玩勢力 (3): `saxons`, `herooftime`, `slave`
- 初始城鎮數: `slave`:23, `stalfos`:9, `ordona`:7, `gerudo`:5, `goron`:5, `gohma`:5, `hylian`:4, `lanayru`:4, `moblin`:4, `lizalfos`:4, `twili`:4, `zora`:3, `kokiri`:3, `deku`:3, `ikana`:3

#### `Hyrule/data/world/maps/campaign/custom/Hyrule_Historia_Locked_Alliances/descr_strat.txt`
- 可玩勢力 (6): `hylian`, `gerudo`, `goron`, `zora`, `kokiri`, `gohma`
- 可解鎖勢力 (22): `ordona`, `lanayru`, `deku`, `moblin`, `darknut`, `lizalfos`, `labrynna`, `fairy`, `stalfos`, `sheikah`, `ikana`, `twili`, `wizzrobe`, `zola`, `zanti`, `majora`, `papal_states`, `zuna`, `subrosian`, `tokay`, `huskus`, `horon`
- 不可玩勢力 (3): `saxons`, `herooftime`, `slave`
- 初始城鎮數: `slave`:23, `stalfos`:9, `ordona`:7, `gerudo`:5, `goron`:5, `gohma`:5, `hylian`:4, `lanayru`:4, `moblin`:4, `lizalfos`:4, `twili`:4, `zora`:3, `kokiri`:3, `deku`:3, `ikana`:3

#### `Hyrule/data/world/maps/campaign/custom/Hyrule_Historia_Free_Alliances/descr_strat.txt`
- 可玩勢力 (6): `hylian`, `gerudo`, `goron`, `zora`, `kokiri`, `gohma`
- 可解鎖勢力 (22): `ordona`, `lanayru`, `deku`, `moblin`, `darknut`, `lizalfos`, `labrynna`, `fairy`, `stalfos`, `sheikah`, `ikana`, `twili`, `wizzrobe`, `zola`, `zanti`, `majora`, `papal_states`, `zuna`, `subrosian`, `tokay`, `huskus`, `horon`
- 不可玩勢力 (3): `saxons`, `herooftime`, `slave`
- 初始城鎮數: `slave`:23, `stalfos`:9, `ordona`:7, `gerudo`:5, `goron`:5, `gohma`:5, `hylian`:4, `lanayru`:4, `moblin`:4, `lizalfos`:4, `twili`:4, `zora`:3, `kokiri`:3, `deku`:3, `ikana`:3

#### `Hyrule/data/world/maps/campaign/custom/Freeform_Campaign_Locked Alliances/descr_strat.txt`
- 可玩勢力 (6): `hylian`, `gerudo`, `goron`, `zora`, `kokiri`, `gohma`
- 可解鎖勢力 (22): `ordona`, `lanayru`, `deku`, `moblin`, `darknut`, `lizalfos`, `labrynna`, `fairy`, `stalfos`, `sheikah`, `ikana`, `twili`, `wizzrobe`, `zola`, `zanti`, `majora`, `papal_states`, `zuna`, `subrosian`, `tokay`, `huskus`, `horon`
- 不可玩勢力 (3): `saxons`, `herooftime`, `slave`
- 初始城鎮數: `slave`:23, `stalfos`:9, `ordona`:7, `gerudo`:5, `goron`:5, `gohma`:5, `hylian`:4, `lanayru`:4, `moblin`:4, `lizalfos`:4, `twili`:4, `zora`:3, `kokiri`:3, `deku`:3, `ikana`:3

---

## 3. 建築樹 (Building Tree)

來源：`Hyrule/data/export_descr_buildings.txt`（共 **124** 條建築線，隱藏資源 **51** 個）

- `hidden_resources`: `sparta rome italy america atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin horde_target no_pirates no_brigands land_hylian land_gerudo land_goron land_zora land_kokiri land_gohma land_ordona land_lanayru land_deku land_moblin land_darknut land_lizalfos land_labrynna land_fairy` ...

| 建築線 (`building`) | 分類 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `` | 5 |  | 0 |
| `core_castle_building` | `` | 5 |  | 0 |
| `hinterland_issettlement` | `` | 8 |  | 0 |
| `iscastle` | `` | 8 |  | 0 |
| `tower` | `` | 2 |  | 0 |
| `castle_tower` | `` | 2 |  | 0 |
| `barracks` | `` | 7 |  | 0 |
| `castle_barracks` | `` | 5 |  | 0 |
| `smith` | `` | 6 |  | 0 |
| `port` | `` | 4 |  | 0 |
| `castle_port` | `` | 4 |  | 0 |
| `sea_trade` | `` | 3 |  | 0 |
| `market` | `` | 5 |  | 0 |
| `hinterland_roads` | `` | 4 |  | 0 |
| `hinterland_castle_roads` | `` | 4 |  | 0 |
| `hinterland_farms` | `` | 4 |  | 0 |
| `hinterland_mines` | `` | 2 |  | 0 |
| `hinterland_castle_mines` | `` | 2 |  | 0 |
| `lumbermills` | `` | 4 |  | 0 |
| `health` | `` | 1 |  | 0 |
| `flora` | `` | 2 |  | 0 |
| `hospital` | `` | 2 |  | 0 |
| `taverns` | `` | 4 |  | 0 |
| `bazaars` | `` | 2 |  | 0 |
| `arenapit` | `` | 3 |  | 0 |
| `city_hall` | `` | 4 |  | 0 |
| `art` | `` | 1 |  | 0 |
| `bullring` | `` | 1 |  | 0 |
| `bank` | `` | 1 |  | 0 |
| `music` | `` | 1 |  | 0 |
| `tourney` | `` | 1 |  | 0 |
| `diplomatic` | `` | 1 |  | 0 |
| `castle_academic` | `` | 2 |  | 0 |
| `convert_to_castle` | `` | 3 |  | 0 |
| `convert_to_city` | `` | 5 |  | 0 |
| `temple_pagan` | `` | 1 |  | 0 |
| `hyl_barracks` | `` | 5 |  | 0 |
| `ger_outpost` | `` | 3 |  | 0 |
| `ger_archer` | `` | 3 |  | 0 |
| `gor_battle` | `` | 3 |  | 0 |
| `gor_bombs` | `` | 2 |  | 0 |
| `gor_armor` | `` | 1 |  | 0 |
| `gor_dodongobase` | `` | 1 |  | 0 |
| `zor_hallsa` | `` | 2 |  | 0 |
| `zor_hallsb` | `` | 3 |  | 0 |
| `zor_octobase` | `` | 2 |  | 0 |
| `kok_grove` | `` | 2 |  | 0 |
| `goh_nest` | `` | 6 |  | 0 |
| `ord_militia` | `` | 1 |  | 0 |
| `ord_ranger` | `` | 1 |  | 0 |
| `ranch` | `` | 1 |  | 0 |
| `lan_warstuff` | `` | 4 |  | 0 |
| `lan_creaturebase` | `` | 3 |  | 0 |
| `dek_poor` | `` | 2 |  | 0 |
| `dek_lower` | `` | 2 |  | 0 |
| `dek_middle` | `` | 2 |  | 0 |
| `dek_upper` | `` | 2 |  | 0 |
| `dek_animalbase` | `` | 5 |  | 0 |
| `mob_angry` | `` | 4 |  | 0 |
| `mob_smart` | `` | 5 |  | 0 |
| `dar_training` | `` | 6 |  | 0 |
| `dar_dishonest` | `` | 1 |  | 0 |
| `dar_foreign` | `` | 1 |  | 0 |
| `liz_warrior` | `` | 3 |  | 0 |
| `lab_training` | `` | 2 |  | 0 |
| `lab_techdep` | `` | 3 |  | 0 |
| `lab_slave` | `` | 1 |  | 0 |
| `fai_spring` | `` | 3 |  | 0 |
| `fai_tarmfound` | `` | 3 |  | 0 |
| `she_brain` | `` | 1 |  | 0 |
| `she_torture` | `` | 1 |  | 0 |
| `she_wizard` | `` | 1 |  | 0 |
| `ika_fissures` | `` | 6 |  | 0 |
| `twi_barrack` | `` | 3 |  | 0 |
| `twi_monsterbase` | `` | 4 |  | 0 |
| `wiz_trainer` | `` | 9 |  | 0 |
| `barracks03` | `` | 3 |  | 0 |
| `grave` | `` | 1 |  | 0 |
| `hinterland_npcbarracks01` | `` | 1 |  | 0 |
| `hinterland_npcbarracks02` | `` | 1 |  | 0 |
| `hinterland_npcbarracks03` | `` | 1 |  | 0 |
| `hinterland_npcbarracks04` | `` | 1 |  | 0 |
| `hinterland_npcbarracks05` | `` | 1 |  | 0 |
| `hinterland_mirrorgate` | `` | 1 |  | 0 |
| `supplyline` | `` | 5 |  | 0 |
| `hinterland_thecapital01` | `` | 9 |  | 0 |
| `hinterland_thecapital02` | `` | 9 |  | 0 |
| `hinterland_temple_tot` | `` | 1 |  | 0 |
| `hinterland_temple_forest` | `` | 1 |  | 0 |
| `hinterland_temple_fire` | `` | 1 |  | 0 |
| `hinterland_temple_water` | `` | 1 |  | 0 |
| `hinterland_temple_shadow` | `` | 1 |  | 0 |
| `hinterland_temple_spirit` | `` | 1 |  | 0 |
| `hinterland_temple_eastern` | `` | 1 |  | 0 |
| `hinterland_temple_snowpeak` | `` | 1 |  | 0 |
| `hinterland_lonlon` | `` | 2 |  | 0 |
| `hinterland_temple_blacktower` | `` | 1 |  | 0 |
| `hinterland_dodongocave` | `` | 1 |  | 0 |
| `hinterland_ordonspring` | `` | 1 |  | 0 |
| `hinterland_jabushrine` | `` | 1 |  | 0 |
| `hinterland_temple_stonetower` | `` | 1 |  | 0 |
| `goddesses_statue` | `` | 3 |  | 0 |
| `goddess_statue` | `` | 3 |  | 0 |
| `deity_statue` | `` | 3 |  | 0 |
| `majora_statue` | `` | 3 |  | 0 |
| `gohma_mind_node` | `` | 1 |  | 0 |
| `gohma_vacuole` | `` | 1 |  | 0 |
| `gohma_nursery` | `` | 1 |  | 0 |
| `uniquehylian` | `` | 1 |  | 0 |
| `uniquegerudo` | `` | 1 |  | 0 |
| `uniquegoron` | `` | 1 |  | 0 |
| `uniquezora` | `` | 1 |  | 0 |
| `uniquekokiri` | `` | 1 |  | 0 |
| `uniquegohma` | `` | 1 |  | 0 |
| `uniqueordona` | `` | 1 |  | 0 |
| `uniquelanayru` | `` | 1 |  | 0 |
| `uniquedeku` | `` | 1 |  | 0 |
| `uniquemoblin` | `` | 1 |  | 0 |
| `uniquedarknut` | `` | 1 |  | 0 |
| `uniquelizalfos` | `` | 1 |  | 0 |
| `uniquelabrynna` | `` | 1 |  | 0 |
| `ruins` | `` | 1 |  | 0 |
| `hinterland_excavateruins` | `` | 8 |  | 0 |
| `ros_target` | `` | 1 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Hyrule/data/export_descr_unit.txt`（共 **500** 支兵種）

- 兵種分類統計: `infantry/light` (129), `infantry/heavy` (102), `cavalry/heavy` (84), `infantry/missile` (80), `infantry/spearmen` (41), `siege/missile` (33), `cavalry/light` (15), `cavalry/missile` (9), `siege/light` (2), `handler/heavy` (2), `cavalry/skirmish` (2), `ship/light` (1)

### 各勢力兵種表

<details><summary><code>all</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Ashei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zuna Merchantmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zuna Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zuna Ziggurat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Tokay Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moldorm Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Moldorm Swarm` | `infantry/light` | -/-/-/- | -/- | `` |
| `Subrosian Gate` | `infantry/light` | -/-/-/- | -/- | `` |
| `Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Huskus1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Huskus2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Huskus3` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Huskus4` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armos1` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>darknut</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Initiates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Adepts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Masters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dishonored` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doomknocker` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mighties` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mighties_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Legendaries` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deities` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gymnitai` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltast` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Idol Throne` | `siege/light` | -/-/-/- | -/- | `` |
| `Lynel Pride` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rebonack` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fokka Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mazura` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `DGreat Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Black Knight` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vaati` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yaraxonal` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Vaati wrath` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>deku</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Underlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battle Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bombardiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Plowers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Camo Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zirros` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Royal Scrubs` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Royal Scrubs_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pikits` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Manhandlites` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Peahats` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Babas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orhats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Deku Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Deku Chanters` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>fairy</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Pink Fairies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Green Fairies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Violet Fairies` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Strays` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bounded` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Banshees` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Humanoid Fairy` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Korrigans` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Golems` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Fairies` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Fairies_gen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Phantoms of Tarm` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mad Mystics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mad Mystics 2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mistwalkers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heraldseasons` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Perception Ward` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Beam Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarmgate` | `siege/missile` | -/-/-/- | -/- | `` |
| `Dezaia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarm` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fairy Queen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>gerudo</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Gerscouts` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Gerscouts` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Glaive Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dune Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Dune Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tomb Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bronze Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Iron Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gold Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudadorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudadorf_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Witches` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ice Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gerudo Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sandblaster` | `siege/missile` | -/-/-/- | -/- | `` |
| `Vagrudanon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twinrova` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twinrova Camp` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Twinrova Witch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kovalian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Volvagians` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>gohma</code>（28 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Gohma Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Juveniles` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Adolescents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gohma Queens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Queens_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pincergohma` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Shield Gohma` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Gohma Long Legs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Keeper` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tank Gohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armogohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Sprayer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Royal Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hivenode` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Batch` | `siege/missile` | -/-/-/- | -/- | `` |
| `Viridgohma` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Trap Door Gohma` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sulkaris` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sulkaris2` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Matriarch` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Infested Mido` | `infantry/light` | -/-/-/- | -/- | `` |
| `Infested Agitha` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Skulltulla1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>goron</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Goron Guardians` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Berzerkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bomb Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tribal Monks` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Goron Miners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Rams` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruby Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Fire Warriors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dodongos` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bomb Platforms` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Powder Keg Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Flamecannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `King Dodongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Biggoron` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Link Normal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>herooftime</code>（17 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hylia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fi1` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Link Normal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Civs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ancient Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ancient Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ancient Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ancient Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gustaf1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Soldiers1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Siroc1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>horon</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Recruits` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Horon Mystics_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>huskus</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hylian</code>（97 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `pirate ship` | `ship/light` | -/-/-/- | -/- | `` |
| `Town Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `hyl surveyor` | `infantry/light` | -/-/-/- | -/- | `` |
| `hyl watch1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swordsmen Recruits` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Recruits` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hylian Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hylian Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Outpost Watch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights of Windfall` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Castle Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hyrulean Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flail Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hyl NewKnight` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Hyrulean Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Red Lions` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ironclad Elites` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironclad Elites_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Triforce Vanguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hylian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Repeater Crossbow` | `siege/missile` | -/-/-/- | -/- | `` |
| `Archer Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Princess Zelda HW` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hyrulean Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of the Iron Triforce` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `New Hyrule Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ordonian Farmers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Farmer Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Farmer Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordona Militiamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lumberjacks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ordona Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Breath of Ordona` | `siege/missile` | -/-/-/- | -/- | `` |
| `Conscripts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Coast Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Aquamarine Escorts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lanayru Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Coralmold Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Shrapnel Flinger` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sheikah Spies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghoul Rats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Murder Crows` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Monks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Interrogators` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hawkeye Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Protectors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Needlestorm` | `siege/missile` | -/-/-/- | -/- | `` |
| `Pistolmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Acolytes 2` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Scouts1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Emissaries1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Commandants Bodyguard` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silent Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silent Stalker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Malon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Fi1` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Link Normal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ancient Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ancient Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Wind Soldiers1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ikana</code>（62 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Civ_ikana` | `infantry/light` | -/-/-/- | -/- | `` |
| `Drafted` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Keese` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers_alive` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Footmen_alive` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ikana Boltmen_alive` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Garo Ninja` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `Death_Shaman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noblemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noblemen_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noblemen_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hollow Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ikanian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Infernocannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Igos_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keeta` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Keeta_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garo Master` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gomess` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gomess_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Link Normal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wild Keese1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Skulltulla1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>kokiri</code>（44 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Kokiri Detachment` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kokiri Minutemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slingshots` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wolfos Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mudmen of Faron` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Grove Watchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Grove Watchers_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Emerald Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shrine of Courage` | `siege/light` | -/-/-/- | -/- | `` |
| `Korok Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Korok Warriors_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Trees` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kok Barricades` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bouldershot` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mudmen Mantlet` | `siege/missile` | -/-/-/- | -/- | `` |
| `The Great Deku Tree` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Link Normal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>labrynna</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cannon Fodder` | `infantry/light` | -/-/-/- | -/- | `` |
| `Borderguards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Homeguards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pathfinders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Ambi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Palace Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Palace Watch_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquadongos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blue Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Grenadiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pistolmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Assault Rifle Dragoon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tokay Slaves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mechs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lab Gunnerposts` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Labrynna Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Steamtank` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Veran` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Maku_Tree_of_Labrynna` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>lanayru</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `hyl surveyor` | `infantry/light` | -/-/-/- | -/- | `` |
| `hyl watch1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Outpost Watch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights of Windfall` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hyl NewKnight` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Red Lions` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Repeater Crossbow` | `siege/missile` | -/-/-/- | -/- | `` |
| `Knights of the Iron Triforce` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `New Hyrule Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Conscripts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Coral Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Coast Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Shore Sentries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ocean Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquamarine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquamarine Escorts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lanayru Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guardian Maidens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guardian Maidens_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battlecrabs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Archer Battlecrabs` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Coralmold Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Shrapnel Flinger` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wild Ampilus` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aracha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moldarach` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>lizalfos</code>（47 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Trinexx` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Finder` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rivrunner` | `infantry/light` | -/-/-/- | -/- | `` |
| `Treehopper` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helmasaur Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bird Catchers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dinalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Darkhammers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Song Sayers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Song Sayers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Iguanalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aeralfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lizalfos Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Spear Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Volvagians` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wild Aneru` | `infantry/light` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>majora</code>（285 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Town Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `hyl surveyor` | `infantry/light` | -/-/-/- | -/- | `` |
| `hyl watch1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swordsmen Recruits` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Recruits` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hylian Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hylian Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Outpost Watch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights of Windfall` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Castle Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hyrulean Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flail Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hyl NewKnight` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Hyrulean Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Red Lions` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ironclad Elites` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Triforce Vanguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hylian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Repeater Crossbow` | `siege/missile` | -/-/-/- | -/- | `` |
| `Archer Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Princess Zelda HW` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hyrulean Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of the Iron Triforce` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `New Hyrule Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gerscouts` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Gerscouts` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Glaive Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dune Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Dune Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tomb Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bronze Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Iron Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gold Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudadorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Witches` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ice Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gerudo Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sandblaster` | `siege/missile` | -/-/-/- | -/- | `` |
| `Vagrudanon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goron Guardians` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Berzerkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bomb Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tribal Monks` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Goron Miners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Rams` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruby Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Fire Warriors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dodongos` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bomb Platforms` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Powder Keg Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Flamecannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Zora Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zora Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zora Blademasters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zora Healers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Infiltrators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bigocto Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sapphire Wardens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shock Troopers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dom Supremes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Floodmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigocto Battle Platform` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bigocto Siege Platform` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Spire` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Kokiri Detachment` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kokiri Minutemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slingshots` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wolfos Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mudmen of Faron` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Grove Watchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Emerald Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shrine of Courage` | `siege/light` | -/-/-/- | -/- | `` |
| `Korok Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Trees` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kok Barricades` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bouldershot` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mudmen Mantlet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Hawk Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `War Wagons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordonian Farmers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Farmer Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Farmer Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordona Militiamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ordona Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lumberjacks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shepherd Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goat Lords` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elder Goats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordona Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Breath of Ordona` | `siege/missile` | -/-/-/- | -/- | `` |
| `Conscripts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Coral Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Coast Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Shore Sentries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ocean Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquamarine Escorts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lanayru Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guardian Maidens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battlecrabs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Archer Battlecrabs` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Coralmold Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Shrapnel Flinger` | `siege/missile` | -/-/-/- | -/- | `` |
| `Underlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battle Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bombardiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Plowers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Camo Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zirros` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Royal Scrubs` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pikits` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Manhandlites` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Peahats` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Babas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orhats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Deku Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Deku Chanters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Miniblin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bokoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Suicide Blins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bulblin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boar Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mob of Moblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblin Grunts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armored Moblin Grunts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Forest Blins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblinox` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Moblin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fecespult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sheikah Spies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghoul Rats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Murder Crows` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Monks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Soldiers of Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Interrogators` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Protectors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kingmakers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Devoured` | `infantry/light` | -/-/-/- | -/- | `` |
| `Devoured Bongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blood Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Skull Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Needlestorm` | `siege/missile` | -/-/-/- | -/- | `` |
| `Initiates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Adepts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Masters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dishonored` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doomknocker` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mighties` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Legendaries` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deities` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gymnitai` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltast` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Idol Throne` | `siege/light` | -/-/-/- | -/- | `` |
| `Lynel Pride` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rebonack` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fokka Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mazura` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `DGreat Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Finder` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rivrunner` | `infantry/light` | -/-/-/- | -/- | `` |
| `Treehopper` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helmasaur Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bird Catchers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dinalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Darkhammers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Song Sayers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Iguanalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aeralfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lizalfos Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Spear Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Cannon Fodder` | `infantry/light` | -/-/-/- | -/- | `` |
| `Borderguards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Homeguards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pathfinders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Ambi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Palace Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquadongos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blue Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Grenadiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pistolmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Assault Rifle Dragoon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tokay Slaves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mechs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lab Gunnerposts` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Labrynna Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Steamtank` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pink Fairies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Green Fairies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Violet Fairies` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Strays` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bounded` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Banshees` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Humanoid Fairy` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Korrigans` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Golems` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Fairies` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Phantoms of Tarm` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mad Mystics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mad Mystics 2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mistwalkers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heraldseasons` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Perception Ward` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Beam Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarmgate` | `siege/missile` | -/-/-/- | -/- | `` |
| `Civ_ikana` | `infantry/light` | -/-/-/- | -/- | `` |
| `Drafted` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Keese` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers_alive` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Footmen_alive` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ikana Boltmen_alive` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Garo Ninja` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `Death_Shaman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Death_Shaman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noblemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noblemen_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hollow Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ikanian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Infernocannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Twili Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Twili Sorceress` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bonemold Monk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Repentant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Nurses` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Messenger` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Kargaroks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Insect` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Bloat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spider Swarm` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fused Shadow` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Assassins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Acolytes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Acolytes 2` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pyro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aqua` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Electro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Geo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aero` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Illusion` | `infantry/light` | -/-/-/- | -/- | `` |
| `Crystal Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Conjure` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Deathwiz` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Earth Reaper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora Seekers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Disciples` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Mask` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Wrath` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Majora Eye` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ancient Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ancient Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Ampilus` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aneru` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aracha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moldarach` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moblin</code>（50 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Civ_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kid_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Miniblin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bokoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Suicide Blins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bulblin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boar Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mob of Moblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblin Grunts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armored Moblin Grunts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblin Grunts_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Forest Blins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblinox` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Moblin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fecespult` | `siege/missile` | -/-/-/- | -/- | `` |
| `King Ganon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `King Bulblin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Demise Imp` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Demise Hum` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ghirahim1` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ordona</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted Hyrulean Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hyrulean Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hawk Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `War Wagons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordonian Farmers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Farmer Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Farmer Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordona Militiamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ordona Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lumberjacks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shepherd Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goat Lords` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Goat Lords_gen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elder Goats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordona Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Breath of Ordona` | `siege/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silent Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silent Stalker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Malon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oocca Scouts1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Emissaries1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Commandants Bodyguard` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silent Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silent Stalker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kovalian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wind Civs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wind Soldiers1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Siroc1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>saxons</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Dodongos` | `cavalry/light` | -/-/-/- | -/- | `` |
| `King Dodongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Battlecrabs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ghoul Rats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Trinexx` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bigocto Broodmother` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Volvagians` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Wild Ampilus` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aneru` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aracha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moldarach` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Wild Keese1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Skulltulla1` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>sheikah</code>（54 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sheikah Spies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghoul Rats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Murder Crows` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Monks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Soldiers of Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Interrogators` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hawkeye Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Protectors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kingmakers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Devoured` | `infantry/light` | -/-/-/- | -/- | `` |
| `Devoured Bongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blood Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Skull Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Interloper Wizard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Interloper Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Needlestorm` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Trinexx` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（412 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `pirate ship` | `ship/light` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `ros_Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Town Guards` | `infantry/light` | -/-/-/- | -/- | `` |
| `hyl surveyor` | `infantry/light` | -/-/-/- | -/- | `` |
| `hyl watch1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swordsmen Recruits` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Recruits` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hylian Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hylian Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Outpost Watch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Castle Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hyrulean Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flail Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hyl NewKnight` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Hyrulean Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Red Lions` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ironclad Elites` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironclad Elites_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Triforce Vanguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hylian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Repeater Crossbow` | `siege/missile` | -/-/-/- | -/- | `` |
| `Archer Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hyrulean Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of the Iron Triforce` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `New Hyrule Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gerscouts` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Gerscouts` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Glaive Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Marauders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dune Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Dune Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tomb Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bronze Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Iron Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gold Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudadorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Witches` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ice Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gerudo Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sandblaster` | `siege/missile` | -/-/-/- | -/- | `` |
| `Vagrudanon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goron Guardians` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Berzerkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bomb Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tribal Monks` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Goron Miners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Rams` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ruby Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Fire Warriors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dodongos` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bomb Platforms` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Powder Keg Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Flamecannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `King Dodongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Zora Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zora Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zora Blademasters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zora Healers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Infiltrators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bigocto Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sapphire Wardens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shock Troopers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dom Supremes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Floodmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigocto Battle Platform` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bigocto Siege Platform` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Spire` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Kokiri Detachment` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kokiri Minutemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slingshots` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wolfos Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mudmen of Faron` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Grove Watchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Emerald Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shrine of Courage` | `siege/light` | -/-/-/- | -/- | `` |
| `Korok Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Trees` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kok Barricades` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bouldershot` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mudmen Mantlet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gohma Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Juveniles` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Adolescents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gohma Queens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pincergohma` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Shield Gohma` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Gohma Long Legs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Keeper` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Tank Gohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armogohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Sprayer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Royal Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hivenode` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Batch` | `siege/missile` | -/-/-/- | -/- | `` |
| `Viridgohma` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Trap Door Gohma` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Matriarch` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hawk Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `War Wagons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordonian Farmers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Farmer Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Farmer Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordona Militiamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ordona Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lumberjacks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Goat Lords` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elder Goats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordona Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Breath of Ordona` | `siege/missile` | -/-/-/- | -/- | `` |
| `Conscripts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Coral Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Coast Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Shore Sentries` | `infantry/light` | -/-/-/- | -/- | `` |
| `Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ocean Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquamarine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquamarine Escorts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lanayru Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guardian Maidens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battlecrabs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Archer Battlecrabs` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Coralmold Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Shrapnel Flinger` | `siege/missile` | -/-/-/- | -/- | `` |
| `Underlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battle Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bombardiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Plowers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Camo Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zirros` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Royal Scrubs` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pikits` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Manhandlites` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Peahats` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Babas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Orhats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Deku Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Stalfos Eurdi` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalfos Gerudo` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalfos Zarko` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotting Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalkin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Stal Troops` | `infantry/light` | -/-/-/- | -/- | `` |
| `Fallen Skull Kids` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalfos Lizal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dark Stalfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bubbles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lost Souls` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battleforged` | `infantry/light` | -/-/-/- | -/- | `` |
| `Staldra` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stallmaster` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Stalhounds` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Parutamu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scythe Lord` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Scythe_Lord_Necro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ReDeads` | `infantry/light` | -/-/-/- | -/- | `` |
| `Corpse Tosser` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bone Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `Civ_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kid_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Miniblin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bokoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Suicide Blins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bulblin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boar Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mob of Moblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblin Grunts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Armored Moblin Grunts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Forest Blins` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblinox` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Moblin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fecespult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sheikah Spies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ghoul Rats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Murder Crows` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Monks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Soldiers of Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Interrogators` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hawkeye Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Protectors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kingmakers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Devoured` | `infantry/light` | -/-/-/- | -/- | `` |
| `Devoured Bongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blood Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Skull Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Interloper Wizard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Interloper Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Needlestorm` | `siege/missile` | -/-/-/- | -/- | `` |
| `Initiates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Adepts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Masters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dishonored` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Doomknocker` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mighties` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Legendaries` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deities` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gymnitai` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltast` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Idol Throne` | `siege/light` | -/-/-/- | -/- | `` |
| `Lynel Pride` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rebonack` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fokka Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mazura` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `DGreat Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Finder` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rivrunner` | `infantry/light` | -/-/-/- | -/- | `` |
| `Treehopper` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helmasaur Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bird Catchers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dinalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Darkhammers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Song Sayers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Iguanalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aeralfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lizalfos Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Spear Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Cannon Fodder` | `infantry/light` | -/-/-/- | -/- | `` |
| `Borderguards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Homeguards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pathfinders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Ambi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Palace Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquadongos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blue Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Grenadiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pistolmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Assault Rifle Dragoon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tokay Slaves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mechs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lab Gunnerposts` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Labrynna Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Steamtank` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pink Fairies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Green Fairies` | `infantry/light` | -/-/-/- | -/- | `` |
| `Violet Fairies` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Strays` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bounded` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Banshees` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Humanoid Fairy` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Korrigans` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Golems` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Fairies` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Phantoms of Tarm` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mad Mystics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mad Mystics 2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mistwalkers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heraldseasons` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Perception Ward` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Beam Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarmgate` | `siege/missile` | -/-/-/- | -/- | `` |
| `Civ_ikana` | `infantry/light` | -/-/-/- | -/- | `` |
| `Drafted` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Keese` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers_alive` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Footmen_alive` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ikana Boltmen_alive` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Garo Ninja` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `Death_Shaman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noblemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noblemen_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hollow Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ikanian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Infernocannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Igos_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keeta_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Twili Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Twili Sorceress` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bonemold Monk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Repentant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Nurses` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Messenger` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Messenger_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twili Infantry_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Shadow Kargaroks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Insect` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Bloat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spider Swarm` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fused Shadow` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acolytes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Acolytes 2` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pyro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aqua` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Electro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Geo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aero` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Illusion` | `infantry/light` | -/-/-/- | -/- | `` |
| `Crystal Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Conjure` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Deathwiz` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Earth Reaper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oocca Scouts1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Emissaries1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Commandants Bodyguard` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Silent Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silent Stalker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kovalian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Seekers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Disciples` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Mask` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Wrath` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Majora Eye` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Manhunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Outrunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geozards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cannibals` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cueball Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cueball Outrunners` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Cyclops Ku` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swampmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `River Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Octozora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zola Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bigocto Broodmother` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Malon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ancient Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ancient Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ancient Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ancient Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Wind Soldiers1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zuna Merchantmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zuna Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zuna Ziggurat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tokay Hunters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Subrosian Excavators_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moldorm Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Moldorm Swarm` | `infantry/light` | -/-/-/- | -/- | `` |
| `Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Huskus1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Huskus2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Huskus3` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Huskus4` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Volvagians` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wild Ampilus` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aneru` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aracha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moldarach` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Wild Keese1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Skulltulla1` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>stalfos</code>（65 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Stalfos Eurdi` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalfos Gerudo` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalfos Zarko` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rotting Scrubs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalkin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Stal Troops` | `infantry/light` | -/-/-/- | -/- | `` |
| `Fallen Skull Kids` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalfos Lizal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dark Stalfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bubbles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lost Souls` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battleforged` | `infantry/light` | -/-/-/- | -/- | `` |
| `Staldra` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stallmaster` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Stalhounds` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Parutamu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Scythe Lord` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Scythe Lord_gen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Scythe_Lord_Necro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ReDeads` | `infantry/light` | -/-/-/- | -/- | `` |
| `Corpse Tosser` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bone Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Stallord` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Undead Onox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lord Akazoo` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deadhand` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Deadarms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dethl` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Devoured` | `infantry/light` | -/-/-/- | -/- | `` |
| `Trinexx` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ancient Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ancient Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>subrosian</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Subrosian Excavators_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>tokay</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Cannon Fodder` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tokay Slaves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Tokay Hunters_gen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>twili</code>（60 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twili Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Twili Sorceress` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bonemold Monk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Repentant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Nurses` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Messenger` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Messenger_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twili Infantry_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Shadow Kargaroks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Insect` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Bloat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spider Swarm` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fused Shadow` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Argorok` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Assassins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Una` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dark Onox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mirror Gate` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mirror Extra` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Wrath` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>wizzrobe</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Princess Zelda HW` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Acolytes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Acolytes 2` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pyro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aqua` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Electro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Geo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aero` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Illusion` | `infantry/light` | -/-/-/- | -/- | `` |
| `Illusion_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Crystal Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Conjure` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Deathwiz` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Earth Reaper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hylia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ancient Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zanti</code>（53 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twili Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Twili Sorceress` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bonemold Monk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Repentant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Nurses` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Messenger` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Messenger_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twili Infantry_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Shadow Kargaroks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Insect` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Bloat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spider Swarm` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fused Shadow` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Argorok` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Assassins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Una` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dark Onox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mirror Gate` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mirror Extra` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Wrath` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zola</code>（48 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Manhunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Outrunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geozards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Geozards_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cannibals` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cueball Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Cueball Outrunners` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `Cyclops Ku` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swampmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `River Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Octozora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zola Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bigocto Broodmother` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Princess Sokuuf` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Baruuda Kan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Archduke` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Summon Zola1` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Summon Zola2` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Summon Zola3` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Summon Zola4` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Summon Zola5` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zora</code>（44 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Zora Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zora Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zora Blademasters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zora Healers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Infiltrators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bigocto Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sapphire Wardens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shock Troopers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shock Troopers_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dom Supremes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Floodmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigocto Battle Platform` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bigocto Siege Platform` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Spire` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Aquamarine Escorts` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lanayru Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zuna</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oceanblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kam Ano Fencers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rogue Hylians1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zuna Merchantmen_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aquadongo Jockeys` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yook Smashers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Train_General` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>
