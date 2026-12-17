# `ven0` 威尼斯共和國（Repubblica di Venezia）— 定案軍制藍圖

- **四碼代碼**：`ven0`（後期統一選項：`ita2` 義大利王國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 5（義大利商業城市民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_italian_maritime`（威尼斯市民）
- **境內邊區／少數民族（`aor_`）**：`eth_croat_dalmatian`（達爾馬提亞）、`eth_greek`（克里特/愛琴海）
- **對應正規軍特徵**：**商業共和國政體**——本土非騎兵強國（鎖定基礎馬廄僅輕騎），主體為 **海軍重步 (`Fanti da Mar`) ＋ 城市大盾弩／長槍 ＋ 兵工廠重砲**；並以 **「傭兵合約行會 (`Condottieri Guild`)」取代貴族騎士團**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 5 母體 ＋ 威尼斯別名）
| 單位 ID | 威尼斯顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ita_levy_spear` | 市民港區矛兵 (`Cernide`) | T1 | 無甲 |
| `std_ita_levy_crossbow` | 市政弩手 (`Balestrieri`) | T1–T2 | 無甲–輕甲 |
| `std_ita_militia_pike` | 威尼斯長槍民兵 (`Ordinanze`) | T3 | 輕甲 |
| `std_ita_militia_musket` | 地方火繩銃民兵 (`Cernide Archibugieri`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_dalmatian_infantry` | 達爾馬提亞海岸步兵 | 無甲–輕甲 | `eth_croat_dalmatian` |
| `aor_` | `aor_cretan_archers` | 克里特島弓箭手 | 無甲–輕甲 | `eth_greek` 東地中海高射速弓手 |
| `merc_` | *(義大利與巴爾幹池)* | **`Stradioti` 阿爾巴尼亞輕騎**、`Condottieri`、瑞士方陣 | 輕–重甲 | — |

### 3. 第三層：君主／執政官直系（Republic Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（海軍重步／長槍） | 遠程壓制（水手弩→火槍） | 機動支援（僅輕中騎/海外歸化） |
| :--- | :--- | :--- | :--- |
| **T1 早期亞得里亞海國** | `ven_t1_arsenal_marines`<br>**兵工廠水手矛兵** | `ven_t1_naval_crossbow`<br>**艦載十字弩手** | `ven_t1_scouts`<br>**威尼斯偵察輕騎** *(無重騎)* |
| **T2 盛期海洋帝國** | `ven_t2_fanti_da_mar`<br>**威尼斯海軍重步兵 (`Fanti da Mar`)** | `ven_t2_pavise_crossbow`<br>**威尼斯大盾重弩團** | `ven_t2_schiavoni`<br>**斯拉沃尼亞重步衛隊 (`Schiavoni`)** *(達爾馬提亞歸化正規軍)* |
| **T3 晚期陸戰擴張** | `ven_t3_san_marco_halberds`<br>**聖馬可宮廷戰戟衛隊** | `ven_t3_venetian_arquebus`<br>**共和國常備火繩銃團** | `ven_t3_stradioti_reg`<br>**常備斯特拉迪奧提輕騎 (`Stradioti`)** *(巴爾幹歸化)* |
| **T4 近代抗鄂圖曼** | `ven_t4_ordinanze_pikemen`<br>**威尼斯職業長槍團** | `ven_t4_fanti_musketeers`<br>**聖馬可海軍火槍團** | `ven_t4_corazzieri`<br>**共和國胸甲騎兵** *(受僱編入)* |
| **歸化民族轉正** | *(可納入 `std_assim_greek` / `std_assim_croat` / `std_assim_albanian`)* | — | — |

### 4. 第四層：商業共和國取代騎士團 — 「傭兵合約行會 (`Condottieri Guild`)」
> 威尼斯不設封建騎士團，而是在城市建築設立 **互斥的合約行會**（高招募費＋高維護費，穩定產出職業外籍精銳，不消耗本土騎士人口）：

| 合約行會 | 輔助人員層 | 核心職業連隊（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 義大利重騎合約行會**<br>*(Condottieri Heavy Guild)* | • `ven_cond_foot`（連隊下馬重步劍盾） | • `ven_cond_lancers`（**僱傭兵隊長重裝騎槍團**＋下馬重步） | 彌補威尼斯陸戰重騎短板 |
| **② 德意志／瑞士長槍合約**<br>*(Ultramontane Guild)* | • `ven_ultramontane_handgun`（外籍火銃輔助） | • `ven_ultramontane_pike`（**職業雙手劍與長槍連隊**） | 偏重硬抗鄂圖曼與神羅步兵線；與重騎行會同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` / 義式鑄砲）**：兵工廠（`Arsenale`）產能極強，全線至 `T4` `grp_basilisk`。
- **海軍（全地中海頂級）**：`std_galley`、`std_galiot`、`std_cog` → `std_war_galley` (*Galea Bastarda*)、`grp_dromon`、`std_caravel` → **`grp_galleass` (*Galeazza*)**、**`grp_lanternas` (*Capitana*)**、`std_carrack`、`grp_grande_carrack`、`std_fire_ship` → `std_galleon`。
- **單人君主／總督 `.mesh`**：`vnc_doge_lod0.mesh`（威尼斯總督，實測已有獨立模型）。
