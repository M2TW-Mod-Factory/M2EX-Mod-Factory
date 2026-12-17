# 海軍船艦與砲兵攻城單位清冊（來自 `factory.db` 實測彙整）

> 統計基準：`factory.db` 全庫 30 個 Mod（已將奇幻 Mod 隔離標註）。
> - **海軍 (`ship`)**：全庫共 45 種 `unit_key`，其中歷史 Mod 涵蓋 **42 種**（另 3 種僅見於奇幻 Mod）。
> - **砲兵／攻城 (`siege`)**：歷史 Mod 共有 **126 種 `unit_key`**，依器械母體可歸納為 **14 大類**。

---

## 一、海軍船艦清冊（歷史 Mod：42 種）

> 註：M2TW 船艦不依賴人形 `.mesh`，主要綁定戰略地圖 `data/models_strat/*.cas` 與海戰數值；`dragon boat` 與 `dragon_boat` 等屬命名格式差異（底線 vs 空白），整理時可直接合併。

### 大西洋／西歐高舷帆船系 (Atlantic / Western Sailing)（15 種）
| `unit_key` | 出現 Mod 數 | 代表來源 Mod |
| :--- | ---: | :--- |
| `Fleute` | 1 | 1648_thirty_years_of_war@2.0 |
| `Kaffenkahn` | 1 | 1648_thirty_years_of_war@2.0 |
| `Laedine` | 1 | 1648_thirty_years_of_war@2.0 |
| `Pinasse` | 1 | 1648_thirty_years_of_war@2.0 |
| `caravel` | 13 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, dlv_ext@6.2, fall_of_constantinople@2.0.13 (+9) |
| `carrack` | 16 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, crpfr@1.0, dlv_ext@6.2 (+12) |
| `cog` | 18 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+14) |
| `cors cog` | 1 | bellum_crucis@7.0 |
| `grande carrack` | 11 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, dlv_ext@6.2, fall_of_constantinople@2.0.13 (+7) |
| `grande_carrack` | 1 | hansoul_totalwar@1.0 |
| `gun holk` | 12 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, crpfr@1.0, dlv_ext@6.2 (+8) |
| `gun_holk` | 1 | hansoul_totalwar@1.0 |
| `holk` | 16 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, crpfr@1.0, dlv_ext@6.2 (+12) |
| `m cog` | 1 | bellum_crucis@7.0 |
| `merc cog` | 14 | bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05, crpfr@1.0 (+10) |

### 地中海／拜占庭漿帆戰艦系 (Mediterranean / Byzantine)（16 種）
| `unit_key` | 出現 Mod 數 | 代表來源 Mod |
| :--- | ---: | :--- |
| `Galiot` | 1 | 1648_thirty_years_of_war@2.0 |
| `cors galley` | 1 | bellum_crucis@7.0 |
| `dromon` | 16 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+12) |
| `galea bastarda` | 1 | tsardoms@3.0.15 |
| `galea grosa` | 1 | tsardoms@3.0.15 |
| `galiot` | 2 | fall_of_constantinople@2.0.13, tsardoms@3.0.15 |
| `galleass` | 14 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+10) |
| `galley` | 17 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+13) |
| `italic galley` | 1 | bellum_crucis@7.0 |
| `lanternas` | 13 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, dlv_ext@6.2, fall_of_constantinople@2.0.13 (+9) |
| `m galley` | 1 | bellum_crucis@7.0 |
| `merc galley` | 13 | bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05, dlv_ext@6.2 (+9) |
| `ousiakon` | 1 | tsardoms@3.0.15 |
| `pamphilon` | 2 | fall_of_constantinople@2.0.13, tsardoms@3.0.15 |
| `war galley` | 14 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+10) |
| `war_galley` | 1 | hansoul_totalwar@1.0 |

### 阿拉伯／印度洋帆船系 (Islamic / Indian Ocean)（2 種）
| `unit_key` | 出現 Mod 數 | 代表來源 Mod |
| :--- | ---: | :--- |
| `baghlah` | 15 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+11) |
| `dhow` | 18 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+14) |

