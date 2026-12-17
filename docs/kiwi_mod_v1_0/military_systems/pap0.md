# `pap0` 教宗國（Stato Pontificio）— 定案軍制藍圖

- **四碼代碼**：`pap0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 5（義大利商業城市民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_italian_maritime`（羅馬/拉齊奧）
- **境內邊區／少數民族（`aor_`）**：`eth_swiss`（宗教合約長期駐防）、翁布里亞／羅馬涅民兵
- **對應正規軍特徵**：高士氣教廷直屬重騎 ＋ 聖天使堡要塞砲兵 ＋ 1506 年起最具標誌性的 **教宗瑞士近衛隊**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 5 母體 ＋ 教宗國別名）
| 單位 ID | 教廷顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ita_levy_spear` | 羅馬市民矛兵 (`Milizia Romana`) | T1 | 無甲 |
| `std_ita_levy_crossbow` | 教廷民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ita_militia_pike` | 羅馬涅長槍民兵 | T3 | 輕甲 |
| `std_ita_militia_musket` | 教廷火繩銃民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_romagna_crossbow` | 羅馬涅城市輕弩手 | 無甲–輕甲 | 教宗國北境輔兵 |
| `merc_` | *(義大利與十字軍池)* | **瑞士長槍與戰戟傭兵**、義大利 `Condottieri`、朝聖十字軍臨時連隊 | 輕–重甲 | 教廷財力充沛，常依賴外籍精銳 |

### 3. 第三層：教廷直系（Papal Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（教廷衛士→瑞士近衛） | 遠程壓制（教廷弩手→火槍） | 機動突擊（教廷重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期教廷護衛** | `pap_t1_roman_sergeants`<br>**羅馬聖座盾矛軍士** | `pap_t1_papal_crossbow`<br>**教廷城防弩手** | `pap_t1_papal_knights`<br>**教宗直屬騎士**（＋下馬劍盾） |
| **T2 盛期十字軍教廷** | `pap_t2_papal_guard`<br>**教宗親衛長矛手 (`Papal Guard`)** | `pap_t2_pavise_crossbow`<br>**梵蒂岡大盾重弩手** | `pap_t2_papal_lancers`<br>**教宗重裝騎士團 (`Lancia Spezzata`)** |
| **T3 文藝復興戰士教宗** | `pap_t3_swiss_guard`<br>**教宗瑞士近衛戟兵 (`Swiss Guard`, 1506)** | `pap_t3_papal_arquebus`<br>**聖天使堡火繩銃衛士** | `pap_t3_noble_guard_early`<br>**教宗貴族近衛重騎** |
| **T4 近代天主教防線** | `pap_t4_swiss_pikemen`<br>**瑞士近衛長槍／大劍團** | `pap_t4_papal_musketeers`<br>**教廷常備火繩槍團** | `pap_t4_papal_cuirassiers`<br>**教宗胸甲近衛騎 (`Noble Guard`)** |
| **歸化民族轉正** | *(僅直系可納入吸納北義／瑞士／西西里後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 基督最高騎士團**<br>*(Supreme Order of Christ，教廷直頒)* | • `pap_christ_halberds`（聖殿護衛戟兵） | • `pap_christ_knights`（**教廷最高騎士團重騎**） | 羅馬梵蒂岡專屬最高榮譽騎兵 |
| **② 羅馬聖約翰／十字軍駐防團** | • `pap_order_crossbow`（修會重弩手） | • `pap_order_knights`（**教廷十字軍重騎**） | 外省／港口分館；與基督最高騎士團同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` / 聖天使堡要塞砲）**：全線至 `T4` `std_culverin`。
- **海軍（神聖同盟艦隊）**：`std_cog`、`std_galley` → `std_war_galley`、`std_caravel` → `std_carrack`、`grp_galleass`、`grp_lanternas`（勒班陀戰役主力）。
- **單人君主／教廷將領 `.mesh`**：`roman_emperor_lod0.mesh`、`fancy_general_lod0.mesh`。
