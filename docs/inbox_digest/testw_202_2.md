# The Elder Scrolls: Total War 2.0.2 (TESTW 2.02)

- **來源路徑**: `/tmp/m2ex_inbox_digest/testw_202_2`
- **CAS 入庫狀態**: `testw@2.02.2`（100% 可還原；22,775 檔 / 10.90 GB / 去重省 3.22 GB / 驗證 12,099 物件 / 索引 `testw@2.02.2.json`）
- **檔案識別 (`slug`)**: `testw_202_2`
- **規模概覽**: 勢力 **25** | 建築線 **78** | 兵種 **455** | `campaign_script` **4** 份（共 **3028** 個 `monitor_event`）

---

## 1. Script 系統

### 戰役腳本 (`campaign_script.txt`, 共 4 份)
#### `The_Elder_Scrolls/data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- 行數: **39051** | `monitor_event`: **860** | Counters: **483** | `historic_event`: **134** | `spawn_army`: **265** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (180), `SettlementTurnStart` (119), `SettlementTurnEnd` (116), `PreFactionTurnStart` (103), `PostBattle` (20), `BecomesFactionLeader` (18), `CharacterTurnEnd` (18), `FactionTurnEnd` (13), `BuildingCompleted` (13), `BattlePlayerUnitAttacksEnemyUnit` (7)
- 歷史事件範例: `ai_hunt_coming`, `blackwood`, `brass_god`, `cc`, `cc2`, `cc2_accepted`, `cc2_declined`, `cc2_messenger`, `cc_accepted`, `cc_declined`, `cc_hint`, `cc_lost_battle`, `cc_messenger`, `cc_ur`, `cc_ur2`, `cc_ur2_accepted`, `cc_ur2_declined`, `cc_ur2_messenger`, `cc_ur_accepted`, `cc_ur_declined`, `cc_ur_hint`, `cc_ur_lost_battle`, `cc_ur_messenger`, `cc_ur_won_battle`, `cc_won_battle` ... (+109)
- 計數器範例: `Ald_Ruhn_Defense`, `Ald_Ruhn_Local`, `Ald_Ruhn_Siege`, `Alinor_Defense`, `Alinor_Local`, `Alinor_Siege`, `Anvil_Defense`, `Anvil_Local`, `Anvil_Siege`, `Azra_Defense`, `Azra_Local`, `Azra_Siege`, `Balmora_Defense`, `Balmora_Local`, `Balmora_Siege`, `Black_Light_Defense`, `Black_Light_Local`, `Black_Light_Siege`, `Bruma_Defense`, `Bruma_Local` ... (+463)

#### `The_Elder_Scrolls/data/world/maps/campaign/custom/Fourth_Era/campaign_script.txt`
- 行數: **36688** | `monitor_event`: **789** | Counters: **473** | `historic_event`: **110** | `spawn_army`: **232** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (154), `SettlementTurnStart` (121), `SettlementTurnEnd` (118), `PreFactionTurnStart` (96), `BecomesFactionLeader` (18), `CharacterTurnEnd` (18), `FactionTurnEnd` (15), `BattlePlayerUnitAttacksEnemyUnit` (7), `EventCounter` (6), `BattleEnemyUnitAttacksPlayerUnit` (6)
- 歷史事件範例: `ai_hunt_coming`, `cc_4e`, `cc_4e_accepted`, `cc_4e_declined`, `cc_4e_hint`, `cc_4e_messenger`, `cc_4e_won_battle`, `dawn_hint`, `dawn_recruitment_ai`, `dawn_recruitment_end`, `dawn_recruitment_player`, `dovahkiin`, `dovahkiin_accepted`, `dovahkiin_ai`, `dovahkiin_dead`, `dovahkiin_declined`, `harcon`, `harcon_accepted`, `harcon_declined`, `harcon_hint`, `help_4e`, `help_accepted_4e`, `help_declined_4e`, `hunt`, `hunt_altar_hint` ... (+85)
- 計數器範例: `Alinor_Defense`, `Alinor_Local`, `Alinor_Siege`, `Balmora_Defense`, `Balmora_Local`, `Balmora_Siege`, `Black_Light_Defense`, `Black_Light_Local`, `Black_Light_Siege`, `Bruma_Defense`, `Bruma_Local`, `Bruma_Siege`, `Camlorn_Defense`, `Camlorn_Local`, `Camlorn_Siege`, `Chorrol_Defense`, `Chorrol_Local`, `Chorrol_Siege`, `Cloudrest_Defense`, `Cloudrest_Local` ... (+453)

#### `The_Elder_Scrolls/data/world/maps/campaign/imperial_campaign/campaign_script/campaign_script.txt`
- 行數: **16888** | `monitor_event`: **725** | Counters: **235** | `historic_event`: **134** | `spawn_army`: **265** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (180), `SettlementTurnStart` (119), `SettlementTurnEnd` (116), `PreFactionTurnStart` (101), `PostBattle` (20), `BecomesFactionLeader` (18), `CharacterTurnEnd` (18), `FactionTurnEnd` (13), `BuildingCompleted` (13), `ButtonPressed` (2)
- 歷史事件範例: `ai_hunt_coming`, `blackwood`, `brass_god`, `cc`, `cc2`, `cc2_accepted`, `cc2_declined`, `cc2_messenger`, `cc_accepted`, `cc_declined`, `cc_hint`, `cc_lost_battle`, `cc_messenger`, `cc_ur`, `cc_ur2`, `cc_ur2_accepted`, `cc_ur2_declined`, `cc_ur2_messenger`, `cc_ur_accepted`, `cc_ur_declined`, `cc_ur_hint`, `cc_ur_lost_battle`, `cc_ur_messenger`, `cc_ur_won_battle`, `cc_won_battle` ... (+109)
- 計數器範例: `Ald_Ruhn_Defense`, `Ald_Ruhn_Local`, `Ald_Ruhn_Siege`, `Alinor_Defense`, `Alinor_Local`, `Alinor_Siege`, `Anvil_Defense`, `Anvil_Local`, `Anvil_Siege`, `Azra_Defense`, `Azra_Local`, `Azra_Siege`, `Balmora_Defense`, `Balmora_Local`, `Balmora_Siege`, `Black_Light_Defense`, `Black_Light_Local`, `Black_Light_Siege`, `Bruma_Defense`, `Bruma_Local` ... (+215)

#### `The_Elder_Scrolls/data/world/maps/campaign/custom/Fourth_Era/campaign_script/campaign_script.txt`
- 行數: **14525** | `monitor_event`: **654** | Counters: **225** | `historic_event`: **110** | `spawn_army`: **232** | Parser 狀態: `OK`
- 主要監聽事件: `FactionTurnStart` (154), `SettlementTurnStart` (121), `SettlementTurnEnd` (118), `PreFactionTurnStart` (94), `BecomesFactionLeader` (18), `CharacterTurnEnd` (18), `FactionTurnEnd` (15), `EventCounter` (6), `PostBattle` (5), `ButtonPressed` (2)
- 歷史事件範例: `ai_hunt_coming`, `cc_4e`, `cc_4e_accepted`, `cc_4e_declined`, `cc_4e_hint`, `cc_4e_messenger`, `cc_4e_won_battle`, `dawn_hint`, `dawn_recruitment_ai`, `dawn_recruitment_end`, `dawn_recruitment_player`, `dovahkiin`, `dovahkiin_accepted`, `dovahkiin_ai`, `dovahkiin_dead`, `dovahkiin_declined`, `harcon`, `harcon_accepted`, `harcon_declined`, `harcon_hint`, `help_4e`, `help_accepted_4e`, `help_declined_4e`, `hunt`, `hunt_altar_hint` ... (+85)
- 計數器範例: `Alinor_Defense`, `Alinor_Local`, `Alinor_Siege`, `Balmora_Defense`, `Balmora_Local`, `Balmora_Siege`, `Black_Light_Defense`, `Black_Light_Local`, `Black_Light_Siege`, `Bruma_Defense`, `Bruma_Local`, `Bruma_Siege`, `Camlorn_Defense`, `Camlorn_Local`, `Camlorn_Siege`, `Chorrol_Defense`, `Chorrol_Local`, `Chorrol_Siege`, `Cloudrest_Defense`, `Cloudrest_Local` ... (+205)

### 其他腳本與事件檔
- `descr_events.txt` (2): `The_Elder_Scrolls/data/world/maps/campaign/imperial_campaign/descr_events.txt`, `The_Elder_Scrolls/data/world/maps/campaign/custom/Fourth_Era/descr_events.txt`

---

## 2. 勢力 (Factions)

來源：`The_Elder_Scrolls/data/descr_sm_factions.txt`（共 **25** 個勢力）

| 勢力代號 | 文化 (Culture) | 宗教 (Religion) | 自訂戰役 | 家族樹 |
| :--- | :--- | :--- | :--- | :--- |
| `england` | `southern_european` | `catholic` | True | False |
| `scotland` | `southern_european` | `catholic` | True | True |
| `papal_states` | `southern_european` | `catholic` | True | True |
| `venice` | `southern_european` | `catholic` | True | True |
| `mongols` | `southern_european` | `catholic` | True | True |
| `moors` | `eastern_european` | `catholic` | True | True |
| `spain` | `eastern_european` | `catholic` | True | True |
| `denmark` | `orcs` | `orc_rel` | True | True |
| `byzantium` | `greek` | `auriel_rel` | True | True |
| `france` | `greek` | `yffre_rel` | True | True |
| `turks` | `middle_eastern` | `orthodox` | True | True |
| `egypt` | `middle_eastern` | `orthodox` | True | True |
| `russia` | `mesoamerican` | `hist_rel` | True | True |
| `sicily` | `northern_european` | `tribunal` | True | True |
| `milan` | `northern_european` | `tribunal` | True | True |
| `hungary` | `northern_european` | `tribunal` | True | True |
| `poland` | `northern_european` | `tribunal` | True | True |
| `timurids` | `northern_european` | `tribunal` | True | True |
| `normans` | `northern_european` | `tribunal` | True | True |
| `portugal` | `northern_european` | `dagoth_rel` | True | True |
| `aztecs` | `northern_european` | `tribunal` | True | True |
| `hre, spawned_on_event` | `orcs` | `pagan` | True | False |
| `saxons` | `southern_european` | `pagan` | True | False |
| `custom` | `southern_european` | `catholic` | False | True |
| `slave` | `southern_european` | `heretic` | False | False |

### 戰役劇本設定 (`descr_strat.txt`)

#### `The_Elder_Scrolls/data/world/maps/campaign/imperial_campaign/descr_strat.txt`
- 起始: `421 winter` | 結束: `470 winter` | 時間比例: `0.084`
- 可玩勢力 (18): `england`, `scotland`, `venice`, `mongols`, `moors`, `spain`, `denmark`, `byzantium`, `france`, `turks`, `egypt`, `russia`, `milan`, `sicily`, `poland`, `hungary`, `timurids`, `portugal`
- 不可玩勢力 (5): `aztecs`, `saxons`, `hre`, `custom`, `slave`
- 初始城鎮數: `slave`:56, `england`:23, `byzantium`:18, `scotland`:16, `spain`:8, `russia`:8, `moors`:7, `sicily`:7, `milan`:7, `hungary`:7, `turks`:6, `poland`:6, `venice`:5, `france`:5, `portugal`:5, `egypt`:4, `aztecs`:3, `mongols`:2, `denmark`:2, `timurids`:2

#### `The_Elder_Scrolls/data/world/maps/campaign/custom/Fourth_Era/descr_strat.txt`
- 起始: `201 winter` | 結束: `250 winter` | 時間比例: `0.084`
- 可玩勢力 (18): `england`, `scotland`, `papal_states`, `venice`, `mongols`, `spain`, `moors`, `denmark`, `byzantium`, `france`, `turks`, `egypt`, `russia`, `milan`, `poland`, `hungary`, `timurids`, `normans`
- 不可玩勢力 (3): `saxons`, `custom`, `slave`
- 初始城鎮數: `slave`:54, `england`:19, `byzantium`:19, `russia`:13, `scotland`:11, `hungary`:9, `spain`:8, `poland`:8, `papal_states`:7, `venice`:7, `moors`:7, `france`:6, `turks`:6, `mongols`:4, `egypt`:4, `milan`:4, `timurids`:4, `normans`:4, `denmark`:3, `saxons`:2

---

## 3. 建築樹 (Building Tree)

來源：`The_Elder_Scrolls/data/export_descr_buildings.txt`（共 **78** 條建築線，隱藏資源 **56** 個）

- `hidden_resources`: `crusade cyrodiil skyrim ebonheart imperial_city high_rock hammerfell ab_gor alikr falinesty morrowind necrom armigers telvanni redoran ashland dres tenmar elsweyr anequina bosmer alinor rimmen black lilmoth mguild roads farms vvarden novvarden reach aldmeri blackwood mountains wildhunt` ...

