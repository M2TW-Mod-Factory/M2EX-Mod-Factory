# Thera v4

- **來源**: `/tmp/m2ex_inbox_digest/therav4`
- **CAS 入庫狀態**: `thera@4.0`（100% 可還原；20,016 檔 / 6.90 GB / 去重省 3.54 GB / 驗證 14,146 物件 / 索引 `thera@4.0.json`）
- **檔案識別**: `therav4`

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `theraV4/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **26035** | `monitor_event`: **513** | Counters: **249** | `historic_event`: **46** | `spawn_army`: **2**
- 主要監聽事件: `FactionTurnStart` (318), `BecomesFactionLeader` (30), `BecomesFactionHeir` (29), `BattlePlayerUnitAttacksEnemyUnit` (7), `BattleEnemyUnitAttacksPlayerUnit` (6), `PreFactionTurnStart` (2), `GeneralAssaultsGeneral` (2), `GeneralAssaultsResidence` (2)
- 歷史事件範例: `ARAZ_START1`, `ARAZ_START2`, `AREUS_START1`, `ARMADA_START1`, `ARMADA_START2`, `AZTEC_START1`, `AZTEC_START2`, `CELEST_START1`, `CONSTANT_START1`, `CONSTANT_START2`, `DESERT_START1`, `DRACULE_START1`, `DRACULE_START2`, `FAUST_START1`, `GAELIC_START1`, `GAELIC_START2`, `GOLDEN_START1`, `HADES_START1`, `INDIAN_START1`, `INDIAN_START2`, `KLINGON_START1`, `KUKU_START1`, `KUKU_START2`, `LAO_START1`, `MASKED_START1` ... (+21)
- 計數器範例: `a2u10_distance`, `a2u10_status`, `a2u10_stuck`, `a2u11_distance`, `a2u11_status`, `a2u11_stuck`, `a2u12_distance`, `a2u12_status`, `a2u12_stuck`, `a2u13_distance`, `a2u13_status`, `a2u13_stuck`, `a2u14_distance`, `a2u14_status`, `a2u14_stuck`, `a2u15_distance`, `a2u15_status`, `a2u15_stuck`, `a2u16_distance`, `a2u16_status` ... (+229)

- 其他腳本/事件：`py`=0, `descr_events`=1

---

## 2. 勢力 (Factions)

來源：`theraV4/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `england` | `southern_european` | `heretic` | True | True |
| `france` | `northern_european` | `catholic` | True | True |
| `hre` | `southern_european` | `catholic` | True | True |
| `spain` | `southern_european` | `catholic` | True | True |
| `venice` | `greek` | `orthodox` | False | True |
| `sicily` | `southern_european` | `islam` | True | True |
| `milan` | `mesoamerican` | `hades` | True | True |
| `scotland` | `eastern_european` | `pagan` | True | True |
| `byzantium` | `greek` | `orthodox` | True | True |
| `russia` | `eastern_european` | `hades` | True | True |
| `moors` | `middle_eastern` | `orthodox` | True | True |
| `turks` | `middle_eastern` | `islam` | True | True |
| `egypt` | `middle_eastern` | `eagle` | True | True |
| `denmark` | `eastern_european` | `cathar` | True | True |
| `portugal` | `underworld` | `pagan` | False | True |
| `poland` | `northern_european` | `catholic` | False | True |
| `papal_states` | `northern_european` | `catholic` | False | False |
| `normans` | `northern_european` | `catholic` | True | True |
| `aztecs` | `mesoamerican` | `orthodox` | True | True |
| `mongols` | `middle_eastern` | `pagan` | True | True |
| `timurids` | `mesoamerican` | `eagle` | True | True |
| `saxons` | `underworld` | `eagle` | True | True |
| `slave` | `southern_european` | `heretic` | False | False |
| `lithuania` | `southern_european` | `arlechin` | True | True |
| `antioch` | `underworld` | `islam` | True | True |
| `hungary` | `middle_eastern` | `hades` | False | True |
| `malta` | `northern_european` | `catholic` | False | True |
| `cehia` | `northern_european` | `catholic` | True | True |
| `pisa` | `greek` | `hades` | True | True |
| `svea` | `greek` | `cathar` | False | True |
| `jerusalem` | `middle_eastern` | `cathar` | False | True |

