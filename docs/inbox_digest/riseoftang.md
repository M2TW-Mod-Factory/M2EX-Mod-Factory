# Rise of Tang (Asia and Europe)

- **來源**: `/tmp/m2ex_inbox_digest/riseoftang`
- **CAS 入庫狀態**: `rise_of_tang@1.0`（100% 可還原；98,849 檔 / 10.93 GB / 去重省 5.46 GB / 驗證 31,545 物件 / 索引 `rise_of_tang@1.0.json`）
- **檔案識別**: `riseoftang`

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 3 份)
#### `Asia_and_Europe/data/world/maps/base/campaign_script.txt`
- 行數: **167** | `monitor_event`: **9** | Counters: **4** | `historic_event`: **4** | `spawn_army`: **0**
- 主要監聽事件: `FactionTurnStart` (8), `FactionTurnEnd` (1)
- 歷史事件範例: `FACTION_JIN`, `FACTION_SONG`, `MOD_INTRO`, `out`
- 計數器範例: `for`, `month`, `play_Jin`, `play_Song`

#### `Asia_and_Europe/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **498** | `monitor_event`: **51** | Counters: **2** | `historic_event`: **19** | `spawn_army`: **0**
- 主要監聽事件: `FactionTurnStart` (43), `PreFactionTurnStart` (4), `FactionTurnEnd` (2), `CharacterTurnStart` (1), `EventCounter` (1)
- 歷史事件範例: `AMERICA_DISCOVERED`, `ASEMWAR`, `LYWA`, `LYWB`, `LYWC`, `LYWD`, `LYWE`, `LYWF`, `LYWG`, `LYWH`, `LYWI`, `LYWJ`, `LYWK`, `LYWL`, `LYWM`, `LYWN`, `Song_intro`, `assassins`, `script_test`
- 計數器範例: `assassin_counter`, `quarter`

#### `Asia_and_Europe/data/world/maps/campaign/imperial_campaign/▒╕╖▌/campaign_script.txt`
- 行數: **505** | `monitor_event`: **49** | Counters: **2** | `historic_event`: **19** | `spawn_army`: **0**
- 主要監聽事件: `FactionTurnStart` (43), `PreFactionTurnStart` (3), `FactionTurnEnd` (1), `CharacterTurnStart` (1), `EventCounter` (1)
- 歷史事件範例: `AMERICA_DISCOVERED`, `ASEMWAR`, `LYWA`, `LYWB`, `LYWC`, `LYWD`, `LYWE`, `LYWF`, `LYWG`, `LYWH`, `LYWI`, `LYWJ`, `LYWK`, `LYWL`, `LYWM`, `LYWN`, `Song_intro`, `assassins`, `script_test`
- 計數器範例: `assassin_counter`, `month`

- 其他腳本/事件：`py`=12, `descr_events`=0

---

## 2. 勢力 (Factions)