| 建築線 (`building`) | 聚落類型 | 等級數 | 等級序列 | 可招募兵種數 |
| :--- | :--- | ---: | :--- | ---: |
| `core_building` | `city` | 5 | wooden_pallisade → wooden_wall → stone_wall → large_stone_wall → huge_stone_wall | 0 |
| `core_castle_building` | `castle` | 5 | motte_and_bailey → wooden_castle → castle → fortress → citadel | 0 |
| `tower` | `city` | 2 | ballista_towers → cannon_towers | 0 |
| `castle_tower` | `castle` | 2 | c_ballista_towers → c_cannon_towers | 0 |
| `equestrian` | `city` | 4 | stables → knights_stables → barons_stables → earls_stables | 49 |
| `barracks` | `city` | 4 | town_watch → town_guard → city_watch → militia_drill_square | 132 |
| `missiles` | `city` | 3 | bowyer → practice_range → archery_range | 53 |
| `siege` | `city` | 3 | ballista_range → catapult_range → siege_works | 27 |
| `professional_military` | `city` | 2 | military_academy → officers_academy | 0 |
| `castle_siege` | `city` | 3 | c_ballista_range → c_catapult_range → c_siege_works | 21 |
| `4e_mages` | `city` | 3 | 4e_mages_1 → 4e_mages_2 → 4e_mages_3 | 19 |
| `fighters_guild` | `city` | 3 | fighters_guild1 → fighters_guild2 → fighters_guild3 | 16 |
| `blackwood_guild` | `city` | 3 | blackwood_guild1 → blackwood_guild2 → blackwood_guild3 | 8 |
| `strider_port` | `city` | 1 | sp1 | 1 |
| `smith` | `city` | 6 | leather_tanner → blacksmith → armourer → heavy_armourer → plate_armourer → gothic_armourer | 0 |
| `castle_smith` | `castle` | 6 | c_leather_tanner → c_blacksmith → c_armourer → c_heavy_armourer → c_plate_armourer → c_gothic_armourer | 0 |
| `port` | `city` | 4 | port → shipwright → dockyard → naval_drydock | 15 |
| `castle_port` | `castle` | 4 | c_port → c_shipwright → c_dockyard → c_naval_drydock | 15 |
| `sea_trade` | `city` | 3 | merchants_wharf → warehouse → docklands | 0 |
| `admiralty` | `city` | 2 | naval_academy → admiralty | 0 |
| `market` | `city` | 5 | corn_exchange → market → fairground → great_market → merchants_quarter | 0 |
| `hinterland_roads` | `city` | 2 | roads → paved_roads | 0 |
| `hinterland_castle_roads` | `castle` | 2 | c_roads → c_paved_roads | 0 |
| `hinterland_farms` | `city` | 4 | farms → farms+1 → farms+2 → farms+3 | 0 |
| `hinterland_mines` | `city` | 2 | mines → mines+1 | 0 |
| `hinterland_castle_mines` | `castle` | 2 | c_mines → c_mines+1 | 0 |
| `hinterland_hunt` | `city` | 4 | hunt → hunt+1 → hunt+2 → hunt+3 | 0 |
| `caravan` | `city` | 3 | caravan_stop → trading_post → caravanersary | 0 |
| `temple_dagoth` | `city` | 2 | d_small_chapel → d_chapel | 0 |
| `temple_auriel` | `city` | 4 | a_small_chapel → a_chapel → a_temple → a_god_temple | 0 |
| `temple_yffre` | `city` | 4 | y_small_chapel → y_chapel → y_temple → y_big_temple | 0 |
| `temple_orc` | `city` | 4 | m_small_chapel → m_chapel → m_big_chapel → m_temple | 0 |
| `temple_catholic` | `city` | 5 | small_church → church → abbey → cathedral → huge_cathedral | 4 |
| `temple_catholic_castle` | `castle` | 2 | small_chapel → chapel | 2 |
| `temple_orthodox` | `city` | 5 | small_church_o → church_o → abbey_o → cathedral_o → huge_cathedral_o | 1 |
| `temple_orthodox_castle` | `castle` | 2 | small_chapel_o → chapel_o | 0 |
| `temple_muslim` | `city` | 7 | small_masjid → masjid → minareted_masjid → jama → great_jama → vivec_temple → mournhold_temple | 0 |
| `temple_muslim_castle` | `castle` | 2 | c_small_masjid → c_masjid | 0 |
| `temple_hist` | `city` | 3 | high_hist → hist → large_hist | 1 |
| `taverns` | `city` | 5 | brothel → inn → tavern → coaching_house → pleasure_palace | 0 |
| `cc_portal_1` | `city` | 1 | cc_portal1 | 4 |
| `cc_portal_2` | `city` | 1 | cc_portal2 | 4 |
| `hinterland_brass_god` | `city` | 1 | brassgod | 0 |
| `knc_wayshrine_emp_b` | `city` | 1 | knc_wayshrine_emp | 0 |
| `knc_crusader_chapel_emp_b` | `city` | 1 | knc_crusader_chapel_emp | 3 |
| `knc_wayshrine_crw_b` | `city` | 1 | knc_wayshrine_crw | 0 |
| `knc_crusader_chapel_crw_b` | `city` | 1 | knc_crusader_chapel_crw | 3 |
| `knc_garlas_malatar_b` | `city` | 1 | knc_garlas_malatar | 3 |
| `ash_guild` | `city` | 2 | ag1 → ag2 | 5 |
| `altar_hircine` | `city` | 1 | altar_hircine | 1 |
| `undead_barrow` | `city` | 1 | undead_barrow | 9 |
| `undead_vampire` | `city` | 1 | undead_vampire | 7 |
| `vampire_castle` | `city` | 1 | vampire_castle1 | 7 |
| `reach_camp` | `city` | 1 | reachmen_camp | 4 |
| `shamans` | `city` | 1 | shaman_hut | 1 |
| `legion_camp` | `city` | 1 | legion_camp1 | 6 |
| `slavery` | `city` | 1 | slavery | 0 |
| `guild_assassins_guild` | `city` | 3 | assassins_guild → m_assassins_guild → gm_assassins_guild | 0 |
| `guild_thiefs_guild` | `city` | 3 | thieves_guild → m_thieves_guild → gm_thieves_guild | 0 |
| `dark_brotherhood` | `city` | 1 | dark_brotherhood1 | 0 |
| `hinterland_blades` | `city` | 1 | blades1 | 1 |
| `tonenaka` | `city` | 1 | tonenaka | 0 |
| `maormer` | `city` | 1 | maormer_port | 0 |
| `hinterland_unique1` | `city` | 9 | winterhold_college → golden_tower → arc → blue_palace → kings_palace → skar → cidhna_mine → green-sap → ... | 3 |
| `hinterland_unique2` | `city` | 4 | dagoth_ur → vivec_palace → baar_dau → orsinium | 0 |
| `hinterland_jorrvaskr` | `city` | 4 | jorrvaskr1 → jorrvaskr2 → jorrvaskr3 → jorrvaskr4 | 1 |
| `hinterland_info_building_cyr` | `city` | 9 | info_ic → info_colovia → info_nibenay → info_jerall → info_gold_coast → info_west_weald → info_blackwood → info_nibenay_valley → ... | 0 |
| `hinterland_info_building_sky` | `city` | 9 | info_haafingar → info_s_reach → info_hjaalmarch → info_pale → info_winterhold → info_eastmarch → info_whiterun → info_falkreath → ... | 0 |
| `hinterland_info_building_hr` | `city` | 9 | info_hr_reach → info_wrothgar → info_rivenspire → info_stormhaven → info_glenumbra → info_balfiera → info_daggerfall → info_wayrest → ... | 0 |
| `hinterland_info_building_ham` | `city` | 9 | info_alikr → info_totambu → info_bangkorai → info_craglorn → info_dragontail → info_hews_bane → info_helkori → info_c_highlands → ... | 0 |
| `hinterland_info_building_sum` | `city` | 9 | info_alinor → info_lillandril → info_eton_nir → info_shimmerene → info_sunhold → info_skywatch → info_crystal → info_dusk → ... | 0 |
| `hinterland_info_building_val` | `city` | 7 | info_reaper → info_greenshade → info_grahtwood → info_malabal_tor → info_silvenar → info_elden_root → info_falinesti | 0 |
| `hinterland_info_building_els` | `city` | 7 | info_anequina → info_tenmar → info_quin_rawl → info_torval → info_khenarthi → info_rimmen → info_orcrest | 0 |
| `hinterland_info_building_arg` | `city` | 7 | info_bm → info_mukmire → info_shadowfen → info_archon → info_thornmarsh → info_gideon → info_blackrose | 0 |
| `hinterland_info_building_mor` | `city` | 8 | info_velothis → info_valus → info_deshaan → info_arnesia → info_stonefalls → info_east → info_mournhold → info_necrom | 0 |
| `hinterland_info_building_var` | `city` | 9 | info_vvardenfell → info_bitter_coast → info_ascadian → info_west_gash → info_sheogorad → info_zafirbel → info_molag_amur → info_ashlands → ... | 0 |
| `hinterland_info_building_oth` | `city` | 9 | info_hirstaang → info_isinfier → info_felsaad → info_roscrea → info_volkihar → info_telvannis → info_scourge → info_new_orsinium → ... | 0 |
| `city_hall` | `city` | 4 | town_hall → council_chambers → city_hall → mayors_palace | 1 |

---

## 4. 兵種樹 (Unit Tree)

來源：`The_Elder_Scrolls/data/export_descr_unit.txt`（共 **455** 支兵種）

- 兵種分類統計: `infantry/heavy` (125), `infantry/missile` (124), `infantry/spearmen` (44), `cavalry/heavy` (42), `infantry/light` (41), `siege/missile` (30), `cavalry/light` (18), `ship/light` (16), `cavalry/missile` (15)

### 各勢力兵種表

<details><summary><code>aztecs</code>（18 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Ashlanders Merc` | `cavalry/light` | 30/2 | 6/10/4/2/4 | 10 | 650/185 |
| `Ashland Swordsmen Merc` | `infantry/heavy` | 60/1 | 12/4/4/3/4 | 8 | 530/175 |
| `Ashland Watchers` | `cavalry/light` | 30/2 | 8/10/6/5/4 | 14 | 730/245 |
| `Ashland BG` | `cavalry/light` | 24/2 | 6/10/4/2/4 | 12 | 650/185 |
| `Ashland Cavalry` | `cavalry/light` | 30/2 | 6/10/4/2/4 | 12 | 650/185 |
| `Ashland Militia` | `infantry/heavy` | 60/1 | 8/6/4/3/4 | 8 | 550/180 |
| `Ashland Swordsmen` | `infantry/heavy` | 60/1 | 12/4/4/3/4 | 8 | 530/175 |
| `Ashland Javelinmen` | `infantry/missile` | 60/1 | 9/3/3/2/4 | 8 | 200/100 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>byzantium</code>（63 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Falinesty Archers` | `infantry/missile` | 60/1 | 6/4/2/5/0 | 12 | 515/165 |
| `Falinesty Archers Merc` | `infantry/missile` | 60/1 | 5/4/2/5/0 | 12 | 555/180 |
| `Aldmeri Swordsmen` | `infantry/light` | 60/1 | 10/4/8/4/4 | 12 | 560/230 |
| `Aldmeri Halberds` | `infantry/spearmen` | 60/1 | 7/4/8/2/4 | 12 | 540/230 |
| `Aldmeri Heavy Pikemen` | `infantry/spearmen` | 60/1 | 10/4/10/2/0 | 16 | 640/270 |
| `Aldmeri Heavy Swordsmen` | `infantry/heavy` | 60/1 | 11/4/10/3/6 | 16 | 600/250 |
| `Aldmeri Archers` | `infantry/missile` | 60/1 | 5/4/8/3/0 | 12 | 560/200 |
| `Aldmeri Heavy Bowmen` | `infantry/missile` | 60/1 | 8/4/10/3/0 | 16 | 600/220 |
| `Aldmeri Heavy Cavalry` | `cavalry/heavy` | 30/2 | 6/8/10/1/6 | 16 | 840/250 |
| `Aldmeri Cavalry` | `cavalry/light` | 30/2 | 6/4/6/2/5 | 12 | 800/240 |
| `Firsthold Wizards` | `infantry/missile` | 32/1 | 7/3/3/6/0 | 10 | 1800/400 |
| `Sapiarchs` | `infantry/missile` | 32/1 | 12/3/5/4/2 | 12 | 2100/390 |
| `Alinor Wizards` | `infantry/missile` | 8/2 | 17/3/5/5/0 | 10 | 7000/450 |
| `Psijics` | `infantry/missile` | 12/2 | 20/3/5/5/0 | 16 | 9000/500 |
| `Thalmor Justicar` | `infantry/missile` | 28/1 | 8/3/3/6/0 | 16 | 3000/500 |
| `Royal Chosen` | `cavalry/heavy` | 30/2 | 6/8/10/1/6 | 18 | 840/250 |
| `Griffon` | `cavalry/heavy` | 4/10 | 0/0/18/10/5 | 24 | 4050/650 |
| `Valenwood Swordsmen` | `infantry/light` | 60/1 | 7/3/4/4/0 | 12 | 280/100 |
| `Valenwood Spearmen` | `infantry/spearmen` | 60/1 | 6/2/4/2/3 | 12 | 300/110 |
| `Wood Swordsmen` | `infantry/heavy` | 60/1 | 12/4/8/5/1 | 16 | 550/235 |
| `Wood Archers` | `infantry/missile` | 60/1 | 10/3/8/6/0 | 16 | 570/250 |
| `Valenwood Archers` | `infantry/missile` | 60/1 | 5/3/4/3/0 | 12 | 300/105 |
| `Bosmer Archers` | `infantry/missile` | 80/1 | 6/3/0/6/0 | 10 | 590/200 |
| `Wild Hunt` | `cavalry/missile` | 30/1 | 14/10/15/9/0 | 20 | 1650/510 |
| `Valenwood Cavalry` | `cavalry/missile` | 30/1 | 8/7/4/3/0 | 12 | 480/170 |
| `Wood Cavalry` | `cavalry/missile` | 30/1 | 10/10/7/8/0 | 14 | 570/270 |
| `Orgnum` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Orgnum Campaign` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Maormeri MAA Merc` | `infantry/light` | 60/1 | 7/3/6/5/4 | 16 | 520/210 |
| `Maormeri Archers Merc` | `infantry/missile` | 60/1 | 6/4/4/6/0 | 16 | 530/200 |
| `Maormeri Spears Merc` | `infantry/spearmen` | 60/1 | 8/4/6/3/4 | 16 | 540/230 |
| `Sea Vipers` | `infantry/light` | 60/1 | 12/4/6/6/0 | 12 | 520/210 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Umaril` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Umaril Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Aurorians` | `infantry/heavy` | 60/1 | 17/10/10/4/4 | 18 | 700/310 |
| `Ayleid Guardians` | `infantry/heavy` | 60/1 | 11/4/10/3/6 | 18 | 670/310 |
| `Ayleid Liches` | `infantry/missile` | 8/2 | 9/3/5/6/0 | 20 | 6000/500 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `AD Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `AD Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `AD Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 500/150 |
| `galley` | `ship/light` | 20/1 | 13/0/0/7/0 | 8 | 750/150 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |
| `galeon` | `ship/light` | 50/1 | 35/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>custom</code>（74 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Company Swordsmen SK` | `infantry/light` | 60/1 | 8/4/4/6/4 | 14 | 840/210 |
| `Company Billmen SK` | `infantry/spearmen` | 60/1 | 5/7/4/4/4 | 14 | 800/210 |
| `Company Archers SK` | `infantry/missile` | 60/1 | 5/2/4/4/0 | 14 | 840/180 |
| `Elite Falanx SK` | `infantry/spearmen` | 60/1 | 11/4/5/5/0 | 16 | 800/200 |
| `Elite Swordsmen SK` | `infantry/heavy` | 60/1 | 13/6/6/7/6 | 16 | 900/260 |
| `Elite Archers SK` | `infantry/missile` | 60/1 | 7/3/6/7/0 | 16 | 880/220 |
| `Elite Cavalry SK` | `cavalry/heavy` | 30/2 | 7/7/9/3/4 | 16 | 990/410 |
| `Ordinator Men At Arms` | `infantry/heavy` | 60/1 | 13/5/8/5/6 | 18 | 640/210 |
| `Ordinator Spearmen` | `infantry/spearmen` | 60/1 | 9/6/8/4/7 | 18 | 570/220 |
| `Ordinator Zweihandr` | `infantry/heavy` | 60/1 | 18/8/8/15/0 | 18 | 570/220 |
| `Bouyant Armigers` | `infantry/heavy` | 60/1 | 15/6/9/7/6 | 22 | 870/300 |
| `High Ordinators` | `infantry/heavy` | 60/1 | 15/7/8/7/6 | 20 | 760/250 |
| `Vivec Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Necrom Ordinators` | `infantry/heavy` | 60/1 | 13/7/8/8/0 | 18 | 690/235 |
| `Ordinator Archers` | `infantry/missile` | 60/1 | 7/3/8/6/0 | 18 | 520/190 |
| `Ordinator Crossbowmen` | `infantry/missile` | 60/1 | 7/3/8/6/0 | 18 | 540/190 |
| `Ordinator Cavalry` | `cavalry/heavy` | 30/2 | 6/7/8/1/5 | 18 | 790/275 |
| `Hands of Almalexia` | `infantry/heavy` | 6/1 | 34/12/9/20/7 | 22 | 1520/650 |
| `Orgnum` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Maormeri MAA Merc` | `infantry/light` | 60/1 | 7/3/6/5/4 | 16 | 520/210 |
| `Maormeri Archers Merc` | `infantry/missile` | 60/1 | 6/4/4/6/0 | 16 | 530/200 |
| `Maormeri Spears Merc` | `infantry/spearmen` | 60/1 | 8/4/6/3/4 | 16 | 540/230 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Restless League` | `infantry/missile` | 60/1 | 13/5/6/6/4 | 15 | 570/230 |
| `Restless League Archers` | `infantry/missile` | 80/1 | 14/3/6/4/4 | 15 | 570/230 |
| `Dawnguard BG` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard CB` | `infantry/missile` | 60/1 | 6/3/8/2/2 | 16 | 540/190 |
| `Armoured Trolls` | `infantry/heavy` | 8/6 | 18/18/13/12/0 | 18 | 3500/400 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Pelinal` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Pelinal Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Kotn Sergeants` | `infantry/spearmen` | 60/1 | 12/5/6/6/6 | 10 | 670/310 |
| `Knights of the Nine` | `infantry/spearmen` | 60/1 | 13/7/7/7/6 | 10 | 700/310 |
| `Kotn Pilgrims` | `infantry/missile` | 32/1 | 6/3/7/4/0 | 12 | 2000/1000 |
| `Umaril` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Umaril Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Aurorians` | `infantry/heavy` | 60/1 | 17/10/10/4/4 | 18 | 700/310 |
| `Ayleid Guardians` | `infantry/heavy` | 60/1 | 11/4/10/3/6 | 18 | 670/310 |
| `Ayleid Liches` | `infantry/missile` | 8/2 | 9/3/5/6/0 | 20 | 6000/500 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |

</details>

<details><summary><code>denmark</code>（52 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Wrothgarian Orcs Merc` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `Wrothgarian Orcs` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `Stronghold Militia` | `infantry/light` | 80/1 | 10/6/3/6/3 | 12 | 200/140 |
| `Stronghold Archers` | `infantry/missile` | 60/1 | 6/4/3/6/0 | 12 | 515/165 |
| `Orc Shamans` | `infantry/missile` | 8/2 | 10/3/3/5/0 | 14 | 3500/300 |
| `Orcrest Warriors` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 550/165 |
| `Orcrest Warriors Merc` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 600/185 |
| `Falinesty Archers` | `infantry/missile` | 60/1 | 6/4/2/5/0 | 12 | 515/165 |
| `Falinesty Archers Merc` | `infantry/missile` | 60/1 | 5/4/2/5/0 | 12 | 555/180 |
| `Orc Archers` | `infantry/missile` | 60/1 | 4/3/7/4/0 | 16 | 500/140 |
| `Orc Spearmen` | `infantry/spearmen` | 60/1 | 6/6/7/6/4 | 16 | 520/180 |
| `Orc Men At Arms` | `infantry/heavy` | 60/1 | 10/4/7/6/4 | 16 | 540/180 |
| `Orsinium Bodyguard` | `infantry/heavy` | 48/1 | 11/6/10/9/0 | 18 | 590/200 |
| `Orsinium Warriors` | `infantry/heavy` | 60/1 | 12/5/8/6/4 | 18 | 600/240 |
| `Orsinium Heavy Warriors` | `infantry/heavy` | 60/1 | 14/4/8/7/0 | 18 | 600/270 |
| `Orsinium Halberds` | `infantry/heavy` | 60/1 | 13/6/8/8/0 | 18 | 600/250 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Merc Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Merc Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Merc Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Merc Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Merc Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Merc Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Merc Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `OR Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `OR Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `OR Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/180 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/180 |

</details>

<details><summary><code>egypt</code>（50 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Orcrest Warriors` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 550/165 |
| `Orcrest Warriors Merc` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 600/185 |
| `Elsweyr Bodyguard` | `cavalry/heavy` | 24/2 | 10/10/8/5/0 | 18 | 650/215 |
| `Elsweyr Peasant Spearmen` | `infantry/spearmen` | 80/1 | 5/5/2/4/1 | 8 | 280/95 |
| `Elsweyr Peasant Archers` | `infantry/missile` | 80/1 | 3/3/2/3/0 | 8 | 260/75 |
| `Elsweyr Peasant Throwers` | `infantry/missile` | 80/1 | 5/3/2/4/1 | 8 | 250/70 |
| `Nomad Archers Merc` | `infantry/missile` | 80/1 | 5/3/2/5/0 | 10 | 410/155 |
| `Khajiit Mage` | `infantry/missile` | 8/2 | 10/3/5/4/0 | 12 | 4500/300 |
| `Sandguard` | `infantry/heavy` | 60/1 | 10/5/6/6/2 | 18 | 530/220 |
| `Twohanded Sandguard` | `infantry/heavy` | 60/1 | 12/6/6/6/0 | 18 | 540/195 |
| `Anequina Guard Spearmen` | `infantry/spearmen` | 60/1 | 7/5/5/6/2 | 15 | 470/170 |
| `Anequina Guard Swordsmen` | `infantry/heavy` | 60/1 | 9/4/5/5/2 | 15 | 490/170 |
| `Anequina Guard Cavalry` | `cavalry/heavy` | 30/2 | 8/6/6/4/0 | 15 | 520/285 |
| `Anequina Spearmen Cavalry` | `cavalry/heavy` | 30/2 | 6/10/6/2/2 | 15 | 500/265 |
| `Desert Raiders` | `cavalry/heavy` | 30/2 | 10/6/2/6/0 | 12 | 480/285 |
| `Anequina Guard Bowmen` | `infantry/missile` | 60/1 | 5/3/5/2/2 | 15 | 400/150 |
| `Anequina Sench Bowmen` | `cavalry/missile` | 30/1 | 7/2/6/4/0 | 15 | 500/245 |
| `Desert Bowmen` | `cavalry/missile` | 30/2 | 8/2/2/6/0 | 12 | 490/290 |
| `Orgnum` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Orgnum Campaign` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Maormeri MAA Merc` | `infantry/light` | 60/1 | 7/3/6/5/4 | 16 | 520/210 |
| `Maormeri Archers Merc` | `infantry/missile` | 60/1 | 6/4/4/6/0 | 16 | 530/200 |
| `Maormeri Spears Merc` | `infantry/spearmen` | 60/1 | 8/4/6/3/4 | 16 | 540/230 |
| `Sea Vipers` | `infantry/light` | 60/1 | 12/4/6/6/0 | 12 | 520/210 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Blackwood Swordsmen` | `infantry/heavy` | 48/1 | 13/4/8/4/4 | 16 | 540/200 |
| `Blackwood Heavy Swordsmen` | `infantry/heavy` | 48/1 | 15/5/8/5/0 | 16 | 560/220 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `ES Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `ES Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `ES Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/180 |
| `merc dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 500/150 |

</details>