### 戰役劇本設定 (`descr_strat.txt`)

#### `theraV4/data/text/descr_strat.txt`
- 可玩勢力 (22): `sicily`, `poland`, `england`, `france`, `denmark`, `portugal`, `hre`, `moors`, `aztecs`, `milan`, `scotland`, `egypt`, `byzantium`, `venice`, `spain`, `timurids`, `normans`, `russia`, `mongols`, `turks`, `saxons`, `papal_states`
- 不可玩勢力 (2): `hungary`, `slave`
- 初始城鎮數: `slave`:110, `denmark`:5, `hre`:5, `spain`:5, `turks`:5, `england`:4, `moors`:4, `sicily`:4, `egypt`:4, `byzantium`:4, `mongols`:4, `france`:3, `portugal`:3, `milan`:3, `timurids`:3

#### `theraV4/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (29): `russia`, `denmark`, `scotland`, `france`, `malta`, `normans`, `cehia`, `poland`, `england`, `hre`, `spain`, `lithuania`, `sicily`, `timurids`, `milan`, `aztecs`, `turks`, `egypt`, `moors`, `jerusalem`, `hungary`, `mongols`, `pisa`, `svea`, `byzantium`, `venice`, `saxons`, `portugal`, `antioch`
- 不可玩勢力 (2): `papal_states`, `slave`
- 初始城鎮數: `slave`:104, `turks`:6, `denmark`:5, `france`:5, `sicily`:5, `normans`:4, `england`:4, `spain`:4, `aztecs`:4, `moors`:4, `byzantium`:4, `venice`:4, `malta`:3, `poland`:3, `cehia`:3

---

## 3. 建築樹 (Building Tree)

來源：`theraV4/data/export_descr_buildings.txt`（共 **78** 條建築線，隱藏資源 **30** 個）

- `hidden_resources`: `sparta rome italy america atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin horde_target no_pirates no_brigands meso norse desert native russ slav steppe wales holy_land aztlan tush Lychen peyota scotland`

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
| `praetorio` | `` | 2 |  | 0 |
| `market` | `` | 5 |  | 0 |
| `hinterland_roads` | `` | 2 |  | 0 |
| `hinterland_castle_roads` | `` | 2 |  | 0 |
| `hinterland_farms` | `` | 4 |  | 0 |
| `hinterland_mines` | `` | 2 |  | 0 |
| `hinterland_castle_mines` | `` | 2 |  | 0 |
| `health` | `` | 2 |  | 0 |
| `hospital` | `` | 2 |  | 0 |
| `academic` | `` | 3 |  | 0 |
| `temple_catholic` | `` | 5 |  | 0 |
| `temple_catholic_castle` | `` | 2 |  | 0 |
| `temple_muslim` | `` | 5 |  | 0 |
| `temple_muslim_castle` | `` | 2 |  | 0 |
| `taverns` | `` | 5 |  | 0 |
| `temple_sun` | `` | 3 |  | 0 |
| `meso_palace` | `` | 3 |  | 0 |
| `meso_market` | `` | 3 |  | 0 |
| `observatory` | `` | 1 |  | 0 |
| `chultun` | `` | 1 |  | 0 |
| `aztec_aqueduct` | `` | 1 |  | 0 |
| `temazcal` | `` | 1 |  | 0 |
| `ball_court` | `` | 2 |  | 0 |
| `skull_rack` | `` | 1 |  | 0 |
| `skull_rack_hades` | `` | 1 |  | 0 |
| `temple_hades` | `` | 3 |  | 0 |
| `city_hall` | `` | 4 |  | 0 |
| `art` | `` | 2 |  | 0 |
| `bullring` | `` | 1 |  | 0 |
| `bank` | `` | 2 |  | 0 |
| `paper` | `` | 2 |  | 0 |
| `icon_art` | `` | 2 |  | 0 |
| `music` | `` | 2 |  | 0 |
| `tourney` | `` | 2 |  | 0 |
| `castle_academic` | `` | 2 |  | 0 |
| `caravan` | `` | 2 |  | 0 |
| `guild_assassins_guild` | `` | 3 |  | 0 |
| `guild_assassins_muslim_guild` | `` | 3 |  | 0 |
| `guild_masons_guild` | `` | 3 |  | 0 |
| `guild_theologians_guild` | `` | 3 |  | 0 |
| `guild_merchants_guild` | `` | 3 |  | 0 |
| `guild_alchemists_guild` | `` | 3 |  | 0 |
| `guild_thiefs_guild` | `` | 3 |  | 0 |
| `guild_explorers_guild` | `` | 3 |  | 0 |
| `guild_swordsmiths_guild` | `` | 3 |  | 0 |
| `guild_templars_chapter_house` | `` | 3 |  | 0 |
| `blood_chapter_house` | `` | 3 |  | 0 |
| `guild_st_johns_chapter_house` | `` | 3 |  | 0 |
| `guild_teutonic_knights_chapter_house` | `` | 3 |  | 0 |
| `guild_knights_of_santiago_chapter_house` | `` | 3 |  | 0 |
| `guild_woodsmens_guild` | `` | 3 |  | 0 |
| `guild_horse_breeders_guild` | `` | 3 |  | 0 |
| `convert_to_castle` | `` | 3 |  | 0 |
| `convert_to_city` | `` | 5 |  | 0 |
| `temple_perkunas` | `` | 3 |  | 0 |
| `temple_eagle` | `` | 3 |  | 0 |
| `skull_rack_eagle` | `` | 1 |  | 0 |
| `inquistion_court` | `` | 1 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`theraV4/data/export_descr_unit.txt`（共 **500** 支兵種）