### 北歐／斯拉夫／哥薩克划槳船系 (Nordic / Slavic)（5 種）
| `unit_key` | 出現 Mod 數 | 代表來源 Mod |
| :--- | ---: | :--- |
| `chaika` | 2 | fall_of_constantinople@2.0.13, tsardoms@3.0.15 |
| `dragon boat` | 12 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, crpfr@1.0, dlv_ext@6.2 (+8) |
| `dragon_boat` | 1 | hansoul_totalwar@1.0 |
| `ladya` | 15 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, crpfr@1.0, dlv_ext@6.2 (+11) |
| `longboat` | 12 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, crpfr@1.0, dlv_ext@6.2 (+8) |

### 特殊／傭兵／海盜／其他 (Special / Mercenary / Pirate)（4 種）
| `unit_key` | 出現 Mod 數 | 代表來源 Mod |
| :--- | ---: | :--- |
| `bismark` | 1 | dlv_ext@6.2 |
| `fire ship` | 14 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+10) |
| `fire_ship` | 1 | hansoul_totalwar@1.0 |
| `pirate ship` | 18 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 (+14) |

*僅見於奇幻 Mod 的船艦（3 種）：* `Mercenary Ribault`, `galeon`, `merc dromon`

---

## 二、砲兵與攻城武器清冊（歷史 Mod：126 種 `unit_key` → 14 種器械母體）

> 註：以下已清楚區分 **「器械母體大類」** 與各文化圈的 **「砲手模型 (`soldier_model`)」**，後續可直接用 **1 個器械母體 ＋ 多國砲手／名稱覆寫** 的方式整理。

### 其他專屬／區域攻城單位 (Other / Special)（22 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `Carroccio Standard M` | `Carroccio_Standard, Italian_Spear_Militia` | 8 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_remastered@1.05 (+5) |
| `Carroccio Standard P` | `Italian_Spear_Militia` | 1 | bellum_crucis@7.0 |
| `Carroccio Standard V` | `Carroccio_Standard, Italian_Spear_Militia` | 9 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_remastered@1.05 (+6) |
| `Dicke Bertha` | `dicke_bertha` | 1 | 1648_thirty_years_of_war@2.0 |
| `Great Cross` | `Great_Cross, templar_sergeants` | 10 | 1648_thirty_years_of_war@2.0, bellum_crucis@7.0, broken_crescent_remastered@1.05 (+7) |
| `Gulay Gorod` | `Gulay_Gorod` | 1 | sigh_of_empire@1.0 |
| `Hessische Orgel` | `hessische_orgel` | 1 | 1648_thirty_years_of_war@2.0 |
| `Jesuiten` | `jesuiten` | 1 | 1648_thirty_years_of_war@2.0 |
| `Kanone` | `kanoniere` | 1 | 1648_thirty_years_of_war@2.0 |
| `Kanone Osman` | `ME_Cannon_Crew` | 1 | 1648_thirty_years_of_war@2.0 |
| `Kanone r` | `kanoniere_r` | 1 | 1648_thirty_years_of_war@2.0 |
| `Korea_Singijeon` | `kr_Rocket_Launcher` | 1 | hansoul_totalwar@1.0 |
| `Lederkanone` | `kanoniere` | 1 | 1648_thirty_years_of_war@2.0 |
| `Leichte Kanone` | `kanoniere_r` | 1 | 1648_thirty_years_of_war@2.0 |
| `Leichte Kanone Osman` | `ME_Cannon_Crew` | 1 | 1648_thirty_years_of_war@2.0 |
| `Ming_hudun` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |
| `Moerser` | `kanoniere_moerser` | 1 | 1648_thirty_years_of_war@2.0 |
| `Moerser Osman` | `ME_Cannon_Crew` | 1 | 1648_thirty_years_of_war@2.0 |
| `Moerser r` | `kanoniere_moerser_r` | 1 | 1648_thirty_years_of_war@2.0 |
| `Reformatoren` | `reformatoren` | 1 | 1648_thirty_years_of_war@2.0 |
| `Strassburger G` | `strassburger_g` | 1 | 1648_thirty_years_of_war@2.0 |
| `jerusalem cross` | `jerusalem_cross, koj_templar_brothers` | 2 | broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 |

