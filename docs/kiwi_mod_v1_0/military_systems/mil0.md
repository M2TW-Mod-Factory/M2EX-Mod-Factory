# `mil0` 米蘭公國（Ducato di Milano）— 定案軍制藍圖

- **四碼代碼**：`mil0`（後期統一選項：`ita2` 義大利王國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 5（義大利商業城市民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_italian_maritime`（倫巴底城市群）
- **境內邊區／少數民族（`aor_`）**：`eth_swiss`（阿爾卑斯南麓邊區）
- **對應正規軍特徵**：全歐頂級 **「米蘭式板甲」製造中心**——同階級城市長矛與公爵衛隊護甲顯著高於他國，搭配 `Condottieri` 公爵親衛重騎。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 5 母體 ＋ 米蘭別名）
| 單位 ID | 米蘭顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ita_levy_spear` | 倫巴底市民矛兵 (`Milizia Lombarda`) | T1 | 無甲 |
| `std_ita_levy_crossbow` | 倫巴底民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ita_militia_pike` | 米蘭長槍民兵 | T3 | 輕甲 |
| `std_ita_militia_musket` | 公國火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_swiss_mountaineers` | 阿爾卑斯山麓長矛兵 | 無甲–輕甲 | `eth_swiss` 北義邊境山民 |
| `merc_` | *(義大利與阿爾卑斯池)* | **瑞士長槍與戟兵方陣**、義大利 `Condottieri`、熱那亞重弩 | 輕–重甲 | 斯福爾扎時期主力外援 |

### 3. 第三層：公國直系（Ducal Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（重甲城市矛戟） | 遠程壓制（大盾重弩→火槍） | 機動突擊（板甲騎兵＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期倫巴底同盟** | `mil_t1_carroccio_spears`<br>**倫巴底重裝市民矛兵** | `mil_t1_milanese_crossbow`<br>**米蘭城防弩手** | `mil_t1_lombard_knights`<br>**倫巴底封建騎士**（＋下馬劍盾） |
| **T2 盛期維斯孔蒂軍** | `mil_t2_heavy_spears`<br>**米蘭板甲長矛團** | `mil_t2_pavise_crossbow`<br>**米蘭大盾鋼弩手** | `mil_t2_broken_lances`<br>**米蘭重裝槍騎 (`Lanze Spezzate`)**（＋下馬雙手錘） |
| **T3 文藝復興斯福爾扎** | `mil_t3_ducal_halberdiers`<br>**公爵米蘭板甲戟衛** | `mil_t3_milanese_handgun`<br>**倫巴底重甲火繩銃手** | `mil_t3_famiglia_ducale`<br>**公爵親衛板甲重騎 (`Famiglia Ducale`)**（＋下馬全甲） |
| **T4 近代哈布斯堡-倫巴底** | `mil_t4_lombard_pikemen`<br>**倫巴底近代長槍團** | `mil_t4_lombard_musketeers`<br>**米蘭防線火繩槍團** | `mil_t4_italian_cuirassiers`<br>**義式重裝胸甲騎兵 (`Corazzieri`)** |
| **歸化民族轉正** | *(僅直系可納入吸納瑞士／法蘭西／日耳曼後的 `std_assim_*`)* | — | — |

### 4. 第四層：商業公國傭兵行會（取代騎士團，同城互斥）
| 系統 | 輔助人員層 | 核心職業連隊（含 `dismount`） | 定位 |
| :--- | :--- | :--- | :--- |
| **① 聖喬治自由連隊行會** | • `mil_company_crossbow`（連隊重弩手） | • `mil_company_condottieri`（**斯福爾扎職業重騎連隊**） | 公國野戰主力重騎 |
| **② 阿爾卑斯長槍合約** | • `mil_alpine_handgun`（阿爾卑斯手銃輔兵） | • `mil_alpine_pikemen`（**重甲瑞士式長槍方陣**） | 專剋騎兵衝鋒；與自由連隊同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵**：義式鑄砲工藝極強，至 `T4` `std_culverin` 與 `grp_monster_ribault`。
- **海軍**：內陸起家，佔領熱那亞或沿海港口後僅配基礎 `std_cog`、`std_galley`。
- **單人君主／公爵 `.mesh`**：`mil_duke_lod0.mesh`、`mil_doge_lod0.mesh`（`factory.db` 實測已有）。