- 兵種分類統計: `infantry/heavy` (130), `infantry/missile` (105), `cavalry/heavy` (80), `infantry/light` (54), `infantry/spearmen` (49), `cavalry/missile` (38), `siege/missile` (23), `ship/light` (11), `cavalry/light` (10)

### 各勢力兵種表

<details><summary><code>antioch</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Pirates Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Valhalla Sper` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Axes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kesh Maces` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Khan's Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dog Soldiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Marshall of the Templars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Light Mamluks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `uruk hai bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Gan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Charon` | `infantry/light` | -/-/-/- | -/- | `` |
| `CharonN` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Skeleton Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Uruk hai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>aztecs</code>（13 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Aztec Royalguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Eagle Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Spear Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aztec Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aztec Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aztec Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cuahchiqueh` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jaguar Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Coyote Priests` | `infantry/light` | -/-/-/- | -/- | `` |
| `Arrow Warriors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aztec Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>byzantium</code>（16 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Greek Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Roman Medieval Praetorian Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `GR Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Trebizond Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Legion Auxiliaries` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Roman legion` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Byzantine Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GR Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Veteran Legions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `SE Town Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Roman Medieval Auxillia Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Roman Medieval Legionary Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Skythikon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Roman Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GR Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Uruk hai` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>cehia</code>（14 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `DRL Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dracule Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dracule Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Poborowy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Poborowy Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Poborowy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Poborowy Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Blood Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Blood Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blood Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blood Order Crossbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bandyty` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dracule Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Ballista` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>denmark</code>（10 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Saxon Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `kongs huscarls` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Valhalla Fria` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jarls Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jarls Huscarls` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Valhalla Vikingr Mounted` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Valhalla Vikingr` | `infantry/light` | -/-/-/- | -/- | `` |
| `Valhalla Boja` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>eastern_european</code>（190 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Spearmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Highland Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Irish Kerns` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ysmirr Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wotan Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Swordsmen Mounted` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hospitaller Crossbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tabardariyya` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Broken Lances` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Broken Lances` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dragon boat` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>egypt</code>（20 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hospitaller Crossbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tabardariyya` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Axes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kesh Maces` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Al Haqa Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hashishim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Camel Gunners` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tushkan Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Desert Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Berber Swordmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lamtuna Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mutatawwi'a` | `infantry/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>england</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Reiters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mounted Aventurier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Forlorn Hope` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Portuguese Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Renn Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sword and Buckler Men` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>france</code>（12 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Chivalric Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Constable of Jerusalem` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Gaelic Wardogs` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noble Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Voulgier` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>greek</code>（193 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Spearmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Highland Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Irish Kerns` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ysmirr Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wotan Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Swordsmen Mounted` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hospitaller Crossbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tabardariyya` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Broken Lances` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Broken Lances` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Levy Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Longbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Templar Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Khan's Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dog Soldiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hre</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Avalon War Clerics` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Avalon Clerics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Avalon Longbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heavy Billmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pilgrims` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Flagellants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Edessa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Edessan Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Jerusalem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Of Jerusalem` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hisp Royal Bodyguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Reiters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mounted Aventurier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Forlorn Hope` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Renn Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sword and Buckler Men` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kaisers Bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Faust Bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Renn Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Demi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuirassers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kaisers Pikes` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Faust Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Grenadiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Faust Guard Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Faust Infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hungary</code>（10 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `SE Bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `AS Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Fu Fang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samurai` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ninj tun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `AS Grand Bombard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Ribault` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>jerusalem</code>（10 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hashishim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Santiago` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `AS Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ninj tun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `AS Grand Bombard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Ribault` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>lithuania</code>（10 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Cuirassiers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Poborowy Spearmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Thunder Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Eixos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noble Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `ME Ballista` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `Dracule Hussars` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>malta</code>（6 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Teutonic Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Wardogs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mesoamerican</code>（185 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Spearmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wotan Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Swordsmen Mounted` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hospitaller Crossbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tabardariyya` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Broken Lances` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Broken Lances` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dhow` | `ship/light` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>middle_eastern</code>（196 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Spearmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wotan Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Swordsmen Mounted` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Broken Lances` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Broken Lances` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noble Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Janissary Horse Musketeers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Janissary Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Janissary Heavy Inf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Janissary Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Janissary Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Janissary Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sultans Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `AS Trebuchet` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Immortals` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Levy Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Longbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Templar Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>milan</code>（6 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Aztec Royalguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Priests Of Kukulcan` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Spear Throwers Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Serpa warriors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Aztec Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cuahchiqueh` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mongols</code>（14 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Hashishim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Heavy Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Heavy Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mongol Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Inf` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mao Li` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mongol Infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ninj tun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `AS Grand Bombard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Ribault` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moors</code>（17 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Kesh Axes` | `infantry/light` | -/-/-/- | -/- | `` |
| `ME Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Al Haqa Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hashishim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Royal Mamluks` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Naffatun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluks` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `English Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khan's Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dog Soldiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>normans</code>（16 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Teutonic Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `TO Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `TO Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ritterbruder` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Halbbruder` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knechten` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dismounted Ritterbruder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Halbbruder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sword Brethren` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Christ Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Livonian Auxiliaries` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>northern_european</code>（201 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Highland Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Irish Kerns` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights of Avalon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Avalon Foot Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Avalon War Clerics` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Avalon Clerics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Avalon Longbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heavy Billmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pilgrims` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Flagellants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Edessa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Edessan Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Jerusalem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Of Jerusalem` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Serbian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Oprychniki Inf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hisp Royal Bodyguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Vallachian Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeant` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Pikemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yeoman Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Billmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（6 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Wardogs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>pisa</code>（6 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Knights of Tripoli` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dominion Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dominion Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dominion Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `SE Late Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Highlanders` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>poland</code>（8 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `DRL Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dracule Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dracule Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Poborowy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Poborowy Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Poborowy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Poborowy Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>portugal</code>（5 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Wotan Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>russia</code>（3 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Royal Wotan Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Cannon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Border Horse` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>saxons</code>（16 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Pirates Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Valhalla Sper` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kali Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Khan's Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dog Soldiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `uruk hai bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Uruk hai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Templar Veterans` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lychen crossbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lychen Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lychen Kerns` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `siege/missile` | -/-/-/- | -/- | `` |
| `Green Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>scotland</code>（8 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Gaelic Royal Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Righs Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Righs Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Righs Spearmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Saethwyr` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Druids` | `infantry/light` | -/-/-/- | -/- | `` |
| `Morrigan Men` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gaelic Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>sicily</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `Privateer Royal Bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Privateer Demi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greystokes Cuirassers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers Dis` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Privateer Bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Sharp Shooters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Buccaneers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `DR Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deathshead Hussars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Hussars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Greystoke Light Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pirates Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Valhalla Sper` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noble Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kali Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `pirate ship` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（487 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Gaelic Royal Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Righs Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Righs Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Righs Spearmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Saethwyr` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Druids` | `infantry/light` | -/-/-/- | -/- | `` |
| `Morrigan Men` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gaelic Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Spearmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Highland Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Irish Kerns` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ysmirr Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `EE Cannon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Border Horse` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wotan Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Swordsmen Mounted` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Saxon Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `kongs huscarls` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Valhalla Fria` | `infantry/light` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Jarls Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jarls Huscarls` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Valhalla Vikingr Mounted` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Valhalla Vikingr` | `infantry/light` | -/-/-/- | -/- | `` |
| `Valhalla Boja` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hospitaller Crossbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tabardariyya` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NE Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chivalric Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Constable of Jerusalem` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Gaelic Wardogs` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Noble Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Voulgier` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Teutonic Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights of Avalon` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Avalon Foot Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Avalon War Clerics` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Avalon Clerics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Avalon Longbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heavy Billmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pilgrims` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Flagellants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Edessa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Edessan Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Jerusalem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Of Jerusalem` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary German Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Mercenary German Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Wardogs` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Serbian Hussars` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Oprychniki Inf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Ritterbruder` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Halbbruder` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Knechten` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Dismounted Ritterbruder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Halbbruder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Sword Brethren` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Order Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Christ Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Crossbowmen` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Burgher Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Livonian Auxiliaries` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Order Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Polish Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dracule Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dracule Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Poborowy Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Poborowy Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Poborowy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Poborowy Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hisp Royal Bodyguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Bombard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Blood Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Blood Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blood Footmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Blood Order Crossbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bandyty` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dracule Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Grand Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeant` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Pikemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yeoman Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Billmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Broken Lances` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Broken Lances` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Peasant Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Reiters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mounted Aventurier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Forlorn Hope` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Portuguese Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swiss Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Canons of the Holy Sepulcher` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Conquistadores` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Conquistadores` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tercio Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gothic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Gothic Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Light Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ducados Light Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Renn Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sword and Buckler Men` | `infantry/light` | -/-/-/- | -/- | `` |
| `Renn Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Demi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuirassers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pioneers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Faust Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Grenadiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Faust Guard Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Faust Infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `Merc Cuirassiers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Poborowy Spearmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Thunder Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Eixos` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noble Knights` | `infantry/light` | -/-/-/- | -/- | `` |
| `ME Ballista` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `Dracule Hussars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Demi Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Marines` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Greystokes Cuirassers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers Dis` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sharp Shooters` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Buccaneers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `DR Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pirates` | `infantry/light` | -/-/-/- | -/- | `` |
| `Deathshead Hussars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Hussars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Greystoke Light Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Pirates Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Valhalla Sper` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noble Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted War Leader` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Thunder Brave` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Thunder Mammuc` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Apache` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Chichimec Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Sycorax Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Koitsenko` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Chichimec War Leader` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mammoth Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Onde's Men` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Chichimec Shamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Chichimec Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Aztec Royalguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Priests Of Kukulcan` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Spear Throwers Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Serpa warriors` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Eagle Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Spear Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aztec Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aztec Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aztec Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Cuahchiqueh` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jaguar Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Coyote Priests` | `infantry/light` | -/-/-/- | -/- | `` |
| `Arrow Warriors` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aztec Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Aztec Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery Kesh` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Rifles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Caliphs Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Caliphs Swords` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kali Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Axes` | `infantry/light` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kesh Maces` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Janissary Horse Musketeers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Janissary Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Janissary Heavy Inf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Janissary Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Janissary Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Janissary Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Sultans Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Al Haqa Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hashishim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Camel Gunners` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Tushkan Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Desert Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Berber Swordmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lamtuna Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mutatawwi'a` | `infantry/light` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `AS Trebuchet` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Santiago` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `AS Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `AS Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mongol Heavy Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Heavy Lancers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Light Lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Mongol Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Inf` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mao Li` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mongol Infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `SE Bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Knights Hospitaller` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `AS Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Fu Fang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samurai` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ninj tun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `AS Grand Bombard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Knights Hospitaller` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Armored Sergeants` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Royal Mamluks` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Naffatun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluks` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Immortals` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `English Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Levy Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Longbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Templar Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Tripoli` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dominion Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dominion Swordsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dominion Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `SE Late Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Highlanders` | `siege/missile` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Khan's Guard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dog Soldiers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greek Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Roman Medieval Praetorian Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `GR Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Trebizond Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Legion Auxiliaries` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Roman legion` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Byzantine Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GR Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Veteran Legions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `SE Town Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Roman Medieval Auxillia Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Roman Medieval Legionary Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Skythikon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Roman Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GR Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Greek Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Roman Medieval Cataphract` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Roman Medieval Clibinarii` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Pretorian Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pretorian Flamethrowers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gridni` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Marshall of the Templars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Light Mamluks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `uruk hai bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Gan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Charon` | `infantry/light` | -/-/-/- | -/- | `` |
| `CharonN` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Skeleton Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Uruk hai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Templar Veterans` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lychen crossbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lychen Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lychen Kerns` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sergeant Spearmen` | `siege/missile` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Green Spears` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Wotan Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Grand Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Monster` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Monster2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Slave Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dragon boat` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `grande carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `pirate ship` | `ship/light` | -/-/-/- | -/- | `` |
| `dhow` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Mercenary Ribault` | `ship/light` | -/-/-/- | -/- | `` |
| `war galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>southern_european</code>（196 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Spearmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Highland Nobles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Irish Kerns` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Ballista` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ysmirr Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wotan Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Swordsmen Mounted` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hospitaller Crossbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tabardariyya` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Vallachian Serfs` | `infantry/light` | -/-/-/- | -/- | `` |
| `Hospitaller Sergeant` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Pikemen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Yeoman Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Billmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Broken Lances` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Broken Lances` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `grande carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>spain</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Avalon War Clerics` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Avalon Clerics` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Avalon Longbows` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Heavy Billmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pilgrims` | `infantry/light` | -/-/-/- | -/- | `` |
| `Religious Fanatics` | `infantry/light` | -/-/-/- | -/- | `` |
| `Flagellants` | `infantry/light` | -/-/-/- | -/- | `` |
| `Knights of Edessa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Edessan Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Jerusalem` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Of Jerusalem` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pale Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Pavise Crossbow Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Italian Spear Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hisp Royal Bodyguard` | `infantry/light` | -/-/-/- | -/- | `` |
| `Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Reiters` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mounted Aventurier` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Forlorn Hope` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Portuguese Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NWorld Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Swiss Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Canons of the Holy Sepulcher` | `infantry/missile` | -/-/-/- | -/- | `` |
| `New World Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Conquistadores` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Conquistadores` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Tercio Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Gothic Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Gothic Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ducados Light Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Renn Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Sword and Buckler Men` | `infantry/light` | -/-/-/- | -/- | `` |
| `NE Serpentine` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `NE Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>svea</code>（2 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Knights of Tripoli` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Highlanders` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>timurids</code>（12 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Mounted War Leader` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Thunder Brave` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Thunder Mammuc` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Apache` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Chichimec Riders` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Sycorax Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Koitsenko` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Chichimec War Leader` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mammoth Riders` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Onde's Men` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Chichimec Shamen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Chichimec Lancers` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>turks</code>（21 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Pirates Pike Militia` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Valhalla Sper` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Caliph Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery Kesh` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Rifles` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Caliphs Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Caliphs Swords` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kali Swords` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Axes` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Basilisk` | `infantry/light` | -/-/-/- | -/- | `` |
| `Kesh Maces` | `infantry/light` | -/-/-/- | -/- | `` |
| `Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Halberd Militia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Al Haqa Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hashishim` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Naffatun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ME Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `ME Catapult` | `siege/missile` | -/-/-/- | -/- | `` |
| `Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>underworld</code>（190 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Welsh Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Celtic Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Calod Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Mercs` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Galloglaich Twin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Grand Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Spearmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Welsh Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Ysmirr Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Wotan Druzhina` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Druzhina` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Alan Light Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Guarda Civica` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Spear Militia` | `infantry/light` | -/-/-/- | -/- | `` |
| `EE Peasant Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Rok` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Jav` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cave Man Bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Luchniki` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Norse Swordsmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hirdmenn` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Santiago Sergeant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Ly Yar` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Norse Swordsmen Mounted` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Norse Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Great Cross` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hospitaller Crossbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Tabardariyya` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ME Bombard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `EE Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NE Ribault` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Heavy Boyars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Berdiche Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Luchniki` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Cossack Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Brodniki` | `infantry/light` | -/-/-/- | -/- | `` |
| `Mercenary Frankish Knights` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Frankish Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Woodsmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Sherwood Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rogues` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Men at Arms` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Free Company Longbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenians of Celicia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Catapult` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hasham` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hungarian Nobles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Magyar Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Bulgarian Brigands` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Broken Lances` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Broken Lances` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Genoese Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mercenary Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Aventurier` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Aventuros` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Landschneckt Pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Mercenary Monster Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Twin Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Andelusi Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lusitanian Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Greystokes Rifles` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Feudal Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Squires` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Venetian Heavy Infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Venetian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NE Monster Ribault` | `siege/missile` | -/-/-/- | -/- | `` |
| `Templar Confrere Knights` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Borgia guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Noble Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Ronin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Peyota gunner` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Peyota Tomahawk` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peyota Archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Rabbit Boys` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Zacatecos Raiders` | `infantry/light` | -/-/-/- | -/- | `` |
| `Apachean Brave` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guachichil Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Guachichil Warriors` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Heavy Sword Militia` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Camel Bodyguard` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Arab Cavalry` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Hornet Throwers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Native Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Native Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Giants` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Javelins` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Sindh Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Elephant Archers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Armored Swordsmen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Kesh Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Elephant Artillery` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ME Monster Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Quapukulu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Hisp General Bodyguard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Light Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `AS Trebuchet` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephants` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Handgunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Armenian Cavalry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nubian Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Sudanese Javelinmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Ronin Horsemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mongol Spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Chinese Halberd` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights Templar` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Templar Sergeant` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Crusader Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Samogitian Axemen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Vampyres` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy horse archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `El Heroi medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `El Heroi heavy spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `El Heroi heavy archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Elephant Rocketeer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `AS Rocket Launcher` | `siege/missile` | -/-/-/- | -/- | `` |
| `Mongol Elephant Archer` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Cuman Horse Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol Foot Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kwarizmian Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Warlord` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Gendarmes` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Crusader Knights` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Dismounted Hasham` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `EE Serpentine` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Prussian Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Clergymen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Mounted Sergeants` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Knights of Antioch` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Abid al Shira` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mamluk Archers` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `AS Bombard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted English Knights` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Levy Spearmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Longbowmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Templar Crossbowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Turkomans` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Otjuk Nobles` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Otjuk Warriors` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Tribesmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Hillmen` | `infantry/light` | -/-/-/- | -/- | `` |
| `Otjuk Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bae light lancers` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Bae medium swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bae light spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Bae light archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Bedouin Camel Riders` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Boyars` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Privateer Lancers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Kerns Cavalry` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Swordsmen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Spartan Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Spartan Bowmen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hesperos Pike` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Hoplite` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Healots` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Heavy Archers` | `infantry/light` | -/-/-/- | -/- | `` |
| `Spartan Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Triarii` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Jinetes` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Slinger` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Hispanicas Dardos` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dismounted Huscarls` | `cavalry/light` | -/-/-/- | -/- | `` |
| `Turkopoles` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Crusader Sergeants` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Highland Archers` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mounted Espada` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Hispanicas Espadas` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Lychen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Green Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Green Swords` | `infantry/light` | -/-/-/- | -/- | `` |
| `Rudiarius` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Rudiarius2` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Bestiarii` | `infantry/light` | -/-/-/- | -/- | `` |
| `Dismounted Arab Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Uruk Yar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted Knights Templar` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Knights of Santiago` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Marshall of the Hospitallers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `test unit` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>venice</code>（22 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Trebizond Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Legion Auxiliaries` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Roman legion` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Byzantine Guard Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GR Trebuchet` | `siege/missile` | -/-/-/- | -/- | `` |
| `Veteran Legions` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `SE Town Militia` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Roman Medieval Auxillia Cavalry` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Roman Medieval Legionary Cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Skythikon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Roman Arquebusiers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GR Ballista` | `siege/missile` | -/-/-/- | -/- | `` |
| `Greek Late Bodyguard` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Roman Medieval Cataphract` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Roman Medieval Clibinarii` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Pretorian Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Pretorian Flamethrowers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `EE Trebuchet` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Gridni` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Marshall of the Templars` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Light Mamluks` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Peasants` | `infantry/light` | -/-/-/- | -/- | `` |

</details>
