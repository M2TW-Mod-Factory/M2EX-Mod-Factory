# 1648 - Thirty Years of War v2.0

- **來源路徑**: `/tmp/m2ex_inbox_digest/1648_thirty_years_of_war_v2_0`
- **CAS 入庫狀態**: `1648_thirty_years_of_war@2.0`（100% 可還原；7,235 檔 / 4.46 GB / 去重省 0.52 GB / 驗證 5,877 物件 / 索引 `1648_thirty_years_of_war@2.0.json`）
- **檔案識別 (`slug`)**: `1648_thirty_years_of_war_v2_0`
- **規模概覽**: 勢力 **30** | 建築線 **124** | 兵種 **479** | `campaign_script` **1** 份（共 **391** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 1 份)
#### `1648_2/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **16974** | `monitor_event`: **391** | Counters: **147** | `historic_event`: **301** | `spawn_army`: **193** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (74), `PreFactionTurnStart` (73), `SettlementTurnStart` (53), `EventCounter` (48), `FactionTurnEnd` (34), `FactionWarDeclared` (31), `GeneralCaptureSettlement` (28), `GeneralDevastatesTile` (26), `GeneralAssaultsResidence` (11), `LeaderDestroyedFaction` (4)
- 歷史事件範例: `1618_01`, `1618_01a`, `1618_01b`, `1618_01c`, `1618_05`, `1619_08`, `1620_05`, `1620_07`, `1620_09`, `1620_11`, `1621_09`, `1621_10`, `1623_05`, `1624_04`, `1624_05`, `1624_07`, `1625_05`, `1625_07`, `1625_08`, `1625_09`, `1626_05`, `1626_07`, `1627_07`, `1627_08`, `1627_09` ... (+276)
- 計數器範例: `Aschaffenburg_siege`, `Bremen_siege`, `Erfurt_siege`, `Freising_siege`, `Heiligenstadt_siege`, `KI_turn`, `Mainz_siege`, `Moempelgard_siege`, `Muenchen_siege`, `Nordenham_siege`, `Stade_siege`, `Stadt10_local`, `Stadt11_local`, `Stadt12_local`, `Stadt13_local`, `Stadt14_local`, `Stadt15_local`, `Stadt16_local`, `Stadt17_local`, `Stadt18_local` ... (+127)

### 其他腳本與事件檔
- `descr_events.txt` (1): `1648_2/data/world/maps/campaign/imperial_campaign/descr_events.txt`
- `.py` (3): `1648_2/data/text/_strings_bin_converter.py`, `1648_2/data/text-DE/_strings_bin_converter.py`, `1648_2/data/text-EN/_strings_bin_converter.py`

---

## 2. 勢力 (Factions)

