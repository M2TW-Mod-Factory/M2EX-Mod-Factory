# `hun0` 匈牙利王國（Magyar Királyság）— 定案軍制藍圖

- **四碼代碼**：`hun0`（後期轉型：`hun1` 匈牙利黑軍 / 抗鄂圖曼常備國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 6（東歐斯拉夫／波羅的海民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_magyar_szekely`（馬扎爾／塞克伊人）
- **境內邊區／少數民族（`aor_`）**：`eth_croat_dalmatian`、`eth_vlach_bulgar`（特蘭西瓦尼亞）、`eth_cuman_kipchak`
- **對應正規軍特徵**：自古主體帶來 **馬扎爾複合弓騎 → 胡薩爾驃騎兵 (`Hussars`) ＋ 黑軍大盾火銃** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 6 母體 ＋ 匈牙利別名）
| 單位 ID | 匈牙利顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_eeu_levy_spear` | 潘諾尼亞鄉鎮矛兵 | T1 | 無甲 |
| `std_eeu_levy_bow` | 匈牙利獵弓民兵 | T1–T2 | 無甲–輕甲 |
| `std_eeu_militia_pike` | 邊境長槍民兵 | T3 | 輕甲 |
| `std_eeu_militia_musket` | 堡壘火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_szekely_riders` | 塞克伊邊防輕弓騎 | 輕甲 | `eth_magyar_szekely` 外西凡尼亞邊防軍 |
| `aor_` | `aor_hajduk_infantry` | 巴爾幹哈伊杜克火槍／弓兵 | 無甲–輕甲 | `eth_vlach_bulgar` / `eth_croat_dalmatian` |
| `merc_` | *(中歐／巴爾幹池)* | 波希米亞胡斯戰車兵、塞爾維亞驃騎、德意志 `Landsknechte` | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（大盾步兵／戟兵） | 遠程壓制（弓弩→黑軍火銃） | 機動突擊（弓騎／驃騎／重騎 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期阿爾帕德王國** | `hun_t1_castle_spears`<br>**王家城堡長矛衛隊** | `hun_t1_magyar_archers`<br>**馬扎爾步弓手** | `hun_t1_magyar_horse_archers`<br>**馬扎爾草原弓騎** |
| **T2 盛期安茹–胡尼亞迪** | `hun_t2_banderial_foot`<br>**貴族旗隊重步 (`Banderium`)** | `hun_t2_heavy_crossbow`<br>**匈牙利重裝鋼弩手** | `hun_t2_banderial_knights`<br>**匈牙利旗隊重騎**（＋下馬劍盾） |
| **T3 晚期黑軍 (`hun1` 改革)**<br>*(馬加什常備職業軍)* | `hun1_t3_black_army_pavise`<br>**黑軍大盾重步兵** | `hun1_t3_black_army_handgun`<br>**黑軍手銃火槍團 (`Black Army`)** | `hun1_t3_early_hussars`<br>**早期匈牙利胡薩爾驃騎 (`Hussars`)** |
| **T4 近代要塞抗鄂圖曼** | `hun1_t4_vegvar_halberds`<br>**邊境要塞重裝戟兵** | `hun1_t4_hajduk_musketeers`<br>**王室哈伊杜克火槍團 (`Hajduks`)** | `hun1_t4_royal_hussars`<br>**皇家重裝驃騎兵**（＋下馬馬刀） |
| **歸化民族轉正** | *(僅直系可納入吸納波希米亞 `wagon_fort`／克羅埃西亞／庫曼後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 龍騎士團**<br>*(Order of the Dragon, 1408)* | • `hun_dragon_halberds`（龍騎士團戟衛）<br>• `hun_dragon_handgun`（護衛火銃手） | • `hun_dragon_knights`（**龍騎士團重裝騎士**＋下馬雙手劍） | 布達王都抗鄂圖曼最高貴族結社 |
| **② 聖喬治匈牙利騎士團**<br>*(Order of St. George, 1326)* | • `hun_george_crossbow`（團部重弩手） | • `hun_george_knights`（**聖喬治重騎兵**） | 維謝格拉德／邊疆要塞；與龍騎士團同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`east_eu`）**：至 `T4` `std_culverin`，`T3` 含 `grp_grand_bombard`、`grp_monster_ribault`。
- **海軍**：內陸為主，若佔達爾馬提亞港僅配基礎 `std_cog`、`std_galley`。
- **單人君主／將軍 `.mesh`**：`hungarian_general_lod0.mesh`、`rm_hungary_captain_lod0.mesh`。
