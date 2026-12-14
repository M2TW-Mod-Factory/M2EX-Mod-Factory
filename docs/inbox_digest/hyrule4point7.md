# Hyrule Total War 4.7

- **來源**: `/tmp/m2ex_inbox_digest/hyrule4point7`
- **CAS 入庫狀態**: `hyrule@4.7`（100% 可還原；28,168 檔 / 7.79 GB / 去重省 1.07 GB / 驗證 20,397 物件 / 索引 `hyrule@4.7.json`）
- **檔案識別**: `hyrule4point7`

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 3 份)
#### `Hyrule4point7/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **40026** | `monitor_event`: **2324** | Counters: **30** | `historic_event`: **229** | `spawn_army`: **380**
- 主要監聽事件: `FactionTurnStart` (811), `BuildingCompleted` (430), `FactionTurnEnd` (236), `FactionAllianceDeclared` (160), `FactionBreakAlliance` (160), `GuildUpgraded` (57), `PreFactionTurnStart` (47), `GeneralCaptureSettlement` (12)
- 歷史事件範例: `darknut_debt`, `darknut_debt_free`, `darknut_hauntsjoin`, `darknut_horonjoin`, `darknut_huskusjoin`, `darknut_rollridgejoin`, `darknut_stormzorajoin`, `darknut_subrosianjoin`, `darknut_tokayjoin`, `darknut_zunajoin`, `deku_debt`, `deku_debt_free`, `deku_hauntsjoin`, `deku_horonjoin`, `deku_huskusjoin`, `deku_rollridgejoin`, `deku_stormzorajoin`, `deku_subrosianjoin`, `deku_tokayjoin`, `deku_zunajoin`, `fairy_debt`, `fairy_debt_free`, `fairy_hauntsjoin`, `fairy_horonjoin`, `fairy_huskusjoin` ... (+204)
- 計數器範例: `AI_GRP`, `AI_HTC`, `AI_reinforcements`, `AI_reinforcements_tc`, `FaW_and_S`, `Release_Labels`, `autumn_change`, `capture_hoplite`, `capture_pike`, `command_and_control`, `corpse_count`, `deploy_check`, `game_start`, `idols_unrest`, `kokiri_alliances`, `kokiri_wars`, `large_battle`, `mad_scrub`, `maj_unrest`, `medium_battle` ... (+10)

#### `Hyrule4point7/data/world/maps/campaign/custom/imperial_campaign/campaign_script.txt`
- 行數: **40026** | `monitor_event`: **2324** | Counters: **30** | `historic_event`: **229** | `spawn_army`: **380**
- 主要監聽事件: `FactionTurnStart` (811), `BuildingCompleted` (430), `FactionTurnEnd` (236), `FactionAllianceDeclared` (160), `FactionBreakAlliance` (160), `GuildUpgraded` (57), `PreFactionTurnStart` (47), `GeneralCaptureSettlement` (12)
- 歷史事件範例: `darknut_debt`, `darknut_debt_free`, `darknut_hauntsjoin`, `darknut_horonjoin`, `darknut_huskusjoin`, `darknut_rollridgejoin`, `darknut_stormzorajoin`, `darknut_subrosianjoin`, `darknut_tokayjoin`, `darknut_zunajoin`, `deku_debt`, `deku_debt_free`, `deku_hauntsjoin`, `deku_horonjoin`, `deku_huskusjoin`, `deku_rollridgejoin`, `deku_stormzorajoin`, `deku_subrosianjoin`, `deku_tokayjoin`, `deku_zunajoin`, `fairy_debt`, `fairy_debt_free`, `fairy_hauntsjoin`, `fairy_horonjoin`, `fairy_huskusjoin` ... (+204)
- 計數器範例: `AI_GRP`, `AI_HTC`, `AI_reinforcements`, `AI_reinforcements_tc`, `FaW_and_S`, `Release_Labels`, `autumn_change`, `capture_hoplite`, `capture_pike`, `command_and_control`, `corpse_count`, `deploy_check`, `game_start`, `idols_unrest`, `kokiri_alliances`, `kokiri_wars`, `large_battle`, `mad_scrub`, `maj_unrest`, `medium_battle` ... (+10)

#### `Hyrule4point7/data/world/maps/campaign/custom/Hyrule_Historia/campaign_script.txt`
- 行數: **138** | `monitor_event`: **2** | Counters: **0** | `historic_event`: **0** | `spawn_army`: **4**
- 主要監聽事件: `PreFactionTurnStart` (1), `FactionTurnStart` (1)

- 其他腳本/事件：`py`=2, `descr_events`=3

---

## 2. 勢力 (Factions)

