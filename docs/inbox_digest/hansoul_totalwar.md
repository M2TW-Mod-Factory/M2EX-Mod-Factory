# Hansoul Total War

- **來源**: `/tmp/m2ex_inbox_digest/hansoul_totalwar`
- **CAS 入庫狀態**: `hansoul_totalwar@1.0`（100% 可還原；34,831 檔 / 17.91 GB / 去重省 5.10 GB / 驗證 18,196 物件 / 索引 `hansoul_totalwar@1.0.json`）
- **檔案識別**: `hansoul_totalwar`

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 2 份)
#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **6316** | `monitor_event`: **232** | Counters: **52** | `historic_event`: **57** | `spawn_army`: **103**
- 主要監聽事件: `FactionTurnStart` (72), `PreFactionTurnStart` (53), `FactionTurnEnd` (43), `CharacterSelected` (22), `SettlementTurnStart` (17)
- 歷史事件範例: `AD1651`, `CHANGERELMOORS`, `CHANGERELTURKS`, `CHENGDIFRA`, `CHENGDIMIL`, `CHENGDIMOO`, `CHENGDISCO`, `CHENGDITUR`, `DAMINGJIE`, `DESCR`, `DESCRT`, `DESMUGHAL`, `ENGWAR`, `GKKX`, `GXNJ`, `JIN_EREDE_EVENT`, `KEJU`, `KEJUQ`, `MANCHUNVASION`, `PHYSYCAL`, `POTOP`, `QIANDU`, `SHOURONG`, `SHUNINVASION`, `SHUNXI` ... (+32)
- 計數器範例: `NANXIA`, `QIANDU`, `RUGUAN`, `baiganbing`, `caobianjiao`, `chongjiandahan`, `damingtierenjundaodun`, `duohuiguanzhong`, `fanzhensuoxiang`, `feiyuejun`, `gebusexian`, `guanningjun`, `hongbing`, `hongchengchou`, `huangdegong`, `jinan`, `juzhuzhaomu`, `keju`, `laoying`, `lidingguo` ... (+32)

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 3/campaign_script.txt`
- 行數: **6316** | `monitor_event`: **232** | Counters: **52** | `historic_event`: **57** | `spawn_army`: **103**
- 主要監聽事件: `FactionTurnStart` (72), `PreFactionTurnStart` (53), `FactionTurnEnd` (43), `CharacterSelected` (22), `SettlementTurnStart` (17)
- 歷史事件範例: `AD1651`, `CHANGERELMOORS`, `CHANGERELTURKS`, `CHENGDIFRA`, `CHENGDIMIL`, `CHENGDIMOO`, `CHENGDISCO`, `CHENGDITUR`, `DAMINGJIE`, `DESCR`, `DESCRT`, `DESMUGHAL`, `ENGWAR`, `GKKX`, `GXNJ`, `JIN_EREDE_EVENT`, `KEJU`, `KEJUQ`, `MANCHUNVASION`, `PHYSYCAL`, `POTOP`, `QIANDU`, `SHOURONG`, `SHUNINVASION`, `SHUNXI` ... (+32)
- 計數器範例: `NANXIA`, `QIANDU`, `RUGUAN`, `baiganbing`, `caobianjiao`, `chongjiandahan`, `damingtierenjundaodun`, `duohuiguanzhong`, `fanzhensuoxiang`, `feiyuejun`, `gebusexian`, `guanningjun`, `hongbing`, `hongchengchou`, `huangdegong`, `jinan`, `juzhuzhaomu`, `keju`, `laoying`, `lidingguo` ... (+32)

- 其他腳本/事件：`py`=2, `descr_events`=1

---

## 2. 勢力 (Factions)

來源：`Hansoul_Total_War/data/descr_sm_factions.txt`（共 **29** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `byzantium, spawned_on_event` | `middle_eastern` | `islam` | True | True |
| `england` | `greek` | `catholicism` | True | False |
| `france, spawned_on_event` | `northern_european` | `catholic` | True | teutonic |
| `hre, spawned_on_event` | `eastern_european` | `pagan` | True | True |
| `spain, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `venice` | `northern_european` | `catholic` | True | True |
| `sicily` | `northern_european` | `catholic` | True | True |
| `milan` | `northern_european` | `catholic` | True | True |
| `scotland` | `northern_european` | `catholic` | True | True |
| `russia` | `northern_european` | `hinduism` | True | True |
| `moors, spawned_on_event` | `eastern_european` | `pagan` | True | True |
| `turks, spawned_on_event` | `eastern_european` | `pagan` | True | True |
| `egypt` | `northern_european` | `catholic` | True | True |
| `denmark` | `southern_european` | `heretic` | True | True |
| `portugal, spawned_on_event` | `northern_european` | `catholic` | True | teutonic |
| `poland` | `northern_european` | `catholic` | True | True |
| `hungary` | `northern_european` | `catholic` | True | True |
| `papal_states` | `northern_european` | `catholic` | True | True |
| `aztecs` | `eastern_european` | `hinayana` | False | True |
| `mongols, spawned_on_event` | `mesoamerican` | `orthodox` | True | teutonic |
| `normans` | `northern_european` | `hinayana` | False | teutonic |
| `zhungeer` | `mesoamerican` | `orthodox` | True | True |
| `ming` | `northern_european` | `catholic` | True | teutonic |
| `hanhuna` | `northern_european` | `catholic` | True | True |
| `hanhunb` | `northern_european` | `pagan` | True | teutonic |
| `hanhunc` | `northern_european` | `catholic` | True | teutonic |
| `hanhund` | `northern_european` | `pagan` | True | True |
| `hanhune` | `eastern_european` | `animism` | True | True |
| `slave` | `northern_european` | `pagan` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (8): `england`, `byzantium`, `moors`, `denmark`, `aztecs`, `normans`, `Zhungeer`, `hanhunb`
- 不可玩勢力 (21): `poland`, `papal_states`, `turks`, `mongols`, `russia`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `moors`:70, `byzantium`:69, `denmark`:24, `zhungeer`:8, `portugal`:6, `normans`:6, `ming`:6, `hanhunc`:5, `aztecs`:2, `hanhunb`:2, `england`:1, `hanhuna`:0, `venice`:0, `hanhune`:0, `milan`:0

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 9/descr_strat.txt`
- 可玩勢力 (10): `england`, `byzantium`, `moors`, `turks`, `denmark`, `poland`, `aztecs`, `normans`, `papal_states`, `Zhungeer`
- 不可玩勢力 (19): `mongols`, `russia`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhunb`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `byzantium`:66, `papal_states`:39, `moors`:30, `denmark`:24, `zhungeer`:8, `portugal`:6, `normans`:6, `ming`:6, `hanhunc`:5, `aztecs`:4, `poland`:3, `england`:1, `hre`:1, `hanhuna`:0, `venice`:0

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 8/descr_strat.txt`
- 可玩勢力 (10): `england`, `byzantium`, `moors`, `turks`, `denmark`, `poland`, `aztecs`, `normans`, `papal_states`, `Zhungeer`
- 不可玩勢力 (19): `mongols`, `russia`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhunb`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `byzantium`:66, `papal_states`:39, `denmark`:24, `turks`:16, `moors`:14, `zhungeer`:8, `portugal`:6, `normans`:6, `ming`:6, `hanhunc`:5, `aztecs`:4, `poland`:3, `england`:1, `hre`:1, `hanhuna`:0

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 2/descr_strat.txt`
- 可玩勢力 (12): `england`, `byzantium`, `russia`, `moors`, `turks`, `denmark`, `poland`, `aztecs`, `mongols`, `normans`, `papal_states`, `Zhungeer`
- 不可玩勢力 (17): `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhunb`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `papal_states`:50, `moors`:23, `byzantium`:17, `turks`:16, `denmark`:13, `portugal`:10, `mongols`:9, `zhungeer`:8, `hanhund`:7, `france`:6, `spain`:6, `ming`:6, `normans`:5, `hanhunc`:5, `slave`:5

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 14/descr_strat.txt`
- 可玩勢力 (8): `england`, `byzantium`, `moors`, `denmark`, `aztecs`, `normans`, `Zhungeer`, `hanhunb`
- 不可玩勢力 (21): `poland`, `papal_states`, `turks`, `mongols`, `russia`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `moors`:70, `byzantium`:69, `denmark`:24, `zhungeer`:8, `portugal`:6, `normans`:6, `ming`:6, `hanhunc`:5, `aztecs`:2, `hanhunb`:2, `england`:1, `hanhuna`:0, `venice`:0, `hanhune`:0, `milan`:0

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 13/descr_strat.txt`
- 可玩勢力 (9): `england`, `byzantium`, `moors`, `denmark`, `poland`, `aztecs`, `normans`, `Zhungeer`, `hanhunb`
- 不可玩勢力 (20): `papal_states`, `turks`, `mongols`, `russia`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `moors`:70, `byzantium`:69, `denmark`:24, `zhungeer`:8, `portugal`:6, `normans`:6, `ming`:6, `hanhunc`:5, `aztecs`:2, `hanhunb`:2, `england`:1, `hanhuna`:0, `venice`:0, `hanhune`:0, `milan`:0

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 11/descr_strat.txt`
- 可玩勢力 (9): `england`, `byzantium`, `moors`, `denmark`, `poland`, `aztecs`, `normans`, `Zhungeer`, `hanhunb`
- 不可玩勢力 (20): `papal_states`, `turks`, `mongols`, `russia`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `moors`:70, `byzantium`:69, `denmark`:24, `zhungeer`:8, `portugal`:6, `normans`:6, `ming`:6, `hanhunc`:5, `aztecs`:2, `hanhunb`:2, `england`:1, `hanhuna`:0, `venice`:0, `hanhune`:0, `milan`:0

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup 10/descr_strat.txt`
- 可玩勢力 (9): `england`, `byzantium`, `moors`, `denmark`, `poland`, `aztecs`, `normans`, `papal_states`, `Zhungeer`
- 不可玩勢力 (20): `turks`, `mongols`, `russia`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `egypt`, `portugal`, `hungary`, `hanhuna`, `hanhunc`, `hanhunb`, `hanhund`, `hanhune`, `ming`, `milan`, `slave`
- 初始城鎮數: `byzantium`:66, `papal_states`:39, `moors`:30, `denmark`:24, `zhungeer`:8, `portugal`:6, `normans`:6, `ming`:6, `hanhunc`:5, `aztecs`:4, `poland`:3, `england`:1, `hre`:1, `hanhuna`:0, `venice`:0

#### `Hansoul_Total_War/data/world/maps/campaign/imperial_campaign/Backup/descr_strat.txt`
- 可玩勢力 (28): `england`, `france`, `hre`, `spain`, `venice`, `sicily`, `scotland`, `byzantium`, `russia`, `moors`, `turks`, `egypt`, `denmark`, `portugal`, `poland`, `hungary`, `aztecs`, `mongols`, `normans`, `papal_states`, `hanhuna`, `hanhunc`, `hanhunb`, `hanhund`, `hanhune`, `ming`, `Zhungeer`, `milan`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `papal_states`:23, `byzantium`:13, `denmark`:13, `slave`:12, `portugal`:10, `moors`:9, `mongols`:9, `hanhund`:8, `zhungeer`:8, `hre`:7, `russia`:7, `turks`:7, `poland`:7, `england`:6, `france`:6

---

## 3. 建築樹 (Building Tree)

來源：`Hansoul_Total_War/data/export_descr_buildings.txt`（共 **84** 條建築線，隱藏資源 **49** 個）

- `hidden_resources`: `papal_states poland byzantium sicily scotland hre moors turks russia portugal hungary egypt venice spain france england mongols hanhunc denmark normans aztecs hanhune hanhuna milan ming zhoufu chengzheng didu silu xiyu` ...

| 建築線 (`building`) | 分類 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `` | 5 |  | 0 |
| `taverns` | `` | 5 |  | 0 |
| `core_castle_building` | `` | 5 |  | 0 |
| `castle_tower` | `` | 2 |  | 0 |
| `hinterland_roads` | `` | 3 |  | 0 |
| `market` | `` | 5 |  | 0 |
| `hinterland_farms` | `` | 4 |  | 0 |
| `hinterland_mines` | `` | 2 |  | 0 |
| `port` | `` | 4 |  | 0 |
| `castle_port` | `` | 4 |  | 0 |
| `sea_trade` | `` | 3 |  | 0 |
| `equestrian` | `` | 5 |  | 0 |
| `barracks` | `` | 7 |  | 0 |
| `hinterland_byzantine_imperial_barracks` | `` | 1 |  | 0 |
| `castle_barracks` | `` | 5 |  | 0 |
| `professional_military` | `` | 2 |  | 0 |
| `missiles` | `` | 4 |  | 0 |
| `smith` | `` | 6 |  | 0 |
| `siege` | `` | 3 |  | 0 |
| `castle_siege` | `` | 3 |  | 0 |
| `cannon` | `` | 4 |  | 0 |
| `castle_cannon` | `` | 4 |  | 0 |
| `urban_equestrian` | `` | 2 |  | 0 |
| `castle_smith` | `` | 6 |  | 0 |
| `admiralty` | `` | 2 |  | 0 |
| `hinterland_castle_roads` | `` | 3 |  | 0 |
| `caravan` | `` | 3 |  | 0 |
| `city_hall` | `` | 4 |  | 0 |
| `music` | `` | 2 |  | 0 |
| `hinterland_castle_mines` | `` | 2 |  | 0 |
| `health` | `` | 2 |  | 0 |
| `hospital` | `` | 2 |  | 0 |
| `academic` | `` | 2 |  | 0 |
| `temple_dievas` | `` | 3 |  | 0 |
| `temple_perkunas` | `` | 3 |  | 0 |
| `temple_giltine` | `` | 3 |  | 0 |
| `temple_tengir` | `` | 3 |  | 0 |
| `temple_of_law` | `` | 3 |  | 0 |
| `temple_of_hunting` | `` | 3 |  | 0 |
| `temple_of_forge` | `` | 3 |  | 0 |
| `temple_of_healing` | `` | 3 |  | 0 |
| `temple_of_justice` | `` | 3 |  | 0 |
| `temple_of_love` | `` | 3 |  | 0 |
| `temple_of_fertility` | `` | 3 |  | 0 |
| `temple_of_battle` | `` | 3 |  | 0 |
| `temple_catholic` | `` | 5 |  | 0 |
| `temple_catholic_castle` | `` | 2 |  | 0 |
| `temple_orthodox` | `` | 5 |  | 0 |
| `temple_orthodox_castle` | `` | 2 |  | 0 |
| `temple_muslim` | `` | 5 |  | 0 |
| `temple_muslim_castle` | `` | 2 |  | 0 |
| `castle_taverns` | `` | 1 |  | 0 |
| `byzantine_mercenary_barracks` | `` | 3 |  | 0 |
| `art` | `` | 2 |  | 0 |
| `bullring` | `` | 1 |  | 0 |
| `bank` | `` | 2 |  | 0 |
| `paper` | `` | 2 |  | 0 |
| `icon_art` | `` | 2 |  | 0 |
| `tourney` | `` | 2 |  | 0 |
| `castle_academic` | `` | 2 |  | 0 |
| `castle_caravan` | `` | 2 |  | 0 |
| `guild_templars_chapter_house` | `` | 3 |  | 0 |
| `st_johns_chapter_house` | `` | 2 |  | 0 |
| `montesa_chapter_house` | `` | 2 |  | 0 |
| `teutonic_knights_chapter_house` | `` | 2 |  | 0 |
| `knights_of_santiago_chapter_house` | `` | 2 |  | 0 |
| `education_libraries` | `` | 2 |  | 0 |
| `education_university` | `` | 3 |  | 0 |
| `bakery` | `` | 2 |  | 0 |
| `castle_bakery` | `` | 1 |  | 0 |
| `stonemason` | `` | 1 |  | 0 |
| `logging_camp` | `` | 1 |  | 0 |
| `castle_gallows` | `` | 1 |  | 0 |
| `hinterland_river_access` | `` | 1 |  | 0 |
| `guild_theologians_guild` | `` | 3 |  | 0 |
| `guild_masons_guild` | `` | 3 |  | 0 |
| `guild_merchants_guild` | `` | 3 |  | 0 |
| `guild_explorers_guild` | `` | 3 |  | 0 |
| `guild_assassins_guild` | `` | 3 |  | 0 |
| `guild_thiefs_guild` | `` | 3 |  | 0 |
| `guild_swordsmiths_guild` | `` | 3 |  | 0 |
| `guild_woodsmens_guild` | `` | 3 |  | 0 |
| `guild_horse_breeders_guild` | `` | 3 |  | 0 |
| `guild_hanseatic_guild` | `` | 1 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Hansoul_Total_War/data/export_descr_unit.txt`（共 **500** 支兵種）