<details><summary><code>england</code>（71 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Townguard Spearmen` | `infantry/spearmen` | 80/1 | 5/5/3/3/3 | 13 | 150/100 |
| `Townguard Swordsmen` | `infantry/light` | 80/1 | 8/3/3/4/3 | 13 | 200/130 |
| `Auxilly Halberds` | `infantry/spearmen` | 60/1 | 7/6/6/4/6 | 14 | 540/240 |
| `Company Swordsmen` | `infantry/light` | 60/1 | 8/4/4/6/4 | 14 | 540/210 |
| `Company Billmen` | `infantry/spearmen` | 60/1 | 5/7/4/4/4 | 14 | 500/210 |
| `Elite Falanx` | `infantry/spearmen` | 60/1 | 11/4/5/5/0 | 16 | 670/200 |
| `Elite Swordsmen` | `infantry/heavy` | 60/1 | 13/6/6/7/6 | 16 | 600/260 |
| `Elite Archers` | `infantry/missile` | 60/1 | 7/3/6/7/0 | 16 | 580/220 |
| `Ebonheart Guard` | `infantry/heavy` | 60/1 | 10/4/5/4/8 | 18 | 600/220 |
| `Empire Billmen` | `infantry/spearmen` | 60/1 | 6/6/4/4/4 | 10 | 450/190 |
| `Empire Swordsmen` | `infantry/light` | 60/1 | 10/4/4/6/4 | 10 | 500/200 |
| `Auxilly Swordsmen` | `infantry/heavy` | 60/1 | 10/4/6/6/6 | 14 | 560/240 |
| `Legion Swordsmen` | `infantry/heavy` | 60/1 | 12/5/8/7/5 | 18 | 600/260 |
| `Legion Knights` | `infantry/heavy` | 60/1 | 20/7/8/15/0 | 18 | 600/260 |
| `Blades Swordsmen` | `infantry/heavy` | 6/5 | 34/12/9/27/0 | 20 | 1520/650 |
| `Auxilly Archers` | `infantry/missile` | 60/1 | 5/2/6/6/0 | 14 | 560/200 |
| `Company Archers` | `infantry/missile` | 60/1 | 5/2/4/4/0 | 14 | 540/180 |
| `Legion Archers` | `infantry/missile` | 60/1 | 6/3/8/7/0 | 18 | 580/220 |
| `Townguard Lancers` | `cavalry/light` | 30/2 | 4/6/3/2/3 | 13 | 600/280 |
| `Legion Cavalry` | `cavalry/heavy` | 30/2 | 6/7/10/4/3 | 18 | 690/410 |
| `Elite Cavalry` | `cavalry/heavy` | 30/2 | 7/7/9/3/4 | 16 | 690/410 |
| `TE Bodyguard` | `cavalry/heavy` | 24/2 | 6/7/10/7/3 | 18 | 700/200 |
| `Imperial Mage` | `infantry/missile` | 32/1 | 6/3/7/4/0 | 12 | 2000/1000 |
| `Archane Mage` | `infantry/missile` | 8/2 | 15/3/5/4/0 | 20 | 7000/1200 |
| `Blades Campaign` | `infantry/heavy` | 6/5 | 34/12/9/27/0 | 20 | 1520/650 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Dawnguard BG` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard CB` | `infantry/missile` | 60/1 | 6/3/8/2/2 | 16 | 540/190 |
| `Armoured Trolls` | `infantry/heavy` | 8/6 | 18/18/13/12/0 | 18 | 3500/400 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Blackwood Swordsmen` | `infantry/heavy` | 48/1 | 13/4/8/4/4 | 16 | 540/200 |
| `Blackwood Heavy Swordsmen` | `infantry/heavy` | 48/1 | 15/5/8/5/0 | 16 | 560/220 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Pelinal` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Pelinal Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Kotn Sergeants` | `infantry/spearmen` | 60/1 | 12/5/6/6/6 | 10 | 670/310 |
| `Knights of the Nine` | `infantry/spearmen` | 60/1 | 13/7/7/7/6 | 10 | 700/310 |
| `Kotn Pilgrims` | `infantry/missile` | 32/1 | 6/3/7/4/0 | 12 | 2000/1000 |
| `Roscrea Warriors` | `infantry/heavy` | 48/1 | 12/5/5/5/5 | 14 | 550/130 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `EP Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `EP Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `EP Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 5 | 850/275 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |
| `galeon` | `ship/light` | 50/1 | 35/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>france</code>（47 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Falinesty Archers` | `infantry/missile` | 60/1 | 6/4/2/5/0 | 12 | 515/165 |
| `Falinesty Archers Merc` | `infantry/missile` | 60/1 | 5/4/2/5/0 | 12 | 555/180 |
| `Valenwood Swordsmen` | `infantry/light` | 60/1 | 7/3/4/4/0 | 12 | 280/100 |
| `Valenwood Spearmen` | `infantry/spearmen` | 60/1 | 6/2/4/2/3 | 12 | 300/110 |
| `Wood Swordsmen` | `infantry/heavy` | 60/1 | 12/4/8/5/1 | 16 | 550/235 |
| `Valenwood Warriors` | `infantry/missile` | 60/1 | 13/3/10/9/0 | 18 | 860/260 |
| `Wood Archers` | `infantry/missile` | 60/1 | 10/3/8/6/0 | 16 | 570/250 |
| `Valenwood Archers` | `infantry/missile` | 60/1 | 5/3/4/3/0 | 12 | 300/105 |
| `Bosmer Archers` | `infantry/missile` | 80/1 | 6/3/0/6/0 | 10 | 590/200 |
| `Valenwood Bodyguard` | `cavalry/missile` | 24/1 | 12/8/8/8/0 | 18 | 570/230 |
| `Valenwood Warriors Cav` | `cavalry/missile` | 30/1 | 12/8/8/8/0 | 18 | 570/230 |
| `Wild Hunt` | `cavalry/missile` | 30/1 | 14/10/15/9/0 | 20 | 1650/510 |
| `Valenwood Cavalry` | `cavalry/missile` | 30/1 | 8/7/4/3/0 | 12 | 480/170 |
| `Wood Cavalry` | `cavalry/missile` | 30/1 | 10/10/7/8/0 | 14 | 570/270 |
| `Wood Sench` | `cavalry/heavy` | 30/2 | 8/6/7/6/1 | 14 | 500/240 |
| `Orgnum` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Orgnum Campaign` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Maormeri MAA Merc` | `infantry/light` | 60/1 | 7/3/6/5/4 | 16 | 520/210 |
| `Maormeri Archers Merc` | `infantry/missile` | 60/1 | 6/4/4/6/0 | 16 | 530/200 |
| `Maormeri Spears Merc` | `infantry/spearmen` | 60/1 | 8/4/6/3/4 | 16 | 540/230 |
| `Sea Vipers` | `infantry/light` | 60/1 | 12/4/6/6/0 | 12 | 520/210 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Umaril` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Umaril Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Aurorians` | `infantry/heavy` | 60/1 | 17/10/10/4/4 | 18 | 700/310 |
| `Ayleid Guardians` | `infantry/heavy` | 60/1 | 11/4/10/3/6 | 18 | 670/310 |
| `Ayleid Liches` | `infantry/missile` | 8/2 | 9/3/5/6/0 | 20 | 6000/500 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/180 |
| `merc dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 500/150 |

</details>

<details><summary><code>hre</code>（20 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Mehrunes Dagon` | `cavalry/missile` | 4/12 | 0/0/22/0/20 | 18 | 10000/2000 |
| `Mehrunes Dagon AI` | `cavalry/missile` | 6/1 | 0/0/5/5/0 | 18 | 10000/2000 |
| `Xivilai` | `infantry/heavy` | 50/2 | 23/10/6/14/0 | 20 | 2800/400 |
| `Daedroths` | `infantry/heavy` | 12/7 | 20/15/8/8/0 | 26 | 3500/800 |
| `Dremora Kerl Mage` | `infantry/missile` | 32/1 | 6/3/3/5/0 | 14 | 1900/800 |
| `Scamps` | `infantry/missile` | 32/1 | 3/3/0/3/0 | 4 | 100/20 |
| `Mithic Dawn Soldier` | `infantry/light` | 80/1 | 10/4/8/6/0 | 14 | 210/225 |
| `Dremora Kaitiff Heavy` | `infantry/heavy` | 60/1 | 16/6/8/4/2 | 18 | 780/325 |
| `Dremora Kaitiff` | `infantry/heavy` | 60/1 | 14/4/8/8/0 | 18 | 660/325 |
| `Dremora Kaitiff Halberd` | `infantry/heavy` | 60/1 | 15/7/5/5/5 | 18 | 660/325 |
| `Dremora Kinval Axe` | `infantry/heavy` | 60/1 | 17/10/10/4/4 | 20 | 790/425 |
| `Dremora Valkinaz` | `infantry/heavy` | 60/1 | 20/10/10/8/0 | 20 | 1020/350 |
| `Dremora Kinval` | `infantry/heavy` | 60/1 | 13/7/8/8/4 | 20 | 720/350 |
| `Dremora Kinval Heavy` | `infantry/heavy` | 60/1 | 15/8/10/6/3 | 20 | 720/350 |
| `Dremora Kinriv` | `infantry/heavy` | 48/1 | 20/10/10/8/4 | 22 | 1020/450 |
| `Dremora Kinval Archer` | `infantry/missile` | 60/1 | 5/3/8/4/0 | 18 | 720/350 |
| `Mithic Dawn Archers` | `infantry/missile` | 80/1 | 5/3/6/4/0 | 16 | 570/250 |
| `OB Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `OB Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `OB Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |

</details>

<details><summary><code>hungary</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Telvanni Men At Arms` | `infantry/heavy` | 60/1 | 11/4/6/2/7 | 15 | 570/190 |
| `Telvanni Spellwrights` | `infantry/missile` | 32/1 | 7/3/6/3/0 | 12 | 2000/1000 |
| `Telvanni Mage` | `infantry/missile` | 32/1 | 5/3/6/6/0 | 15 | 900/300 |
| `Masters Of Mage` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 22 | 9000/700 |
| `Telvanni Wizards` | `infantry/missile` | 8/2 | 15/3/4/5/0 | 14 | 6000/500 |
| `Telvanni Spearmen` | `infantry/spearmen` | 60/1 | 7/6/6/3/7 | 15 | 550/190 |
| `Telvanni Cavalry` | `cavalry/heavy` | 30/2 | 6/10/6/1/6 | 15 | 650/210 |
| `Telvanni BG` | `cavalry/heavy` | 24/2 | 6/10/6/3/4 | 18 | 650/210 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Roscrea Warriors` | `infantry/heavy` | 48/1 | 12/5/5/5/5 | 14 | 550/130 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>milan</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Ordinator Men At Arms` | `infantry/heavy` | 60/1 | 13/5/8/5/6 | 18 | 640/210 |
| `Ordinator Spearmen` | `infantry/spearmen` | 60/1 | 9/6/8/4/7 | 18 | 570/220 |
| `Ordinator Zweihandr` | `infantry/heavy` | 60/1 | 18/8/8/15/0 | 18 | 570/220 |
| `Bouyant Armigers` | `infantry/heavy` | 60/1 | 15/6/9/7/6 | 22 | 870/300 |
| `High Ordinators` | `infantry/heavy` | 60/1 | 15/7/8/7/6 | 20 | 760/250 |
| `Vivec Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Necrom Ordinators` | `infantry/heavy` | 60/1 | 13/7/8/8/0 | 18 | 690/235 |
| `Ordinator Archers` | `infantry/missile` | 60/1 | 7/3/8/6/0 | 18 | 520/190 |
| `Ordinator Crossbowmen` | `infantry/missile` | 60/1 | 7/3/8/6/0 | 18 | 540/190 |
| `Ordinator Cavalry` | `cavalry/heavy` | 30/2 | 6/7/8/1/5 | 18 | 790/275 |
| `Ordinator BG` | `cavalry/heavy` | 24/2 | 6/7/8/1/5 | 18 | 790/275 |
| `Hands of Almalexia` | `infantry/heavy` | 6/1 | 34/12/9/20/7 | 22 | 1520/650 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>mongols</code>（65 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Yeomen` | `cavalry/heavy` | 30/2 | 7/7/6/3/5 | 12 | 410/160 |
| `Free Company` | `infantry/missile` | 80/1 | 6/3/5/5/2 | 12 | 510/160 |
| `BE Townguard Swordsmen` | `infantry/light` | 80/1 | 8/4/4/3/3 | 12 | 210/160 |
| `BE Townguard Billmen` | `infantry/spearmen` | 80/1 | 6/6/4/3/3 | 12 | 200/160 |
| `Dismounted High Rock Spearmen` | `infantry/heavy` | 60/1 | 14/4/6/8/0 | 14 | 580/260 |
| `Dismounted High Rock Halberds` | `infantry/heavy` | 60/1 | 10/5/6/6/0 | 14 | 480/200 |
| `BE Townguard Crossbowmen` | `infantry/missile` | 80/1 | 5/3/4/2/3 | 14 | 210/160 |
| `Dismounted High Rock Knights` | `infantry/heavy` | 60/1 | 10/4/6/5/3 | 14 | 470/200 |
| `Dismounted Breton Knights` | `infantry/heavy` | 48/1 | 12/5/10/2/5 | 18 | 650/225 |
| `High Rock Archers` | `infantry/missile` | 60/1 | 4/2/6/5/0 | 14 | 580/200 |
| `High Rock Knights` | `cavalry/heavy` | 30/2 | 7/7/6/3/4 | 14 | 900/300 |
| `Breton Knights` | `cavalry/heavy` | 24/2 | 5/10/9/5/5 | 18 | 700/250 |
| `Breton Masters` | `infantry/missile` | 8/2 | 12/3/5/4/0 | 10 | 5000/625 |
| `Breton Mage AP` | `infantry/missile` | 32/1 | 5/3/2/3/0 | 4 | 1100/400 |
| `Wayrest Guard` | `infantry/heavy` | 60/1 | 11/4/7/5/4 | 18 | 600/270 |
| `Wayrest Pikemen` | `infantry/spearmen` | 60/1 | 9/3/7/2/0 | 18 | 400/200 |
| `Wayrest Archers` | `infantry/missile` | 60/1 | 5/2/7/2/0 | 18 | 580/200 |
| `Wayrest Cavalry` | `cavalry/heavy` | 30/2 | 8/9/7/3/4 | 18 | 650/250 |
| `Knights of the Rose` | `cavalry/heavy` | 30/2 | 7/10/9/5/5 | 22 | 790/360 |
| `Wrothgarian Orcs Merc` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `Restless League` | `infantry/missile` | 60/1 | 13/5/6/6/4 | 15 | 570/230 |
| `Restless League Archers` | `infantry/missile` | 80/1 | 14/3/6/4/4 | 15 | 570/230 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Merc Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Merc Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Merc Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Merc Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Merc Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Merc Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Merc Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `BE Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `BE Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `BE Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 5 | 850/275 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>moors</code>（61 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Wrothgarian Orcs Merc` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `HM Bodyguards` | `cavalry/heavy` | 24/2 | 10/5/8/7/0 | 16 | 680/295 |
| `Dismounted Redguard Guards` | `infantry/heavy` | 48/1 | 12/5/8/7/0 | 16 | 510/270 |
| `Rg Warriors` | `infantry/heavy` | 60/1 | 10/5/4/6/4 | 14 | 400/140 |
| `Rg Nomad Swordsmen` | `infantry/light` | 80/1 | 6/3/2/6/0 | 8 | 180/110 |
| `Rg Spearmen` | `infantry/spearmen` | 60/1 | 5/3/4/8/4 | 14 | 410/150 |
| `Rg Archers` | `infantry/missile` | 60/1 | 5/3/4/3/0 | 14 | 400/105 |
| `Rg Nomad Archers` | `infantry/missile` | 80/1 | 4/4/2/4/0 | 8 | 160/90 |
| `Rg Nomad Knights` | `cavalry/light` | 30/2 | 4/6/2/6/0 | 8 | 460/180 |
| `Alikr Warriors` | `cavalry/light` | 30/2 | 11/7/6/4/0 | 15 | 510/240 |
| `Alikr Warriors Merc` | `cavalry/light` | 30/2 | 11/7/6/4/0 | 15 | 510/240 |
| `Dismounted Alikr Warriors` | `infantry/light` | 60/1 | 9/2/3/5/0 | 15 | 260/100 |
| `Dismounted Alikr Warriors Merc` | `infantry/light` | 60/1 | 9/2/3/5/0 | 15 | 260/100 |
| `Abibon-Gorah Knights` | `cavalry/heavy` | 30/2 | 8/7/9/4/5 | 17 | 680/280 |
| `Forebears Swordsmen` | `infantry/heavy` | 60/1 | 13/5/4/9/4 | 17 | 500/200 |
| `Knights of the Moon` | `infantry/heavy` | 60/1 | 15/5/8/5/6 | 20 | 700/260 |
| `Ra Gada` | `infantry/heavy` | 60/1 | 16/5/8/7/6 | 20 | 750/290 |
| `Forebears Pikemen` | `infantry/spearmen` | 60/1 | 9/3/5/4/0 | 17 | 400/180 |
| `Forebears Archers` | `infantry/missile` | 60/1 | 6/4/4/4/4 | 17 | 500/180 |
| `Knights of the Horn` | `cavalry/heavy` | 30/2 | 9/6/9/4/5 | 20 | 680/280 |
| `Restless League` | `infantry/missile` | 60/1 | 13/5/6/6/4 | 15 | 570/230 |
| `Restless League Archers` | `infantry/missile` | 80/1 | 14/3/6/4/4 | 15 | 570/230 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Merc Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Merc Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Merc Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Merc Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Merc Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Merc Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Merc Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `RG Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `RG Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `RG Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `galley` | `ship/light` | 20/1 | 13/0/0/7/0 | 8 | 750/150 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 5 | 1150/300 |

</details>

<details><summary><code>normans</code>（54 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Sadras Spearmen` | `infantry/spearmen` | 60/1 | 7/5/7/5/5 | 17 | 550/220 |
| `Sadras Men At Arms` | `infantry/heavy` | 60/1 | 11/5/7/4/5 | 17 | 530/220 |
| `Sadras Pikemen` | `infantry/spearmen` | 60/1 | 9/3/7/3/0 | 17 | 570/180 |
| `Sadras Avengers` | `infantry/heavy` | 60/1 | 15/5/9/8/0 | 18 | 670/240 |
| `Narsis Guard` | `infantry/spearmen` | 60/1 | 10/5/9/5/3 | 20 | 650/225 |
| `Sadras Crossbows` | `infantry/missile` | 60/1 | 5/2/7/4/0 | 17 | 500/190 |
| `Sadras Archers` | `infantry/missile` | 60/1 | 6/3/7/4/0 | 17 | 500/190 |
| `Sadras Agents` | `infantry/missile` | 60/1 | 6/3/10/6/0 | 18 | 650/190 |
| `Dunmer Cavalry` | `cavalry/light` | 30/2 | 5/8/4/2/4 | 12 | 650/185 |
| `Sadras Cavalry` | `cavalry/heavy` | 30/2 | 7/10/7/3/5 | 17 | 670/250 |
| `Sadras Cavalry Archers` | `cavalry/missile` | 30/1 | 8/2/7/4/0 | 17 | 660/250 |
| `Sadras BG` | `cavalry/heavy` | 24/2 | 7/10/7/3/5 | 18 | 670/250 |
| `Sadras Mages-Agents` | `infantry/missile` | 32/1 | 8/3/6/6/0 | 12 | 2000/1000 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Dawnguard BG` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard CB` | `infantry/missile` | 60/1 | 6/3/8/2/2 | 16 | 540/190 |
| `Armoured Trolls` | `infantry/heavy` | 8/6 | 18/18/13/12/0 | 18 | 3500/400 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Roscrea Warriors` | `infantry/heavy` | 48/1 | 12/5/5/5/5 | 14 | 550/130 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>papal_states</code>（57 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Skyrim Mercs` | `infantry/light` | 60/1 | 7/3/4/4/0 | 10 | 280/100 |
| `Companions` | `infantry/heavy` | 60/1 | 14/4/8/5/7 | 20 | 670/280 |
| `Winterhold Mage` | `infantry/missile` | 32/1 | 6/3/4/4/0 | 8 | 1500/700 |
| `Unblooded` | `infantry/light` | 80/1 | 7/5/4/3/0 | 8 | 300/130 |
| `Stormcloacks Sw` | `infantry/light` | 80/1 | 8/4/4/2/3 | 10 | 400/130 |
| `Stormcloacks Th` | `infantry/light` | 80/1 | 9/4/4/2/0 | 10 | 420/160 |
| `Armoured Stormcloacks Spearmen` | `infantry/spearmen` | 60/1 | 7/4/6/3/4 | 13 | 490/170 |
| `Armoured Stormcloacks Swordsmen` | `infantry/heavy` | 60/1 | 12/6/6/3/4 | 13 | 485/220 |
| `Bone-Breakers` | `infantry/heavy` | 60/1 | 13/4/8/4/5 | 16 | 560/250 |
| `Snow-Hammers` | `infantry/heavy` | 60/1 | 17/4/9/5/0 | 16 | 550/230 |
| `Stormblades` | `infantry/heavy` | 60/1 | 13/5/10/5/3 | 18 | 620/250 |
| `Stormlords` | `infantry/heavy` | 48/1 | 15/5/10/3/6 | 18 | 630/215 |
| `Stormcloacks Bowmen` | `infantry/missile` | 80/1 | 4/3/4/2/0 | 10 | 360/130 |
| `Armoured Stormcloacks Bowmen` | `infantry/missile` | 60/1 | 7/3/7/2/0 | 12 | 420/160 |
| `Ice-Veins` | `infantry/missile` | 60/1 | 9/3/8/3/0 | 16 | 510/160 |
| `Patrol` | `cavalry/light` | 30/2 | 4/6/4/2/1 | 10 | 600/260 |
| `Stormcloack Horsearchers` | `cavalry/missile` | 30/1 | 7/2/5/4/1 | 12 | 600/270 |
| `Mounted Nobles` | `cavalry/heavy` | 30/2 | 9/7/10/3/2 | 18 | 650/290 |
| `Blades Campaign` | `infantry/heavy` | 6/5 | 34/12/9/27/0 | 20 | 1520/650 |
| `Dawnguard BG` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard CB` | `infantry/missile` | 60/1 | 6/3/8/2/2 | 16 | 540/190 |
| `Armoured Trolls` | `infantry/heavy` | 8/6 | 18/18/13/12/0 | 18 | 3500/400 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Roscrea Warriors` | `infantry/heavy` | 48/1 | 12/5/5/5/5 | 14 | 550/130 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `SK Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `SK Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `SK Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 5 | 570/150 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 8 | 500/150 |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 8 | 730/200 |

