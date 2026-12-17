# `sco0` 蘇格蘭王國（Kingdom of Scotland）— 定案軍制藍圖

- **四碼代碼**：`sco0`（後期合併選項：`gbr2` 大不列顛）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`（16 世紀可轉 `protestant` 長老會）
- **民兵外觀群**：**群 1（不列顛／凱爾特民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_scottish_gael`（蘇格蘭高地與低地）
- **境內邊區／少數民族（`aor_`）**：赫布里底群島蓋爾氏族
- **對應正規軍特徵**：自古主體帶來 **極強抗騎 `Schiltron` 長矛方陣＋高地雙手大劍士（`Claymore`）** 正規軍特徵，騎兵偏輕捷側翼支援。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（共用「群 1：不列顛民兵」母體 ＋ 蘇格蘭別名）
| 單位 ID | 蘇格蘭顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_brit_levy_spear` | 高地／低地民兵矛兵 (`Scots Levy`) | T1 | 無甲 |
| `std_brit_levy_bow` | 邊區民兵弓手 (`Border Archers`) | T1–T2 | 無甲–輕甲 |
| `std_brit_militia_pike` | 蘇格蘭城鎮長槍民兵 (`Burgh Pikemen`) | T3 | 輕甲 |
| `std_brit_militia_musket` | 長老會火繩銃民兵 (`Kirk Musketeers`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_` 無甲～輕甲）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_highland_raiders` | 高地氏族掠襲戰士 | 無甲–輕甲 | `eth_scottish_gael` 高機動突擊 |
| `aor_` | `aor_highland_archers` | 高地獵弓手 | 無甲–輕甲 | `eth_scottish_gael` 山林遠程 |
| `merc_` | *(不列顛群島池)* | 愛爾蘭 `Gallowglass` 重斧、法蘭德斯長槍手（老同盟支援） | 輕–中甲 | 彌補重裝與火器 |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（長矛／大劍） | 遠程壓制（弓弩／火槍） | 機動突擊（邊境騎／重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期王室衛戍** | `sco_t1_border_spear`<br>**蘇格蘭邊境長矛兵** | `sco_t1_scots_archers`<br>**低地王室弓手** | `sco_t1_border_horse`<br>**蘇格蘭邊境輕騎 (`Border Horse`)** |
| **T2 盛期常備編制** | `sco_t2_schiltron`<br>**蘇格蘭長矛圓陣 (`Schiltron`)** | `sco_t2_highland_nobles`<br>**高地雙手巨劍士 (`Claymore Nobles`)** *(破甲側翼)* | `sco_t2_scots_knights`<br>**低地封建騎士**（＋下馬長矛/劍） |
| **T3 晚期全甲精銳** | `sco_t3_noble_pikemen`<br>**蘇格蘭王家重甲長槍手** | `sco_t3_scots_guard_bow`<br>**皇家蘇格蘭弓衛 (`Scots Guard`)** | `sco_t3_chivalric_knights`<br>**蘇格蘭重裝板甲騎士**（＋下馬雙手劍） |
| **T4 近代改制** | `sco_t4_covenanter_pike`<br>**盟約派長槍軍團** | `sco_t4_covenanter_musket`<br>**盟約派齊射火槍團** | `sco_t4_scots_cuirassiers`<br>**皇家蘇格蘭胸甲龍騎 (`Scots Greys` 前身)** |
| **歸化民族轉正** | *(僅君主直系可納入征服英格蘭／愛爾蘭／北歐後的 `std_assim_welsh` / `std_assim_irish` / `std_assim_nordic`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 薊花王室騎士團**<br>*(Order of the Thistle)* | • `sco_thistle_claymore`（薊花扈從大劍衛）<br>• `sco_thistle_pikemen`（王家守備長槍） | • `sco_thistle_knights`（**薊花騎士團重騎**＋下馬巨劍） | 愛丁堡／斯特靈王室重鎮專屬，與修會分館互斥 |
| **② 聖約翰蘇格蘭分館**<br>*(Torphichen Preceptory)* | • `sco_order_sergeants`（修會盾矛軍士）<br>• `sco_order_crossbow`（修會重弩手） | • `sco_order_knights`（**蘇格蘭聖約翰騎士**） | 托菲肯修會領地；改宗長老會時轉型為皇家近衛 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` 文化砲手）**：全線支援至 `T4` 長管砲（含 T3 專屬名砲 **Mons Meg** `grp_grand_bombard`）。
- **海軍**：`std_longboat`、`grp_knarr`、`std_cog` → `std_holk`、`std_carrack` → `std_gun_holk` → `std_galleon`、`std_brig_schooner`。
- **單人君主／將軍 `.mesh`**：`wallace_general_lod0.mesh`、`william_wallace_lod0.mesh`、`late_general_northern_lod0.mesh`。