來源：`Asia_and_Europe/data/descr_sm_factions.txt`（共 **31** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `song` | `middle_eastern` | `daoxue` | True | True |
| `england` | `middle_eastern` | `buddhist` | True | True |
| `xixia` | `middle_eastern` | `buddhist` | True | True |
| `sicily` | `middle_eastern` | `buddhist` | True | True |
| `france` | `southern_european` | `catholic` | True | True |
| `hre` | `southern_european` | `catholic` | True | True |
| `spain` | `middle_eastern` | `buddhist` | True | True |
| `venice` | `southern_european` | `pagan` | True | True |
| `milan` | `middle_eastern` | `pagan` | True | True |
| `scotland` | `middle_eastern` | `orthodox` | False | True |
| `byzantium` | `southern_european` | `catholic` | True | True |
| `russia` | `northern_european` | `heretic` | False | True |
| `moors` | `eastern_european` | `heretic` | True | True |
| `turks` | `eastern_european` | `islam` | True | True |
| `egypt` | `middle_eastern` | `islam` | True | True |
| `denmark` | `middle_eastern` | `islam` | False | True |
| `portugal` | `eastern_european` | `orthodox` | True | True |
| `poland` | `northern_european` | `buddhist` | True | True |
| `hungary` | `southern_european` | `catholic` | True | True |
| `papal_states` | `middle_eastern` | `pagan` | True | False |
| `aztecs` | `middle_eastern` | `buddhist` | True | True |
| `mongols` | `northern_european` | `pagan` | False | True |
| `timurids` | `middle_eastern` | `catholic` | True | True |
| `normans` | `middle_eastern` | `buddhist` | True | True |
| `saxons` | `middle_eastern` | `buddhist` | True | True |
| `jin` | `middle_eastern` | `pagan` | True | True |
| `qi` | `eastern_european` | `orthodox` | True | True |
| `xiliao` | `northern_european` | `buddhist` | True | True |
| `tibet` | `northern_european` | `buddhist` | True | True |
| `japan` | `middle_eastern` | `buddhist` | True | True |
| `slave` | `northern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `Asia_and_Europe/data/world/maps/base/descr_strat.txt`
- 可玩勢力 (22): `Song`, `Jin`, `XiXia`, `mongols`, `spain`, `england`, `aztecs`, `france`, `XiLiao`, `moors`, `turks`, `sicily`, `Japan`, `Tibet`, `venice`, `Qi`, `byzantium`, `normans`, `hre`, `hungary`, `saxons`, `milan`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `turks`:43, `slave`:37, `song`:25, `byzantium`:9, `xiliao`:7, `mongols`:7, `moors`:5, `tibet`:5, `milan`:4, `hre`:4, `hungary`:4, `aztecs`:4, `xixia`:4, `venice`:3, `spain`:3

#### `Asia_and_Europe/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 可玩勢力 (27): `Song`, `Jin`, `XiXia`, `mongols`, `spain`, `england`, `aztecs`, `france`, `XiLiao`, `moors`, `turks`, `sicily`, `Japan`, `Tibet`, `venice`, `Qi`, `byzantium`, `normans`, `hre`, `hungary`, `saxons`, `milan`, `portugal`, `papal_states`, `poland`, `timurids`, `egypt`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:35, `moors`:31, `song`:17, `byzantium`:14, `papal_states`:12, `qi`:8, `turks`:7, `mongols`:7, `sicily`:6, `england`:6, `tibet`:5, `hre`:4, `hungary`:4, `timurids`:3, `venice`:3

#### `Asia_and_Europe/data/world/maps/campaign/imperial_campaign/▒╕╖▌/descr_strat.txt`
- 可玩勢力 (27): `Song`, `Jin`, `XiXia`, `mongols`, `spain`, `england`, `aztecs`, `france`, `XiLiao`, `moors`, `turks`, `sicily`, `Japan`, `Tibet`, `venice`, `Qi`, `byzantium`, `normans`, `hre`, `hungary`, `saxons`, `milan`, `portugal`, `papal_states`, `poland`, `timurids`, `egypt`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:35, `moors`:31, `song`:17, `byzantium`:14, `papal_states`:12, `qi`:8, `turks`:7, `mongols`:7, `sicily`:6, `england`:6, `tibet`:5, `hre`:4, `hungary`:4, `timurids`:3, `venice`:3

#### `Asia_and_Europe/data/world/maps/campaign/imperial_campaign/┐¬╛╓▒╕╖▌/descr_strat.txt`
- 可玩勢力 (27): `Song`, `Jin`, `XiXia`, `mongols`, `spain`, `england`, `aztecs`, `france`, `XiLiao`, `moors`, `turks`, `sicily`, `Japan`, `Tibet`, `venice`, `Qi`, `byzantium`, `normans`, `hre`, `hungary`, `saxons`, `milan`, `portugal`, `papal_states`, `poland`, `timurids`, `egypt`
- 不可玩勢力 (1): `slave`
- 初始城鎮數: `slave`:35, `moors`:31, `song`:17, `byzantium`:14, `papal_states`:12, `qi`:8, `turks`:7, `mongols`:7, `sicily`:6, `england`:6, `tibet`:5, `hre`:4, `hungary`:4, `timurids`:3, `venice`:3

---

## 3. 建築樹 (Building Tree)

來源：`Asia_and_Europe/data/export_descr_buildings.txt`（共 **76** 條建築線，隱藏資源 **40** 個）