</details>

<details><summary><code>poland</code>（51 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Redoran Swordsmen` | `infantry/heavy` | 60/1 | 12/4/7/4/6 | 16 | 570/220 |
| `Defenders Of Faith` | `infantry/heavy` | 60/1 | 14/4/7/5/0 | 18 | 600/220 |
| `Redoran Women` | `infantry/heavy` | 60/1 | 12/5/7/5/0 | 16 | 530/190 |
| `Redoran Spearmen` | `infantry/spearmen` | 60/1 | 9/6/7/6/5 | 16 | 570/220 |
| `Redoran Warmasters` | `infantry/heavy` | 60/1 | 15/4/10/8/0 | 20 | 640/240 |
| `Redoran Crossbowmen` | `infantry/missile` | 60/1 | 7/2/7/5/0 | 16 | 540/190 |
| `Redoran Cavalry` | `cavalry/heavy` | 30/2 | 8/10/7/4/4 | 16 | 770/250 |
| `Redoran Watchers` | `cavalry/light` | 30/2 | 6/10/6/3/4 | 18 | 770/300 |
| `Redoran Bodyguard` | `cavalry/heavy` | 24/2 | 12/7/7/4/4 | 18 | 700/235 |
| `Bouyant Armigers` | `infantry/heavy` | 60/1 | 15/6/9/7/6 | 22 | 870/300 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Dawnguard BG` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard CB` | `infantry/missile` | 60/1 | 6/3/8/2/2 | 16 | 540/190 |
| `Armoured Trolls` | `infantry/heavy` | 8/6 | 18/18/13/12/0 | 18 | 3500/400 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Roscrea Warriors` | `infantry/heavy` | 48/1 | 12/5/5/5/5 | 14 | 550/130 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>portugal</code>（26 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Akhulahan` | `cavalry/missile` | 4/12 | 0/0/22/0/20 | 18 | 10000/2000 |
| `Corprus Lame` | `infantry/heavy` | 32/3 | 16/12/3/5/7 | 18 | 900/200 |
| `Corprus Stalker` | `infantry/light` | 100/1 | 4/2/3/3/3 | 5 | 210/70 |
| `Ash Zombies` | `infantry/light` | 100/1 | 8/3/0/9/0 | 10 | 280/70 |
| `Dreamers` | `infantry/light` | 100/1 | 6/3/4/0/4 | 8 | 200/30 |
| `Ash Spawn 2h` | `infantry/heavy` | 60/2 | 9/6/0/0/5 | 15 | 250/100 |
| `Dagoth Spearmen` | `infantry/spearmen` | 60/1 | 7/6/8/4/6 | 17 | 580/290 |
| `Dagoth Swordsmen` | `infantry/heavy` | 60/1 | 12/5/8/1/6 | 17 | 560/300 |
| `DA Bodyguard` | `infantry/heavy` | 48/1 | 10/4/8/4/6 | 17 | 560/300 |
| `Dagoth Ur Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Dagoth Ur` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Ash Slaves` | `infantry/missile` | 32/1 | 5/3/3/2/0 | 8 | 1100/400 |
| `Ash Spawn` | `infantry/missile` | 8/2 | 10/3/0/0/5 | 10 | 3000/400 |
| `Dagoth Mage` | `infantry/missile` | 32/1 | 7/3/6/5/0 | 10 | 2000/1000 |
| `Ash Ghouls` | `infantry/missile` | 32/1 | 7/3/4/5/0 | 10 | 1500/700 |
| `Ascended Sleepers` | `infantry/missile` | 8/2 | 15/3/5/5/0 | 20 | 7000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>russia</code>（55 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Slaves Javelins Merc` | `infantry/missile` | 60/1 | 5/3/1/6/3 | 8 | 90/40 |
| `Slaves Spearmen Merc` | `infantry/spearmen` | 80/1 | 7/3/1/5/1 | 6 | 70/25 |
| `Slaves Lumbermen Merc` | `infantry/light` | 80/1 | 7/6/1/5/0 | 8 | 75/50 |
| `Slaves Archers Merc` | `infantry/missile` | 60/1 | 6/3/1/5/0 | 6 | 100/40 |
| `Lilmothits` | `infantry/missile` | 60/1 | 5/3/1/6/3 | 8 | 290/80 |
| `Argonian Militia` | `infantry/spearmen` | 80/1 | 7/3/1/5/1 | 8 | 270/50 |
| `Argonian Lumbermen` | `infantry/light` | 80/1 | 7/6/1/5/0 | 8 | 275/100 |
| `Argonian Swordsmen` | `infantry/light` | 60/1 | 10/4/4/5/3 | 12 | 500/140 |
| `Argonian Men At Arms` | `infantry/heavy` | 60/1 | 8/4/5/4/5 | 14 | 500/160 |
| `Argonian Spearmen` | `infantry/spearmen` | 60/1 | 6/6/5/4/5 | 12 | 480/140 |
| `An-Xileel Invaders` | `infantry/heavy` | 60/1 | 13/4/6/6/5 | 16 | 620/160 |
| `An-Xileel Skirmishers` | `infantry/heavy` | 60/1 | 9/5/7/7/0 | 16 | 600/225 |
| `Slave Hunters` | `infantry/heavy` | 60/1 | 15/6/7/9/0 | 18 | 560/100 |
| `Argonian Bodyguard` | `infantry/heavy` | 60/1 | 15/6/7/9/0 | 18 | 560/100 |
| `Dark Brotherhood` | `infantry/heavy` | 48/1 | 17/6/6/6/0 | 18 | 495/200 |
| `Argonian Zweihander` | `infantry/light` | 60/1 | 9/3/4/4/0 | 16 | 400/200 |
| `Db Archers` | `infantry/missile` | 60/1 | 9/5/6/5/0 | 18 | 460/225 |
| `Argonian Archers` | `infantry/missile` | 60/1 | 6/3/1/5/0 | 8 | 300/80 |
| `Argonian Archers Ambush` | `infantry/missile` | 60/1 | 7/4/1/5/0 | 13 | 330/100 |
| `Argonian Cavalry` | `cavalry/light` | 30/2 | 6/8/4/5/0 | 13 | 540/200 |
| `Argonian Cav Javelinmen` | `cavalry/missile` | 30/1 | 8/3/4/1/5 | 14 | 550/200 |
| `Hist Priest` | `infantry/missile` | 32/1 | 6/3/3/4/0 | 8 | 1700/550 |
| `Orgnum` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Orgnum Campaign` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Maormeri MAA Merc` | `infantry/light` | 60/1 | 7/3/6/5/4 | 16 | 520/210 |
| `Maormeri Archers Merc` | `infantry/missile` | 60/1 | 6/4/4/6/0 | 16 | 530/200 |
| `Maormeri Spears Merc` | `infantry/spearmen` | 60/1 | 8/4/6/3/4 | 16 | 540/230 |
| `Sea Vipers` | `infantry/light` | 60/1 | 12/4/6/6/0 | 12 | 520/210 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Blackwood Swordsmen` | `infantry/heavy` | 48/1 | 13/4/8/4/4 | 16 | 540/200 |
| `Blackwood Heavy Swordsmen` | `infantry/heavy` | 48/1 | 15/5/8/5/0 | 16 | 560/220 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `AG Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `AG Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `AG Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 5 | 850/275 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |

</details>

<details><summary><code>saxons</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Merc Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Merc Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Merc Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Merc Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Merc Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Merc Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Merc Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Necromancers BG` | `infantry/missile` | 28/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 8 | 570/150 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/180 |

</details>