來源：`Hyrule4point7/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `hylian` | `northern_european` | `catholic` | True | False |
| `gerudo` | `darknutish` | `catholic` | True | False |
| `goron` | `barbari_european` | `orthodox` | True | False |
| `zora` | `northern_european` | `orthodox` | True | False |
| `kokiri` | `southern_european` | `orthodox` | True | False |
| `gohma` | `middle_eastern` | `islam` | True | False |
| `ordona` | `northern_european` | `catholic` | True | False |
| `lanayru` | `northern_european` | `lesser` | True | False |
| `deku` | `southern_european` | `lesser` | True | False |
| `moblin` | `barbari_european` | `lesser` | True | False |
| `darknut` | `darknutish` | `idols` | True | False |
| `lizalfos` | `barbari_european` | `pantheon` | True | False |
| `labrynna` | `northern_european` | `pagan` | True | False |
| `fairy` | `southern_european` | `nature` | True | False |
| `stalfos` | `vreek` | `pagan` | True | False |
| `sheikah` | `vreek` | `catholic` | True | False |
| `ikana` | `vreek` | `heretic` | True | False |
| `twili` | `mesoamerican` | `heretic` | True | False |
| `wizzrobe` | `northern_european` | `wizzrobe_inf` | True | False |
| `zola` | `mesoamerican` | `lesser` | True | False |
| `zuna` | `darknutish` | `idols` | False | False |
| `subrosian` | `barbari_european` | `idols` | False | False |
| `tokay` | `barbari_european` | `idols` | False | False |
| `huskus` | `southern_european` | `catholic` | False | False |
| `horon` | `southern_european` | `nature` | False | False |
| `haunts` | `vreek` | `heretic` | False | False |
| `papal_states` | `southern_european` | `catholic` | True | False |
| `majora` | `mesoamerican` | `heretic` | True | False |
| `stormzora` | `mesoamerican` | `pantheon` | False | False |
| `rollridge` | `southern_european` | `nature` | False | False |
| `slave` | `northern_european` | `pagan` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Hyrule4point7/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (6): `hylian`, `gerudo`, `goron`, `zora`, `kokiri`, `gohma`
- 可解鎖勢力 (15): `ordona`, `lanayru`, `deku`, `moblin`, `darknut`, `lizalfos`, `labrynna`, `fairy`, `stalfos`, `sheikah`, `ikana`, `twili`, `wizzrobe`, `zola`, `majora`
- 不可玩勢力 (10): `zuna`, `subrosian`, `tokay`, `huskus`, `horon`, `haunts`, `papal_states`, `stormzora`, `rollridge`, `slave`
- 初始城鎮數: `slave`:59, `hylian`:4, `gerudo`:4, `goron`:4, `labrynna`:4, `zora`:3, `kokiri`:3, `gohma`:3, `moblin`:3, `ordona`:2, `lanayru`:2, `deku`:2, `darknut`:2, `lizalfos`:2, `twili`:2

#### `Hyrule4point7/data/world/maps/campaign/custom/imperial_campaign/descr_strat.txt`
- 可玩勢力 (6): `hylian`, `gerudo`, `goron`, `zora`, `kokiri`, `gohma`
- 可解鎖勢力 (15): `ordona`, `lanayru`, `deku`, `moblin`, `darknut`, `lizalfos`, `labrynna`, `fairy`, `stalfos`, `sheikah`, `ikana`, `twili`, `wizzrobe`, `zola`, `majora`
- 不可玩勢力 (10): `zuna`, `subrosian`, `tokay`, `huskus`, `horon`, `haunts`, `papal_states`, `stormzora`, `rollridge`, `slave`
- 初始城鎮數: `slave`:58, `hylian`:4, `gerudo`:4, `goron`:4, `labrynna`:4, `zora`:3, `kokiri`:3, `gohma`:3, `moblin`:3, `ordona`:2, `lanayru`:2, `deku`:2, `darknut`:2, `lizalfos`:2, `twili`:2

#### `Hyrule4point7/data/world/maps/campaign/custom/Hyrule_Historia/descr_strat.txt`
- 可玩勢力 (1): `herooftime`
- 不可玩勢力 (29): `hylian`, `gerudo`, `goron`, `zora`, `kokiri`, `gohma`, `ordona`, `lanayru`, `deku`, `moblin`, `darknut`, `lizalfos`, `labrynna`, `fairy`, `stalfos`, `sheikah`, `ikana`, `twili`, `wizzrobe`, `zola`, `zuna`, `subrosian`, `tokay`, `huskus`, `horon`, `papal_states`, `majora`, `saxons`, `slave`
- 初始城鎮數: `slave`:63, `hylian`:5, `gerudo`:4, `goron`:4, `zora`:3, `kokiri`:3, `gohma`:3, `subrosian`:3, `ordona`:2, `lanayru`:2, `deku`:2, `moblin`:2, `darknut`:2, `lizalfos`:2, `labrynna`:2

---

## 3. 建築樹 (Building Tree)

來源：`Hyrule4point7/data/export_descr_buildings.txt`（共 **91** 條建築線，隱藏資源 **35** 個）

- `hidden_resources`: `sparta rome italy america atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin fairy_target no_pirates no_brigands land_hylian land_gerudo land_goron land_zora land_kokiri land_gohma land_ordona land_lanayru land_deku land_moblin land_darknut land_lizalfos land_labrynna land_fairy` ...

| 建築線 (`building`) | 分類 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `` | 5 |  | 0 |
| `core_castle_building` | `` | 5 |  | 0 |
| `hinterland_issettlement` | `` | 7 |  | 0 |
| `tower` | `` | 2 |  | 0 |
| `smith` | `` | 2 |  | 0 |
| `port` | `` | 4 |  | 0 |
| `castle_port` | `` | 4 |  | 0 |
| `sea_trade` | `` | 1 |  | 0 |
| `hinterland_roads` | `` | 5 |  | 0 |
| `hinterland_farms` | `` | 5 |  | 0 |
| `hinterland_mines` | `` | 4 |  | 0 |
| `hyl_barracks` | `` | 5 |  | 0 |
| `ger_outpost` | `` | 1 |  | 0 |
| `ger_archer` | `` | 1 |  | 0 |
| `gor_battle` | `` | 7 |  | 0 |
| `gor_bombs` | `` | 3 |  | 0 |
| `gor_dodongobase` | `` | 2 |  | 0 |
| `zor_hallsa` | `` | 4 |  | 0 |
| `zor_hallsb` | `` | 6 |  | 0 |
| `zor_octobase` | `` | 3 |  | 0 |
| `kok_grove` | `` | 1 |  | 0 |
| `kok_groveb` | `` | 1 |  | 0 |
| `kok_lands` | `` | 6 |  | 0 |
| `goh_nest` | `` | 6 |  | 0 |
| `ord_militia` | `` | 1 |  | 0 |
| `ord_ranger` | `` | 2 |  | 0 |
| `ranch` | `` | 2 |  | 0 |
| `lan_warstuff` | `` | 4 |  | 0 |
| `lan_creaturebase` | `` | 4 |  | 0 |
| `dek_upper` | `` | 1 |  | 0 |
| `dek_animalbase` | `` | 1 |  | 0 |
| `dar_training` | `` | 3 |  | 0 |
| `dar_foreign` | `` | 3 |  | 0 |
| `lab_barracks` | `` | 4 |  | 0 |
| `lab_slave` | `` | 1 |  | 0 |
| `ika_fissures` | `` | 6 |  | 0 |
| `twi_barrack` | `` | 3 |  | 0 |
| `twi_monsterbase` | `` | 4 |  | 0 |
| `wiz_trainer` | `` | 9 |  | 0 |
| `barracks03` | `` | 1 |  | 0 |
| `grave` | `` | 4 |  | 0 |
| `supplyline` | `` | 5 |  | 0 |
| `market` | `` | 4 |  | 0 |
| `lumbermills` | `` | 3 |  | 0 |
| `health` | `` | 3 |  | 0 |
| `flora` | `` | 3 |  | 0 |
| `hospital` | `` | 3 |  | 0 |
| `cells` | `` | 1 |  | 0 |
| `taverns` | `` | 4 |  | 0 |
| `bazaars` | `` | 2 |  | 0 |
| `arenapit` | `` | 1 |  | 0 |
| `art` | `` | 2 |  | 0 |
| `bullring` | `` | 3 |  | 0 |
| `bank` | `` | 2 |  | 0 |
| `music` | `` | 2 |  | 0 |
| `tourney` | `` | 1 |  | 0 |
| `diplomatic` | `` | 1 |  | 0 |
| `castle_academic` | `` | 1 |  | 0 |
| `gohma_lumber` | `` | 4 |  | 0 |
| `gohma_vacuole` | `` | 3 |  | 0 |
| `ger_base` | `` | 3 |  | 0 |
| `mask_shop` | `` | 4 |  | 0 |
| `she_wizard` | `` | 1 |  | 0 |
| `uniquehylian` | `` | 1 |  | 0 |
| `uniquegerudo` | `` | 1 |  | 0 |
| `uniquezora` | `` | 1 |  | 0 |
| `temple_uniquedarknut` | `` | 3 |  | 0 |
| `uniquelizalfos` | `` | 1 |  | 0 |
| `uniquelabrynna` | `` | 1 |  | 0 |
| `hinterland_npcbarracks` | `` | 9 |  | 0 |
| `hinterland_thecapital01` | `` | 9 |  | 0 |
| `hinterland_thecapital02` | `` | 9 |  | 0 |
| `hinterland_temples_strict` | `` | 8 |  | 0 |
| `hinterland_temple_eastern` | `` | 8 |  | 0 |
| `hinterland_special_shrine` | `` | 8 |  | 0 |
| `hinterland_temple_stonetower` | `` | 4 |  | 0 |
| `temple_goddesses_statue` | `` | 3 |  | 0 |
| `temple_goddess_statue` | `` | 1 |  | 0 |
| `temple_deity_statue` | `` | 2 |  | 0 |
| `temple_tarm_portal` | `` | 1 |  | 0 |
| `temple_hylia_statue` | `` | 3 |  | 0 |
| `temple_gohma_mind_node` | `` | 3 |  | 0 |
| `temple_schools` | `` | 3 |  | 0 |
| `temple_majora_statue` | `` | 3 |  | 0 |
| `guild_npckeaton_guild` | `` | 1 |  | 0 |
| `guild_npcminish_guild` | `` | 1 |  | 0 |
| `guild_npcvolvagian_guild` | `` | 1 |  | 0 |
| `ruins` | `` | 1 |  | 0 |
| `hinterland_excavateruins` | `` | 8 |  | 0 |
| `oocca_barracks` | `` | 1 |  | 0 |
| `majora_barracks` | `` | 1 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Hyrule4point7/data/export_descr_unit.txt`（共 **469** 支兵種）