- 兵種分類統計: `cavalry/heavy` (121), `infantry/missile` (119), `infantry/spearmen` (66), `infantry/heavy` (55), `cavalry/missile` (48), `infantry/light` (32), `siege/missile` (23), `ship/light` (20), `cavalry/light` (8), `cavalry/skirmish` (6), `infantry/skirmish` (2)

### 各勢力兵種表

<details><summary><code>Zhungeer</code>（13 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Nomadic_archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nomadic_sword` | `infantry/light` | -/-/-/- | -/- | `` |
| `Nomadic_gongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Uyghur_Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Uyghur_Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Uyghur_zhongSword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary_Arquebusiers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khitan_Heavy_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Khitai_Noblemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Warlord` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khitan_Heavy_QiArchers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Warlordweidui` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zhungeer_cannon` | `siege/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>all</code>（10 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `yingzhaonongminqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yingzhaonongmindao` | `infantry/light` | -/-/-/- | -/- | `` |
| `yingzhaonongmingong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yingzhao_wushi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `tusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xbyh_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shoubeichangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `shoubeidaodun` | `infantry/light` | -/-/-/- | -/- | `` |
| `shoubeigongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaoke` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>aztecs</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `viet_guard_cav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `viet_elephant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `viet_milita_xbow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Le_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `viet_regular_arq` | `infantry/missile` | -/-/-/- | -/- | `` |
| `viet_peasant` | `infantry/light` | -/-/-/- | -/- | `` |
| `viet_milita_spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Le_Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Le_Swordman` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Le_Palace_Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lizububing` | `infantry/light` | -/-/-/- | -/- | `` |
| `lizubugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `lizubuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lichaozhongjia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lizuruibu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lizuruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `lizuqinqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lizuruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>byzantium</code>（82 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `dhow` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `Qing_bambard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qing_cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qing_jiangjunpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `qingbaoyi` | `infantry/light` | -/-/-/- | -/- | `` |
| `Lvying_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lvying_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lvyingjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_qibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manbusheshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzujingrui` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzuyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bqzd_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manbubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `manzuyongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `manzubatulu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yuqianshiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `menghuying` | `infantry/light` | -/-/-/- | -/- | `` |
| `manzuzhengbaiqi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `manzuxianghuang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `manzuxianglan` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `manzuxianghong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `lvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `manzuxiangbai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `manzuzhenglan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `manzuzhenghong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzuzhenghuang` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzuyongshi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzhouqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ggunmanzhouqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzujingruiqigong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzuyongshigong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `daqinghuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generallvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuxiangbai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuzhenglan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuzhenghong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `huangtaiji` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalmanzuzhenghuang` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalmanzuzhengbaiqi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuxianghuang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuxianglan` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `generalmanzuxianghong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzujingruilan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wusangui` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zudashou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `duoergun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daishan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ajige` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `haoge` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `nikan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `aobai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `duoze` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fanwencheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `amin` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Qshenjiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhongdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanjunzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhonggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Steppe_Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Steppe_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kheshig` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted_Kheshig` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `mon_lubchiten` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mon_hoshiga` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol_Horse_Heavy_Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mon_keshikten` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mon_torhaguti_inf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `mon_horchi_inf` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuanbugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuanchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dayuanchangqiangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bayala` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `manqingzhenghongqinwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chaoxiantieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>denmark</code>（12 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `dragon_boat` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `samurai_weidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `gong_wushi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `x_huoqiang_zuqing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `samurai_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jiansheng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `changqiangwushi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `changdao_wushi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zuqing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nongbing_Pikeman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chibeiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>eastern_european</code>（2 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>egypt</code>（167 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lvying_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lvyingjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_qibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzubatulu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `menghuying` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daqinghuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalzhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generallvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liuliangzuo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liuliangzuo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fanwencheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Qshenjiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhongdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanjunzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhonggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>england</code>（23 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `fire_ship` | `ship/light` | -/-/-/- | -/- | `` |
| `grande_carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `Dragoon_bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Western_Dragoon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Colony_pikeman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Western_pikeman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Colony_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Western_Mercenary` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dutch_levy_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dutch_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Colony_Mosqueteros` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Western_Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Western_Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `Western_Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `yingduhuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yingdudaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ouzhouchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `helanchangqiangshou` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `helanjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `oongqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ouzhouqinqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `helanhuanghuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `helanhuangjiaweidui` | `infantry/spearmen` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>france</code>（177 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lvying_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lvyingjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_qibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzubatulu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `menghuying` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daqinghuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalbianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generallvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalCapital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalguanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `gengzhongming` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shangkexi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yuanchonghuan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wusangui` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zudashou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `sunchenzong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wangzaijin` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `fanwencheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Qshenjiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhongdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanjunzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhonggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chaoxiantieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hanhuna</code>（167 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lvying_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lvyingjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_qibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzubatulu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `menghuying` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daqinghuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalzhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generallvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fanwencheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Qshenjiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhongdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanjunzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhonggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hanhunb</code>（27 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `Chuang_chosen_spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nongmingdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xichuan_militia_arch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangjunjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jin_hanjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanrenjun_podaoshou` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qiyijungongjianshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbuzu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `luogansidui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nongminpaotu` | `siege/missile` | -/-/-/- | -/- | `` |
| `nongming` | `infantry/light` | -/-/-/- | -/- | `` |
| `generalchuangjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `luorucai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yanyangcheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hejin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `luojiangjun1` | `infantry/missile` | -/-/-/- | -/- | `` |
| `fireflamer_nongmin` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu_yijun` | `siege/missile` | -/-/-/- | -/- | `` |
| `nmzhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `nmpianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hanhunc</code>（149 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalzhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalhanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hanhund</code>（141 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalxibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalJianghan_Heavy_cav` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalqinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `chenqiyu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hanhune</code>（8 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusishouling` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hre</code>（184 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Chuang_chosen_spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nongmingdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xichuan_militia_arch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangjunjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_qiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_xbow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruichangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_daopai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_qiangpai` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_qiangs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daxi_yinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruidaopai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nongminshouchengpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `nongminpaotu` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `nongming` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_danyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_sanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_dingguo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generaldaxi_qiangs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `sunchuanting` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `wangqiaolian` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lidingguo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `houxu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yangwenyue` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanzhonghuochong_elephant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `fireflamer_nongmin` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu_yijun` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `nmzhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `nmpianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hungary</code>（147 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>milan</code>（148 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalzhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalhanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>ming</code>（147 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalhanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mongols</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `dayuanbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `dayuanqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dayuangobing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuangoqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `dayuanqiangqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Steppe_Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Steppe_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kheshig` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted_Kheshig` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `mon_lubchiten` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mon_hoshiga` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol_Horse_Heavy_Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mon_keshikten` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mon_torhaguti_inf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `mon_horchi_inf` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuanbugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuanchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dayuanchangqiangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moors</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `Chuang_chosen_spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nongmingdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xichuan_militia_arch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangjunjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunshunjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangyingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangyingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangyingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dashunjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `dashunjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dashunjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunjingruiqima` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `chuangyingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chuang_cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Chuang_bambard` | `siege/missile` | -/-/-/- | -/- | `` |
| `nongming` | `infantry/light` | -/-/-/- | -/- | `` |
| `chuangyingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nongminjunhuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalchuangjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalchuangyingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaldashunjingruiqima` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `luorucai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yanyangcheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hejin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lizicheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liguo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lizijing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lilaiheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `haoyaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liujinxing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `songxiance` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liyan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `liuzongmin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liutichun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `tianjianxiu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yuanzongdi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dangsousu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liufangliang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `gaoyigong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xianfengqibingying` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shunjiangjun1` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer_nongmin` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu_yijun` | `siege/missile` | -/-/-/- | -/- | `` |
| `nmzhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `nmpianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>normans</code>（17 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Myanmar_Peasant` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Myanmar_Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Myanmar_Swordman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Myanmar_Peasant_Swordman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Myanmar_musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guyong_Mon_skirmisher` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mon_skirmisher` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Myanmar_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `burma_guard_cav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Myanmar_elephant_jav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `burma_elephant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `miandianchanggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miandiandao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `miandianruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miandianwang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `miandiangongqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `miandianqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>northern_european</code>（2 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `carrack` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（174 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_dingguo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalmingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaldaxi_qiangs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaltianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalwuqianying` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaljinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `daminghuangdiweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalshenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wusangui` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zudashou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `shikefa` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yanyingyuan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chenmingyu` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalshiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `gaohongtu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhangguowei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liuzhongzhou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `sunyuejin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xiawanchun` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `caobianjiao` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mangui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yuankeli` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xiongtingbi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yangsichang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhouyanru` | `infantry/missile` | -/-/-/- | -/- | `` |
| `caowenzhao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hongchengchou` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chaoxiantieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>poland</code>（165 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Western_Mercenary` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalhanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalZhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `generalJianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalJianghan_xuanwujun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhengjiashuiguiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalhanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zuoliangyu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhengzhikong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shilang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liuguoxuan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhengjing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhouquanbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ganhui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `wanli` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `wangxiuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangting` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangdaozhou` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhengchenggong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>portugal</code>（179 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lvying_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lvyingjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_qibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzubatulu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `menghuying` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daqinghuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalbianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generallvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalCapital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `dongjiangweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `maowenlong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `kongyoude` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `gengzhongming` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shangkexi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hetengjiao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `caobianjiao` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wangzaijin` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `fanwencheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `hanjunjingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Qshenjiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhongdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanjunzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhonggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chaoxiantieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>russia</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `dromon` | `ship/light` | -/-/-/- | -/- | `` |
| `Korea_Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Korea_Singijeon` | `siege/missile` | -/-/-/- | -/- | `` |
| `korea_jinjun_cav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `korea_bow_cavalvy` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `korea_heavy_cavalvy` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `korea_bow_infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `korea_arquebusiers_infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mercenary_Korea_yijun_bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Korea_yijun_bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `korea_jinjun_bow_infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `korea_sword_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Korea_swordman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Korea_yijun_pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mercenary_Korea_yijun_pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Korea_halberder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `korea_jinjun_sword_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chaoxiantieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>scotland</code>（149 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalhanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalbianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangdaozhou` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>sicily</code>（148 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangdaozhou` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（488 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `caravel` | `ship/light` | -/-/-/- | -/- | `` |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `dhow` | `ship/light` | -/-/-/- | -/- | `` |
| `dragon_boat` | `ship/light` | -/-/-/- | -/- | `` |
| `dromon` | `ship/light` | -/-/-/- | -/- | `` |
| `fire_ship` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `grande_carrack` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `pirate ship` | `ship/light` | -/-/-/- | -/- | `` |
| `merc galley` | `ship/light` | -/-/-/- | -/- | `` |
| `merc cog` | `ship/light` | -/-/-/- | -/- | `` |
| `Qing_bambard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qing_cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qing_jiangjunpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Korea_Bombard` | `siege/missile` | -/-/-/- | -/- | `` |
| `Korea_Singijeon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Chuang_chosen_spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nongmingdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xichuan_militia_arch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangjunjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunshunjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangyingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangyingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangyingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dashunjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `dashunjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dashunjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunjingruiqima` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `chuangyingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daxi_qiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_xbow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruichangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_daopai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_qiangpai` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_qiangs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daxi_yinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruidaopai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jin_hanjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanrenjun_podaoshou` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qiyijungongjianshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbuzu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `luogansidui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `samurai_weidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `gong_wushi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `x_huoqiang_zuqing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `samurai_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jiansheng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `changqiangwushi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `changdao_wushi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zuqing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nongbing_Pikeman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chibeiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `korea_jinjun_cav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `korea_bow_cavalvy` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `korea_heavy_cavalvy` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `korea_bow_infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `korea_arquebusiers_infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mercenary_Korea_yijun_bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Korea_yijun_bow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `korea_jinjun_bow_infantry` | `infantry/missile` | -/-/-/- | -/- | `` |
| `korea_sword_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `Korea_swordman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Korea_yijun_pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mercenary_Korea_yijun_pikemen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Korea_halberder` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `korea_jinjun_sword_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Dragoon_bodyguard` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Western_Dragoon` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Colony_pikeman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Western_pikeman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Colony_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Western_Mercenary` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dutch_levy_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Dutch_muskteers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Colony_Mosqueteros` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Western_Basilisk` | `siege/missile` | -/-/-/- | -/- | `` |
| `Western_Culverin` | `siege/missile` | -/-/-/- | -/- | `` |
| `Western_Mortar` | `siege/missile` | -/-/-/- | -/- | `` |
| `viet_guard_cav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `viet_elephant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `viet_milita_xbow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Le_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `viet_regular_arq` | `infantry/missile` | -/-/-/- | -/- | `` |
| `viet_peasant` | `infantry/light` | -/-/-/- | -/- | `` |
| `viet_milita_spear` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Le_Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Le_Swordman` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Le_Palace_Guard` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Myanmar_Peasant` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Myanmar_Spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Myanmar_Swordman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Myanmar_Peasant_Swordman` | `infantry/light` | -/-/-/- | -/- | `` |
| `Myanmar_musketeers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Guyong_Mon_skirmisher` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Mon_skirmisher` | `infantry/skirmish` | -/-/-/- | -/- | `` |
| `Myanmar_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `burma_guard_cav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Myanmar_elephant_jav` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `burma_elephant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Chuang_cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `Chuang_bambard` | `siege/missile` | -/-/-/- | -/- | `` |
| `nongminshouchengpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `nongminpaotu` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `nongming` | `infantry/light` | -/-/-/- | -/- | `` |
| `qingbaoyi` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Lvying_infantry` | `infantry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lvyingjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Lvying_qibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lvyingjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lvyingjingruihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manbusheshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzujingrui` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzuyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bqzd_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manbubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `manzuyongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `manzubatulu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yuqianshiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `menghuying` | `infantry/light` | -/-/-/- | -/- | `` |
| `manzuzhengbaiqi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `manzuxianghuang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `manzuxianglan` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `manzuxianghong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `lvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `manzuxiangbai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `manzuzhenglan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `manzuzhenghong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzuzhenghuang` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzuyongshi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzhouqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Ggunmanzhouqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzujingruiqigong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `manzuyongshigong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `daqinghuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shizujundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `shizujungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shizujunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangyingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nongminjunhuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_danyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_sanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_dingguo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalzhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalhanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalbianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalxibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaljingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalmingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalbaiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `baiganqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generallvyingzhongjiajun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuxiangbai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuzhenglan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuzhenghong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `huangtaiji` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalmanzuzhenghuang` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalmanzuzhengbaiqi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuxianghuang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalmanzuxianglan` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `generalmanzuxianghong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalchuangjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalchuangyingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaldaxi_qiangs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaldashunjingruiqima` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaltianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalwuqianying` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalCapital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalguanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalZhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `generaljinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `generalJianghan_Heavy_cav` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalqinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalJianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `generalJianghan_xuanwujun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhengjiashuiguiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalhanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `manzujingruilan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zuoliangyu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daminghuangdiweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalshenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `sunchuanting` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `wangqiaolian` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lidingguo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xinanweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhangxianzhong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liuwenxiu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `sunkewang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ainengqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `houxu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yangwenyue` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `maowenlong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `kongyoude` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `gengzhongming` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shangkexi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `luorucai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yanyangcheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hejin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liuliangzuo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yuanchonghuan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wusangui` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zudashou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `shikefa` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yanyingyuan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chenmingyu` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `generalshiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `gaohongtu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhangguowei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liuzhongzhou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `sunyuejin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xiawanchun` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zhengzhikong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shilang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liuguoxuan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhengjing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhouquanbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ganhui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `wanli` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `wangxiuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangting` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangdaozhou` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hetengjiao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lizicheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liguo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lizijing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `lilaiheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `haoyaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liujinxing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `songxiance` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liyan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `liuzongmin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liutichun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `tianjianxiu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yuanzongdi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dangsousu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liufangliang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `gaoyigong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `sunchenzong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chenqiyu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `caobianjiao` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mangui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `wangzaijin` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `yuankeli` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xiongtingbi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yangsichang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhouyanru` | `infantry/missile` | -/-/-/- | -/- | `` |
| `caowenzhao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhengchenggong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hongchengchou` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `duoergun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daishan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ajige` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `haoge` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `nikan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `aobai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `duoze` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fanwencheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `amin` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xianfengqibingying` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `hanjunjingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanjunjingruiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusishouling` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miandianchanggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miandiandao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `miandianruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miandianwang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `miandiangongqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `miandianqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yingduhuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yingdudaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ouzhouchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `helanchangqiangshou` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `helanjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `oongqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ouzhouqinqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `helanhuanghuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `helanhuangjiaweidui` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lizububing` | `infantry/light` | -/-/-/- | -/- | `` |
| `lizubugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `lizubuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `lichaozhongjia` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lizuruibu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `lizuruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `lizuqinqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `lizuruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shunjiangjun1` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `luojiangjun1` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qshenjiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhongdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanjunzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanjunzhonggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `dayuanbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `dayuanqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dayuangobing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuangoqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `dayuanqiangqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Steppe_Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Steppe_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Kheshig` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Dismounted_Kheshig` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `mon_lubchiten` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mon_hoshiga` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Mongol_Horse_Heavy_Archers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `mon_keshikten` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mon_torhaguti_inf` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `mon_horchi_inf` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuanbugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `dayuanchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dayuanchangqiangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Nomadic_archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Nomadic_sword` | `infantry/light` | -/-/-/- | -/- | `` |
| `Nomadic_gongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Uyghur_Spearmen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Uyghur_Sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Uyghur_zhongSword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Mercenary_Arquebusiers` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khitan_Heavy_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Khitai_Noblemen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Warlord` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Khitan_Heavy_QiArchers` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `Warlordweidui` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zhungeer_cannon` | `siege/missile` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bayala` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `manqingzhenghongqinwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanzhonghuochong_elephant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `fireflamer_nongmin` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu_yijun` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chaoxiantieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `nmzhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `nmpianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>spain</code>（153 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalbianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generaljingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `generalCapital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `gengzhongming` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shangkexi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `caobianjiao` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `wangzaijin` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>turks</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `baghlah` | `ship/light` | -/-/-/- | -/- | `` |
| `lanternas` | `ship/light` | -/-/-/- | -/- | `` |
| `longboat` | `ship/light` | -/-/-/- | -/- | `` |
| `Chuang_chosen_spearman` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nongmingdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xichuan_militia_arch` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `chuangjunjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_qiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_sword` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_xbow` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruichangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_daopai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `daxi_qiangpai` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `daxi_qiangs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `daxi_yinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_jingruidaopai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nongminshouchengpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `nongminpaotu` | `siege/missile` | -/-/-/- | -/- | `` |
| `nongming` | `infantry/light` | -/-/-/- | -/- | `` |
| `daxi_danyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `daxi_sanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generaldaxi_qiangs` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhangxianzhong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `liuwenxiu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `sunkewang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ainengqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `luorucai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `yanyangcheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hejin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xianfengqibingying` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nanzhonghuochong_elephant` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer_nongmin` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu_yijun` | `siege/missile` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nmzhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `nmpianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>venice</code>（154 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `cog` | `ship/light` | -/-/-/- | -/- | `` |
| `galleass` | `ship/light` | -/-/-/- | -/- | `` |
| `galley` | `ship/light` | -/-/-/- | -/- | `` |
| `gun_holk` | `ship/light` | -/-/-/- | -/- | `` |
| `holk` | `ship/light` | -/-/-/- | -/- | `` |
| `ladya` | `ship/light` | -/-/-/- | -/- | `` |
| `war_galley` | `ship/light` | -/-/-/- | -/- | `` |
| `Ming_hudun` | `siege/missile` | -/-/-/- | -/- | `` |
| `ming_rocketer` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_hongyipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Ming_gongrongpao` | `siege/missile` | -/-/-/- | -/- | `` |
| `shenlonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenweipao` | `siege/missile` | -/-/-/- | -/- | `` |
| `jupao` | `siege/missile` | -/-/-/- | -/- | `` |
| `Qin_Archers` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xiangyong` | `infantry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifangweisuo` | `infantry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuo_dao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_xinandao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xibeimingjundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `xinmingweisuodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifangweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `liaodongweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangweisuo_gong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanweisuogong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_xinangong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeimingjungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyong` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunmingyongdao` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunmingyonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hanhunmingyonghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `liaodongweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifangweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `nanfangweisuo` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `nanfangjingruibubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `jingruixinmingweisuodao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshudao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xinanjingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `xuanwuwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `minggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jingruimingweisuoG` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xuanwuweigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_archer` | `infantry/missile` | -/-/-/- | -/- | `` |
| `wujunyingchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jingruimingchang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `hanhunchangqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `xibeijingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_xinanjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `damingNBqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `Capital_changqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `mingweiqingqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `liaodongweisuoqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `beifangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `nanfangweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanweisuoqinqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `xibeiweisuoqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhongyuanzhenshuqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hanhunxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `bianjunzhengshuzhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xibeijingruixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `jingruimingweiqingqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingchangQ` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huoqiangweisuo` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Qin_Gunners` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfangniaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyingxunlei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shenjiyinghuochong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xinanhuoqiying` | `infantry/missile` | -/-/-/- | -/- | `` |
| `bianjunhuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `nanfanghuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `xibeijingruihuoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweihuoqi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `mdianqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `tianxiongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `yaowuwang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `shiweiqinjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Capital_horcearcher` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningtieqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `guanningbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zhen_foot_bodyguard` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `jinyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunjingyiwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `Jianghan_Heavy_cav` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `qinjun_zhongqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jianghan_horsearcher` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhuntierenjun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shizujundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `shizujungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `shizujunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `baiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bj_heavy_cavalry` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `dongjiangjungongshou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `jinweitieqi` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yLtiejiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `ming_toudushou` | `infantry/missile` | -/-/-/- | -/- | `` |
| `generalbaiganbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `baiganqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `xinanweidui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `ming_liaodongbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `ming_liaodongqiangbing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `ming_bianjunsheshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodongtieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `Jizhou_mounted_gunner` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `ming_yonglijingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `youqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `chuangjunbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `chuangjungon` | `infantry/missile` | -/-/-/- | -/- | `` |
| `chuangjunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `dashunsanyan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `miaozutusigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `tusidaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusitengpai` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusimiaodao` | `infantry/light` | -/-/-/- | -/- | `` |
| `tusishouling` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `tusiqinqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `niangbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `ming_liaodonggongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `damingtierenjundaodun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hanhunqianniuweibubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `hanhunqianniuweiqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `nvqinwei` | `infantry/light` | -/-/-/- | -/- | `` |
| `mingyulinjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Capital_elite_infantry` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `luboshecong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingjinwuwei` | `infantry/missile` | -/-/-/- | -/- | `` |
| `feiyuejun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `fireflamer` | `siege/missile` | -/-/-/- | -/- | `` |
| `chuang_nu` | `siege/missile` | -/-/-/- | -/- | `` |
| `sanqiangying` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `xinanxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_guyongxiangbing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `mingzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `pianxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `zhengxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `pianxiangxiaoche` | `cavalry/skirmish` | -/-/-/- | -/- | `` |
| `langxian` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `yiwofeng` | `infantry/missile` | -/-/-/- | -/- | `` |

</details>