### 射石砲／火砲 (Bombard)（21 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `AS Bombard` | `ME_Cannon_Crew, Mongol_Bombard_Crew` | 6 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+3) |
| `AS Monster Bombard` | `Mongol_Monster_Bombard_Crew` | 4 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, sigh_of_empire@1.0 (+1) |
| `Bombard` | `bombard_crew` | 1 | bellum_crucis@7.0 |
| `Chuang_bambard` | `ee_bombard_crew` | 1 | hansoul_totalwar@1.0 |
| `EE Bombard` | `EE_Bombard_Crew` | 5 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+2) |
| `GR Bombard` | `Greek_Bombard_Crew` | 5 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+2) |
| `Korea_Bombard` | `kr_cannon_crew` | 1 | hansoul_totalwar@1.0 |
| `ME Bombard` | `ME_Bombard_Crew` | 8 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+5) |
| `ME Monster Bombard` | `ME_Monster_Bombard_Crew` | 10 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+7) |
| `Mercenary Monster Bombard` | `ME_Monster_Bombard_Crew` | 6 | bellum_crucis@7.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+3) |
| `Ming_gongrongpao` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |
| `Ming_hongyipao` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |
| `NE Bombard` | `NE_Bombard_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `Qing_bambard` | `ne_mortar_crew` | 1 | hansoul_totalwar@1.0 |
| `Qing_jiangjunpao` | `mongol_bombard_crew` | 1 | hansoul_totalwar@1.0 |
| `SD Bombard` | `shidakai_huopao` | 1 | sigh_of_empire@1.0 |
| `jupao` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |
| `nian Bombard` | `nianjuni_huopao` | 1 | sigh_of_empire@1.0 |
| `nongminpaotu` | `nongminpaoshou` | 1 | hansoul_totalwar@1.0 |
| `nongminshouchengpao` | `nongminpaoshou` | 1 | hansoul_totalwar@1.0 |
| `shenweipao` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |

### 標準加農砲 (Cannon)（15 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `AS Cannon` | `Mongol_Cannon_Crew` | 4 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, sigh_of_empire@1.0 (+1) |
| `Cannon` | `cannon_crew` | 1 | bellum_crucis@7.0 |
| `Chuang_cannon` | `ee_mortar_crew` | 1 | hansoul_totalwar@1.0 |
| `EE Canno` | `ee_cannon_cr` | 1 | sigh_of_empire@1.0 |
| `EE Cannon` | `EE_Cannon_Crew` | 6 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+3) |
| `Hand canno` | `Hand_canno` | 1 | sigh_of_empire@1.0 |
| `LIT Cannon` | `EE_Cannon_Crew` | 1 | dlv_ext@6.2 |
| `ME Cannon` | `ME_Cannon_Crew` | 8 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+5) |
| `NE Canno` | `NE_Cannon_Crew` | 1 | sigh_of_empire@1.0 |
| `NE Cannon` | `NE_Cannon_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `Qing_cannon` | `mongol_bombard_crew` | 1 | hansoul_totalwar@1.0 |
| `changshengcanno` | `ee_serpentine_crew` | 1 | sigh_of_empire@1.0 |
| `frzhong Cannon` | `ee_cannon_cr` | 1 | sigh_of_empire@1.0 |
| `ying Canno` | `EE_Cannon_Crew` | 1 | sigh_of_empire@1.0 |
| `zhungeer_cannon` | `Nomadic_sword` | 1 | hansoul_totalwar@1.0 |