來源：`1648_2/data/descr_sm_factions.txt`（共 **30** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `england, spawned_on_event` | `northern_european` | `orthodox` | True | True |
| `france, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `hre` | `northern_european` | `catholic` | True | True |
| `spain` | `northern_european` | `orthodox` | True | True |
| `venice` | `northern_european` | `orthodox` | True | teutonic |
| `sicily` | `northern_european` | `orthodox` | True | True |
| `milan` | `northern_european` | `catholic` | True | True |
| `scotland` | `northern_european` | `orthodox` | True | True |
| `byzantium` | `northern_european` | `orthodox` | True | True |
| `russia` | `northern_european` | `orthodox` | True | True |
| `moors` | `northern_european` | `orthodox` | True | True |
| `turks` | `northern_european` | `orthodox` | True | True |
| `egypt` | `northern_european` | `catholic` | True | teutonic |
| `denmark` | `northern_european` | `orthodox` | True | True |
| `portugal` | `northern_european` | `catholic` | True | True |
| `poland, spawned_on_event` | `northern_european` | `catholic` | True | True |
| `hungary` | `northern_european` | `catholic` | True | teutonic |
| `papal_states` | `northern_european` | `catholic` | True | True |
| `mongols` | `northern_european` | `orthodox` | True | teutonic |
| `timurids, spawned_on_event` | `northern_european` | `catholic` | True | teutonic |
| `normans, spawned_on_event` | `northern_european` | `orthodox` | True | True |
| `saxons, spawned_on_event` | `northern_european` | `orthodox` | True | True |
| `trier, spawned_on_event` | `northern_european` | `catholic` | True | teutonic |
| `osmanen, spawned_on_event` | `middle_eastern` | `islam` | True | teutonic |
| `repven, spawned_on_event` | `northern_european` | `orthodox` | False | True |
| `bayreuth, spawned_on_event` | `northern_european` | `orthodox` | True | True |
| `siebenbuergen, spawned_on_event` | `northern_european` | `orthodox` | True | True |
| `malta, spawned_on_event` | `southern_european` | `catholic` | False | True |
| `aztecs, spawned_on_event` | `mesoamerican` | `pagan` | False | False |
| `slave` | `northern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `1648_2/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `1618 winter` | 結束: `1648 winter` | 時間比例: `0.0833`
- 可玩勢力 (22): `england`, `france`, `hre`, `venice`, `sicily`, `scotland`, `byzantium`, `moors`, `denmark`, `portugal`, `poland`, `hungary`, `mongols`, `timurids`, `normans`, `saxons`, `trier`, `bayreuth`, `turks`, `russia`, `egypt`, `papal_states`
- 不可玩勢力 (8): `spain`, `milan`, `siebenbuergen`, `repven`, `osmanen`, `malta`, `aztecs`, `slave`
- 初始城鎮數: `spain`:49, `milan`:32, `hre`:17, `denmark`:12, `poland`:10, `russia`:9, `papal_states`:9, `sicily`:7, `venice`:6, `timurids`:6, `france`:5, `byzantium`:5, `mongols`:5, `scotland`:4, `england`:3, `moors`:3, `portugal`:3, `hungary`:3, `egypt`:3, `normans`:2

---

## 3. 建築樹 (Building Tree)

來源：`1648_2/data/export_descr_buildings.txt`（共 **124** 條建築線，隱藏資源 **19** 個）

- `hidden_resources`: `atlantic explorers_guild swordsmiths_guild woodsmens_guild teutonic_knights_chapter_house knights_of_santiago_chapter_house crusade jihad arguin horde_target no_pirates no_brigands binnenwest fleute hochseehafen rekrutierung kanal tuerkeneinfall binnenost`

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 0 |
| `smith` | `city` | 6 | gothic_armourer → blacksmith → armourer → heavy_armourer → plate_armourer → leather_tanner | 0 |
| `castle_smith` | `city` | 6 | c_gothic_armourer → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_leather_tanner | 0 |
| `castle_cannon` | `city` | 4 | c_gunsmith → c_cannon_maker → c_cannon_foundry → c_royal_arsenal | 5 |
| `hinterland_tower` | `city` | 2 | cannon_towers → ballista_towers | 0 |
| `equestrian` | `city` | 5 | stables → knights_stables → barons_stables → earls_stables → kings_stables | 2 |
| `barracks` | `city` | 7 | militia_drill_square → militia_barracks → army_barracks → royal_armoury → town_watch → town_guard → city_watch | 8 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 0 |
| `missiles` | `city` | 4 | archery_range → bowyer → practice_range → marksmans_range | 0 |
| `cannon` | `city` | 4 | cannon_maker → cannon_foundry → royal_arsenal → gunsmith | 6 |
| `urban_equestrian` | `city` | 2 | racing_track → sultans_racing_track | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 4 |
| `castle_port` | `city` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 2 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 0 |
| `admiralty` | `city` | 2 | naval_academy → admiralty | 0 |
| `res_silver` | `city` | 1 | res_silver | 0 |
| `res_silk` | `city` | 1 | res_silk | 0 |
| `res_coal` | `city` | 1 | res_coal | 0 |
| `res_gold` | `city` | 1 | res_gold | 0 |
| `res_marble` | `city` | 1 | res_marble | 0 |
| `res_iron` | `city` | 1 | res_iron | 0 |
| `res_ivory` | `city` | 1 | res_ivory | 0 |
| `res_tin` | `city` | 1 | res_tin | 0 |
| `res_spices` | `city` | 1 | res_spices | 0 |
| `res_sulfur` | `city` | 1 | res_sulfur | 0 |
| `res_wool` | `city` | 1 | res_wool | 0 |
| `res_furs` | `city` | 1 | res_furs | 0 |
| `res_dogs` | `city` | 1 | res_dogs | 0 |
| `res_slaves` | `city` | 1 | res_slaves | 0 |
| `res_tobacco` | `city` | 1 | res_tobacco | 0 |
| `res_camels` | `city` | 1 | res_camels | 0 |
| `res_textiles` | `city` | 1 | res_textiles | 0 |
| `res_cotton` | `city` | 1 | res_cotton | 0 |
| `res_fish` | `city` | 1 | res_fish | 0 |
| `res_amber` | `city` | 1 | res_amber | 0 |
| `res_wine` | `city` | 1 | res_wine | 0 |
| `res_chocolate` | `city` | 1 | res_chocolate | 0 |
| `res_dyes` | `city` | 1 | res_dyes | 0 |
| `res_elephants` | `city` | 1 | res_elephants | 0 |
| `res_sugar` | `city` | 1 | res_sugar | 0 |
| `res_timber` | `city` | 1 | res_timber | 0 |
| `res_grain` | `city` | 1 | res_grain | 0 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 1 |
| `hinterland_roads` | `city` | 3 | roads → paved_roads → highways | 0 |
| `hinterland_castle_roads` | `city` | 2 | c_roads → c_paved_roads | 0 |
| `hinterland_farms` | `city` | 4 | farms → farms+1 → farms+2 → farms+3 | 0 |
| `health` | `city` | 2 | public_baths → aqueduct | 0 |
| `hospital` | `city` | 2 | bimaristan → great_bimaristan | 0 |
| `academic` | `city` | 3 | alchemists_lab → alchemy_school → university | 0 |
| `hinterland_temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 2 |
| `hinterland_temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 3 |
| `hinterland_temple_judaism` | `city` | 7 | judischerglaube → temple_pagan → fernhandler → toraschule → handelskonsortium → rabbinerkolleg → warenborse | 0 |
| `hinterland_temple_muslim` | `city` | 5 | small_masjid → masjid → minareted_masjid → jama → great_jama | 0 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 1 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 0 |
| `art` | `city` | 2 | artist_studio → artist_gallery | 0 |
| `bullring` | `city` | 1 | plaza_del_toro | 0 |
| `bank` | `city` | 2 | merchant_bank → merchant_vault | 0 |
| `paper` | `city` | 2 | printing_press → printing_house | 0 |
| `icon_art` | `city` | 2 | ikoner_studio → master_ikoner_studio | 0 |
| `music` | `city` | 2 | theatre → conservatorium | 0 |
| `castle_academic` | `city` | 2 | library → academy | 0 |
| `caravan` | `city` | 2 | caravan_stop → caravanersary | 0 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_assassins_muslim_guild` | `city` | 3 | eastern_assassins_guild → m_eastern_assassins_guild → gm_eastern_assassins_guild | 0 |
| `guild_masons_guild` | `city` | 3 | masons_guild → m_masons_guild → gm_masons_guild | 0 |
| `guild_theologians_guild` | `city` | 3 | theologians_guild → m_theologians_guild → gm_theologians_guild | 1 |
| `guild_merchants_guild` | `city` | 3 | merchants_guild → m_merchants_guild → gm_merchants_guild | 0 |
| `guild_alchemists_guild` | `city` | 3 | alchemists_guild → m_alchemists_guild → gm_alchemists_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `guild_explorers_guild` | `city` | 3 | explorers_guild → m_explorers_guild → gm_explorers_guild | 0 |
| `guild_swordsmiths_guild` | `city` | 3 | swordsmiths_guild → m_swordsmiths_guild → gm_swordsmiths_guild | 0 |
| `guild_woodsmens_guild` | `city` | 3 | woodsmens_guild → m_woodsmens_guild → gm_woodsmens_guild | 0 |
| `guild_horse_breeders_guild` | `city` | 3 | horse_breeders_guild → m_horse_breeders_guild → gm_horse_breeders_guild | 0 |
| `guild_hanseatic_guild` | `city` | 1 | hanseatic_guild | 0 |
| `hinterland_wunder_atheist` | `city` | 4 | rundetarn → kopernikusturm → uni_rostock → uni_dole_dom | 4 |
| `hinterland_wunder_heiden` | `city` | 5 | raukar → bautasteine → stubbenkammer → lolland → juetland | 3 |
| `hinterland_wunder_protestant` | `city` | 6 | kolbergerdom → marienkirche → jakobskathedrale → schwerinerdom → meldorf_dom → antwerp_dom | 5 |
| `hinterland_wunder_katholisch` | `city` | 4 | notre → posen_dom → liebfrau_dom → bauruine_dom | 3 |
| `hinterland_wunder_01` | `city` | 9 | schmugglernest → kurischenehrung → koenigsbergerschloss → kulmerhandfeste → holstentor → lauenburg → michel → umschlag → ... | 6 |
| `hinterland_wunder_02` | `city` | 9 | marienburg → armeslandderweitenwelt → deutschkrone → rathausstralsund → festungkuestrin → fuenen → zamek → wawel → ... | 8 |
| `hinterland_wunder_03` | `city` | 9 | fest_karl → gottscheer → zimbern → buoncon → hinter_deich → fest_arens → schwarz_haus → kyffhaus → ... | 13 |
| `hinterland_wunder_04` | `city` | 9 | raaber → hoya → bres_rathaus → waltrudis_dom → heilig_martin → fest_hofburg → ansbach → fest_kufstein → ... | 13 |
| `hinterland_wunder_05` | `city` | 9 | ruetli → fest_herzog → fest_heidel → porta_nigra → mainz_dom → fest_branden → elb_gebirge → roland → ... | 10 |
| `hinterland_wunder_06` | `city` | 9 | fest_wolfen → essen → fest_floren → ulm_theater → fest_zollern → fest_salz → karlsaue → nurn_rathaus → ... | 12 |
| `hinterland_wunder_07` | `city` | 9 | hradschin → calvin → vendsyssel → fest_windau → frank_romer → elbing → thorn → westpreusen → ... | 8 |
| `hinterland_wunder_08` | `city` | 9 | schamaiten → usedom → warthegau → wohlau → liegnitz → cottbus → niederlausitz → oberlausitz → ... | 5 |
| `hinterland_wunder_09` | `city` | 9 | basel → bisanz → tull → verdenmaas → metz → bistumetz → sundgau → vorderoster → ... | 2 |
| `hinterland_wunder_10` | `city` | 9 | landau → bistumspey → worms → schwablande → nassausaar → bohmerwald → riesengebirg → wied → ... | 4 |
| `hinterland_wunder_11` | `city` | 9 | leipzig → pfalzrhein → schaumburg → grubenhagen → veltlin → freising → butjading → diepholz → ... | 7 |
| `hinterland_wunder_12` | `city` | 9 | erfurt → minden → sponheim → fulda → welsche → meissen → goslar → speyer → ... | 5 |
| `hinterland_wunder_13` | `city` | 9 | mompelgard → bistumaugs → wetzlar → juterbog → karnten → steiermark → mahren → verdenaller → ... | 3 |
| `hinterland_wunder_14` | `city` | 9 | eichsfeld → muhlhausen → bayreuth_bau → bamberg → rothenburg → hall → reuss → wurzburg → ... | 1 |
| `hinterland_wunder_15` | `city` | 9 | vogtland → sudeten → luxemburg → limburg → luttich → kleve → groningen → friesland → ... | 6 |
| `hinterland_wunder_16` | `city` | 9 | oldenburg → lippe → ravensberg → osnabruck → paderborn → munster → overjissel → drenthe → ... | 3 |
| `hinterland_wunder_17` | `city` | 9 | nassau → berg → mark → westfalen → waldeck → flandern → waadt → augsburg → ... | 6 |
| `hinterland_wunder_18` | `city` | 9 | memmingen → ravensberg → uberlingen → burgau → oberoster → biberach → passau → regensburg → ... | 3 |
| `hinterland_wunder_19` | `city` | 9 | herzsachsen → schweinfurt → kursachsen → hildesheim → altmark → magdeburg → calenberg → eichstatt → ... | 8 |
| `hinterland_wunder_20` | `city` | 9 | bistumainz → artesien → seeland → luneburg → bregenz → osel → laseoe → sylt → ... | 7 |
| `hinterland_wunder_zt01` | `city` | 9 | erlau → lemberg → wien → prag → berditschew → kamenez → k_nopel → valetta → ... | 14 |
| `hinterland_wunder_zt02` | `city` | 9 | polei → udine → oppeln → klagenfurt → lienz → schabatz → kruja → pilsen → ... | 8 |
| `hinterland_wunder_zt03` | `city` | 9 | belgrad → salerno → prischtina → groswardein → halitsch → frauenbach → mediasch → schassburg → ... | 15 |
| `hinterland_wunder_zt04` | `city` | 9 | hermannstadt → klausenburg → akkerman → constantiana → adrianopel → thessalonike → ancyra → laodicea → ... | 8 |
| `hinterland_wunder_zt05` | `city` | 9 | antiphellos → erythrai → polygyros → nicaea → tschigirin → rom → wihatsch → vereja → ... | 9 |
| `hinterland_wunder_zt06` | `city` | 9 | rhodos → salzburg → lienz → styr → kleinpolen → otschakow → ragusa → zadar → ... | 10 |
| `hinterland_wunder_zt07` | `city` | 4 | kotor → raabkreuz → korfu → paulaner | 3 |
| `hinterland_wunder_neu1` | `city` | 9 | spanstras → schwed → poln → franzos → verheer → libau → stuttgart → gesandt → ... | 38 |
| `core_castle_building` | `city` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 0 |
| `guild_knights_of_santiago_chapter_house` | `city` | 3 | knights_of_santiago_minor_ch → knights_of_santiago_major_ch → knights_of_santiago_hq | 0 |
| `guild_teutonic_knights_chapter_house` | `city` | 3 | teutonic_knights_minor_ch → teutonic_knights_major_ch → teutonic_knights_hq | 0 |
| `guild_st_johns_chapter_house` | `city` | 3 | st_johns_minor_ch → st_johns_major_ch → st_johns_hq | 0 |
| `guild_templars_chapter_house` | `city` | 3 | templars_minor_ch → templars_major_ch → templars_hq | 0 |
| `castle_barracks` | `city` | 5 | mustering_hall → garrison_quarters → drill_square → barracks → armoury | 0 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 0 |
| `castle_siege` | `city` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 0 |
| `castle_tower` | `city` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `hinterland_mines` | `city` | 2 | mines → mines+1 | 0 |
| `hinterland_castle_mines` | `city` | 2 | c_mines → c_mines+1 | 0 |
| `temple_catholic_castle` | `city` | 2 | small_chapel → chapel | 0 |
| `temple_orthodox_castle` | `city` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim_castle` | `city` | 2 | c_small_masjid → c_masjid | 0 |
| `tourney` | `city` | 2 | jousting_lists → tourney_fields | 0 |
| `convert_to_castle` | `city` | 3 | village_to_wooden_castle → small_town_to_stone_keep → large_town_to_castle | 0 |
| `convert_to_city` | `city` | 5 | wooden_castle_to_village → stone_keep_to_small_town → castle_to_large_town → large_castle_to_city → fortress_to_city | 0 |

---

## 4. 兵種樹 (Unit Tree)

來源：`1648_2/data/export_descr_unit.txt`（共 **479** 支兵種）

- 兵種分類統計: `infantry/missile` (116), `cavalry/heavy` (65), `infantry/spearmen` (64), `infantry/heavy` (59), `cavalry/missile` (51), `siege/missile` (38), `infantry/light` (32), `ship/light` (23), `cavalry/light` (14), `infantry/skirmish` (8), `siege/light` (5), `cavalry/skirmish` (3), `handler/heavy` (1)

### 各勢力兵種表

<details><summary><code>all</code>（75 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Lothringer` | `infantry/heavy` | 80/1 | 18/6/4/8/0 | 6 | 650/250 |
| `Tercio` | `infantry/spearmen` | 80/1 | 12/1/8/7/0 | 14 | 650/250 |
| `Maerkische` | `infantry/spearmen` | 80/1 | 20/3/7/6/0 | 15 | 800/325 |
| `Danziger_Wehr` | `infantry/heavy` | 90/1 | 19/2/3/6/0 | 11 | 550/200 |
| `Badner` | `infantry/heavy` | 90/1 | 18/3/2/5/0 | 8 | 550/200 |
| `Ulmer Lanzen` | `infantry/spearmen` | 80/1 | 20/3/7/6/0 | 15 | 750/300 |
| `Ottajasko` | `infantry/heavy` | 80/1 | 20/4/4/8/0 | 5 | 650/250 |
| `Freies Volk` | `infantry/heavy` | 100/1 | 7/5/0/3/0 | 5 | 400/125 |
| `Landsknechte` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Breuner P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Fuerstenberg P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Weimar P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Verdugo P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Wolkenstein P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Grana P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Comargo P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Lippe P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Vohenstein P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Soeldner Reg Ostpreussen P` | `infantry/spearmen` | 80/1 | 3/2/5/4/0 | 15 | 500/175 |
| `Bischofsgarde` | `infantry/heavy` | 50/1 | 22/6/7/10/0 | 11 | 850/350 |
| `Rabenbrueder` | `infantry/heavy` | 50/1 | 26/4/10/14/0 | 22 | 1000/425 |
| `Bidenhaender` | `infantry/heavy` | 50/1 | 14/6/7/10/0 | 11 | 650/225 |
| `Ruganer` | `infantry/heavy` | 60/1 | 20/4/2/11/6 | 15 | 600/200 |
| `Hausmacht` | `infantry/heavy` | 50/1 | 24/5/10/7/0 | 11 | 800/300 |
| `Gotlaender` | `infantry/heavy` | 50/1 | 24/7/2/11/0 | 11 | 700/275 |
| `Geusen` | `infantry/heavy` | 60/1 | 20/3/1/8/6 | 11 | 600/225 |
| `Dithmarscher` | `infantry/heavy` | 80/1 | 14/3/0/6/5 | 5 | 550/200 |
| `Schlesier` | `infantry/heavy` | 60/1 | 17/5/3/6/0 | 11 | 600/225 |
| `Niedersachsen` | `infantry/heavy` | 70/1 | 24/2/4/9/0 | 5 | 700/275 |
| `Unsterbliche` | `infantry/heavy` | 50/1 | 26/6/10/10/0 | 21 | 950/400 |
| `Reislaeufer` | `infantry/heavy` | 80/1 | 10/4/5/9/0 | 11 | 575/215 |
| `Luzerner Hammer` | `infantry/heavy` | 50/1 | 18/5/4/9/0 | 11 | 650/350 |
| `Slawonen` | `infantry/heavy` | 60/1 | 18/4/0/5/0 | 15 | 550/225 |
| `Leibwache` | `infantry/heavy` | 60/1 | 20/6/2/4/0 | 15 | 600/325 |
| `Matrosen` | `infantry/heavy` | 80/1 | 20/6/2/4/0 | 9 | 600/250 |
| `Meistersinger` | `infantry/heavy` | 50/1 | 10/6/0/15/0 | 9 | 600/250 |
| `Smolensker` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 550/225 |
| `Tiroler` | `infantry/missile` | 60/1 | 20/1/3/4/0 | 10 | 600/250 |
| `Schiffsinfanterie` | `infantry/missile` | 60/1 | 20/1/3/4/0 | 10 | 650/275 |
| `Dragoner abg` | `infantry/light` | 50/1 | 18/1/5/6/0 | 11 | 750/375 |
| `Soeldner musketiere` | `infantry/light` | 50/1 | 13/1/4/4/1 | 8 | 700/350 |
| `Soeldner Reg Breuner M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Weimar M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Wolkenstein M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Verdugo M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Fuerstenberg M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Grana M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Comargo M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Lippe M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Vohenstein M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Soeldner Reg Ostpreussen M` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 700/250 |
| `Grenzer` | `infantry/missile` | 60/1 | 16/1/3/4/0 | 8 | 600/250 |
| `Wilderer` | `infantry/missile` | 60/1 | 15/1/3/4/0 | 7 | 500/200 |
| `Kosacken Musketiere` | `infantry/light` | 60/1 | 15/3/4/9/1 | 11 | 800/400 |
| `Pommersche` | `infantry/missile` | 60/1 | 15/1/6/3/1 | 10 | 600/250 |
| `Jaeger` | `infantry/skirmish` | 60/2 | 13/3/0/9/0 | 11 | 600/225 |
| `Aventurier_neu` | `infantry/missile` | 60/1 | 14/3/6/8/0 | 9 | 650/250 |
| `Imker` | `infantry/skirmish` | 20/1 | 34/1/1/2/5 | 3 | 700/300 |
| `Alchemisten` | `infantry/missile` | 20/1 | 88/3/3/4/5 | 9 | 1250/575 |
| `Junker` | `cavalry/heavy` | 32/2 | 24/7/8/12/0 | 11 | 1350/815 |
| `Greifenreiter` | `cavalry/heavy` | 32/1 | 18/5/0/7/0 | 7 | 980/630 |
| `Hussaria` | `cavalry/heavy` | 40/3 | 26/8/6/12/0 | 11 | 1425/850 |
| `Pappenheimer` | `cavalry/missile` | 40/1 | 20/4/6/5/0 | 9 | 1175/730 |
| `Italiener` | `cavalry/missile` | 40/1 | 10/3/1/6/0 | 0 | 700/500 |
| `Kroaten` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 800/540 |
| `Livlaender` | `cavalry/missile` | 40/1 | 20/4/8/8/0 | 9 | 1000/640 |
| `Hussiten` | `cavalry/missile` | 24/1 | 14/1/18/36/0 | 13 | 1550/925 |
| `Hussiten_Supply` | `cavalry/light` | 4/1 | 0/0/2/36/0 | 13 | 930/50 |
| `Galiot` | `ship/light` | 50/1 | 28/0/0/28/0 | 5 | 1900/350 |
| `Fleute` | `ship/light` | 60/1 | 32/0/0/32/0 | 5 | 2100/380 |
| `Pinasse` | `ship/light` | 75/1 | 38/0/0/38/0 | 5 | 2600/400 |
| `Kaffenkahn` | `ship/light` | 20/1 | 12/0/0/10/0 | 8 | 670/200 |
| `Laedine` | `ship/light` | 10/1 | 12/0/0/10/0 | 8 | 670/200 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |
| `grande carrack` | `ship/light` | 60/1 | 35/0/0/35/0 | 5 | 1900/350 |

</details>

<details><summary><code>aztecs</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Aztec Peasants` | `infantry/light` | 60/1 | 7/1/0/1/3 | 3 | 180/90 |