- `hidden_resources`: `sparta rome italy america atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin horde_target no_pirates no_brigands race_han race_mongols race_jin race_tibet race_japan race_qidan race_dangxiang race_kor race_dali race_dongnanya not_here mixed nomad farming` ...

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
| `guild_st_johns_chapter_house` | `` | 3 |  | 0 |
| `guild_teutonic_knights_chapter_house` | `` | 3 |  | 0 |
| `guild_knights_of_santiago_chapter_house` | `` | 3 |  | 0 |
| `guild_woodsmens_guild` | `` | 3 |  | 0 |
| `guild_horse_breeders_guild` | `` | 3 |  | 0 |
| `convert_to_castle` | `` | 3 |  | 0 |
| `convert_to_city` | `` | 5 |  | 0 |
| `temple_pagan` | `` | 1 |  | 0 |
| `temple_buddhist` | `` | 5 |  | 0 |
| `temple_buddhist_castle` | `` | 2 |  | 0 |
| `temple_daoxue` | `` | 5 |  | 0 |
| `temple_daoxue_castle` | `` | 2 |  | 0 |
| `government` | `` | 2 |  | 0 |
| `minimumbuilding` | `` | 4 |  | 0 |
| `nomadcamp` | `` | 3 |  | 0 |
| `nomadsett` | `` | 3 |  | 0 |
| `nomadherd` | `` | 8 |  | 0 |
| `multipurpose` | `` | 5 |  | 0 |
| `barracks_t` | `` | 5 |  | 0 |
| `hinterland_goldfinger` | `` | 2 |  | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`Asia_and_Europe/┼«═⌡╣·/zf/export_descr_unit.txt`（共 **489** 支兵種）

- 兵種分類統計: `cavalry/heavy` (149), `infantry/heavy` (147), `infantry/missile` (75), `cavalry/missile` (47), `infantry/spearmen` (31), `infantry/light` (15), `cavalry/light` (13), `ship/light` (9), `siege/missile` (3)

### 各勢力兵種表