<details><summary><code>scotland</code>（67 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Skyrim Mercs` | `infantry/light` | 60/1 | 7/3/4/4/0 | 10 | 280/100 |
| `Arrow in the Knee Sw` | `infantry/light` | 80/1 | 8/4/4/2/3 | 10 | 400/130 |
| `Arrow in the Knee Th` | `infantry/light` | 80/1 | 9/4/4/2/0 | 10 | 420/160 |
| `Steel Armor Spearmen` | `infantry/spearmen` | 60/1 | 6/6/6/4/4 | 13 | 430/170 |
| `Steel Armor Swordsmen` | `infantry/heavy` | 60/1 | 14/4/6/6/0 | 13 | 580/220 |
| `Iron Armor Zweihander` | `infantry/heavy` | 60/1 | 16/4/8/2/0 | 16 | 580/250 |
| `Iron Armor Swordsmen` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Nordplate Warriors` | `infantry/heavy` | 60/1 | 15/4/10/12/0 | 18 | 600/250 |
| `Companions` | `infantry/heavy` | 60/1 | 14/4/8/5/7 | 20 | 670/280 |
| `Skyrim Huscarles` | `infantry/heavy` | 48/1 | 12/5/10/3/6 | 18 | 630/215 |
| `Arrow in the Knee Bowmen` | `infantry/missile` | 80/1 | 4/3/4/2/0 | 10 | 360/130 |
| `Iron Armor Bowmen` | `infantry/missile` | 60/1 | 6/3/8/2/0 | 16 | 510/160 |
| `Aitk Lancers` | `cavalry/light` | 30/2 | 4/6/4/2/1 | 10 | 600/260 |
| `Nordplate Cavalry` | `cavalry/heavy` | 30/2 | 8/7/10/5/0 | 18 | 690/290 |
| `Winterhold Mage` | `infantry/missile` | 32/1 | 6/3/4/4/0 | 8 | 1500/700 |
| `Company Swordsmen SK` | `infantry/light` | 60/1 | 8/4/4/6/4 | 14 | 840/210 |
| `Company Billmen SK` | `infantry/spearmen` | 60/1 | 5/7/4/4/4 | 14 | 800/210 |
| `Company Archers SK` | `infantry/missile` | 60/1 | 5/2/4/4/0 | 14 | 840/180 |
| `Elite Falanx SK` | `infantry/spearmen` | 60/1 | 11/4/5/5/0 | 16 | 800/200 |
| `Elite Swordsmen SK` | `infantry/heavy` | 60/1 | 13/6/6/7/6 | 16 | 900/260 |
| `Elite Archers SK` | `infantry/missile` | 60/1 | 7/3/6/7/0 | 16 | 880/220 |
| `Elite Cavalry SK` | `cavalry/heavy` | 30/2 | 7/7/9/3/4 | 16 | 990/410 |
| `Wrothgarian Orcs Merc` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `Blades Campaign` | `infantry/heavy` | 6/5 | 34/12/9/27/0 | 20 | 1520/650 |
| `Dawnguard BG` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard CB` | `infantry/missile` | 60/1 | 6/3/8/2/2 | 16 | 540/190 |
| `Armoured Trolls` | `infantry/heavy` | 8/6 | 18/18/13/12/0 | 18 | 3500/400 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Roscrea Warriors` | `infantry/heavy` | 48/1 | 12/5/5/5/5 | 14 | 550/130 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `SK Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `SK Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `SK Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `ladya` | `ship/light` | 30/1 | 10/0/0/4/0 | 5 | 570/150 |
| `longboat` | `ship/light` | 20/1 | 8/0/0/5/0 | 8 | 500/150 |
| `dragon boat` | `ship/light` | 30/1 | 12/0/0/10/0 | 8 | 730/200 |

</details>

<details><summary><code>sicily</code>（46 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Ebonheart Guard` | `infantry/heavy` | 60/1 | 10/4/5/4/8 | 18 | 600/220 |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Hlaalu Spearmen` | `infantry/spearmen` | 60/1 | 8/3/6/6/6 | 15 | 570/220 |
| `Hlaalu Men At Arms` | `infantry/heavy` | 60/1 | 12/4/6/6/5 | 15 | 570/220 |
| `Hlaalu Nobles` | `infantry/heavy` | 60/1 | 15/5/9/9/0 | 18 | 640/240 |
| `Kings Guard` | `infantry/heavy` | 48/1 | 13/5/8/6/4 | 20 | 590/225 |
| `Hlaalu Crossbows` | `infantry/missile` | 60/1 | 7/2/6/5/0 | 15 | 540/190 |
| `Hlaalu Archers` | `infantry/missile` | 60/1 | 6/3/6/5/0 | 15 | 520/190 |
| `Hlaalu Cavalry` | `cavalry/heavy` | 30/2 | 7/10/6/5/4 | 15 | 770/250 |
| `Hlaalu Cavalry Archers` | `cavalry/missile` | 30/1 | 7/2/6/4/0 | 15 | 780/250 |
| `Hlaalu BG` | `cavalry/heavy` | 24/2 | 6/10/6/3/4 | 18 | 770/250 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>slave</code>（289 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Townguard Spearmen` | `infantry/spearmen` | 80/1 | 5/5/3/3/3 | 13 | 150/100 |
| `Townguard Swordsmen` | `infantry/light` | 80/1 | 8/3/3/4/3 | 13 | 200/130 |
| `Elite Falanx` | `infantry/spearmen` | 60/1 | 11/4/5/5/0 | 16 | 670/200 |
| `Ebonheart Guard` | `infantry/heavy` | 60/1 | 10/4/5/4/8 | 18 | 600/220 |
| `Legion Swordsmen` | `infantry/heavy` | 60/1 | 12/5/8/7/5 | 18 | 600/260 |
| `Townguard Lancers` | `cavalry/light` | 30/2 | 4/6/3/2/3 | 13 | 600/280 |
| `Legion Cavalry` | `cavalry/heavy` | 30/2 | 6/7/10/4/3 | 18 | 690/410 |
| `Elite Cavalry` | `cavalry/heavy` | 30/2 | 7/7/9/3/4 | 16 | 690/410 |
| `TE Bodyguard` | `cavalry/heavy` | 24/2 | 6/7/10/7/3 | 18 | 700/200 |
| `Skyrim Mercs` | `infantry/light` | 60/1 | 7/3/4/4/0 | 10 | 280/100 |
| `Arrow in the Knee Sw` | `infantry/light` | 80/1 | 8/4/4/2/3 | 10 | 400/130 |
| `Arrow in the Knee Th` | `infantry/light` | 80/1 | 9/4/4/2/0 | 10 | 420/160 |
| `Steel Armor Spearmen` | `infantry/spearmen` | 60/1 | 6/6/6/4/4 | 13 | 430/170 |
| `Steel Armor Swordsmen` | `infantry/heavy` | 60/1 | 14/4/6/6/0 | 13 | 580/220 |
| `Iron Armor Swordsmen` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Companions` | `infantry/heavy` | 60/1 | 14/4/8/5/7 | 20 | 670/280 |
| `Arrow in the Knee Bowmen` | `infantry/missile` | 80/1 | 4/3/4/2/0 | 10 | 360/130 |
| `Aitk Lancers` | `cavalry/light` | 30/2 | 4/6/4/2/1 | 10 | 600/260 |
| `Nordplate Cavalry` | `cavalry/heavy` | 30/2 | 8/7/10/5/0 | 18 | 690/290 |
| `Company Swordsmen SK` | `infantry/light` | 60/1 | 8/4/4/6/4 | 14 | 840/210 |
| `Company Billmen SK` | `infantry/spearmen` | 60/1 | 5/7/4/4/4 | 14 | 800/210 |
| `Company Archers SK` | `infantry/missile` | 60/1 | 5/2/4/4/0 | 14 | 840/180 |
| `Elite Falanx SK` | `infantry/spearmen` | 60/1 | 11/4/5/5/0 | 16 | 800/200 |
| `Elite Swordsmen SK` | `infantry/heavy` | 60/1 | 13/6/6/7/6 | 16 | 900/260 |
| `Elite Archers SK` | `infantry/missile` | 60/1 | 7/3/6/7/0 | 16 | 880/220 |
| `Elite Cavalry SK` | `cavalry/heavy` | 30/2 | 7/7/9/3/4 | 16 | 990/410 |
| `Unblooded` | `infantry/light` | 80/1 | 7/5/4/3/0 | 8 | 300/130 |
| `Stormcloacks Sw` | `infantry/light` | 80/1 | 8/4/4/2/3 | 10 | 400/130 |
| `Stormcloacks Th` | `infantry/light` | 80/1 | 9/4/4/2/0 | 10 | 420/160 |
| `Armoured Stormcloacks Spearmen` | `infantry/spearmen` | 60/1 | 7/4/6/3/4 | 13 | 490/170 |
| `Armoured Stormcloacks Swordsmen` | `infantry/heavy` | 60/1 | 12/6/6/3/4 | 13 | 485/220 |
| `Bone-Breakers` | `infantry/heavy` | 60/1 | 13/4/8/4/5 | 16 | 560/250 |
| `Snow-Hammers` | `infantry/heavy` | 60/1 | 17/4/9/5/0 | 16 | 550/230 |
| `Stormblades` | `infantry/heavy` | 60/1 | 13/5/10/5/3 | 18 | 620/250 |
| `Stormlords` | `infantry/heavy` | 48/1 | 15/5/10/3/6 | 18 | 630/215 |
| `Stormcloacks Bowmen` | `infantry/missile` | 80/1 | 4/3/4/2/0 | 10 | 360/130 |
| `Armoured Stormcloacks Bowmen` | `infantry/missile` | 60/1 | 7/3/7/2/0 | 12 | 420/160 |
| `Ice-Veins` | `infantry/missile` | 60/1 | 9/3/8/3/0 | 16 | 510/160 |
| `Patrol` | `cavalry/light` | 30/2 | 4/6/4/2/1 | 10 | 600/260 |
| `Stormcloack Horsearchers` | `cavalry/missile` | 30/1 | 7/2/5/4/1 | 12 | 600/270 |
| `Mounted Nobles` | `cavalry/heavy` | 30/2 | 9/7/10/3/2 | 18 | 650/290 |
| `Yeomen` | `cavalry/heavy` | 30/2 | 7/7/6/3/5 | 12 | 410/160 |
| `Free Company` | `infantry/missile` | 80/1 | 6/3/5/5/2 | 12 | 510/160 |
| `BE Townguard Swordsmen` | `infantry/light` | 80/1 | 8/4/4/3/3 | 12 | 210/160 |
| `BE Townguard Billmen` | `infantry/spearmen` | 80/1 | 6/6/4/3/3 | 12 | 200/160 |
| `Dismounted High Rock Spearmen` | `infantry/heavy` | 60/1 | 14/4/6/8/0 | 14 | 580/260 |
| `Dismounted High Rock Halberds` | `infantry/heavy` | 60/1 | 10/5/6/6/0 | 14 | 480/200 |
| `BE Townguard Crossbowmen` | `infantry/missile` | 80/1 | 5/3/4/2/3 | 14 | 210/160 |
| `Dismounted High Rock Knights` | `infantry/heavy` | 60/1 | 10/4/6/5/3 | 14 | 470/200 |
| `Dismounted Breton Knights` | `infantry/heavy` | 48/1 | 12/5/10/2/5 | 18 | 650/225 |
| `High Rock Archers` | `infantry/missile` | 60/1 | 4/2/6/5/0 | 14 | 580/200 |
| `Breton Knights` | `cavalry/heavy` | 24/2 | 5/10/9/5/5 | 18 | 700/250 |
| `Dismounted Daggerfall Bowmen` | `infantry/missile` | 60/1 | 5/2/7/5/0 | 18 | 580/220 |
| `Knights of the Dragon` | `cavalry/heavy` | 30/2 | 9/6/9/5/5 | 22 | 790/360 |
| `Wayrest Pikemen` | `infantry/spearmen` | 60/1 | 9/3/7/2/0 | 18 | 400/200 |
| `Knights of the Rose` | `cavalry/heavy` | 30/2 | 7/10/9/5/5 | 22 | 790/360 |
| `Wrothgarian Orcs Merc` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `Wrothgarian Orcs` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `Stronghold Militia` | `infantry/light` | 80/1 | 10/6/3/6/3 | 12 | 200/140 |
| `Stronghold Archers` | `infantry/missile` | 60/1 | 6/4/3/6/0 | 12 | 515/165 |
| `Orc Shamans` | `infantry/missile` | 8/2 | 10/3/3/5/0 | 14 | 3500/300 |
| `Orcrest Warriors` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 550/165 |
| `Orcrest Warriors Merc` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 600/185 |
| `Falinesty Archers` | `infantry/missile` | 60/1 | 6/4/2/5/0 | 12 | 515/165 |
| `Falinesty Archers Merc` | `infantry/missile` | 60/1 | 5/4/2/5/0 | 12 | 555/180 |
| `Orc Archers` | `infantry/missile` | 60/1 | 4/3/7/4/0 | 16 | 500/140 |
| `Orc Spearmen` | `infantry/spearmen` | 60/1 | 6/6/7/6/4 | 16 | 520/180 |
| `Orc Men At Arms` | `infantry/heavy` | 60/1 | 10/4/7/6/4 | 16 | 540/180 |
| `Rg Warriors` | `infantry/heavy` | 60/1 | 10/5/4/6/4 | 14 | 400/140 |
| `Rg Nomad Swordsmen` | `infantry/light` | 80/1 | 6/3/2/6/0 | 8 | 180/110 |
| `Rg Spearmen` | `infantry/spearmen` | 60/1 | 5/3/4/8/4 | 14 | 410/150 |
| `Rg Archers` | `infantry/missile` | 60/1 | 5/3/4/3/0 | 14 | 400/105 |
| `Rg Nomad Archers` | `infantry/missile` | 80/1 | 4/4/2/4/0 | 8 | 160/90 |
| `Rg Cavalry` | `cavalry/light` | 30/2 | 4/6/2/6/0 | 14 | 460/180 |
| `Rg Nomad Knights` | `cavalry/light` | 30/2 | 4/6/2/6/0 | 8 | 460/180 |
| `Alikr Warriors` | `cavalry/light` | 30/2 | 11/7/6/4/0 | 15 | 510/240 |
| `Alikr Warriors Merc` | `cavalry/light` | 30/2 | 11/7/6/4/0 | 15 | 510/240 |
| `Dismounted Alikr Warriors` | `infantry/light` | 60/1 | 9/2/3/5/0 | 15 | 260/100 |
| `Dismounted Alikr Warriors Merc` | `infantry/light` | 60/1 | 9/2/3/5/0 | 15 | 260/100 |
| `Forebears Pikemen` | `infantry/spearmen` | 60/1 | 9/3/5/4/0 | 17 | 400/180 |
| `Crownbearers Warriors` | `infantry/heavy` | 60/1 | 12/4/5/6/4 | 17 | 450/200 |
| `Crowned Spearmen` | `infantry/spearmen` | 60/1 | 7/6/5/8/4 | 17 | 450/200 |
| `Crowned Warriors Halberd` | `infantry/heavy` | 60/1 | 14/6/3/8/2 | 17 | 460/200 |
| `Crowned Knights` | `cavalry/heavy` | 30/2 | 13/6/6/3/4 | 17 | 800/290 |
| `Aldmeri Swordsmen` | `infantry/light` | 60/1 | 10/4/8/4/4 | 12 | 560/230 |
| `Aldmeri Halberds` | `infantry/spearmen` | 60/1 | 7/4/8/2/4 | 12 | 540/230 |
| `Aldmeri Archers` | `infantry/missile` | 60/1 | 5/4/8/3/0 | 12 | 560/200 |
| `Aldmeri Heavy Bowmen` | `infantry/missile` | 60/1 | 8/4/10/3/0 | 16 | 600/220 |
| `Aldmeri Cavalry` | `cavalry/light` | 30/2 | 6/4/6/2/5 | 12 | 800/240 |
| `Psijics` | `infantry/missile` | 12/2 | 20/3/5/5/0 | 16 | 9000/500 |
| `Valenwood Swordsmen` | `infantry/light` | 60/1 | 7/3/4/4/0 | 12 | 280/100 |
| `Valenwood Spearmen` | `infantry/spearmen` | 60/1 | 6/2/4/2/3 | 12 | 300/110 |
| `Wood Swordsmen` | `infantry/heavy` | 60/1 | 12/4/8/5/1 | 16 | 550/235 |
| `Valenwood Warriors` | `infantry/missile` | 60/1 | 13/3/10/9/0 | 18 | 860/260 |
| `Wood Archers` | `infantry/missile` | 60/1 | 10/3/8/6/0 | 16 | 570/250 |
| `Valenwood Archers` | `infantry/missile` | 60/1 | 5/3/4/3/0 | 12 | 300/105 |
| `Bosmer Archers` | `infantry/missile` | 80/1 | 6/3/0/6/0 | 10 | 590/200 |
| `Valenwood Bodyguard` | `cavalry/missile` | 24/1 | 12/8/8/8/0 | 18 | 570/230 |
| `Valenwood Warriors Cav` | `cavalry/missile` | 30/1 | 12/8/8/8/0 | 18 | 570/230 |
| `Wild Hunt` | `cavalry/missile` | 30/1 | 14/10/15/9/0 | 20 | 1650/510 |
| `Valenwood Cavalry` | `cavalry/missile` | 30/1 | 8/7/4/3/0 | 12 | 480/170 |
| `Wood Cavalry` | `cavalry/missile` | 30/1 | 10/10/7/8/0 | 14 | 570/270 |
| `Wood Sench` | `cavalry/heavy` | 30/2 | 8/6/7/6/1 | 14 | 500/240 |
| `Elsweyr Bodyguard` | `cavalry/heavy` | 24/2 | 10/10/8/5/0 | 18 | 650/215 |
| `Elsweyr Peasant Spearmen` | `infantry/spearmen` | 80/1 | 5/5/2/4/1 | 8 | 280/95 |
| `Elsweyr Peasant Archers` | `infantry/missile` | 80/1 | 3/3/2/3/0 | 8 | 260/75 |
| `Elsweyr Peasant Throwers` | `infantry/missile` | 80/1 | 5/3/2/4/1 | 8 | 250/70 |
| `Nomad Archers Merc` | `infantry/missile` | 80/1 | 5/3/2/5/0 | 10 | 410/155 |
| `Khajiit Mage` | `infantry/missile` | 8/2 | 10/3/5/4/0 | 12 | 4500/300 |
| `Khajiit Lumbermen` | `infantry/light` | 80/1 | 10/5/0/6/0 | 10 | 420/110 |
| `Dagi-Rath Javelinmen` | `infantry/missile` | 80/1 | 6/1/0/3/0 | 8 | 300/100 |
| `Om-Rath Archers` | `infantry/missile` | 80/1 | 5/2/0/7/0 | 10 | 590/180 |
| `Pelletine Guard Swordsmen` | `infantry/heavy` | 60/1 | 10/4/4/5/2 | 15 | 450/150 |
| `Pelletine Guard Cavalry` | `cavalry/heavy` | 30/2 | 6/7/4/2/3 | 15 | 500/185 |
| `Pelletine Guard Bowmen` | `infantry/missile` | 60/1 | 6/4/4/4/0 | 15 | 400/150 |
| `Pelletine Sench Bowmen` | `cavalry/missile` | 30/1 | 7/2/5/4/0 | 15 | 500/245 |
| `Sandguard` | `infantry/heavy` | 60/1 | 10/5/6/6/2 | 18 | 530/220 |
| `Twohanded Sandguard` | `infantry/heavy` | 60/1 | 12/6/6/6/0 | 18 | 540/195 |
| `Anequina Guard Swordsmen` | `infantry/heavy` | 60/1 | 9/4/5/5/2 | 15 | 490/170 |
| `Anequina Guard Cavalry` | `cavalry/heavy` | 30/2 | 8/6/6/4/0 | 15 | 520/285 |
| `Anequina Spearmen Cavalry` | `cavalry/heavy` | 30/2 | 6/10/6/2/2 | 15 | 500/265 |
| `Desert Raiders` | `cavalry/heavy` | 30/2 | 10/6/2/6/0 | 12 | 480/285 |
| `Anequina Guard Bowmen` | `infantry/missile` | 60/1 | 5/3/5/2/2 | 15 | 400/150 |
| `Anequina Sench Bowmen` | `cavalry/missile` | 30/1 | 7/2/6/4/0 | 15 | 500/245 |
| `Desert Bowmen` | `cavalry/missile` | 30/2 | 8/2/2/6/0 | 12 | 490/290 |
| `Slaves Javelins Merc` | `infantry/missile` | 60/1 | 5/3/1/6/3 | 8 | 90/40 |
| `Slaves Spearmen Merc` | `infantry/spearmen` | 80/1 | 7/3/1/5/1 | 6 | 70/25 |
| `Slaves Lumbermen Merc` | `infantry/light` | 80/1 | 7/6/1/5/0 | 8 | 75/50 |
| `Slaves Archers Merc` | `infantry/missile` | 60/1 | 6/3/1/5/0 | 6 | 100/40 |
| `Lilmothits` | `infantry/missile` | 60/1 | 5/3/1/6/3 | 8 | 290/80 |
| `Argonian Militia` | `infantry/spearmen` | 80/1 | 7/3/1/5/1 | 8 | 270/50 |
| `Argonian Lumbermen` | `infantry/light` | 80/1 | 7/6/1/5/0 | 8 | 275/100 |
| `Argonian Archers` | `infantry/missile` | 60/1 | 6/3/1/5/0 | 8 | 300/80 |
| `Argonian Archers Ambush` | `infantry/missile` | 60/1 | 7/4/1/5/0 | 13 | 330/100 |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Hlaalu Spearmen` | `infantry/spearmen` | 60/1 | 8/3/6/6/6 | 15 | 570/220 |
| `Hlaalu Men At Arms` | `infantry/heavy` | 60/1 | 12/4/6/6/5 | 15 | 570/220 |
| `Hlaalu Crossbows` | `infantry/missile` | 60/1 | 7/2/6/5/0 | 15 | 540/190 |
| `Hlaalu Archers` | `infantry/missile` | 60/1 | 6/3/6/5/0 | 15 | 520/190 |
| `Hlaalu Cavalry` | `cavalry/heavy` | 30/2 | 7/10/6/5/4 | 15 | 770/250 |
| `Hlaalu Cavalry Archers` | `cavalry/missile` | 30/1 | 7/2/6/4/0 | 15 | 780/250 |
| `Hlaalu BG` | `cavalry/heavy` | 24/2 | 6/10/6/3/4 | 18 | 770/250 |
| `Telvanni Men At Arms` | `infantry/heavy` | 60/1 | 11/4/6/2/7 | 15 | 570/190 |
| `Telvanni Spearmen` | `infantry/spearmen` | 60/1 | 7/6/6/3/7 | 15 | 550/190 |
| `Telvanni Cavalry` | `cavalry/heavy` | 30/2 | 6/10/6/1/6 | 15 | 650/210 |
| `Telvanni BG` | `cavalry/heavy` | 24/2 | 6/10/6/3/4 | 18 | 650/210 |
| `Redoran Swordsmen` | `infantry/heavy` | 60/1 | 12/4/7/4/6 | 16 | 570/220 |
| `Redoran Spearmen` | `infantry/spearmen` | 60/1 | 9/6/7/6/5 | 16 | 570/220 |
| `Redoran Crossbowmen` | `infantry/missile` | 60/1 | 7/2/7/5/0 | 16 | 540/190 |
| `Redoran Cavalry` | `cavalry/heavy` | 30/2 | 8/10/7/4/4 | 16 | 770/250 |
| `Dres Light Swordsmen` | `infantry/light` | 80/1 | 9/3/5/4/0 | 12 | 460/160 |
| `Dres Bowmen` | `infantry/missile` | 80/1 | 5/3/4/2/0 | 12 | 530/170 |
| `Dres Men At Arms` | `infantry/heavy` | 60/1 | 11/4/7/3/6 | 15 | 570/220 |
| `Dres Spearmen` | `infantry/spearmen` | 60/1 | 7/6/7/4/6 | 15 | 570/220 |
| `Dres Javelinmen` | `infantry/missile` | 60/1 | 9/3/7/2/6 | 15 | 550/150 |
| `Dres Cavalry` | `cavalry/heavy` | 30/2 | 6/10/7/2/6 | 15 | 830/275 |
| `Dres BG` | `cavalry/heavy` | 24/2 | 6/10/7/2/6 | 18 | 830/275 |
| `Ordinator Spearmen` | `infantry/spearmen` | 60/1 | 9/6/8/4/7 | 18 | 570/220 |
| `Sadras Spearmen` | `infantry/spearmen` | 60/1 | 7/5/7/5/5 | 17 | 550/220 |
| `Sadras Men At Arms` | `infantry/heavy` | 60/1 | 11/5/7/4/5 | 17 | 530/220 |
| `Sadras Pikemen` | `infantry/spearmen` | 60/1 | 9/3/7/3/0 | 17 | 570/180 |
| `Sadras Avengers` | `infantry/heavy` | 60/1 | 15/5/9/8/0 | 18 | 670/240 |
| `Narsis Guard` | `infantry/spearmen` | 60/1 | 10/5/9/5/3 | 20 | 650/225 |
| `Sadras Crossbows` | `infantry/missile` | 60/1 | 5/2/7/4/0 | 17 | 500/190 |
| `Sadras Archers` | `infantry/missile` | 60/1 | 6/3/7/4/0 | 17 | 500/190 |
| `Sadras Agents` | `infantry/missile` | 60/1 | 6/3/10/6/0 | 18 | 650/190 |
| `Dunmer Cavalry` | `cavalry/light` | 30/2 | 5/8/4/2/4 | 12 | 650/185 |
| `Sadras Cavalry` | `cavalry/heavy` | 30/2 | 7/10/7/3/5 | 17 | 670/250 |
| `Sadras Cavalry Archers` | `cavalry/missile` | 30/1 | 8/2/7/4/0 | 17 | 660/250 |
| `Sadras BG` | `cavalry/heavy` | 24/2 | 7/10/7/3/5 | 18 | 670/250 |
| `Sadras Mages-Agents` | `infantry/missile` | 32/1 | 8/3/6/6/0 | 12 | 2000/1000 |
| `Ashlanders Merc` | `cavalry/light` | 30/2 | 6/10/4/2/4 | 10 | 650/185 |
| `Ashland Swordsmen Merc` | `infantry/heavy` | 60/1 | 12/4/4/3/4 | 8 | 530/175 |
| `Ashland Watchers` | `cavalry/light` | 30/2 | 8/10/6/5/4 | 14 | 730/245 |
| `Ashland BG` | `cavalry/light` | 24/2 | 6/10/4/2/4 | 12 | 650/185 |
| `Ashland Cavalry` | `cavalry/light` | 30/2 | 6/10/4/2/4 | 12 | 650/185 |
| `Ashland Militia` | `infantry/heavy` | 60/1 | 8/6/4/3/4 | 8 | 550/180 |
| `Ashland Swordsmen` | `infantry/heavy` | 60/1 | 12/4/4/3/4 | 8 | 530/175 |
| `Ashland Javelinmen` | `infantry/missile` | 60/1 | 9/3/3/2/4 | 8 | 200/100 |
| `Dreamers` | `infantry/light` | 100/1 | 6/3/4/0/4 | 8 | 200/30 |
| `Ash Spawn 2h` | `infantry/heavy` | 60/2 | 9/6/0/0/5 | 15 | 250/100 |
| `Ash Spawn` | `infantry/missile` | 8/2 | 10/3/0/0/5 | 10 | 3000/400 |
| `Orgnum` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Orgnum Campaign` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Maormeri MAA Merc` | `infantry/light` | 60/1 | 7/3/6/5/4 | 16 | 520/210 |
| `Maormeri Archers Merc` | `infantry/missile` | 60/1 | 6/4/4/6/0 | 16 | 530/200 |
| `Maormeri Spears Merc` | `infantry/spearmen` | 60/1 | 8/4/6/3/4 | 16 | 540/230 |
| `Sea Vipers` | `infantry/light` | 60/1 | 12/4/6/6/0 | 12 | 520/210 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Restless League` | `infantry/missile` | 60/1 | 13/5/6/6/4 | 15 | 570/230 |
| `Restless League Archers` | `infantry/missile` | 80/1 | 14/3/6/4/4 | 15 | 570/230 |
| `Dawnguard BG` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard` | `infantry/heavy` | 60/1 | 12/4/8/5/5 | 16 | 570/230 |
| `Dawnguard CB` | `infantry/missile` | 60/1 | 6/3/8/2/2 | 16 | 540/190 |
| `Armoured Trolls` | `infantry/heavy` | 8/6 | 18/18/13/12/0 | 18 | 3500/400 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Blackwood Swordsmen` | `infantry/heavy` | 48/1 | 13/4/8/4/4 | 16 | 540/200 |
| `Blackwood Heavy Swordsmen` | `infantry/heavy` | 48/1 | 15/5/8/5/0 | 16 | 560/220 |
| `Skaal Warriors` | `infantry/light` | 60/1 | 14/6/6/5/0 | 16 | 450/130 |
| `Skaal` | `infantry/missile` | 60/1 | 7/4/2/3/0 | 16 | 410/100 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Pelinal` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Pelinal Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Kotn Sergeants` | `infantry/spearmen` | 60/1 | 12/5/6/6/6 | 10 | 670/310 |
| `Knights of the Nine` | `infantry/spearmen` | 60/1 | 13/7/7/7/6 | 10 | 700/310 |
| `Kotn Pilgrims` | `infantry/missile` | 32/1 | 6/3/7/4/0 | 12 | 2000/1000 |
| `Umaril` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Umaril Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Aurorians` | `infantry/heavy` | 60/1 | 17/10/10/4/4 | 18 | 700/310 |
| `Ayleid Guardians` | `infantry/heavy` | 60/1 | 11/4/10/3/6 | 18 | 670/310 |
| `Ayleid Liches` | `infantry/missile` | 8/2 | 9/3/5/6/0 | 20 | 6000/500 |
| `Roscrea Warriors` | `infantry/heavy` | 48/1 | 12/5/5/5/5 | 14 | 550/130 |
| `Rebels` | `infantry/light` | 80/1 | 4/3/2/2/2 | 6 | 100/50 |
| `Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Merc Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Merc Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Merc Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Merc Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Merc Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Merc Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Merc Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Necromancers BG` | `infantry/missile` | 28/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Dremora Kaitiff Heavy` | `infantry/heavy` | 60/1 | 16/6/8/4/2 | 18 | 780/325 |
| `pirate ship` | `ship/light` | 20/1 | 10/0/0/10/0 | 8 | 570/150 |
| `merc galley` | `ship/light` | 20/1 | 8/0/0/7/0 | 8 | 520/180 |
| `merc cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/180 |
| `merc dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 500/150 |

</details>

<details><summary><code>spain</code>（66 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Wrothgarian Orcs Merc` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `HM Bodyguards` | `cavalry/heavy` | 24/2 | 10/5/8/7/0 | 16 | 680/295 |
| `Dismounted Redguard Guards` | `infantry/heavy` | 48/1 | 12/5/8/7/0 | 16 | 510/270 |
| `Rg Warriors` | `infantry/heavy` | 60/1 | 10/5/4/6/4 | 14 | 400/140 |
| `Rg Nomad Swordsmen` | `infantry/light` | 80/1 | 6/3/2/6/0 | 8 | 180/110 |
| `Rg Spearmen` | `infantry/spearmen` | 60/1 | 5/3/4/8/4 | 14 | 410/150 |
| `Rg Nomad Archers` | `infantry/missile` | 80/1 | 4/4/2/4/0 | 8 | 160/90 |
| `Rg Cavalry` | `cavalry/light` | 30/2 | 4/6/2/6/0 | 14 | 460/180 |
| `Rg Nomad Knights` | `cavalry/light` | 30/2 | 4/6/2/6/0 | 8 | 460/180 |
| `Alikr Warriors` | `cavalry/light` | 30/2 | 11/7/6/4/0 | 15 | 510/240 |
| `Alikr Warriors Merc` | `cavalry/light` | 30/2 | 11/7/6/4/0 | 15 | 510/240 |
| `Dismounted Alikr Warriors` | `infantry/light` | 60/1 | 9/2/3/5/0 | 15 | 260/100 |
| `Dismounted Alikr Warriors Merc` | `infantry/light` | 60/1 | 9/2/3/5/0 | 15 | 260/100 |
| `Abibon-Gorah Knights` | `cavalry/heavy` | 30/2 | 8/7/9/4/5 | 17 | 680/280 |
| `Crownbearers Warriors` | `infantry/heavy` | 60/1 | 12/4/5/6/4 | 17 | 450/200 |
| `Crowned Spearmen` | `infantry/spearmen` | 60/1 | 7/6/5/8/4 | 17 | 450/200 |
| `Crowned Warriors Halberd` | `infantry/heavy` | 60/1 | 14/6/3/8/2 | 17 | 460/200 |
| `Crowned Knights` | `cavalry/heavy` | 30/2 | 13/6/6/3/4 | 17 | 800/290 |
| `Knights of the True Horn` | `cavalry/heavy` | 30/2 | 9/6/9/4/5 | 20 | 680/280 |
| `Katafractaries` | `cavalry/heavy` | 30/2 | 10/10/10/6/7 | 19 | 1500/320 |
| `Restless League` | `infantry/missile` | 60/1 | 13/5/6/6/4 | 15 | 570/230 |
| `Restless League Archers` | `infantry/missile` | 80/1 | 14/3/6/4/4 | 15 | 570/230 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Pelinal` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Pelinal Campaign` | `infantry/heavy` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Kotn Sergeants` | `infantry/spearmen` | 60/1 | 12/5/6/6/6 | 10 | 670/310 |
| `Knights of the Nine` | `infantry/spearmen` | 60/1 | 13/7/7/7/6 | 10 | 700/310 |
| `Kotn Pilgrims` | `infantry/missile` | 32/1 | 6/3/7/4/0 | 12 | 2000/1000 |
| `Merc Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Merc Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Merc Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Merc Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Merc Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Merc Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Merc Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `RG Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `RG Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `RG Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `dhow` | `ship/light` | 20/1 | 5/0/0/6/0 | 8 | 470/150 |
| `galley` | `ship/light` | 20/1 | 13/0/0/7/0 | 8 | 750/150 |
| `galleass` | `ship/light` | 40/1 | 26/0/0/20/0 | 5 | 1150/300 |

</details>

<details><summary><code>timurids</code>（45 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Danmer Mercs` | `infantry/heavy` | 60/1 | 12/4/5/3/4 | 12 | 530/175 |
| `Danmer Militia` | `infantry/spearmen` | 60/1 | 5/5/4/1/4 | 11 | 200/140 |
| `Danmer Bowmen` | `infantry/missile` | 60/1 | 4/3/4/4/0 | 11 | 200/150 |
| `Siltstriders` | `cavalry/heavy` | 4/6 | 10/9/5/7/0 | 30 | 2400/700 |
| `Dres Raiders` | `infantry/light` | 60/1 | 16/7/7/5/0 | 16 | 570/220 |
| `Dres Light Swordsmen` | `infantry/light` | 80/1 | 9/3/5/4/0 | 12 | 460/160 |
| `Dres Bowmen` | `infantry/missile` | 80/1 | 5/3/4/2/0 | 12 | 530/170 |
| `Dres Men At Arms` | `infantry/heavy` | 60/1 | 11/4/7/3/6 | 15 | 570/220 |
| `Dres Spearmen` | `infantry/spearmen` | 60/1 | 7/6/7/4/6 | 15 | 570/220 |
| `Dres Javelinmen` | `infantry/missile` | 60/1 | 9/3/7/2/6 | 15 | 550/150 |
| `Dres Cavalry` | `cavalry/heavy` | 30/2 | 6/10/7/2/6 | 15 | 830/275 |
| `Dres BG` | `cavalry/heavy` | 24/2 | 6/10/7/2/6 | 18 | 830/275 |
| `Dres Wizards` | `infantry/missile` | 8/2 | 13/3/5/5/0 | 18 | 7000/500 |
| `Sotha Sil Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Sotha Sil Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Custom` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Galyn Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Mecinar Campaign` | `infantry/missile` | 8/1 | 10/3/10/5/0 | 26 | 3000/500 |
| `Factotum Swords` | `infantry/heavy` | 60/1 | 10/2/10/7/3 | 22 | 700/300 |
| `Factotum CB` | `infantry/missile` | 60/1 | 5/2/10/7/0 | 22 | 720/300 |
| `Factotum Mage` | `infantry/missile` | 28/1 | 10/3/7/5/0 | 26 | 3000/500 |
| `Imperfect` | `infantry/heavy` | 6/8 | 22/15/13/12/0 | 26 | 5000/1600 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Blackwood Swordsmen` | `infantry/heavy` | 48/1 | 13/4/8/4/4 | 16 | 540/200 |
| `Blackwood Heavy Swordsmen` | `infantry/heavy` | 48/1 | 15/5/8/5/0 | 16 | 560/220 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `DA Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `DA Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `DA Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>turks</code>（52 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Orcrest Warriors` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 550/165 |
| `Orcrest Warriors Merc` | `infantry/heavy` | 60/1 | 10/3/6/6/5 | 16 | 600/185 |
| `Elsweyr Bodyguard` | `cavalry/heavy` | 24/2 | 10/10/8/5/0 | 18 | 650/215 |
| `Elsweyr Peasant Spearmen` | `infantry/spearmen` | 80/1 | 5/5/2/4/1 | 8 | 280/95 |
| `Elsweyr Peasant Archers` | `infantry/missile` | 80/1 | 3/3/2/3/0 | 8 | 260/75 |
| `Elsweyr Peasant Throwers` | `infantry/missile` | 80/1 | 5/3/2/4/1 | 8 | 250/70 |
| `Khajiit Mage` | `infantry/missile` | 8/2 | 10/3/5/4/0 | 12 | 4500/300 |
| `Khajiit Lumbermen` | `infantry/light` | 80/1 | 10/5/0/6/0 | 10 | 420/110 |
| `Tojay-Rath Spearmen` | `infantry/spearmen` | 60/1 | 10/4/8/3/6 | 18 | 590/195 |
| `Moon Archers` | `infantry/missile` | 60/1 | 12/3/7/8/2 | 18 | 630/205 |
| `Dagi-Rath Javelinmen` | `infantry/missile` | 80/1 | 6/1/0/3/0 | 8 | 300/100 |
| `Om-Rath Archers` | `infantry/missile` | 80/1 | 5/2/0/7/0 | 10 | 590/180 |
| `Pelletine Guard Swordsmen` | `infantry/heavy` | 60/1 | 10/4/4/5/2 | 15 | 450/150 |
| `Pelletine Guard Spearmen` | `infantry/spearmen` | 60/1 | 8/6/4/6/2 | 15 | 460/150 |
| `Pelletine Guard Cavalry` | `cavalry/heavy` | 30/2 | 6/7/4/2/3 | 15 | 500/185 |
| `Pelletine Guard Bowmen` | `infantry/missile` | 60/1 | 6/4/4/4/0 | 15 | 400/150 |
| `Pelletine Sench Bowmen` | `cavalry/missile` | 30/1 | 7/2/5/4/0 | 15 | 500/245 |
| `Orgnum` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Orgnum Campaign` | `infantry/light` | 6/5 | 34/12/9/20/7 | 20 | 1520/650 |
| `Maormeri MAA Merc` | `infantry/light` | 60/1 | 7/3/6/5/4 | 16 | 520/210 |
| `Maormeri Archers Merc` | `infantry/missile` | 60/1 | 6/4/4/6/0 | 16 | 530/200 |
| `Maormeri Spears Merc` | `infantry/spearmen` | 60/1 | 8/4/6/3/4 | 16 | 540/230 |
| `Sea Vipers` | `infantry/light` | 60/1 | 12/4/6/6/0 | 12 | 520/210 |
| `Dinieras Campaign` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Swordsmen` | `infantry/heavy` | 60/1 | 15/7/12/8/0 | 26 | 700/300 |
| `Akavir Pikemen` | `infantry/spearmen` | 60/1 | 11/3/7/4/0 | 26 | 720/300 |
| `Akavir Bowmen` | `infantry/missile` | 60/1 | 11/3/8/8/0 | 26 | 670/300 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Blackwood Swordsmen` | `infantry/heavy` | 48/1 | 13/4/8/4/4 | 16 | 540/200 |
| `Blackwood Heavy Swordsmen` | `infantry/heavy` | 48/1 | 15/5/8/5/0 | 16 | 560/220 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `ES Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `ES Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `ES Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `dromon` | `ship/light` | 30/1 | 7/0/0/9/0 | 8 | 500/150 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 5 | 850/275 |
| `holk` | `ship/light` | 30/1 | 11/0/0/12/0 | 8 | 685/225 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |
| `galeon` | `ship/light` | 50/1 | 35/0/0/30/0 | 5 | 1500/350 |