</details>

<details><summary><code>bayreuth</code>（31 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |

</details>

<details><summary><code>byzantium</code>（49 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `Kataphractoi` | `cavalry/heavy` | 32/1 | 10/6/8/5/3 | 9 | 790/250 |
| `Byzantine Lancers` | `cavalry/heavy` | 32/1 | 8/5/5/4/4 | 5 | 500/210 |
| `Latinkon` | `cavalry/heavy` | 32/1 | 10/8/7/4/4 | 9 | 730/250 |
| `Greek Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/7/6/4 | 11 | 820/250 |
| `Greek Militia Cavalry` | `cavalry/light` | 32/1 | 7/3/4/3/3 | 3 | 320/150 |
| `Byzantine Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/5/3 | 3 | 530/175 |
| `Skythikon` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/175 |
| `Vardariotai` | `cavalry/missile` | 32/1 | 9/3/5/9/3 | 11 | 800/250 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/180 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `S Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/3/0 | 3 | 250/100 |
| `Trebizond Archers` | `infantry/missile` | 48/1 | 9/2/0/4/3 | 5 | 460/150 |
| `Byzantine Guard Archers` | `infantry/missile` | 48/1 | 9/3/5/8/3 | 9 | 710/175 |
| `Southern Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `SE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/100 |
| `Byzantine Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/155 |
| `SE Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Byzantine Infantry` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 5 | 400/125 |

</details>

<details><summary><code>denmark</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 8 | 670/200 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 8 | 500/150 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 11/4/5/7/4 | 9 | 690/210 |
| `Armored Clergy` | `cavalry/heavy` | 32/1 | 10/4/8/7/4 | 9 | 750/250 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Scouts` | `cavalry/light` | 32/1 | 7/3/4/3/4 | 3 | 410/150 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Norse Archers` | `infantry/missile` | 48/1 | 7/2/4/6/6 | 5 | 480/125 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Viking Raiders` | `infantry/light` | 60/1 | 9/2/0/3/6 | 5 | 480/155 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Swordstaff Militia` | `infantry/heavy` | 48/1 | 7/3/7/3/0 | 5 | 550/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |

</details>