### 扭力投石機 (Catapult / Mangonel)（13 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `AS Catapult` | `Mongol_Catapult_Crew, cum_cheled_sw_ug0` | 6 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+3) |
| `Catapult` | `catapult_crew` | 1 | bellum_crucis@7.0 |
| `EE Catapult` | `EE_Catapult_Crew, song_peasant` | 6 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+3) |
| `EE Mangonel` | `NE_Mangonel_Crew, ee_mangonel_crew` | 2 | crpfr@1.0, dlv_ext@6.2 |
| `GR Catapult` | `Greek_Ballista_Crew, Greek_Catapult_Crew` | 5 | broken_crescent_remastered@1.05, dlv_ext@6.2, rise_of_tang@1.0 (+2) |
| `GR Mangonel` | `gr_mangonel_crew` | 1 | dlv_ext@6.2 |
| `ME Catapult` | `ME_Catapult_Crew` | 7 | broken_crescent_remastered@1.05, dlv_ext@6.2, fall_of_constantinople@2.0.13 (+4) |
| `ME Mangonel` | `me_mangonel_Crew, me_mangonel_crew` | 3 | dlv_ext@6.2, fall_of_constantinople@2.0.13, tsardoms@3.0.15 |
| `Mangonel` | `NE_Mangonel_Crew, mangonel_crew` | 7 | bellum_crucis@7.0, crpfr@1.0, fall_of_constantinople@2.0.13 (+4) |
| `NE Catapult` | `NE_Catapult_Crew` | 10 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+7) |
| `NE Mangonel` | `ne_mangonel_crew` | 1 | dlv_ext@6.2 |
| `Norman Catapult` | `NE_Catapult_Crew` | 2 | broken_crescent_remastered@1.05, vanilla@m2tw |
| `bc catapult` | `bc_catapult_crew` | 2 | broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 |

### 弩砲／床弩 (Ballista)（9 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `AS Ballista` | `Mongol_Ballista_Crew, cum_cheled_sw_ug0` | 6 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+3) |
| `Ballista` | `ballista_crew` | 1 | bellum_crucis@7.0 |
| `EE Ballista` | `EE_Ballista_Crew, song_peasant` | 7 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+4) |
| `GR Ballista` | `Greek_Ballista_Crew` | 6 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+3) |
| `ME Ballista` | `ME_Ballista_Crew, me_ballista_crew` | 8 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+5) |
| `NE Ballista` | `NE_Ballista_Crew, NE_Catapult_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `bc ballista` | `bc_ballista_crew` | 2 | broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 |
| `chuang_nu` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |
| `chuang_nu_yijun` | `nongminpaoshou` | 1 | hansoul_totalwar@1.0 |

### 管風琴砲 (Ribault)（7 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `EE Ribault` | `EE_Cannon_Crew, EE_Ribault_Crew` | 5 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+2) |
| `Mercenary Ribault` | `NE_Ribault_Crew, ribault_crew` | 7 | bellum_crucis@7.0, broken_crescent_remastered@1.05, crpfr@1.0 (+4) |
| `NE Ribault` | `NE_Ribault_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `fran_Ribault` | `fr_jiqiangcr` | 1 | sigh_of_empire@1.0 |
| `huai_Ribault` | `Hand_paojun` | 1 | sigh_of_empire@1.0 |
| `japan_Ribault` | `jp_cannon_jiqi` | 1 | sigh_of_empire@1.0 |
| `ying_Ribault` | `ee_jiqiangcrew` | 1 | sigh_of_empire@1.0 |

### 配重投石機 (Trebuchet)（7 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `AS Trebuchet` | `Mongol_Catapult_Crew, Mongol_Trebuchet_Crew, cum_cheled_sw_ug0` | 6 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+3) |
| `EE Trebuchet` | `EE_Trebuchet_Crew, song_peasant` | 6 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+3) |
| `GR Trebuchet` | `Greek_Ballista_Crew, Greek_Trebuchet_Crew` | 5 | broken_crescent_remastered@1.05, dlv_ext@6.2, rise_of_tang@1.0 (+2) |
| `ME Trebuchet` | `ME_Trebuchet_Crew` | 8 | broken_crescent_remastered@1.05, dlv_ext@6.2, fall_of_constantinople@2.0.13 (+5) |
| `NE Trebuchet` | `NE_Catapult_Crew, NE_Trebuchet_Crew` | 11 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+8) |
| `Trebuchet` | `trebuchet_crew` | 1 | bellum_crucis@7.0 |
| `bc trebuchet` | `bc_trebuchet_crew` | 2 | broken_crescent_kingdoms@2.4, broken_crescent_remastered@1.05 |