</details>

<details><summary><code>venice</code>（66 支兵種）</summary>

| `type` | 分類 (`category/class`) | 人數/HP | 攻/衝/甲/防/盾 | 士氣 | 徵募費/維護費 |
| :--- | :--- | :--- | :--- | ---: | :--- |
| `Yeomen` | `cavalry/heavy` | 30/2 | 7/7/6/3/5 | 12 | 410/160 |
| `Free Company` | `infantry/missile` | 80/1 | 6/3/5/5/2 | 12 | 510/160 |
| `BE Townguard Swordsmen` | `infantry/light` | 80/1 | 8/4/4/3/3 | 12 | 210/160 |
| `BE Townguard Billmen` | `infantry/spearmen` | 80/1 | 6/6/4/3/3 | 12 | 200/160 |
| `Dismounted High Rock Spearmen` | `infantry/heavy` | 60/1 | 14/4/6/8/0 | 14 | 580/260 |
| `Dismounted High Rock Halberds` | `infantry/heavy` | 60/1 | 10/5/6/6/0 | 14 | 480/200 |
| `BE Townguard Crossbowmen` | `infantry/missile` | 80/1 | 5/3/4/2/3 | 14 | 210/160 |
| `Dismounted High Rock Knights` | `infantry/heavy` | 60/1 | 10/4/6/5/3 | 14 | 470/200 |
| `Dismounted Breton Knights` | `infantry/heavy` | 48/1 | 12/5/10/2/5 | 18 | 650/225 |
| `High Rock Archers` | `infantry/missile` | 60/1 | 4/2/6/5/0 | 14 | 580/200 |
| `High Rock Knights` | `cavalry/heavy` | 30/2 | 7/7/6/3/4 | 14 | 900/300 |
| `Breton Knights` | `cavalry/heavy` | 24/2 | 5/10/9/5/5 | 18 | 700/250 |
| `Breton Masters` | `infantry/missile` | 8/2 | 12/3/5/4/0 | 10 | 5000/625 |
| `Breton Mage AP` | `infantry/missile` | 32/1 | 5/3/2/3/0 | 4 | 1100/400 |
| `Dismounted Daggerfall Guard` | `infantry/heavy` | 60/1 | 10/4/8/4/6 | 18 | 580/240 |
| `Dismounted Daggerfall Pikemen` | `infantry/spearmen` | 60/1 | 9/3/8/2/0 | 18 | 400/200 |
| `Dismounted Daggerfall Bowmen` | `infantry/missile` | 60/1 | 5/2/7/5/0 | 18 | 580/220 |
| `Daggerfall Lances` | `cavalry/heavy` | 30/2 | 9/9/8/3/4 | 18 | 700/280 |
| `Knights of the Dragon` | `cavalry/heavy` | 30/2 | 9/6/9/5/5 | 22 | 790/360 |
| `Breton Mage` | `infantry/missile` | 32/1 | 11/3/3/4/0 | 10 | 1500/590 |
| `Wrothgarian Orcs Merc` | `infantry/light` | 80/1 | 10/6/3/6/0 | 12 | 200/140 |
| `Restless League` | `infantry/missile` | 60/1 | 13/5/6/6/4 | 15 | 570/230 |
| `Restless League Archers` | `infantry/missile` | 80/1 | 14/3/6/4/4 | 15 | 570/230 |
| `Fighters Guild` | `infantry/heavy` | 48/1 | 12/4/7/5/5 | 18 | 610/230 |
| `Fighters Guild Heavy` | `infantry/heavy` | 48/1 | 13/4/8/6/0 | 18 | 640/260 |
| `Knights of the Hour` | `infantry/heavy` | 40/1 | 15/5/8/10/10 | 18 | 900/350 |
| `Mentors` | `infantry/heavy` | 40/1 | 17/4/8/11/6 | 18 | 800/350 |
| `Vigilants` | `infantry/heavy` | 40/1 | 18/5/8/8/9 | 20 | 800/350 |
| `Knights of the Rim` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 18 | 800/350 |
| `Knights of the Lily` | `infantry/heavy` | 40/1 | 14/4/8/8/6 | 16 | 800/350 |
| `Knights of the Iron` | `infantry/heavy` | 40/1 | 18/14/12/10/0 | 18 | 800/350 |
| `Reachmen` | `infantry/light` | 80/1 | 12/6/0/8/0 | 16 | 500/170 |
| `Reachmen Cavalry` | `cavalry/light` | 30/2 | 4/6/4/3/0 | 16 | 600/260 |
| `Briarhearts` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Reachmen Mammoth` | `cavalry/heavy` | 4/1 | 10/9/5/7/0 | 30 | 2400/700 |
| `RB Campaign` | `infantry/missile` | 30/3 | 6/3/3/6/0 | 26 | 1500/700 |
| `Merc Vraseth` | `cavalry/light` | 30/2 | 9/8/10/8/4 | 20 | 950/300 |
| `Merc Garlythi` | `infantry/heavy` | 60/2 | 14/6/10/6/4 | 20 | 900/300 |
| `Merc Lyrezi` | `infantry/heavy` | 60/1 | 16/2/10/7/1 | 20 | 900/300 |
| `Merc Montalion` | `infantry/spearmen` | 60/1 | 10/3/10/2/0 | 20 | 900/300 |
| `Merc Selenu` | `infantry/missile` | 60/3 | 10/3/8/6/0 | 20 | 2000/700 |
| `Merc Khulari` | `infantry/heavy` | 60/1 | 17/7/10/7/0 | 20 | 900/350 |
| `Merc Thrafey` | `infantry/missile` | 60/1 | 9/3/10/7/2 | 20 | 900/190 |
| `Merc Volkihar Swordsmen` | `infantry/heavy` | 60/1 | 14/4/8/6/0 | 14 | 600/260 |
| `Merc Volkihar Mages` | `infantry/missile` | 32/1 | 12/3/7/6/0 | 14 | 2000/500 |
| `Merc Volkihar Lords` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Harkon Campaign` | `infantry/missile` | 8/2 | 18/3/6/7/0 | 14 | 9000/1000 |
| `Merc Zombies` | `infantry/light` | 100/3 | 6/1/3/6/0 | 10 | 150/0 |
| `Merc Skeletons` | `infantry/light` | 100/1 | 7/3/3/2/2 | 10 | 290/0 |
| `Merc Skeleton Archers` | `infantry/missile` | 100/1 | 5/2/6/6/0 | 10 | 290/0 |
| `Merc Gloom Wraiths` | `infantry/heavy` | 60/3 | 11/5/4/5/0 | 10 | 490/0 |
| `Merc Draugr Archers` | `infantry/missile` | 60/1 | 5/2/5/4/0 | 10 | 500/0 |
| `Merc Draugr Infantry` | `infantry/heavy` | 60/1 | 9/3/5/3/4 | 10 | 490/0 |
| `Merc Draugr Spearmen` | `infantry/spearmen` | 60/1 | 6/5/5/5/4 | 9 | 500/0 |
| `Merc Liches` | `infantry/missile` | 8/2 | 16/3/5/5/0 | 20 | 7000/500 |
| `Merc Necromancers` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `Mannimarco Campaign` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Merc Worm Cult` | `infantry/missile` | 8/2 | 16/3/7/7/0 | 20 | 9000/800 |
| `Send Off Necromancers` | `infantry/missile` | 32/1 | 9/3/3/3/3 | 10 | 2000/500 |
| `Merc Necromancers BG` | `infantry/missile` | 32/1 | 9/3/3/6/0 | 10 | 2000/500 |
| `BE Ballista` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 370/150 |
| `BE Catapult` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 400/150 |
| `BE Trebuchet` | `siege/missile` | 16/1 | 7/3/2/5/0 | 9 | 430/250 |
| `cog` | `ship/light` | 20/1 | 5/0/0/8/0 | 8 | 500/150 |
| `caravel` | `ship/light` | 30/1 | 15/0/0/15/0 | 5 | 850/275 |
| `carrack` | `ship/light` | 50/1 | 30/0/0/30/0 | 5 | 1500/350 |

</details>