<details><summary><code>eastern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `EE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |

</details>

<details><summary><code>egypt</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 8/2/0/5/3 | 5 | 540/150 |
| `Bedouin Camel Riders` | `cavalry/missile` | 32/1 | 8/2/0/7/3 | 5 | 630/300 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 510/175 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/8/5/0 | 9 | 750/300 |
| `ME Bodyguard` | `cavalry/heavy` | 16/2 | 14/5/7/7/4 | 11 | 900/250 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/9/6/4 | 11 | 1070/250 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/5/7/0 | 11 | 380/50 |
| `Desert Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/100 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 7/1/0/1/3 | 3 | 470/125 |
| `ME Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Sudanese Gunners` | `infantry/missile` | 48/1 | 16/3/0/7/0 | 9 | 570/150 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 90/90 |
| `Kurdish Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/5/6 | 3 | 400/125 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 48/1 | 7/3/4/3/6 | 5 | 430/150 |
| `Saracen Militia` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/155 |
| `ME Halberd Militia` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Hashishim` | `infantry/heavy` | 24/2 | 16/3/6/9/6 | 11 | 840/250 |
| `Tabardariyya` | `infantry/heavy` | 48/1 | 20/6/6/5/0 | 11 | 490/175 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `ME Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |

</details>

<details><summary><code>england</code>（89 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `Blaue Brigade P` | `infantry/spearmen` | 80/1 | 10/2/7/4/0 | 15 | 600/225 |
| `Rote Brigade P` | `infantry/spearmen` | 80/1 | 10/2/7/4/0 | 15 | 600/225 |
| `Gelbe Brigade P` | `infantry/spearmen` | 80/1 | 10/2/7/4/0 | 15 | 600/225 |
| `Gaidheal` | `infantry/spearmen` | 80/1 | 4/2/3/4/0 | 7 | 450/150 |
| `redshanks` | `infantry/heavy` | 50/1 | 14/6/1/5/0 | 11 | 525/180 |
| `Wardogs` | `handler/heavy` | 10/1 | 8/3/2/4/6 | 13 | 500/200 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Leibgarde Schwe` | `infantry/missile` | 60/1 | 15/1/3/4/0 | 15 | 650/257 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Blaue Brigade M` | `infantry/missile` | 60/1 | 15/1/4/3/1 | 10 | 600/250 |
| `Rote Brigade M` | `infantry/missile` | 60/1 | 15/1/4/3/1 | 10 | 600/250 |
| `Gelbe Brigade M` | `infantry/missile` | 60/1 | 15/1/4/3/1 | 10 | 600/250 |
| `Norbotten` | `infantry/missile` | 60/1 | 11/1/3/4/1 | 10 | 525/210 |
| `Muintir` | `infantry/light` | 60/1 | 13/4/3/8/0 | 10 | 550/225 |
| `Highmusketen` | `infantry/missile` | 60/1 | 12/1/4/3/1 | 10 | 600/250 |
| `Bauernschuetze` | `infantry/missile` | 60/1 | 8/1/4/3/0 | 10 | 500/200 |
| `Hamiltons` | `infantry/missile` | 60/1 | 12/1/4/3/0 | 10 | 550/225 |
| `Highlander` | `infantry/skirmish` | 60/1 | 6/1/1/4/3 | 8 | 450/125 |
| `Lappen` | `infantry/skirmish` | 60/1 | 6/1/1/1/3 | 6 | 400/125 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kuerassiere Smaland` | `cavalry/missile` | 40/1 | 15/3/5/6/0 | 9 | 1025/650 |
| `Lederkanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 900/400 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `English Knights` | `cavalry/heavy` | 32/1 | 10/8/8/4/4 | 9 | 860/250 |
| `Demi Lancers` | `cavalry/heavy` | 32/1 | 13/8/7/5/0 | 11 | 700/250 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Hobilars` | `cavalry/light` | 32/1 | 7/3/4/3/0 | 3 | 280/150 |
| `Albanian Cavalry` | `cavalry/light` | 32/1 | 11/5/4/6/0 | 9 | 610/210 |
| `Mounted Longbowmen` | `cavalry/missile` | 32/1 | 8/2/5/5/0 | 5 | 770/210 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Longbowmen` | `infantry/missile` | 48/1 | 6/1/0/1/3 | 3 | 560/150 |
| `Yeoman Archers` | `infantry/missile` | 48/1 | 8/2/0/2/3 | 5 | 650/150 |
| `Sherwood Archers` | `infantry/missile` | 24/2 | 13/3/0/9/0 | 11 | 510/250 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Dismounted Longbowmen` | `infantry/missile` | 48/1 | 8/2/5/6/3 | 5 | 710/150 |
| `Balkan Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/120 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/150 |
| `Billmen` | `infantry/heavy` | 48/1 | 15/5/0/3/0 | 5 | 230/125 |
| `Heavy Billmen` | `infantry/heavy` | 48/1 | 15/5/7/3/0 | 5 | 300/150 |
| `Bill Militia` | `infantry/heavy` | 48/1 | 13/4/0/1/0 | 3 | 170/100 |
| `Heavy Bill Militia` | `infantry/heavy` | 48/1 | 15/5/7/3/0 | 5 | 300/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 2520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |

</details>

<details><summary><code>france</code>（76 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `Kamisarden P` | `infantry/spearmen` | 80/1 | 4/2/7/5/0 | 10 | 575/210 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Kamisarden M` | `infantry/missile` | 60/1 | 15/1/8/3/1 | 10 | 650/275 |
| `Armagnaken` | `infantry/missile` | 60/1 | 12/1/4/3/0 | 5 | 550/225 |
| `Euskaldunak` | `infantry/missile` | 60/1 | 10/1/4/3/0 | 10 | 500/200 |
| `Breizh` | `infantry/missile` | 60/1 | 10/1/4/3/0 | 10 | 500/200 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Normaunde` | `cavalry/missile` | 40/1 | 12/3/3/5/0 | 9 | 850/565 |
| `Garde Musket` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 825/560 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Noble Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 930/320 |
| `Lancers` | `cavalry/heavy` | 32/1 | 13/8/11/5/0 | 11 | 930/320 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 10/8/11/4/0 | 9 | 770/320 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 470/175 |
| `French Mounted Archers` | `cavalry/missile` | 32/1 | 7/3/6/8/0 | 9 | 1030/210 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Aventurier` | `infantry/missile` | 48/1 | 14/3/7/8/0 | 9 | 690/175 |
| `Scots Guard` | `infantry/missile` | 48/1 | 9/3/8/9/0 | 11 | 800/175 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Dismounted French Archers` | `infantry/missile` | 48/1 | 8/3/6/8/0 | 9 | 750/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Pikemen` | `infantry/spearmen` | 60/1 | 9/3/0/3/0 | 5 | 240/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Voulgier` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Partisan Militia` | `infantry/heavy` | 48/1 | 5/2/5/1/0 | 3 | 390/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |

</details>

<details><summary><code>greek</code>（5 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 600/150 |
| `fire ship` | `ship/light` | 30/1 | 16/0/0/10/0 | 8 | 700/200 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `GR Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `GR Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |

</details>

<details><summary><code>hre</code>（70 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `Tercio Cadiz` | `infantry/spearmen` | 90/1 | 12/1/8/7/0 | 18 | 650/250 |
| `Escuderos` | `infantry/heavy` | 60/1 | 17/3/7/5/4 | 9 | 650/350 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Mosqueteros` | `infantry/missile` | 60/1 | 12/1/5/3/1 | 10 | 550/225 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Hildagos` | `cavalry/missile` | 40/1 | 8/2/3/8/0 | 11 | 860/570 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Gothic Knights` | `cavalry/heavy` | 32/1 | 13/8/10/5/0 | 11 | 1000/320 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Teutonic Knights` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 950/250 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 470/175 |
| `Reiters` | `cavalry/missile` | 32/1 | 20/3/7/6/0 | 9 | 920/250 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 60/1 | 11/4/0/4/0 | 9 | 350/225 |
| `Zweihander` | `infantry/heavy` | 48/1 | 14/6/7/4/0 | 9 | 680/150 |
| `Forlorn Hope` | `infantry/heavy` | 24/1 | 17/6/7/5/0 | 11 | 620/250 |
| `Halberd Militia` | `infantry/heavy` | 48/1 | 5/2/0/1/0 | 3 | 300/150 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `NE Serpentine` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 700/150 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |

</details>

<details><summary><code>hungary</code>（60 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 880/250 |
| `Royal Banderium` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 790/320 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Hussars` | `cavalry/light` | 32/1 | 13/6/5/6/4 | 11 | 750/210 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/3/0 | 3 | 400/175 |
| `Hungarian Nobles` | `cavalry/missile` | 32/1 | 8/3/5/8/3 | 9 | 750/210 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Bosnian Archers` | `infantry/missile` | 48/1 | 5/1/0/3/6 | 3 | 300/125 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Slav Levies` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 210/100 |
| `Croat Axemen` | `infantry/light` | 48/1 | 15/5/4/3/0 | 5 | 260/125 |
| `Transilvanian Peasants` | `infantry/light` | 48/1 | 5/2/0/1/0 | 3 | 270/100 |
| `EE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/3 | 3 | 160/100 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Pavise Spearmen` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/155 |
| `Halberd Militia` | `infantry/heavy` | 48/1 | 5/2/0/1/0 | 3 | 300/150 |
| `Dismounted E Chivalric Knights` | `infantry/heavy` | 48/1 | 13/3/8/8/3 | 9 | 590/225 |
| `EE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |

</details>

<details><summary><code>malta</code>（21 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |

</details>

<details><summary><code>middle_eastern</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |

</details>

<details><summary><code>milan</code>（68 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 10/8/9/4/0 | 9 | 730/320 |
| `Famiglia Ducale` | `cavalry/heavy` | 32/1 | 13/8/9/5/0 | 11 | 880/320 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 470/175 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Genoese Crossbowmen` | `infantry/missile` | 48/1 | 14/2/6/4/6 | 5 | 600/125 |
| `Genoese Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/6/3/6 | 3 | 570/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Musketeers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 940/150 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Militia` | `infantry/light` | 60/1 | 7/3/0/3/6 | 5 | 370/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 11/2/8/7/6 | 5 | 460/225 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 11/2/9/7/6 | 5 | 490/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Carroccio Standard M` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |

</details>

<details><summary><code>mongols</code>（52 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/8/5/0 | 9 | 750/300 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/5/7/0 | 11 | 380/50 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 90/90 |
| `ME Town Militia` | `infantry/spearmen` | 48/1 | 5/2/0/1/6 | 3 | 250/100 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `ME Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Mongol Horse Archers` | `cavalry/missile` | 32/1 | 8/3/0/6/0 | 9 | 590/0 |
| `Mongol Light Lancers` | `cavalry/light` | 32/1 | 10/6/4/5/3 | 9 | 590/0 |
| `Mongol Heavy Archers` | `cavalry/missile` | 32/1 | 8/3/5/7/3 | 9 | 900/0 |
| `Mongol Heavy Lancers` | `cavalry/heavy` | 32/1 | 13/6/5/6/3 | 11 | 850/0 |
| `Khan's Guard` | `cavalry/heavy` | 32/1 | 13/6/8/6/3 | 11 | 950/250 |
| `Mongol Foot Archers` | `infantry/missile` | 48/1 | 7/1/0/1/0 | 3 | 300/0 |
| `Mongol Infantry` | `infantry/missile` | 48/1 | 9/2/4/6/6 | 5 | 580/0 |
| `Mongol Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/8/6/3 | 11 | 860/0 |
| `Dismounted Archers` | `infantry/missile` | 48/1 | 9/3/0/6/0 | 9 | 470/100 |
| `Dismounted Light Lancers` | `infantry/spearmen` | 48/1 | 9/4/4/4/3 | 9 | 420/100 |
| `Dismounted Heavy Archers` | `infantry/missile` | 48/1 | 9/3/5/4/3 | 9 | 710/150 |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | 48/1 | 12/4/5/5/3 | 11 | 560/150 |
| `AS Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |

</details>

<details><summary><code>moors</code>（63 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 8/2/0/5/3 | 5 | 540/150 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 510/175 |
| `Christian Guard` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 970/250 |
| `Granadine CB Cav` | `cavalry/missile` | 32/1 | 7/2/5/4/0 | 5 | 580/175 |
| `Camel Gunners` | `cavalry/missile` | 32/1 | 16/3/0/6/0 | 9 | 1180/300 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 11/5/0/6/4 | 9 | 600/300 |
| `ME Bodyguard` | `cavalry/heavy` | 16/2 | 14/5/7/7/4 | 11 | 900/250 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/9/6/4 | 11 | 1070/250 |
| `Desert Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/100 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 850/150 |
| `Sudanese Gunners` | `infantry/missile` | 48/1 | 16/3/0/7/0 | 9 | 570/150 |
| `Sudanese Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/6 | 3 | 350/100 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 48/1 | 12/1/0/4/0 | 3 | 400/100 |
| `ME Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/100 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 90/90 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `ME Town Militia` | `infantry/spearmen` | 48/1 | 5/2/0/1/6 | 3 | 250/100 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Berber Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `Lamtuna Spearmen` | `infantry/spearmen` | 60/1 | 9/4/0/4/6 | 9 | 580/185 |
| `Dismounted Arab Cavalry` | `infantry/spearmen` | 48/1 | 7/3/4/3/6 | 5 | 430/150 |
| `Dismounted Tuareg` | `infantry/spearmen` | 48/1 | 9/4/0/4/6 | 9 | 510/150 |
| `Hashishim` | `infantry/heavy` | 24/2 | 16/3/6/9/6 | 11 | 840/250 |
| `Urban Militia` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 5 | 400/125 |
| `Dismounted Christian Guard` | `infantry/heavy` | 48/1 | 16/3/7/9/6 | 11 | 690/175 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `ME Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |

</details>

<details><summary><code>normans</code>（42 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |

</details>

<details><summary><code>northern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 5 | 800/275 |

</details>

<details><summary><code>osmanen</code>（31 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Bosnier` | `infantry/missile` | 60/1 | 7/1/3/3/1 | 7 | 350/150 |
| `Tufekci` | `infantry/missile` | 60/1 | 7/1/4/3/1 | 8 | 350/150 |
| `Janirekrut` | `infantry/missile` | 60/1 | 6/1/4/3/0 | 18 | 350/150 |
| `Marinjan` | `infantry/missile` | 60/1 | 7/1/4/3/0 | 8 | 350/150 |
| `Janitschar` | `infantry/missile` | 60/1 | 12/1/4/8/0 | 22 | 550/225 |
| `Bektaschi` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 10 | 550/200 |
| `Peyk` | `infantry/heavy` | 48/1 | 8/3/7/3/0 | 15 | 450/150 |
| `Jaffatun` | `infantry/missile` | 16/1 | 18/3/5/7/0 | 11 | 650/275 |
| `Mamesipahi` | `cavalry/heavy` | 40/1 | 11/5/5/6/4 | 9 | 870/360 |
| `Kapikulu` | `cavalry/heavy` | 40/1 | 11/4/5/7/4 | 9 | 870/360 |
| `Tataren` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 9 | 870/360 |
| `Osmansipahi` | `cavalry/missile` | 40/3 | 26/6/5/7/6 | 19 | 1280/565 |
| `Deli` | `cavalry/missile` | 40/1 | 12/3/1/10/0 | 9 | 950/425 |
| `Arabhilf` | `cavalry/heavy` | 40/1 | 11/5/0/7/4 | 9 | 900/400 |
| `Kazaks` | `cavalry/missile` | 40/1 | 6/1/0/3/0 | 7 | 775/340 |
| `Alan Light Cavalry` | `cavalry/light` | 40/1 | 11/5/0/8/3 | 9 | 920/410 |
| `Akinci` | `cavalry/missile` | 40/1 | 3/1/0/3/0 | 7 | 730/310 |
| `Kanone Osman` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Leichte Kanone Osman` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Moerser Osman` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1600/700 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Slav Levies` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 210/100 |
| `Transilvanian Peasants` | `infantry/light` | 48/1 | 5/2/0/1/0 | 3 | 270/100 |
| `Sipahi Lancers` | `cavalry/heavy` | 32/1 | 11/5/5/6/4 | 9 | 750/210 |
| `ME Bodyguard` | `cavalry/heavy` | 16/2 | 14/5/7/7/4 | 11 | 900/250 |
| `Turkopoles` | `cavalry/missile` | 32/1 | 6/1/4/3/3 | 3 | 530/210 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/5/7/0 | 11 | 380/50 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 90/90 |
| `Janissary Heavy Inf` | `infantry/heavy` | 48/1 | 12/4/8/8/0 | 11 | 650/250 |
| `Saracen Militia` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/155 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 48/1 | 9/4/5/4/6 | 9 | 630/175 |

</details>

<details><summary><code>papal_states</code>（67 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `Tercio Cadiz` | `infantry/spearmen` | 90/1 | 12/1/8/7/0 | 18 | 650/250 |
| `Escuderos` | `infantry/heavy` | 60/1 | 17/3/7/5/4 | 9 | 650/350 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Mosqueteros` | `infantry/missile` | 60/1 | 12/1/5/3/1 | 10 | 550/225 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Hildagos` | `cavalry/missile` | 40/1 | 8/2/3/8/0 | 11 | 860/570 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 10/8/9/4/0 | 9 | 730/320 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 470/175 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Militia` | `infantry/light` | 60/1 | 7/3/0/3/6 | 5 | 370/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Papal Guard` | `infantry/spearmen` | 60/1 | 12/4/5/5/6 | 11 | 740/215 |
| `Halberd Militia` | `infantry/heavy` | 48/1 | 5/2/0/1/0 | 3 | 300/150 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 11/2/8/7/6 | 5 | 460/225 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 11/2/9/7/6 | 5 | 490/225 |
| `Swiss Guard` | `infantry/heavy` | 48/1 | 12/4/7/5/0 | 11 | 890/175 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 2520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `Great Cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |

</details>

<details><summary><code>poland</code>（69 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `Czernihow` | `infantry/spearmen` | 80/1 | 3/1/3/5/0 | 12 | 400/125 |
| `Lettgallen` | `infantry/heavy` | 60/1 | 12/4/5/7/0 | 5 | 600/200 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Minsker` | `infantry/missile` | 60/1 | 13/1/4/3/1 | 8 | 550/225 |
| `Lemberg` | `infantry/missile` | 60/1 | 12/1/5/3/1 | 8 | 500/225 |
| `Galizien` | `infantry/missile` | 60/1 | 11/1/4/4/1 | 8 | 550/225 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Dnjepr` | `cavalry/missile` | 40/1 | 7/4/0/6/0 | 11 | 925/600 |
| `Kijowskie` | `cavalry/missile` | 40/1 | 7/3/0/6/0 | 4 | 825/560 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 5 | 800/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `Polish Nobles` | `cavalry/missile` | 32/1 | 10/3/5/8/4 | 9 | 800/210 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 840/250 |
| `Polish Guard` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 840/320 |
| `Polish Retainers` | `cavalry/heavy` | 32/1 | 10/8/6/4/4 | 9 | 650/175 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Hussars` | `cavalry/light` | 32/1 | 13/6/5/6/4 | 11 | 750/210 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 6/2/0/7/4 | 5 | 500/175 |
| `Polish Shooters` | `cavalry/missile` | 32/1 | 5/1/4/4/4 | 3 | 510/175 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/4/3/0 | 3 | 300/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Lithuanian Archers` | `infantry/missile` | 48/1 | 5/1/0/3/6 | 3 | 430/125 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Dismounted Lithuanian Cavalry` | `infantry/missile` | 48/1 | 7/2/0/6/6 | 5 | 420/150 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Woodsmen` | `infantry/light` | 48/1 | 13/4/0/1/0 | 3 | 170/70 |
| `EE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/3 | 3 | 160/100 |
| `Slav Mercenaries` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/150 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `EE Spearmen` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 500/125 |
| `Halberd Militia` | `infantry/heavy` | 48/1 | 5/2/0/1/0 | 3 | 300/150 |
| `Dismounted Polish Knights` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/225 |
| `Dismounted Polish Nobles` | `infantry/spearmen` | 48/1 | 7/3/5/3/6 | 5 | 410/150 |
| `EE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |

</details>

<details><summary><code>portugal</code>（64 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 5 | 850/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `SE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Knights of Santiago` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/2/4/7/4 | 5 | 520/175 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Musketeers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 940/150 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Portuguese Arquebusiers` | `infantry/missile` | 48/1 | 20/3/5/8/0 | 9 | 760/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Lusitanian Javelinmen` | `infantry/missile` | 48/1 | 8/2/0/4/3 | 5 | 330/100 |
| `Almughavars` | `infantry/missile` | 48/1 | 13/3/0/5/3 | 11 | 640/150 |
| `Swordsmen Militia` | `infantry/light` | 48/1 | 11/2/5/7/6 | 5 | 400/100 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Aventuros` | `infantry/spearmen` | 60/1 | 14/4/5/5/0 | 11 | 610/185 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |

</details>

<details><summary><code>repven</code>（27 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |

</details>

<details><summary><code>russia</code>（58 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `gun holk` | `ship/light` | 30/1 | 16/0/0/16/0 | 5 | 800/275 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 5 | 570/150 |
| `Druzhina` | `cavalry/heavy` | 32/1 | 11/5/5/6/4 | 9 | 690/210 |
| `Tsars Guard` | `cavalry/heavy` | 32/1 | 14/5/8/7/4 | 11 | 840/320 |
| `EE Cavalry Militia` | `cavalry/heavy` | 32/1 | 7/3/4/3/4 | 3 | 350/150 |
| `EE Bodyguard` | `cavalry/heavy` | 16/2 | 14/5/7/7/4 | 11 | 820/250 |
| `EE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/4 | 11 | 910/250 |
| `Boyar Sons` | `cavalry/missile` | 32/1 | 8/2/5/5/4 | 5 | 670/210 |
| `Dvor Cavalry` | `cavalry/missile` | 32/1 | 10/3/5/7/4 | 9 | 800/250 |
| `Cossack Cavalry` | `cavalry/missile` | 32/1 | 8/3/0/8/3 | 9 | 700/150 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Cossack Musketeers` | `infantry/missile` | 48/1 | 17/3/0/9/0 | 11 | 950/150 |
| `EE Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/4/3/0 | 3 | 300/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Woodsmen` | `infantry/light` | 48/1 | 13/4/0/1/0 | 3 | 170/70 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `EE Spearmen` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 500/125 |
| `Berdiche Axemen` | `infantry/heavy` | 48/1 | 17/6/5/4/0 | 9 | 380/150 |
| `Dismounted Druchima` | `infantry/heavy` | 48/1 | 11/3/5/4/6 | 9 | 690/150 |
| `Dismounted Boyar Sons` | `infantry/heavy` | 48/1 | 11/3/5/4/6 | 9 | 690/150 |
| `Dismounted Dvor` | `infantry/missile` | 48/1 | 11/3/5/4/6 | 9 | 770/225 |
| `EE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `EE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `EE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |

</details>

<details><summary><code>saxons</code>（34 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Peasant Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |

</details>

<details><summary><code>scotland</code>（59 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 10/0/0/12/0 | 8 | 670/200 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `NE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Border Horse` | `cavalry/light` | 32/1 | 9/4/4/5/0 | 5 | 390/150 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Highland Archers` | `infantry/missile` | 48/1 | 5/1/0/1/3 | 3 | 320/100 |
| `Noble Highland Archers` | `infantry/missile` | 48/1 | 7/3/5/4/3 | 9 | 600/175 |
| `Highland Rabble` | `infantry/light` | 60/1 | 2/1/0/1/0 | 3 | 120/90 |
| `Highlanders` | `infantry/light` | 60/1 | 11/3/0/1/3 | 5 | 400/125 |
| `Highland Pikemen` | `infantry/spearmen` | 60/1 | 9/3/0/3/0 | 5 | 210/125 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Scots Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Heavy Pike Militia` | `infantry/spearmen` | 60/1 | 9/3/8/3/0 | 5 | 410/185 |
| `Noble Pikemen` | `infantry/spearmen` | 60/1 | 11/4/8/4/0 | 9 | 570/215 |
| `Highland Nobles` | `infantry/heavy` | 48/1 | 14/6/5/4/0 | 9 | 490/175 |
| `Noble Swordsmen` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/175 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 2520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |

</details>

<details><summary><code>sicily</code>（65 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Norman Knights` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 8/7/9/3/3 | 5 | 520/400 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 470/175 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Sicilian Muslim Archers` | `infantry/missile` | 48/1 | 9/2/4/6/0 | 5 | 550/125 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Southern Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Sword and Buckler Men` | `infantry/light` | 48/1 | 13/3/5/8/6 | 9 | 540/150 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Militia` | `infantry/light` | 60/1 | 7/3/0/3/6 | 5 | 370/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Halberd Militia` | `infantry/heavy` | 48/1 | 5/2/0/1/0 | 3 | 300/150 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 11/2/8/7/6 | 5 | 460/225 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 11/2/9/7/6 | 5 | 490/225 |
| `Dismounted Norman Knights` | `infantry/heavy` | 48/1 | 13/3/7/8/6 | 9 | 570/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 2520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |

</details>

<details><summary><code>siebenbuergen</code>（38 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `Aufgebot Karlsburg` | `infantry/heavy` | 90/1 | 12/2/3/3/0 | 3 | 500/175 |
| `Aufgebot Klausenburg` | `infantry/spearmen` | 90/1 | 3/2/3/4/0 | 5 | 450/150 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Aufgebot Hermannstadt` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 500/200 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Aufgebot Kronstadt` | `infantry/skirmish` | 20/1 | 18/3/5/7/0 | 11 | 1000/450 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `Szekler` | `cavalry/heavy` | 40/1 | 14/4/0/7/0 | 9 | 850/565 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Ungarn` | `cavalry/missile` | 40/1 | 18/4/0/10/0 | 9 | 900/590 |
| `Wallachen` | `cavalry/missile` | 40/1 | 7/3/0/6/0 | 4 | 825/560 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |

</details>

<details><summary><code>slave</code>（209 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `Tercio Cadiz` | `infantry/spearmen` | 90/1 | 12/1/8/7/0 | 18 | 650/250 |
| `Aufgebot Karlsburg` | `infantry/heavy` | 90/1 | 12/2/3/3/0 | 3 | 500/175 |
| `Aufgebot Klausenburg` | `infantry/spearmen` | 90/1 | 3/2/3/4/0 | 5 | 450/150 |
| `Kamisarden P` | `infantry/spearmen` | 80/1 | 4/2/7/5/0 | 10 | 575/210 |
| `Blaue Brigade P` | `infantry/spearmen` | 80/1 | 10/2/7/4/0 | 15 | 600/225 |
| `Rote Brigade P` | `infantry/spearmen` | 80/1 | 10/2/7/4/0 | 15 | 600/225 |
| `Gelbe Brigade P` | `infantry/spearmen` | 80/1 | 10/2/7/4/0 | 15 | 600/225 |
| `Gaidheal` | `infantry/spearmen` | 80/1 | 4/2/3/4/0 | 7 | 450/150 |
| `Czernihow` | `infantry/spearmen` | 80/1 | 3/1/3/5/0 | 12 | 400/125 |
| `Lettgallen` | `infantry/heavy` | 60/1 | 12/4/5/7/0 | 5 | 600/200 |
| `redshanks` | `infantry/heavy` | 50/1 | 14/6/1/5/0 | 11 | 525/180 |
| `Escuderos` | `infantry/heavy` | 60/1 | 17/3/7/5/4 | 9 | 650/350 |
| `Wardogs` | `handler/heavy` | 10/1 | 8/3/2/4/6 | 13 | 500/200 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Leibgarde Schwe` | `infantry/missile` | 60/1 | 15/1/3/4/0 | 15 | 650/257 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Aufgebot Hermannstadt` | `infantry/missile` | 60/1 | 13/1/3/4/1 | 8 | 500/200 |
| `Mosqueteros` | `infantry/missile` | 60/1 | 12/1/5/3/1 | 10 | 550/225 |
| `Kamisarden M` | `infantry/missile` | 60/1 | 15/1/8/3/1 | 10 | 650/275 |
| `Blaue Brigade M` | `infantry/missile` | 60/1 | 15/1/4/3/1 | 10 | 600/250 |
| `Rote Brigade M` | `infantry/missile` | 60/1 | 15/1/4/3/1 | 10 | 600/250 |
| `Gelbe Brigade M` | `infantry/missile` | 60/1 | 15/1/4/3/1 | 10 | 600/250 |
| `Armagnaken` | `infantry/missile` | 60/1 | 12/1/4/3/0 | 5 | 550/225 |
| `Euskaldunak` | `infantry/missile` | 60/1 | 10/1/4/3/0 | 10 | 500/200 |
| `Breizh` | `infantry/missile` | 60/1 | 10/1/4/3/0 | 10 | 500/200 |
| `Minsker` | `infantry/missile` | 60/1 | 13/1/4/3/1 | 8 | 550/225 |
| `Lemberg` | `infantry/missile` | 60/1 | 12/1/5/3/1 | 8 | 500/225 |
| `Galizien` | `infantry/missile` | 60/1 | 11/1/4/4/1 | 8 | 550/225 |
| `Norbotten` | `infantry/missile` | 60/1 | 11/1/3/4/1 | 10 | 525/210 |
| `Muintir` | `infantry/light` | 60/1 | 13/4/3/8/0 | 10 | 550/225 |
| `Highmusketen` | `infantry/missile` | 60/1 | 12/1/4/3/1 | 10 | 600/250 |
| `Bauernschuetze` | `infantry/missile` | 60/1 | 8/1/4/3/0 | 10 | 500/200 |
| `Hamiltons` | `infantry/missile` | 60/1 | 12/1/4/3/0 | 10 | 550/225 |
| `Highlander` | `infantry/skirmish` | 60/1 | 6/1/1/4/3 | 8 | 450/125 |
| `Lappen` | `infantry/skirmish` | 60/1 | 6/1/1/1/3 | 6 | 400/125 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Aufgebot Kronstadt` | `infantry/skirmish` | 20/1 | 18/3/5/7/0 | 11 | 1000/450 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Ungarn` | `cavalry/missile` | 40/1 | 18/4/0/10/0 | 9 | 900/590 |
| `Hildagos` | `cavalry/missile` | 40/1 | 8/2/3/8/0 | 11 | 860/570 |
| `Normaunde` | `cavalry/missile` | 40/1 | 12/3/3/5/0 | 9 | 850/565 |
| `Dnjepr` | `cavalry/missile` | 40/1 | 7/4/0/6/0 | 11 | 925/600 |
| `Kuerassiere Smaland` | `cavalry/missile` | 40/1 | 15/3/5/6/0 | 9 | 1025/650 |
| `Wallachen` | `cavalry/missile` | 40/1 | 7/3/0/6/0 | 4 | 825/560 |
| `Kijowskie` | `cavalry/missile` | 40/1 | 7/3/0/6/0 | 4 | 825/560 |
| `Garde Musket` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 825/560 |
| `Lederkanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 900/400 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Bosnier` | `infantry/missile` | 60/1 | 7/1/3/3/1 | 7 | 350/150 |
| `Tufekci` | `infantry/missile` | 60/1 | 7/1/4/3/1 | 8 | 350/150 |
| `Janirekrut` | `infantry/missile` | 60/1 | 6/1/4/3/0 | 18 | 350/150 |
| `Marinjan` | `infantry/missile` | 60/1 | 7/1/4/3/0 | 8 | 350/150 |
| `Janitschar` | `infantry/missile` | 60/1 | 12/1/4/8/0 | 22 | 550/225 |
| `Bektaschi` | `infantry/heavy` | 48/1 | 11/2/5/7/6 | 10 | 550/200 |
| `Peyk` | `infantry/heavy` | 48/1 | 8/3/7/3/0 | 15 | 450/150 |
| `Jaffatun` | `infantry/missile` | 16/1 | 18/3/5/7/0 | 11 | 650/275 |
| `Mamesipahi` | `cavalry/heavy` | 40/1 | 11/5/5/6/4 | 9 | 870/360 |
| `Kapikulu` | `cavalry/heavy` | 40/1 | 11/4/5/7/4 | 9 | 870/360 |
| `Tataren` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 9 | 870/360 |
| `Osmansipahi` | `cavalry/missile` | 40/3 | 26/6/5/7/6 | 19 | 1280/565 |
| `Deli` | `cavalry/missile` | 40/1 | 12/3/1/10/0 | 9 | 950/425 |
| `Arabhilf` | `cavalry/heavy` | 40/1 | 11/5/0/7/4 | 9 | 900/400 |
| `Kazaks` | `cavalry/missile` | 40/1 | 6/1/0/3/0 | 7 | 775/340 |
| `Alan Light Cavalry` | `cavalry/light` | 40/1 | 11/5/0/8/3 | 9 | 920/410 |
| `Akinci` | `cavalry/missile` | 40/1 | 3/1/0/3/0 | 7 | 730/310 |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 8 | 570/150 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Norman Knights` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `English Knights` | `cavalry/heavy` | 32/1 | 10/8/8/4/4 | 9 | 860/250 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Byzantine Lancers` | `cavalry/heavy` | 32/1 | 8/5/5/4/4 | 5 | 500/210 |
| `E Chivalric Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 880/250 |
| `Polish Nobles` | `cavalry/missile` | 32/1 | 10/3/5/8/4 | 9 | 800/210 |
| `Polish Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/4 | 11 | 840/250 |
| `Huscarls` | `cavalry/heavy` | 32/1 | 11/4/5/7/4 | 9 | 690/210 |
| `NE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `Mercenary Frankish Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/300 |
| `Mercenary German Knights` | `cavalry/heavy` | 32/1 | 8/7/9/3/4 | 5 | 670/300 |
| `Mercenary Knights` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/300 |
| `Condottieri` | `cavalry/heavy` | 32/1 | 8/7/9/3/3 | 5 | 520/400 |
| `Serbian Knights` | `cavalry/heavy` | 32/1 | 13/8/8/5/3 | 11 | 880/300 |
| `Crusader Knights` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/300 |
| `Border Horse` | `cavalry/light` | 32/1 | 9/4/4/5/0 | 5 | 390/150 |
| `Hobilars` | `cavalry/light` | 32/1 | 7/3/4/3/0 | 3 | 280/150 |
| `Albanian Cavalry` | `cavalry/light` | 32/1 | 11/5/4/6/0 | 9 | 610/210 |
| `Serbian Hussars` | `cavalry/light` | 32/1 | 13/6/5/6/4 | 11 | 830/250 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/2/4/7/4 | 5 | 520/175 |
| `Boyar Sons` | `cavalry/missile` | 32/1 | 8/2/5/5/4 | 5 | 670/210 |
| `Byzantine Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/5/3 | 3 | 530/175 |
| `Skythikon` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/175 |
| `Magyar Cavalry` | `cavalry/missile` | 32/1 | 6/1/4/3/0 | 3 | 400/175 |
| `Lithuanian Cavalry` | `cavalry/missile` | 32/1 | 6/2/0/7/4 | 5 | 500/175 |
| `Polish Shooters` | `cavalry/missile` | 32/1 | 5/1/4/4/4 | 3 | 510/175 |
| `Cuman Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 380/180 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `S Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `S Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/3/0 | 3 | 250/100 |
| `Longbowmen` | `infantry/missile` | 48/1 | 6/1/0/1/3 | 3 | 560/150 |
| `Highland Archers` | `infantry/missile` | 48/1 | 5/1/0/1/3 | 3 | 320/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Crossbowmen` | `infantry/missile` | 48/1 | 9/1/5/3/0 | 3 | 330/125 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Sicilian Muslim Archers` | `infantry/missile` | 48/1 | 9/2/4/6/0 | 5 | 550/125 |
| `EE Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Archer Militia` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `EE Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/4/3/0 | 3 | 300/100 |
| `Trebizond Archers` | `infantry/missile` | 48/1 | 9/2/0/4/3 | 5 | 460/150 |
| `Bosnian Archers` | `infantry/missile` | 48/1 | 5/1/0/3/6 | 3 | 300/125 |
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
| `Highland Rabble` | `infantry/light` | 60/1 | 2/1/0/1/0 | 3 | 120/90 |
| `Highlanders` | `infantry/light` | 60/1 | 11/3/0/1/3 | 5 | 400/125 |
| `Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/3 | 3 | 270/100 |
| `EE Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Woodsmen` | `infantry/light` | 48/1 | 13/4/0/1/0 | 3 | 170/70 |
| `SE Town Militia` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/100 |
| `Slav Levies` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 210/100 |
| `Croat Axemen` | `infantry/light` | 48/1 | 15/5/4/3/0 | 5 | 260/125 |
| `Transilvanian Peasants` | `infantry/light` | 48/1 | 5/2/0/1/0 | 3 | 270/100 |
| `Viking Raiders` | `infantry/light` | 60/1 | 9/2/0/3/6 | 5 | 480/155 |
| `Irish Kerns` | `infantry/missile` | 48/1 | 6/1/0/1/0 | 3 | 250/100 |
| `Catalans` | `infantry/missile` | 48/1 | 13/3/4/5/3 | 11 | 720/180 |
| `Slav Mercenaries` | `infantry/light` | 48/1 | 5/2/0/1/6 | 3 | 230/150 |
| `Pilgrims` | `infantry/light` | 60/1 | 2/1/0/1/0 | 3 | 120/90 |
| `Religious Fanatics` | `infantry/light` | 60/1 | 13/6/0/1/0 | 9 | 180/90 |
| `Flagellants` | `infantry/light` | 48/1 | 10/4/0/1/3 | 9 | 410/70 |
| `Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Scots Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `EE Spear Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Byzantine Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/155 |
| `SE Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Italian Militia` | `infantry/light` | 60/1 | 7/3/0/3/6 | 5 | 370/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Welsh Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/3 | 5 | 340/125 |
| `Flemish Pikemen` | `infantry/spearmen` | 60/1 | 9/3/5/3/0 | 5 | 340/155 |
| `Swiss Pikemen` | `infantry/spearmen` | 60/1 | 14/4/0/5/0 | 11 | 470/185 |
| `Landschneckt Pikemen` | `infantry/spearmen` | 60/1 | 11/4/0/4/0 | 9 | 350/225 |
| `Mercenary Spearmen` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/185 |
| `Crusader Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/185 |
| `Armored Swordsmen` | `infantry/heavy` | 48/1 | 13/3/8/8/6 | 9 | 610/150 |
| `Halberd Militia` | `infantry/heavy` | 48/1 | 5/2/0/1/0 | 3 | 300/150 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 510/150 |
| `Sipahi Lancers` | `cavalry/heavy` | 32/1 | 11/5/5/6/4 | 9 | 750/210 |
| `Desert Cavalry` | `cavalry/missile` | 32/1 | 8/2/0/5/3 | 5 | 540/150 |
| `Bedouin Cavalry` | `cavalry/light` | 32/1 | 9/4/0/5/4 | 5 | 430/180 |
| `Bedouin Camel Riders` | `cavalry/missile` | 32/1 | 8/2/0/7/3 | 5 | 630/300 |
| `Arab Cavalry` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 510/175 |
| `Tuareg Camel Spearmens` | `cavalry/heavy` | 32/1 | 11/5/0/6/4 | 9 | 600/300 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/8/5/0 | 9 | 750/300 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 800/300 |
| `Turkopoles` | `cavalry/missile` | 32/1 | 6/1/4/3/3 | 3 | 530/210 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Turkish Archers` | `infantry/missile` | 48/1 | 7/1/4/3/3 | 3 | 440/100 |
| `Turkish Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/3 | 3 | 300/100 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/5/7/0 | 11 | 380/50 |
| `Desert Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/100 |
| `Nubian Archers` | `infantry/missile` | 48/1 | 7/1/0/1/3 | 3 | 470/125 |
| `Sudanese Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/6 | 3 | 350/100 |
| `ME Peasant Crossbowmen` | `infantry/missile` | 48/1 | 12/1/0/4/0 | 3 | 400/100 |
| `Armenian Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/150 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 90/90 |
| `Azabs` | `infantry/light` | 48/1 | 5/2/0/1/3 | 3 | 190/100 |
| `Nubian Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 400/155 |
| `ME Town Militia` | `infantry/spearmen` | 48/1 | 5/2/0/1/6 | 3 | 250/100 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `ME Levy Spearmen` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Sudanese Tribesmen` | `infantry/light` | 48/1 | 11/2/0/7/3 | 5 | 260/100 |
| `Ghazis` | `infantry/light` | 48/1 | 10/3/0/1/6 | 9 | 490/70 |
| `Janissary Heavy Inf` | `infantry/heavy` | 48/1 | 12/4/8/8/0 | 11 | 650/250 |
| `Saracen Militia` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/155 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 48/1 | 9/4/5/4/6 | 9 | 630/175 |
| `Aztec Peasants` | `infantry/light` | 60/1 | 7/1/0/1/3 | 3 | 180/90 |
| `Great Cross` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |

</details>

<details><summary><code>southern_european</code>（1 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |

</details>

<details><summary><code>spain</code>（66 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 5 | 850/275 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Gendarmes` | `cavalry/heavy` | 32/1 | 10/8/11/4/0 | 9 | 770/320 |
| `Conquistadores` | `cavalry/heavy` | 32/1 | 13/6/7/6/4 | 11 | 880/250 |
| `SE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Merchant Cavalry Militia` | `cavalry/heavy` | 32/1 | 6/2/7/3/4 | 3 | 370/210 |
| `Knights of Santiago` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Jinetes` | `cavalry/missile` | 32/1 | 8/2/4/7/4 | 5 | 520/175 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbowmen` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/125 |
| `Crossbow Militia` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Musketeers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 940/150 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/3 | 3 | 270/100 |
| `Almughavars` | `infantry/missile` | 48/1 | 13/3/0/5/3 | 11 | 640/150 |
| `Sword and Buckler Men` | `infantry/light` | 48/1 | 13/3/5/8/6 | 9 | 540/150 |
| `Swordsmen Militia` | `infantry/light` | 48/1 | 11/2/5/7/6 | 5 | 400/100 |
| `Town Militia` | `infantry/light` | 60/1 | 5/2/0/1/6 | 3 | 290/125 |
| `Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Tercio Pikemen` | `infantry/spearmen` | 60/1 | 11/4/0/4/0 | 9 | 350/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Basilisk` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1080/400 |

</details>

<details><summary><code>timurids</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `Turkish Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 420/150 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 510/150 |
| `Elephants` | `cavalry/heavy` | 18/1 | 16/3/5/7/0 | 9 | 2090/0 |
| `Elephant Artillery` | `cavalry/heavy` | 12/1 | 28/3/5/7/0 | 9 | 2750/0 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/8/5/0 | 9 | 750/300 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Turkish Archers` | `infantry/missile` | 48/1 | 7/1/4/3/3 | 3 | 440/100 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/5/7/0 | 11 | 380/50 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 850/150 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 90/90 |
| `ME Town Militia` | `infantry/spearmen` | 48/1 | 5/2/0/1/6 | 3 | 250/100 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Afghan Javelinmen` | `infantry/missile` | 48/1 | 10/3/0/8/6 | 9 | 640/125 |
| `ME Halberd Militia` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Mongol Heavy Archers` | `cavalry/missile` | 32/1 | 8/3/5/7/3 | 9 | 900/0 |
| `Mongol Heavy Lancers` | `cavalry/heavy` | 32/1 | 13/6/5/6/3 | 11 | 850/0 |
| `Khan's Guard` | `cavalry/heavy` | 32/1 | 13/6/8/6/3 | 11 | 950/250 |
| `Sabadar Militia` | `infantry/missile` | 48/1 | 9/3/5/4/6 | 9 | 780/0 |
| `Mongol Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/8/6/3 | 11 | 860/0 |
| `Dismounted Heavy Archers` | `infantry/missile` | 48/1 | 9/3/5/4/3 | 9 | 710/150 |
| `Dismounted Heavy Lancers` | `infantry/spearmen` | 48/1 | 12/4/5/5/3 | 11 | 560/150 |
| `AS Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `AS Rocket Launcher` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 1100/250 |
| `AS Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `AS Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `AS Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |

</details>

<details><summary><code>trier</code>（32 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Jesuiten` | `siege/light` | 50/1 | 3/6/0/1/0 | 4 | 750/90 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |

</details>

<details><summary><code>turks</code>（66 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `baghlah` | `ship/light` | 50/1 | 18/0/0/22/0 | 8 | 1150/350 |
| `lanternas` | `ship/light` | 40/1 | 18/0/0/18/0 | 5 | 970/275 |
| `war galley` | `ship/light` | 30/1 | 12/0/0/12/0 | 8 | 700/200 |
| `Turkish Horse Archers` | `cavalry/missile` | 32/1 | 6/1/0/3/0 | 3 | 420/150 |
| `Turkomans` | `cavalry/missile` | 32/1 | 6/1/0/5/3 | 3 | 510/150 |
| `Sipahis` | `cavalry/missile` | 32/1 | 8/2/5/7/3 | 5 | 760/175 |
| `Sipahi Lancers` | `cavalry/heavy` | 32/1 | 11/5/5/6/4 | 9 | 750/210 |
| `Quapukulu` | `cavalry/heavy` | 32/1 | 13/6/8/6/4 | 11 | 1100/250 |
| `Kwarizmian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/8/5/0 | 9 | 750/300 |
| `ME Bodyguard` | `cavalry/heavy` | 16/2 | 14/5/7/7/4 | 11 | 900/250 |
| `ME Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/6/9/6/4 | 11 | 1070/250 |
| `Armenian Cavalry` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 800/300 |
| `ME Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Turkish Archers` | `infantry/missile` | 48/1 | 7/1/4/3/3 | 3 | 440/100 |
| `Ottoman Infantry` | `infantry/missile` | 48/1 | 9/2/5/6/6 | 5 | 670/150 |
| `Janissary Archers` | `infantry/missile` | 48/1 | 10/3/5/8/0 | 11 | 780/175 |
| `Janissary Musketeers` | `infantry/missile` | 48/1 | 17/3/5/9/0 | 11 | 830/175 |
| `Turkish Javelinmen` | `infantry/missile` | 48/1 | 6/1/0/3/3 | 3 | 300/100 |
| `Naffatun` | `infantry/missile` | 16/1 | 23/3/5/7/0 | 11 | 380/50 |
| `ME Hand Gunners` | `infantry/missile` | 48/1 | 13/3/5/8/0 | 9 | 850/150 |
| `Armenian Archers` | `infantry/missile` | 48/1 | 7/1/0/3/3 | 3 | 390/150 |
| `ME Peasants` | `infantry/light` | 60/1 | 1/0/0/1/0 | 1 | 90/90 |
| `Azabs` | `infantry/light` | 48/1 | 5/2/0/1/3 | 3 | 190/100 |
| `ME Town Militia` | `infantry/spearmen` | 48/1 | 5/2/0/1/6 | 3 | 250/100 |
| `ME Spear Militia` | `infantry/spearmen` | 60/1 | 5/2/0/1/6 | 3 | 310/125 |
| `Janissary Heavy Inf` | `infantry/heavy` | 48/1 | 12/4/8/8/0 | 11 | 650/250 |
| `Saracen Militia` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 490/155 |
| `ME Halberd Militia` | `infantry/heavy` | 48/1 | 7/3/5/3/0 | 5 | 510/150 |
| `Hashishim` | `infantry/heavy` | 24/2 | 16/3/6/9/6 | 11 | 840/250 |
| `Dismounted Sipahi Lancers` | `infantry/spearmen` | 48/1 | 9/4/5/4/6 | 9 | 630/175 |
| `ME Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `ME Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `ME Grand Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 730/250 |
| `ME Cannon` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 870/250 |
| `ME Monster Bombard` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 1900/400 |

</details>

<details><summary><code>venice</code>（68 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Eiferer` | `infantry/light` | 100/1 | 1/2/0/1/0 | 1 | 400/60 |
| `Fanatiker` | `infantry/light` | 100/1 | 1/3/0/1/0 | 2 | 480/65 |
| `Reformatoren` | `siege/light` | 50/1 | 3/3/0/1/0 | 11 | 750/90 |
| `Buergerwehr` | `infantry/spearmen` | 100/1 | 5/2/1/2/0 | 7 | 350/125 |
| `Pikeniere` | `infantry/spearmen` | 90/1 | 2/2/5/3/0 | 8 | 400/125 |
| `Pikeniere r` | `infantry/spearmen` | 80/1 | 6/2/3/5/0 | 10 | 500/175 |
| `BuergerwehrG` | `infantry/heavy` | 100/1 | 5/2/4/3/0 | 3 | 400/125 |
| `MusketiereG` | `infantry/missile` | 60/1 | 9/1/4/3/0 | 8 | 350/150 |
| `GrenadiereG` | `infantry/skirmish` | 20/1 | 38/3/4/8/0 | 11 | 800/350 |
| `PikeniereG` | `infantry/spearmen` | 90/1 | 2/2/4/3/0 | 15 | 450/175 |
| `Musketiere` | `infantry/missile` | 60/1 | 9/1/4/4/1 | 8 | 400/150 |
| `Musketiere r` | `infantry/missile` | 80/1 | 20/1/3/4/1 | 8 | 650/275 |
| `Grenadiere` | `infantry/skirmish` | 20/1 | 38/3/4/3/0 | 11 | 900/400 |
| `Grenadiere r` | `infantry/skirmish` | 20/1 | 38/3/0/7/0 | 11 | 950/425 |
| `Hakkapeliitta` | `cavalry/missile` | 40/1 | 24/5/1/11/0 | 9 | 1000/640 |
| `1648 Bodyguard` | `cavalry/skirmish` | 12/1 | 1/3/7/6/4 | 3 | 1170/0 |
| `MusketierH` | `cavalry/skirmish` | 40/1 | 8/1/2/3/0 | 8 | 775/530 |
| `MusketierH r` | `cavalry/skirmish` | 40/1 | 7/1/3/3/0 | 8 | 800/540 |
| `Kurfuerst` | `cavalry/missile` | 40/1 | 8/3/0/6/0 | 11 | 875/580 |
| `Kuerassiere` | `cavalry/missile` | 40/1 | 16/4/6/5/0 | 12 | 880/590 |
| `Kuerassiere r` | `cavalry/missile` | 40/1 | 18/4/4/7/0 | 12 | 1120/690 |
| `Reg Eynatten` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Reg Lebenstein` | `cavalry/missile` | 40/1 | 16/4/5/5/0 | 12 | 880/580 |
| `Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1060/480 |
| `Kanone r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1310/605 |
| `Leichte Kanone` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 920/410 |
| `Strassburger G` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 960/430 |
| `Dicke Bertha` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 2900/1275 |
| `Moerser` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 1500/650 |
| `Moerser r` | `siege/missile` | 12/1 | 6/6/4/4/0 | 9 | 800/350 |
| `Hessische Orgel` | `siege/missile` | 12/1 | 6/6/4/5/0 | 11 | 1100/700 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 5 | 1150/275 |
| `galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/150 |
| `Mailed Knights` | `cavalry/heavy` | 32/1 | 10/6/5/5/4 | 9 | 680/250 |
| `Feudal Knights` | `cavalry/heavy` | 32/1 | 10/6/7/5/4 | 9 | 730/250 |
| `Italian MAA` | `cavalry/heavy` | 32/1 | 8/7/8/3/4 | 5 | 580/250 |
| `Broken Lances` | `cavalry/heavy` | 32/1 | 10/8/9/4/0 | 9 | 730/320 |
| `Italian Cavalry Militia` | `cavalry/heavy` | 32/1 | 8/5/7/4/4 | 5 | 540/150 |
| `SE Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/7/5/4 | 11 | 820/250 |
| `SE Late Bodyguard` | `cavalry/heavy` | 16/2 | 13/8/9/5/3 | 11 | 870/250 |
| `Knights Templar` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Knights Hospitaller` | `cavalry/heavy` | 32/1 | 13/8/7/5/4 | 11 | 880/250 |
| `Mounted Sergeants` | `cavalry/light` | 32/1 | 9/4/4/5/4 | 5 | 470/175 |
| `Stradiots` | `cavalry/light` | 32/1 | 11/5/4/6/0 | 9 | 610/210 |
| `Mounted Crossbowmen` | `cavalry/missile` | 32/1 | 5/1/5/5/0 | 3 | 470/175 |
| `Peasant Archers` | `infantry/missile` | 48/1 | 5/1/0/1/0 | 3 | 220/100 |
| `Peasant Crossbowmen` | `infantry/missile` | 48/1 | 9/1/0/1/0 | 3 | 220/100 |
| `Pavise Crossbow Militia` | `infantry/missile` | 48/1 | 12/1/5/3/6 | 3 | 490/100 |
| `Venetian Archers` | `infantry/missile` | 48/1 | 9/2/7/6/0 | 5 | 610/150 |
| `Arquebusiers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 460/125 |
| `Musketeers` | `infantry/missile` | 48/1 | 18/1/0/3/0 | 3 | 940/150 |
| `Hand Gunners` | `infantry/missile` | 48/1 | 17/2/7/6/0 | 5 | 650/150 |
| `Peasants` | `infantry/light` | 60/1 | 4/0/0/3/0 | 1 | 110/90 |
| `Sergeant Spearmen` | `infantry/spearmen` | 60/1 | 7/3/0/3/6 | 5 | 420/155 |
| `Armored Sergeants` | `infantry/spearmen` | 60/1 | 7/3/5/3/6 | 5 | 540/155 |
| `Pike Militia` | `infantry/spearmen` | 60/1 | 7/2/0/1/0 | 3 | 150/125 |
| `Italian Militia` | `infantry/light` | 60/1 | 7/3/0/3/6 | 5 | 370/125 |
| `Italian Spear Militia` | `infantry/spearmen` | 60/1 | 7/3/4/3/6 | 5 | 460/125 |
| `Venetian Heavy Infantry` | `infantry/heavy` | 48/1 | 16/5/7/3/6 | 5 | 640/150 |
| `Dismounted Italian MAA` | `infantry/heavy` | 48/1 | 11/2/8/7/6 | 5 | 460/225 |
| `Dismounted Broken Lances` | `infantry/heavy` | 48/1 | 11/2/9/7/6 | 5 | 490/225 |
| `NE Ballista` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 370/150 |
| `NE Bombard` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 610/250 |
| `NE Mortar` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 2520/250 |
| `NE Ribault` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 400/250 |
| `NE Culverin` | `siege/missile` | 16/1 | 6/3/4/4/0 | 9 | 800/250 |
| `NE Monster Ribault` | `siege/missile` | 16/1 | 9/3/4/5/0 | 11 | 910/400 |
| `Carroccio Standard V` | `siege/light` | 24/1 | 12/4/5/5/6 | 11 | 750/85 |

</details>
