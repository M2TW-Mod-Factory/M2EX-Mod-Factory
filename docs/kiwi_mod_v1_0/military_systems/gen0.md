# `gen0` 熱那亞共和國（Repubblica di Genova）— 定案軍制藍圖

- **四碼代碼**：`gen0`（後期統一選項：`ita2` 義大利王國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 5（義大利商業城市民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_italian_maritime`（熱那亞市民）
- **境內邊區／少數民族（`aor_`）**：科西嘉山民、`eth_greek` / `eth_armenian`（黑海卡法殖民地）
- **對應正規軍特徵**：**非騎兵海洋商業共和國**——鎖定基礎馬廄僅出輕騎；核心為 **全歐第一「熱那亞大盾重弩手」＋ 海軍陸戰劍盾衛隊 ＋ 聖喬治金融傭兵合約**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 5 母體 ＋ 熱那亞別名）
| 單位 ID | 熱那亞顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ita_levy_spear` | 利古里亞港市矛兵 | T1 | 無甲 |
| `std_ita_levy_crossbow` | 熱那亞市民弩手 | T1–T2 | 無甲–輕甲 |
| `std_ita_militia_pike` | 熱那亞長槍民兵 | T3 | 輕甲 |
| `std_ita_militia_musket` | 共和國火繩銃民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_corsican_skirmish` | 科西嘉山地標槍／獵手 | 無甲–輕甲 | 科西嘉領地特色兵 |
| `aor_` | `aor_caffa_auxiliaries` | 黑海卡法殖民弓手 | 無甲–輕甲 | `eth_greek` / `eth_armenian` 黑海省 |
| `merc_` | *(義大利與黑海池)* | 義大利 `Condottieri` 重騎、克里米亞輕騎、德意志長槍 | 輕–重甲 | 彌補本土無重騎短板 |

### 3. 第三層：共和國直系（Republic Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（海軍陸戰盾劍） | 遠程壓制（熱那亞重弩→火槍核心） | 機動支援（僅輕騎，重騎須靠歸化/傭兵） |
| :--- | :--- | :--- | :--- |
| **T1 早期利古里亞水師** | `gen_t1_sailor_spears`<br>**熱那亞水兵矛陣** | `gen_t1_genoese_crossbow`<br>**熱那亞十字弩手** | `gen_t1_ligurian_scouts`<br>**利古里亞偵察輕騎** *(無重騎)* |
| **T2 盛期商業霸權** | `gen_t2_marines_shields`<br>**熱那亞大盾海軍步兵** | `gen_t2_pavise_crossbow`<br>**熱那亞大盾重弩團 (`Pavise`)** | *(無本土重騎，依賴傭兵或海外歸化)* |
| **T3 晚期聖喬治時代** | `gen_t3_compagna_guard`<br>**聖喬治總督重裝衛隊** | `gen_t3_heavy_pavise`<br>**精銳破甲鋼弩衛隊** | `gen_t3_corsican_cavalry`<br>**科西嘉中裝輕騎** |
| **T4 近代多利亞海軍改革** | `gen_t4_doria_pikemen`<br>**多利亞艦隊護衛長槍** | `gen_t4_doria_musketeers`<br>**熱那亞艦載火繩槍團** | `gen_t4_genoese_dragoons`<br>**利古里亞龍騎兵**（下馬火槍） |
| **歸化民族轉正** | *(僅直系可納入吸納倫巴底／卡斯提爾／韃靼後的 `std_assim_*` 補齊騎兵)* | — | — |

### 4. 第四層：聖喬治銀行合約行會（取代騎士團，同城互斥）
| 系統 | 輔助人員層 | 核心職業連隊（含 `dismount`） | 定位 |
| :--- | :--- | :--- | :--- |
| **① 聖喬治銀行外籍騎士團合約** | • `gen_bank_halberds`（銀行護衛戟兵） | • `gen_bank_condottieri`（**高薪僱傭重裝騎兵連隊**） | 用金融財力直接買斷重騎兵團 |
| **② 佩拉／黑海防務合約** | • `gen_pera_crossbow`（殖民重弩守衛） | • `gen_pera_marines`（**重甲海軍突擊劍盾**） | 偏海外港口爭奪；與銀行重騎合約同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` / 義式）**：強在海岸重砲與艦載臼砲/長管砲（`T4` `std_culverin`）。
- **海軍（地中海與黑海雙雄）**：`std_galley`、`std_galiot`、`std_cog` → `std_war_galley`、`std_caravel` → `std_carrack`、`grp_grande_carrack`、`grp_galleass`、`grp_lanternas`、`std_fire_ship` → `std_galleon`。
- **單人君主／總督 `.mesh`**：`gen_doge_lod0.mesh`（熱那亞總督，實測已有獨立模型）。