### 火箭／火器發射器 (Rocket / Fireflamer)（6 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `AS Rocket Launcher` | `Mongol_Rocket_Launcher_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `Mercenary Rocket Launcher` | `Mongol_Rocket_Launcher_Crew` | 7 | bellum_crucis@7.0, broken_crescent_remastered@1.05, crpfr@1.0 (+4) |
| `NE Rocket Launcher` | `ne_rocket_launcher_crew` | 2 | fall_of_constantinople@2.0.13, tsardoms@3.0.15 |
| `fireflamer` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |
| `fireflamer_nongmin` | `nongminpaoshou` | 1 | hansoul_totalwar@1.0 |
| `ming_rocketer` | `huopaoshou` | 1 | hansoul_totalwar@1.0 |

### 迫擊砲 (Mortar)（6 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `EE Mortar` | `EE_Cannon_Crew` | 1 | crpfr@1.0 |
| `Fire Mortar` | `NE_Mortar_Crew` | 2 | rocss_m2ex@1.00, rocss_uno@1.0 |
| `ME Mortar` | `ME_Mortar_Crew` | 2 | fall_of_constantinople@2.0.13, tsardoms@3.0.15 |
| `Mortar` | `mortar_crew` | 1 | bellum_crucis@7.0 |
| `NE Mortar` | `ME_Cannon_Crew, NE_Mortar_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `Western_Mortar` | `Western_Mortar_crew` | 1 | hansoul_totalwar@1.0 |

### 巨型射石砲 (Grand Bombard)（5 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `AS Grand Bombard` | `Mongol_Cannon_Crew` | 4 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, sigh_of_empire@1.0 (+1) |
| `EE Grand Bombard` | `EE_Cannon_Crew` | 6 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+3) |
| `Grand Bombard` | `cannon_crew` | 1 | bellum_crucis@7.0 |
| `ME Grand Bombard` | `ME_Cannon_Crew` | 8 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, dlv_ext@6.2 (+5) |
| `NE Grand Bombard` | `NE_Cannon_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |

### 重型長砲 (Basilisk)（5 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `Basilisk` | `basilisk_crew` | 1 | bellum_crucis@7.0 |
| `EE Basilisk` | `EE_Basilisk_Crew` | 6 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+3) |
| `ME Basilisk` | `ME_Basilisk_Crew` | 2 | fall_of_constantinople@2.0.13, tsardoms@3.0.15 |
| `NE Basilisk` | `NE_Basilisk_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `Western_Basilisk` | `Western_Basilisk_crew` | 1 | hansoul_totalwar@1.0 |

### 長管蛇砲 (Culverin)（4 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `Culverin` | `culverin_crew` | 1 | bellum_crucis@7.0 |
| `EE Culverin` | `EE_Cannon_Crew` | 1 | crpfr@1.0 |
| `NE Culverin` | `NE_Culverin_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `Western_Culverin` | `Western_Culverin_crew` | 1 | hansoul_totalwar@1.0 |

### 蛇形砲 (Serpentine)（3 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `EE Serpentine` | `EE_Serpentine_Crew` | 5 | broken_crescent_remastered@1.05, crpfr@1.0, dlv_ext@6.2 (+2) |
| `NE Serpentine` | `NE_Serpentine_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
| `Serpentine` | `serpentine_crew` | 1 | bellum_crucis@7.0 |

### 重型管風琴砲 (Monster Ribault)（3 筆地區/文化變體）
| `unit_key` | 砲手模型 (`soldier_model`) | 出現 Mod 數 | 代表來源 Mod |
| :--- | :--- | ---: | :--- |
| `EE Monster Ribault` | `EE_Cannon_Crew` | 1 | crpfr@1.0 |
| `Mercenary Monster Ribault` | `NE_Monster_Ribault_Crew, monster_ribault_crew` | 7 | bellum_crucis@7.0, broken_crescent_remastered@1.05, crpfr@1.0 (+4) |
| `NE Monster Ribault` | `NE_Monster_Ribault_Crew` | 11 | 1648_thirty_years_of_war@2.0, broken_crescent_remastered@1.05, crpfr@1.0 (+8) |