- 兵種分類統計: `infantry/light` (116), `infantry/heavy` (100), `cavalry/heavy` (84), `infantry/missile` (68), `infantry/spearmen` (46), `siege/missile` (32), `cavalry/light` (10), `cavalry/missile` (7), `handler/heavy` (3), `siege/light` (2), `ship/light` (1)

### 各勢力兵種表

<details><summary><code>darknut</code>（76 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Rehorror` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gymnitai` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltast` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Legionary` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Legionary_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doomknocker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jermafenser` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lynel Pride` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rebonack` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fokka Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mazura` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Idol Throne` | `siege/light` | -/-/-/- | -/- | `` |
| `DGreat Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Senturon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vaati` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Zalunbar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yaraxonal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vaati_wrath` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Malon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `MERC Forest Blins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Deadhand` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Huskus Bounty Hunters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>deku</code>（68 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Underlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guardlings` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Guardlings_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bubblings` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nutlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Orhat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baba Orhat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pikits` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Snap Dragons` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Manhandla` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Peahats` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giant Orhats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Deku Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Deku King` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deku Princess` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Voice of Odolwa` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kado` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Forest Blins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Huskus Bounty Hunters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>fairy</code>（71 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Drove` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strays` | `infantry/light` | -/-/-/- | -/- | `` |
| `Undine` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bounded` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Banshees` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mad Mystics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mistwalkers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Golems` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Phantoms of Tarm` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Great FairyA` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyB` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyC` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyD` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Fairies_gen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Striders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarmgate` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fairy Queen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Venus` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dezaia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarm` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Forest Blins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Huskus Bounty Hunters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>gerudo</code>（71 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Glaive Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sand Snipers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gerudadorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudadorf_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vagrudanon` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dune Runners` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tomb Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ice Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wind Witches` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Iron Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudo Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sandblaster` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ganondorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Nabooru` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Koume` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kotake` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Ooccoo Hero` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kovalian` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>gohma</code>（25 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Gohma Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Caretakers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Caretakers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Royal Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pincergohma` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shield Gohma` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gohma Long Legs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Keeper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tank Gohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armogohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Sprayer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hivenode` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Batch` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sulkaris` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sulkaris2` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Matriarch` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Infested Mido` | `infantry/light` | -/-/-/- | -/- | `` |
| `Infested Agitha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Larva Nest` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wild Aracha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moldarach` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>goron</code>（62 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Goron Guardians` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Berzerkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bomb Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tribal Monks` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dodongos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Goron Miners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruby Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sumos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goron Rams` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Powder Keg Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Flamecannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Darunia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dangoro` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `King Dodongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Biggoron` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>haunts</code>（7 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Gomess` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gomess_undead` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Keese1` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>horon</code>（3 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>huskus</code>（5 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hylian</code>（82 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Civ_hylian` | `infantry/light` | -/-/-/- | -/- | `` |
| `Town Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Recruits` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Recruits` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kingdom Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kingdom Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Castle Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hyrulean Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flail Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Hyrulean Knights` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ironclad Elites` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironclad Elites_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Triforce Vanguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hylian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Repeater Crossbow` | `siege/missile` | -/-/-/- | -/- | `` |
| `princess zelda HW` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Princess Zelda V` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rauru` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Link` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fi1` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kazakk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yeoman Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Impa` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Wind Soldiers1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Civs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Ooccoo Hero` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Malon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Silent Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silent Stalker` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ikana</code>（78 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Rehorror` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Civ_ikana` | `infantry/light` | -/-/-/- | -/- | `` |
| `Drafted` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Keese` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Garo Ninja` | `infantry/light` | -/-/-/- | -/- | `` |
| `Death Shaman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noblemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noblemen_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hollow Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ikanian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Infernocannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Igos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keeta` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Keeta_undead` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garo Master` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gomess` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gomess_undead` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers_alive` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen_alive` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen_alive` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noblemen_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Igos_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keeta_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gomess_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Deadhand` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>kokiri</code>（68 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Kokiri Detachment` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kokiri Minutemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slingshots` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wolfos Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mudmen of Faron` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Grove Watchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Grove Watchers_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Emerald Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shrine of Courage` | `siege/light` | -/-/-/- | -/- | `` |
| `Korok Councilors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deku Trees` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bouldershot` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mudmen Mantlet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Saria` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mirora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `The Great Deku Tree` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mido` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Forest Blins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Huskus Bounty Hunters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>labrynna</code>（65 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Tokay Slaves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Homeguards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Borderguards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conquerors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Ambi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Palace Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Palace Watch_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hand Cannoneers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blue Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Steamtank` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Labrynna Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Organ Gun` | `siege/missile` | -/-/-/- | -/- | `` |
| `Queen Ambi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ralph` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Veran` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Maku_Tree_of_Labrynna` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>lanayru</code>（66 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Civ_lanayru` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conscripts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shore Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Coast Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ocean Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquamarine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Guardian Maidens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guardian Maidens_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battlecrabs` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Coralmold Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Shrapnel Flinger` | `siege/missile` | -/-/-/- | -/- | `` |
| `Laruto` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Queen Rutela` | `infantry/light` | -/-/-/- | -/- | `` |
| `Prince Ralis` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Aydia` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>lizalfos</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Trinexx` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Predators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Treehopper` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Trapper` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Helmasaur Trackers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Butchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Iguanalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dinalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Darkhammers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Song Sayers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Song Sayers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aeralfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lizalfos Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Spear Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Okakusha` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vakat` | `infantry/light` | -/-/-/- | -/- | `` |
| `Nardu` | `infantry/light` | -/-/-/- | -/- | `` |
| `Talik` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Forest Blins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Huskus Bounty Hunters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>majora</code>（207 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Recruits` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Recruits` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kingdom Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kingdom Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Castle Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hyrulean Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hyrulean Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flail Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flail Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Hyrulean Knights` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ironclad Elites` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Triforce Vanguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hylian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Glaive Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sand Snipers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gerudadorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vagrudanon` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dune Runners` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tomb Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ice Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wind Witches` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Iron Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudo Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sandblaster` | `siege/missile` | -/-/-/- | -/- | `` |
| `Goron Guardians` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Guardians` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Berzerkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bomb Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tribal Monks` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dodongos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Goron Miners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruby Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sumos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goron Rams` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Powder Keg Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Flamecannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Zora Halberdiers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zora Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zora Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zora Blademasters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zora Healers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bigocto Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sapphire Wardens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shock Troopers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dom Supremes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Floodmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigocto Sparkpikes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Siegeocto` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Kokiri Detachment` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kokiri Minutemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kokiri Minutemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slingshots` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wolfos Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mudmen of Faron` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Grove Watchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Emerald Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shrine of Courage` | `siege/light` | -/-/-/- | -/- | `` |
| `Korok Councilors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deku Trees` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bouldershot` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mudmen Mantlet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ordonian Farmers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Yeoman Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yeoman Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordona Militiamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ordona Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lumberjacks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Goat Lords` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hawk Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `War Wagons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordona Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Conscripts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shore Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Coast Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ocean Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquamarine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Guardian Maidens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battlecrabs` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Coralmold Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Shrapnel Flinger` | `siege/missile` | -/-/-/- | -/- | `` |
| `Underlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guardlings` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bubblings` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nutlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Orhat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baba Orhat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pikits` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Snap Dragons` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Manhandla` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Peahats` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giant Orhats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Deku Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Miniblin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bokoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dodoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulblin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boar Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Durpyblins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mob of Moblins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moblin Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bigblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblinox` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hinox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Moblin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Soldiers of Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gymnitai` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltast` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Legionary` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doomknocker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jermafenser` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lynel Pride` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rebonack` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fokka Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mazura` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Idol Throne` | `siege/light` | -/-/-/- | -/- | `` |
| `DGreat Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Predators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Treehopper` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Helmasaur Trackers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Butchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Iguanalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dinalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Darkhammers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Song Sayers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aeralfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lizalfos Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Spear Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Tokay Slaves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Homeguards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Borderguards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conquerors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Ambi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Palace Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hand Cannoneers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blue Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Steamtank` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Labrynna Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Organ Gun` | `siege/missile` | -/-/-/- | -/- | `` |
| `Drove` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strays` | `infantry/light` | -/-/-/- | -/- | `` |
| `Undine` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bounded` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Banshees` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mad Mystics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mistwalkers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Golems` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Phantoms of Tarm` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Great FairyA` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyB` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyC` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyD` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Striders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarmgate` | `siege/missile` | -/-/-/- | -/- | `` |
| `Drafted` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Keese` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Garo Ninja` | `infantry/light` | -/-/-/- | -/- | `` |
| `Death Shaman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noblemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hollow Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ikanian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Infernocannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Twili Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Twili Sorceress` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bonemold Monk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sol Nurses` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shadow Messenger` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Kargaroks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Insect` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Bloat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spider Swarm` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fused Shadow` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acolytes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pyro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aqua` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Electro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Geo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aero` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Illusion` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conjure` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deathwiz` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Earth Reaper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Crystal Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora Zelda` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Majora Seekers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Disciples` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Mask` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Wrath` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Majora Eye` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moblin</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Civ_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kid_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Miniblin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bokoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dodoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulblin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boar Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Durpyblins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mob of Moblins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moblin Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Moblin Grunts_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bigblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblinox` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hinox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Moblin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `King Ganon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `King Bulblin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ogalon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Demise Imp` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Demise Hum` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ghirahim1` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ordona</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Ordonian Farmers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Yeoman Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yeoman Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordona Militiamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ordona Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lumberjacks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Goat Lords` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Goat Lords_gen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hawk Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `War Wagons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordona Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mayor Bo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rusl` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ilia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ashei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Ooccoo Hero` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Malon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（7 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Ooccoo Hero` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Commandants Bodyguard` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oocca Scouts1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Emissaries1` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>rollridge</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>sheikah</code>（80 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Rehorror` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ghoul Rats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Monks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Soldiers of Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Agahnim_Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Agahnim_Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Interrogators` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Protectors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hawkeye Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Devoured` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blood Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Murder Crows` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Needlestorm` | `siege/missile` | -/-/-/- | -/- | `` |
| `Impa` | `infantry/light` | -/-/-/- | -/- | `` |
| `Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sheik` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Door` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Trinexx` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Wind Soldiers1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Civs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Ooccoo Hero` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Deadhand` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（457 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `Civ_hylian` | `infantry/light` | -/-/-/- | -/- | `` |
| `Town Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Recruits` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mounted Recruits` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Kingdom Infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kingdom Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Castle Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hyrulean Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Flail Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Hyrulean Knights` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ironclad Elites` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ironclad Elites_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Triforce Vanguards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hylian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Repeater Crossbow` | `siege/missile` | -/-/-/- | -/- | `` |
| `Princess Zelda V` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rauru` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Link` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kazakk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Marauders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Glaive Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sand Snipers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Gerudadorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudadorf_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vagrudanon` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dune Runners` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tomb Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ice Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wind Witches` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Iron Knuckle` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gerudo Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sandblaster` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ganondorf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Nabooru` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Koume` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kotake` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Goron Guardians` | `infantry/light` | -/-/-/- | -/- | `` |
| `Goron Berzerkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bomb Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Tribal Monks` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dodongos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Goron Miners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ruby Guards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sumos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Goron Rams` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Fire Warriors_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Powder Keg Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Flamecannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Darunia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dangoro` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `King Dodongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Biggoron` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Zora Halberdiers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zora Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zora Blademasters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zora Healers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bigocto Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sapphire Wardens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shock Troopers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shock Troopers_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dom Supremes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Floodmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigocto Sparkpikes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Siegeocto` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `King Farkos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Princess Ruto` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zaleen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Telara` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kokiri Detachment` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kokiri Minutemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Slingshots` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wolfos Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mudmen of Faron` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Grove Watchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Grove Watchers_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Emerald Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shrine of Courage` | `siege/light` | -/-/-/- | -/- | `` |
| `Korok Councilors` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deku Trees` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Bouldershot` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mudmen Mantlet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Saria` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mirora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `The Great Deku Tree` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mido` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Caretakers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gohma Caretakers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Royal Larva` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pincergohma` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shield Gohma` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gohma Long Legs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Keeper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tank Gohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armogohma` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Sprayer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hivenode` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Acid Batch` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sulkaris` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sulkaris2` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Matriarch` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Infested Mido` | `infantry/light` | -/-/-/- | -/- | `` |
| `Infested Agitha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Larva Nest` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordonian Farmers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Yeoman Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Yeoman Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ordona Militiamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ordona Horsemen` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Lumberjacks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rangers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Goat Lords` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Goat Lords_gen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hawk Flock` | `infantry/light` | -/-/-/- | -/- | `` |
| `War Wagons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ordona Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mayor Bo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rusl` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ilia` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Ashei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Civ_lanayru` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conscripts` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shore Sentries` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Coral Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Coast Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ocean Guard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aquamarine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Guardian Maidens` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guardian Maidens_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battlecrabs` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Coralmold Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Shrapnel Flinger` | `siege/missile` | -/-/-/- | -/- | `` |
| `Laruto` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Queen Rutela` | `infantry/light` | -/-/-/- | -/- | `` |
| `Prince Ralis` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Aydia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Underlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Guardlings` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Guardlings_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bubblings` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nutlings` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Orhat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Baba Orhat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Pikits` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Snap Dragons` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Manhandla` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Peahats` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Giant Orhats` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Deku Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Deku King` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deku Princess` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Voice of Odolwa` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kado` | `siege/missile` | -/-/-/- | -/- | `` |
| `Stal Troops` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalkin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bubbles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lost Souls` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battleforged` | `infantry/light` | -/-/-/- | -/- | `` |
| `Staldra` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stallmaster` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Stalhounds` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scythe Lord` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Scythe Lord_gen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ReDeads` | `infantry/light` | -/-/-/- | -/- | `` |
| `Corpse Tosser` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bone Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Stallord` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Undead Onox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lord Akazoo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Malmord` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rehorror` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dethl` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Civ_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kid_moblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Miniblin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bokoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dodoblin` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bulblin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Boar Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Durpyblins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mob of Moblins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moblin Grunts` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Moblin Grunts_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bigblins` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Moblinox` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hinox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Moblin Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `King Ganon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `King Bulblin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ogalon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Demise Imp` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Demise Hum` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ghoul Rats` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sheikah Monks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Soldiers of Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Agahnim_Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Agahnim_Guards` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Interrogators` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sheikah Assassins` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Truthbearers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hawkeye Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Devoured` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Blood Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Murder Crows` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Needlestorm` | `siege/missile` | -/-/-/- | -/- | `` |
| `Agahnim` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bongo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sheik` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Door` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gymnitai` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peltast` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Legionary` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Legionary_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Doomknocker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jermafenser` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lynel Pride` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Rebonack` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Fokka Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mazura` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Idol Throne` | `siege/light` | -/-/-/- | -/- | `` |
| `DGreat Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Senturon` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vaati` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Zalunbar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yaraxonal` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vaati_wrath` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Predators` | `infantry/light` | -/-/-/- | -/- | `` |
| `Treehopper` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Trapper` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Helmasaur Trackers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Butchers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Iguanalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dinalfos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Darkhammers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Song Sayers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Song Sayers_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aeralfos` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lizalfos Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Spear Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Okakusha` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Vakat` | `infantry/light` | -/-/-/- | -/- | `` |
| `Nardu` | `infantry/light` | -/-/-/- | -/- | `` |
| `Talik` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tokay Slaves` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Homeguards` | `infantry/light` | -/-/-/- | -/- | `` |
| `Borderguards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conquerors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Ambi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Palace Watch` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Palace Watch_gen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hand Cannoneers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Blue Dragoons` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Steamtank` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Labrynna Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Organ Gun` | `siege/missile` | -/-/-/- | -/- | `` |
| `Queen Ambi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ralph` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Veran` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Maku_Tree_of_Labrynna` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Drove` | `infantry/light` | -/-/-/- | -/- | `` |
| `Strays` | `infantry/light` | -/-/-/- | -/- | `` |
| `Undine` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bounded` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Banshees` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mad Mystics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mistwalkers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Golems` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Phantoms of Tarm` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Great FairyA` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyB` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyC` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great FairyD` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Fairies_gen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Striders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarmgate` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fairy Queen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Venus` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dezaia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tarm` | `siege/missile` | -/-/-/- | -/- | `` |
| `Civ_ikana` | `infantry/light` | -/-/-/- | -/- | `` |
| `Drafted` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Keese` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Garo Ninja` | `infantry/light` | -/-/-/- | -/- | `` |
| `Death Shaman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Noblemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noblemen_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hollow Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ikanian Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Infernocannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Igos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keeta` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Keeta_undead` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Garo Master` | `infantry/light` | -/-/-/- | -/- | `` |
| `Gomess` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gomess_undead` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ikana Gatekeepers_alive` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ikana Footmen_alive` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ikana Boltmen_alive` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noblemen_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Battle Chariot_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Igos_alive` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Keeta_alive` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Twili Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Twili Sorceress` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bonemold Monk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sol Nurses` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shadow Messenger` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Messenger_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Kargaroks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Insect` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Bloat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spider Swarm` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fused Shadow` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Repentant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imp Midna` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Midna` | `infantry/light` | -/-/-/- | -/- | `` |
| `Queen Midna` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prince Zant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Una` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Middee` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dark Onox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spiderbase` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Acolytes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pyro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aqua` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Electro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Geo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aero` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Illusion` | `infantry/light` | -/-/-/- | -/- | `` |
| `Illusion_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conjure` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deathwiz` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Earth Reaper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Crystal Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Nostrum` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Carock` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hylia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lana` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Manhunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Outrunners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geozards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Geozards_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cannibals` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cueball Dragoons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cyclops Ku` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swampmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `River Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Octozora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zola Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bigocto Broodmother` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Princess Sokuuf` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Baruuda Kan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `King Zarosef` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Archduke` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Loftwing Cavalier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Wind Soldiers1` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wind Civs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Surveyors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Oocca Commandants` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Ooccoo Hero` | `handler/heavy` | -/-/-/- | -/- | `` |
| `Oocca Walker Cannons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Oocca Scouts1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Oocca Emissaries1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Seekers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Disciples` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Mask` | `infantry/light` | -/-/-/- | -/- | `` |
| `Majora Wrath` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Majora Eye` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Majora True` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Malon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `MERC Forest Blins` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Deadhand` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Forest Thieves` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Huskus Bounty Hunters` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Geru Macemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Daira Marauders` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Wild Ampilus` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aneru` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Aracha` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Arurodas` | `infantry/light` | -/-/-/- | -/- | `` |
| `Moldarach` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Wild Moldorm Swarm` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Keese1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wild Skulltulla1` | `infantry/light` | -/-/-/- | -/- | `` |
| `Silent Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Silent Stalker` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kovalian` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>stalfos</code>（68 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Stal Troops` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stalkin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bubbles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lost Souls` | `infantry/light` | -/-/-/- | -/- | `` |
| `Battleforged` | `infantry/light` | -/-/-/- | -/- | `` |
| `Staldra` | `infantry/light` | -/-/-/- | -/- | `` |
| `Stallmaster` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Stalhounds` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Scythe Lord` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Scythe Lord_gen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ReDeads` | `infantry/light` | -/-/-/- | -/- | `` |
| `Corpse Tosser` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bone Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Stallord` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Undead Onox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lord Akazoo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Malmord` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rehorror` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dethl` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Trinexx` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `MERC Stalchildren` | `infantry/light` | -/-/-/- | -/- | `` |
| `MERC Deadhand` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `MERC Gibdo` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>stormzora</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>subrosian</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>tokay</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>twili</code>（74 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `Twili Infantry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Twili Sorceress` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bonemold Monk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sol Nurses` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shadow Messenger` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Messenger_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shadow Kargaroks` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Insect` | `infantry/light` | -/-/-/- | -/- | `` |
| `Shadow Bloat` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spider Swarm` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Fused Shadow` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sol Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Avatar Majora` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Repentant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Imp Midna` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Midna` | `infantry/light` | -/-/-/- | -/- | `` |
| `Queen Midna` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `King Zant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `King Zant Camp` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prince Zant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Una` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Middee` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dark Onox` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Argorok` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Spiderbase` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>wizzrobe</code>（66 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Acolytes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pyro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aqua` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Electro` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Geo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aero` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Illusion` | `infantry/light` | -/-/-/- | -/- | `` |
| `Illusion_gen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Conjure` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Deathwiz` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hylian Wizards` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Earth Reaper` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Crystal Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Nostrum` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Carock` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hylia` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Lana` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zola</code>（65 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Manhunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Outrunners` | `infantry/light` | -/-/-/- | -/- | `` |
| `Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Geozards` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Geozards_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cannibals` | `infantry/light` | -/-/-/- | -/- | `` |
| `Cueball Dragoons` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cyclops Ku` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swampmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `River Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Octozora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zola Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Bigocto Broodmother` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Princess Sokuuf` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Baruuda Kan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `King Zarosef` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Archduke` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zora</code>（65 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Zora Halberdiers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Zora Mages` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zora Blademasters` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zora Healers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Bigocto Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sapphire Wardens` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Shock Troopers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Shock Troopers_gen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dom Supremes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Floodmasters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bigocto Sparkpikes` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Siegeocto` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mage Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `King Farkos` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Princess Ruto` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zaleen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Telara` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `NPC Rosa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Subrosian Excavators` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Ore Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Moldorm Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Warrior Caste` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Huskus Forest Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Huskus Priestess Caste` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Empress` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Palagard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Otaylo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Hunters` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Tokay Slingers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tokay Bonkers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Soldiers` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Horon Mystics` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Maku Tree Horon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Schelzga` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Bound Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Icy Poes` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Vengeful Poes` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Halthor` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Highwaymen` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Keaton Marksmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Keaton Saboteur` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Minish Mischief` | `infantry/light` | -/-/-/- | -/- | `` |
| `NPC Minish Armos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Minish Golem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Halfbreeds` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Serpents` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Clutch Queen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Vyorsoth` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NPC Wazkora` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Bracers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Bastions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Rock Shamans` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Mahgxai` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Tiderunners` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Vipers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NPC Stormbringers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Gerudo Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deku Monkeys` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosDM` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ArmosTP` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BeamosALTTP` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zuna</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NPC Vorday` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tridenteer` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NPC Zuna Tribowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NPC Zuna Triballista` | `siege/missile` | -/-/-/- | -/- | `` |

</details>
