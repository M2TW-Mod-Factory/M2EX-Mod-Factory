# `fla0` 法蘭德斯／勃艮第公國（Flanders / Burgundy）— 定案軍制藍圖

- **四碼代碼**：`fla0`（後期轉型：`fla1` 荷蘭七省聯邦）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`（`fla1` 可轉 `protestant` 歸正宗）
- **民兵外觀群**：**群 2（西歐／低地民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_flemish_walloon`（佛蘭芒／瓦隆）
- **境內邊區／少數民族（`aor_`）**：弗里斯蘭沿海自由民
- **對應正規軍特徵**：自古主體帶來 **高紀律市民長矛方陣（`Goedendag`／`Pike`）＋ 莫里斯齊射火槍改革 ＋ 遠洋商戰艦隊** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 2 母體 ＋ 低地別名）
| 單位 ID | 低地顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_weu_levy_spear` | 佛蘭芒行會矛兵 (`Schutterij Spearmen`) | T1 | 無甲 |
| `std_weu_levy_crossbow` | 行會弩手 (`Gildeboogschutters`) | T1–T2 | 無甲–輕甲 |
| `std_weu_militia_pike` | 城市長槍民兵 (`Stadspiekeniers`) | T3 | 輕甲 |
| `std_weu_militia_musket` | 市民火繩銃兵 (`Schutterij Musketeers`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_frisian_freemen` | 弗里斯蘭沿海自由民 | 無甲–輕甲 | 北海沼澤地形反騎矛兵 |
| `aor_` | `aor_walloon_sappers` | 瓦隆礦工工兵／早期手銃 | 輕甲 | 擅長圍城爆破與火藥操作 |
| `merc_` | *(西歐與低地商業熱區)* | 瑞士長槍方陣、英格蘭長弓、蘇格蘭僱傭旅（荷蘭獨立期） | 輕–重甲 | 商業財力極雄厚，傭兵池極大 |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（長矛方陣線） | 遠程壓制（弩→火槍齊射線） | 機動突擊（騎兵線，含 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期市民軍團** | `fla_t1_goedendag`<br>**戈登達格長矛狼牙棒兵 (`Goedendag`)** | `fla_t1_guild_crossbow`<br>**城市行會弩手** | `fla_t1_flemish_horse`<br>**佛蘭芒領主重騎**（＋下馬劍盾） |
| **T2 盛期勃艮第軍制** | `fla_t2_flemish_pikemen`<br>**佛蘭芒常備長槍方陣** | `fla_t2_burgundian_bows`<br>**勃艮第勅令弓弩手** | `fla_t2_burgundian_ord`<br>**勃艮第勅令重騎 (`Ordonnance`)**（＋下馬重劍） |
| **T3 晚期要塞火藥軍** | `fla_t3_heavy_pikemen`<br>**尼德蘭重甲長槍團** | `fla_t3_walloon_arquebus`<br>**瓦隆常備火繩銃手** | `fla_t3_lowland_lancers`<br>**低地披甲長槍騎兵** |
| **T4 改制聯省 (`fla1`)**<br>*(莫里斯軍事改革，1590–1680)* | `fla1_t4_staatse_pike`<br>**聯省共和長槍團 (`Staatse Leger`)** | `fla1_t4_maurice_musket`<br>**莫里斯三段齊射火槍團** | `fla1_t4_dutch_cuirassiers`<br>**荷蘭胸甲手槍騎**（＋下馬火槍） |
| **歸化民族轉正** | *(僅君主直系可納入征服法蘭西／德意志／英格蘭後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
> **改制路線 A（替換制）**：`fla0` 時期以「金羊毛騎士團」為最高榮譽；轉型為荷蘭七省共和國 `fla1` 後，貴族騎士團退場，替換為 **「聯省海軍陸戰與砲兵學院近衛」**。

| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 金羊毛騎士團**<br>*(Order of the Golden Fleece, 1430)* | • `fla_fleece_halberds`（金羊毛戟衛）<br>• `fla_fleece_archers`（大公護衛弓弩） | • `fla_fleece_knights`（**金羊毛重裝騎士**＋下馬大劍） | 布魯日／根特／布魯塞爾宮廷專屬，全歐最奢華重甲 |
| **② 布拉班特聖喬治行會團**<br>*(Guild of St. George)* | • `fla_stgeorge_crossbow`（聖喬治重盾弩手） | • `fla_stgeorge_men_at_arms`（**城市重裝步戰武士**） | 商業市民武裝精英，與金羊毛同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：擅長圍城與艦載重砲（`std_ribault`、`grp_monster_ribault`、`std_culverin`、`grp_basilisk`）。
- **海軍（北海強權）**：`std_cog` → `std_holk`、`std_caravel` → `std_gun_holk`、`std_carrack`、`grp_grande_carrack`、`std_fire_ship` → `std_galleon`、**`grp_fleute`（荷蘭弗萊特主力）**、**`grp_pinasse`**。
- **單人君主／將軍 `.mesh`**：`northern_general`、`fancy_general`、`late_general_northern`（`teutonic_general` 系板甲大公可套金羊毛塗裝）。