<details><summary><code>all</code>（9 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `merc_dihuwushi` | `infantry/light` | -/-/-/- | -/- | `` |
| `merc_liangzhoutuqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `merc_liangzhoutieqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_jiezuwuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BSdachui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_xiyuqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_xiyuqigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `merc_gaogouliqibing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `merc_LXmanliaofu` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>aragon</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `GLqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLqingjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `GLweishufu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `GLweishugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLweishuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `GLweishunu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLweishuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `GLwangshigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLzhongjiachangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `GLzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Ea` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_YanYu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>byzantium</code>（37 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `XBqingnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `XBqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `XBqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `XQzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiabiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `XQwuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XQjingruisishi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_1701-ZhangLu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_1702-ZhangWei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_1703-ZhangFu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_YangBai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_YangRen` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_YangAng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0321-qifuqiantun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0331-wangsongshou` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_YanYu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>cumans</code>（36 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `LXtianshixintu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `LXqingjiamao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `LXqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LXqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `LXzhongjiabu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LXzhongjiashuijun` | `infantry/light` | -/-/-/- | -/- | `` |
| `LXmanliaofu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yaoshushi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LXdaoshi` | `infantry/light` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `doujian_Liubiao` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_yaoyang` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_zhonghua` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_minghe` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_jiaolong` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `SYjiangjun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_MaWan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChengYin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_LiangXin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_HouXuan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>denmark</code>（33 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `buzubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `buzubinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `buzuqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `HXqingjiajian` | `infantry/light` | -/-/-/- | -/- | `` |
| `HXqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HXqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BLzhongjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjiagong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BLjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BLjingruibiaoqiangqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BLjingruiji` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0109-YueJin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_juqumujian` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0703-PangDe` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0704-MaXiu` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0706-juqutianzhou` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1001-YanBaiHu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>egypt</code>（24 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `CSminbing` | `infantry/light` | -/-/-/- | -/- | `` |
| `CSqinjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `CSqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CSqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `CSqingjiabiaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CSzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CSzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CSzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `CSzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `CStengjiaqiangzheng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CStengjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CStengjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>england</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `zhoujundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhoujunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhoujunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhoujungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhoujunnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongjunqiangzhen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunqianggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifuchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifushenshe` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `beifunuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `panlongjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `panlongjungong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `panglongjungongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_wubaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `doujian_Liubiao` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_yaoyang` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_zhonghua` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_minghe` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_jiaolong` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_DaHan_Da` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_suanjian` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_yingjingren` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0305-HanDang` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0302-ZhouYu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0329-GanNing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0303-sunchu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0304-Liucui` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0305-zhugechangming` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0306-xiehun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZhangYing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Chenheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZhouXin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1012-XuGong` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>france</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `HQqingqiying` | `cavalry/light` | -/-/-/- | -/- | `` |
| `HQbiaoqiangying` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQbiaoqiangqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQchangmaoying` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `HQzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQdaodunqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HQzhongjiabiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQzhongjiabiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQjingruishuangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQguanzhonruishi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQguanzhongxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQjinruibiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `doujian_Liubiao` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_DaHan_Ea` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_dongzhuo` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_CaoZhang` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0112-yaochengdu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0111-yaoshuode` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_XunYu` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChengYu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0120-yaohuang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0303-ChengPu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0304-HuangGai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_J-3122-wanghuilong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0120-SiMaYi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_J-0129-dangzhilong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_J-3305-XuSheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_J-3320-yaojun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_XiaHouBa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_CaoZhen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_CaoXiu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_CaoAng` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0106-duhuidu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0107-simachuzhi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_HaoMeng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChengLian` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_1804-gaoduozhu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0703-PangDe` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1001-YanBaiHu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hre</code>（89 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `XBqingnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `XBqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `XBqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BWzhongbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BWzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BWzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BWzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BWchangqianggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BWzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zongzijunqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BWzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zongzijunnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zongzijundao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zongzijunqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zongzijungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zongzijungongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zongzijunbiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zongzijunchangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BWjingruijian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BWjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BWjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `doujian_Liubiao` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0112-yaochengdu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_J-3122-wanghuilong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_DengAi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_CaoXiu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_CaoAng` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0107-simachuzhi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_huamulan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0508-ZhangHe` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0521-JuYi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0103-CaoHong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0307-ZhouTai` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_ShenPei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0506-YanLiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0501-YuanShao` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0508-antong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0509-GaoLan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0521-zhanggun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_muguan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0105-XiaHouYuan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_GaoGan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YuanShang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HanMeng` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0102-luojie` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0321-LuXun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0103-zhouji` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0105-tuobachong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0108-anjie` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0109-duchao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0123-anyuan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_wenyang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_zhugedan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_PanZhang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_DongXi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_LvDai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0307-tuobayao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0104-XiaHouDun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_HuoQi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_J-3314-ZhuHeng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_weiluo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_QuanZhong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_DingFeng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_huaxiong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0403-morongfa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_luzhi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_juqumujian` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1611-songyou` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_LiKan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1501-MengHuo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_YanYu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>hungary</code>（41 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `XBqingnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `XBqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `XBqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NYzhongjianu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjianuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NYhubantuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYtujisishi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NYjingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0401-LvBu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_HouCheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0403-morongfa` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_SongXian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_morongzheng` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0402-GaoShun` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_HaoMeng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_CaoXing` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChengLian` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_1804-gaoduozhu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_YanYu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>milan</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `BSbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `BSgongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSnubing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `BSqingji` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BSzhongbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BSchangqiangzhen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `QSzhongchangqiangqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BSzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSjingruifu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BSjingruinu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0803-qiaozhong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0807-qiaomingzi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0810-houhun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0814-qiaodaofu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>mongols</code>（31 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `buzubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `buzubinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `buzuqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `RRqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `RRqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `RRqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `RRqingjiamao` | `infantry/light` | -/-/-/- | -/- | `` |
| `RRzhongjiabing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `RRzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `RRzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `RRzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `RRjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `RRjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `RRjingruigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `RRjingruibumao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_shelun` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_hulv` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0707-MaTie` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0711-datan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_yanxing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1001-YanBaiHu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>moors</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>normans</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `buzubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `buzubinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `buzuqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `HXqingjiajian` | `infantry/light` | -/-/-/- | -/- | `` |
| `HXqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HXqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `HXzhongjiaqiangqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HXzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `HXzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HXzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `HXjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HXjingruiqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HXjingruizhanmadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HXjingruigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_J-0129-CaoPi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_huaxiong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_1101-helianliaiti` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_1102-helianyoudidai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_1103-ZhangJi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_xurong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0904-HuCheEr` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_1115-huanshikang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0901-ZhangXiu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_0903-gaolian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1001-YanBaiHu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>novgorod</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `XBqingnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `XBqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `XBqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NLzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NLzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NLzhongjiachangmao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NLzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NLzhongjiabiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NLjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NLjinruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NLjingruichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_YangQiu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ZhangHeng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_LiKan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChengYi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1501-MengHuo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1502-tufafanni` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1505-WuTuGu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `JiangJun_YangXuan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_YanYu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>papal_states</code>（48 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `zhoujundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhoujunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhoujunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhoujungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhoujunnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongjunqiangzhen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunqianggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `suweijunzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `suweijunchangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `suweijunzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `suweijungongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `suweijungong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `DJzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifuchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifushenshe` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `beifunuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_wubaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_DaHan_Nuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_ZhuJuan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_HuangPuSong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_ZhongHui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_DengAi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>pisa</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>poland</code>（36 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `XBqingnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `XBqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `XBqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NYzhongjianu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjianuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `TGHguizuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `TGHguizugong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `TGHguizugongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_1907-ciganyijian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_1901-YuanShu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_1906-ZhangXun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_QiaoRui` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_LiuXun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0605-YanGang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_YanYu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>portugal</code>（26 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `BGqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BGqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `BGqingjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BGqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `BGqingjiabiaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BGzhongjiabu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BGzhongjianu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BGzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BGzhanxiang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BGmanzunvbing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1608-ChenYing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_YangLing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1610-BaoLong` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>russia</code>（30 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `buzubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `buzubinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `buzuqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `WSqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `WSqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `WSqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `WSqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `YTzhongjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `YTzhongjiabiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `YTzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `YTzhongjiachan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `YTjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `YTjingruifeifu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `YTjingruishuangfu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1001-YanBaiHu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>saxons</code>（40 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `XBqingnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `XBqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `XBqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BYhuweichangmaozhen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BYhuweichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BYhuweigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BYhuweidaoqiying` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BYjingruigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BYlongchengqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BYlongchengqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_GongSunZan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_fengyong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_GongSunFan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0602-GongSunYue` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_0604-GongSunXu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_GongSunDu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_luzhi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_GongSunKang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_YanYu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>scotland</code>（39 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `WSqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `WSqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `WSqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `WSqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `XLzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XLzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XLzhongjiachangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XLzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XLzhongjianu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XLxuanjiachangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XLxuanjiatuqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `XLxuanjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XLxuanjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_1804-gaoduozhu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0312-lihao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1004-lixing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_J-3304-LuShu` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_J-3119-lixun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1502-ZhuRongFuRen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1611-songyou` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>sicily</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `CCqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `CCqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CCqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `CCqingjiabiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CCqingjiafubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `CCzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CCzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CCzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `CCchangqiangzhen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `CCmengshi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CCjingruinu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CCjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `CCjingruichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `doujian_Liubiao` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1508-MuLuDaWang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZhangYing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Chenheng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZhouXin` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1012-XuGong` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>slave</code>（305 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `zhoujundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhoujunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhoujunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhoujungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhoujunnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongjunqiangzhen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunqianggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `suweijunzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `suweijunchangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `suweijunzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `suweijungongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `suweijungong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `DJzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifuchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifushenshe` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `beifunuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuedao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyueqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `LSqueyuenu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LSqueyueqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuechangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuexianfeng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuexianzhennu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LSqueyuexianzhenying` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HCzhiji` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HCshuangji` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HCzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BSbubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `BSgongbing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSnubing` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSqibing` | `cavalry/light` | -/-/-/- | -/- | `` |
| `BSqingji` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BSzhongbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BSchangqiangzhen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `QSzhongchangqiangqibing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BSzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BSjingruifu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BSjingruinu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `Minbin` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `HQqingqiying` | `cavalry/light` | -/-/-/- | -/- | `` |
| `HQbiaoqiangying` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQbiaoqiangqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQchangmaoying` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `HQzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQdaodunqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HQzhongjiabiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQzhongjiabiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQjingruishuangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQguanzhonruishi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HQguanzhongxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HQjinruibiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `buzubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `buzubinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `buzuqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `HXqingjiajian` | `infantry/light` | -/-/-/- | -/- | `` |
| `HXqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HXqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `HXzhongjiaqiangqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HXzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `HXzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HXzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `HXjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HXjingruiqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `HXjingruizhanmadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HXjingruigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `XBqingnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XBqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `XBqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `XBqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BWzhongbubing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BWzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BWzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BWzhongqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BWchangqianggongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BWzhonggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zongzijunqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BWzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zongzijunnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zongzijundao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zongzijunqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zongzijungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zongzijungongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `zongzijunbiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zongzijunchangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BWjingruijian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BWjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BWjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NYzhongjianu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NYzhongjianuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `NYhubantuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NYtujisishi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NYjingrui` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `TGHguizuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `TGHguizugong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `TGHguizugongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BYhuweichangmaozhen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BYhuweichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BYhuweigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BYhuweidaoqiying` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BYjingruigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BYlongchengqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BYlongchengqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `GLqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLqingjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `GLweishufu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `GLweishugong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLweishuqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `GLweishunu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLweishuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `GLwangshigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `GLzhongjiachangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `GLzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `RRqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `RRqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `RRqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `RRqingjiamao` | `infantry/light` | -/-/-/- | -/- | `` |
| `RRzhongjiabing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `RRzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `RRzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `RRzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `RRjingruigong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `RRjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `RRjingruigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `RRjingruibumao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `LXtianshixintu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `LXqingjiamao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `LXqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LXqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `LXzhongjiabu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LXzhongjiashuijun` | `infantry/light` | -/-/-/- | -/- | `` |
| `LXmanliaofu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Yaoshushi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LXdaoshi` | `infantry/light` | -/-/-/- | -/- | `` |
| `CCqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `CCqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CCqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `CCqingjiabiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CCqingjiafubing` | `infantry/light` | -/-/-/- | -/- | `` |
| `CCzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CCzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CCzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `CCchangqiangzhen` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `CCmengshi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CCjingruinu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CCjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `CCjingruichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JDzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `WSqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `WSqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `WSqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `WSqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `WSzhongjiachangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `WSzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `WSzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `WSzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `WSzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `WSjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `WSjingruigong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BGqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BGqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `BGqingjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BGqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `BGqingjiabiaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BGzhongjiabu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BGzhongjianu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `BGzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `BGzhanxiang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BGmanzunvbing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjiagong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `BLzhongjigongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `BLjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BLjingruibiaoqiangqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `BLjingruiji` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiabiaoqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XQzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `XQwuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XQjingruisishi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XLzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XLzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XLzhongjiachangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XLzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XLzhongjianu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `XLxuanjiachangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `XLxuanjiatuqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `XLxuanjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `XLxuanjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `YTzhongjiaqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `YTzhongjiabiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `YTzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `YTzhongjiachan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `YTjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `YTjingruifeifu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `YTjingruishuangfu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `panlongjun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `panlongjungong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `panglongjungongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `CSminbing` | `infantry/light` | -/-/-/- | -/- | `` |
| `CSqinjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `CSqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CSqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `CSqingjiabiaoqiang` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CSzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CSzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CSzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `CSzhongjiaqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `CStengjiaqiangzheng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `CStengjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `CStengjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NLzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NLzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NLzhongjiachangmao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `NLzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `NLzhongjiabiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NLjingruiqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `NLjinruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `NLjingruichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_wubaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_DaHan_Nuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_DaHan_Ea` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_DaHan_Da` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Ea` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Ea` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Da` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `SYjiangjun` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0312-lihao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1004-lixing` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_J-3304-LuShu` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_J-3119-lixun` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1502-ZhuRongFuRen` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1611-songyou` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_shelun` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_hulv` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0707-MaTie` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_0711-datan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_yanxing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_MaWan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChengYin` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_LiangXin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_HouXuan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_YangQiu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ZhangHeng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_LiKan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChengYi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1501-MengHuo` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1502-tufafanni` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1505-WuTuGu` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `JiangJun_NanMan_Aa_1508-MuLuDaWang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YangXuan` | `infantry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>spain</code>（84 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `zhoujundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhoujunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhoujunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhoujungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhoujunnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongjunqiangzhen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunqianggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifuchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifushenshe` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `beifunuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuedao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyueqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `LSqueyuenu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LSqueyueqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuechangqiang` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuexianfeng` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSqueyuexianzhennu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `LSqueyuexianzhenying` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `LSzhanche` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_wubaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `doujian_Liubiao` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_DaHan_Da` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_liuxingdi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_LiuBei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_liudaoling` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_liudaogui` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_PangTong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhangFei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_shenqingzhi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhangNi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_WangPing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_tanshao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_ShaMoKe` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ChenDao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhuGeLiang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_xuetong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_xiehui` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_J-3212-xuxianzhi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_wangyi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_J-3214-LiYan` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0212-LiuFeng` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_GuanSuo` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_1108-ZhuJuan` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_GuanXing` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_1110-HuangPuSong` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_ZhangBao` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_JiangWei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_liuxiuzhi` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0802-maozhude` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_LeiBo` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_ChenLan` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_fengyong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0803-qiaozhong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0807-qiaomingzi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0810-houhun` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Aa_0814-qiaodaofu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_0305-HanDang` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_1407-QingNiuJiao` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>timurids</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>turks</code>（30 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Toushiche` | `siege/missile` | -/-/-/- | -/- | `` |
| `buzubing` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `buzubinggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `buzuqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `WSqingjiadao` | `infantry/light` | -/-/-/- | -/- | `` |
| `WSqingjiaqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `WSqingjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `WSqingjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `WSzhongjiachangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `WSzhongjiadao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `WSzhongjiaqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `WSzhongjiagong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `WSzhongjiagongqi` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `WSjingruiqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `WSjingruigong` | `cavalry/missile` | -/-/-/- | -/- | `` |
| `huangshuyulinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `huangshuyulinxiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_BaShu_Ca` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Aa_1001-YanBaiHu` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>venice</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `One_ballista_All` | `siege/missile` | -/-/-/- | -/- | `` |
| `Piliche_Wei` | `siege/missile` | -/-/-/- | -/- | `` |
| `zhoujundao` | `infantry/light` | -/-/-/- | -/- | `` |
| `zhoujunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhoujunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `zhoujungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhoujunnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `zhongjunqiangzhen` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `zhongjunqianggong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `zhongjunchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongbu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifuzhongmao` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `beifuchangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `beifushenshe` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongnu` | `infantry/missile` | -/-/-/- | -/- | `` |
| `beifuzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `beifunuqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `HCzhiji` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HCshuangji` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `HCzhongqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinweixiaoqi` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `hubenjinwei` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `qinjunxiaoqiwei` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `merc_qihuojungong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_qihuojunqiang` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `merc_qihuojunqi` | `cavalry/light` | -/-/-/- | -/- | `` |
| `merc_wushidao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_dahegong` | `infantry/missile` | -/-/-/- | -/- | `` |
| `merc_wushichangdao` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `merc_wubaobing` | `infantry/light` | -/-/-/- | -/- | `` |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `doujian_Liubiao` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_yaoyang` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_zhonghua` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_minghe` | `ship/light` | -/-/-/- | -/- | `` |
| `zhanjian_jiaolong` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Ea` | `infantry/spearmen` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_TianKai` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_SanJin` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_HeBei_Aa_TianYu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_zhulingshi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_ZhongYuan_Aa_J-0410-zhuchaoshi` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_YongLiang_Aa_1104-fenggai` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1204-LiuPang` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1205-huanqian` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1206-HuangZhu` | `cavalry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1210-hufan` | `infantry/missile` | -/-/-/- | -/- | `` |
| `JiangJun_JingZhou_Aa_1212-huanxiu` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_ZuoRong` | `infantry/heavy` | -/-/-/- | -/- | `` |
| `JiangJun_JiangDong_Xueli` | `cavalry/heavy` | -/-/-/- | -/- | `` |

</details>

<details><summary><code>zenghids</code>（4 支兵種）</summary>

| `type` | 分類 (`category/class`) | 攻/衝/防/甲 | 徵募費/維護費 | 時代 (`era`) |
| :--- | :--- | :--- | :--- | :--- |
| `Zouke_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei` | `ship/light` | -/-/-/- | -/- | `` |
| `Mengchong_wei2` | `ship/light` | -/-/-/- | -/- | `` |
| `merc_Zouke` | `ship/light` | -/-/-/- | -/- | `` |

</details>
