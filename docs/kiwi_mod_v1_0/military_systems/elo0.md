# `elo0` 耶路撒冷王國（Regnum Hierosolymitanum）— 定案軍制藍圖

- **四碼代碼**：`elo0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 4（伊比利／南義／十字軍民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：黎凡特法蘭克核心
- **境內邊區／少數民族（`aor_`）**：`eth_maronite_syrian`（馬龍派／敘利亞基督徒）、`eth_armenian`
- **對應正規軍特徵**：法蘭克重騎為主體，搭配本地 `eth_maronite_syrian` 提供的 **`Turcopoles` 輕弓騎** 與行軍方陣防禦戰術。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 4 母體 ＋ 耶路撒冷別名）
| 單位 ID | 耶路撒冷顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ib_levy_spear` | 朝聖者矛兵 (`Pilgrim Militia`) | T1 | 無甲 |
| `std_ib_levy_crossbow` | 聖地城市弩手 | T1–T2 | 無甲–輕甲 |
| `std_ib_militia_pike` | 阿卡長槍民兵 | T3 | 輕甲 |
| `std_ib_militia_musket` | 黎凡特火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_maronite_archers` | 馬龍派黎巴嫩山區弓手 | 無甲–輕甲 | `eth_maronite_syrian` 山地守軍 |
| `aor_` | `aor_turcopoles` | 土耳科普爾輕弓騎 (`Turcopoles`) | 輕甲 | 本地混血/改宗輕騎射 |
| `merc_` | *(黎凡特十字軍池)* | 歐陸朝聖志願騎士、熱那亞海軍弩手、亞美尼亞弩手 | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（行軍方陣重步） | 遠程壓制（弩→火槍） | 機動突擊（法蘭克重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期十字軍建國** | `elo_t1_crusader_sergeants`<br>**法蘭克軍士盾矛兵** | `elo_t1_outremer_crossbow`<br>**聖地常備弩手** | `elo_t1_outremer_knights`<br>**耶路撒冷王國騎士**（＋下馬劍盾） |
| **T2 盛期鮑德溫時代** | `elo_t2_syrian_heavy_foot`<br>**阿爾蘇夫行軍方陣重步** | `elo_t2_heavy_crossbow`<br>**聖城大盾重弩團** | `elo_t2_heavy_turcopoles`<br>**精銳重裝土耳科普爾弓騎** |
| **T3 晚期阿卡堡壘線** | `elo_t3_outremer_halberds`<br>**聖地重甲戰戟衛隊** | `elo_t3_levant_handgun`<br>**黎凡特早期火銃手** | `elo_t3_chivalric_knights`<br>**黎凡特板甲重裝騎士** |
| **T4 近代存續衛戍** | `elo_t4_outremer_pikemen`<br>**聖地近代長槍團** | `elo_t4_outremer_musketeers`<br>**耶路撒冷火繩槍團** | `elo_t4_holy_cuirassiers`<br>**黎凡特胸甲重騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納亞美尼亞／埃及／希臘／阿拉伯後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 聖墓騎士團**<br>*(Order of the Holy Sepulchre)* | • `elo_sepulchre_crossbow`（聖墓護衛重弩）<br>• `elo_sepulchre_spears`（聖墓盾矛護衛） | • `elo_sepulchre_knights`（**聖墓騎士團重騎**＋下馬重劍） | 耶路撒冷聖墓教堂專屬直系騎士團 |
| **② 聖拉撒路騎士團**<br>*(Order of Saint Lazarus)* | • `elo_lazarus_foot`（聖拉撒路狂熱步戰軍士） | • `elo_lazarus_knights`（**聖拉撒路死戰重騎**） | 士氣極高、不退卻；與聖墓騎士團同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：至 `T4` `std_culverin`。
- **海軍**：`std_cog`、`std_galley` → `std_war_galley` → `std_carrack`。
- **單人君主／將軍 `.mesh`**：`teutonic_captain_lod0.mesh`、`crusader_captain`、`jerusalem cross`。
