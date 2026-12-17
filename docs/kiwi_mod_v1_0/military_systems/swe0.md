# `swe0` 瑞典王國（Konungariket Sverige）— 定案軍制藍圖

- **四碼代碼**：`swe0`（後期轉型：`swe1` 瑞典帝國 / 瓦薩軍事大國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`（1527 年轉 `protestant` 路德宗）
- **民兵外觀群**：**群 3（日耳曼／北歐民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_nordic`（瑞典斯韋阿） + `eth_finnic`（芬蘭）
- **境內邊區／少數民族（`aor_`）**：波美拉尼亞/愛沙尼亞沿岸
- **對應正規軍特徵**：早期以 **達拉納自由農重弩＋林地抗騎** 立國；17 世紀轉型 `swe1` 後完成 **古斯塔夫二世軍事革命**，成為全歐火力機動最強的 **齊射旅 (`Swedish Brigade`) ＋ 芬蘭突擊騎兵 (`Hakkapeliitta`)**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 3 母體 ＋ 瑞典別名）
| 單位 ID | 瑞典顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ger_levy_spear` | 斯韋阿鄉鎮矛兵 (`Upplands Levy`) | T1 | 無甲 |
| `std_ger_levy_crossbow` | 瑞典農民弩手 (`Bonde Armborst`) | T1–T2 | 無甲–輕甲 |
| `std_ger_militia_pike` | 城鎮長槍民兵 | T3 | 輕甲 |
| `std_ger_militia_musket` | 地方火繩民兵 (`Knektar`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_finnish_archers` | 芬蘭極地弓手 | 無甲–輕甲 | `eth_finnic` 森林隱藏與抗嚴寒 |
| `aor_` | `aor_finnish_scouts` | 芬蘭森林輕騎 | 輕甲 | `eth_finnic` (`Hakkapeliitta` 前身) |
| `merc_` | *(波羅的海／三十年戰爭池)* | **蘇格蘭火槍傭兵旅**、德意志 `Reiters`、漢薩傭兵 | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（長矛／長槍旅） | 遠程壓制（達拉納重弩→齊射火槍） | 機動突擊（芬蘭騎兵／重騎 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期烏普薩拉王國** | `swe_t1_svea_axemen`<br>**斯韋阿王室戰斧衛隊** | `swe_t1_nordic_archers`<br>**瑞典王家弓手** | `swe_t1_svea_horse`<br>**瑞典王室輕重騎** |
| **T2 盛期達拉納起義** | `swe_t2_dalkarlar_pikes`<br>**達拉納長矛方陣 (`Dalkarlar`)** | `swe_t2_dalkarlar_crossbow`<br>**達拉納自由農重弩團** | `swe_t2_fralse_knights`<br>**瑞典貴族騎士 (`Frälse`)**（＋下馬劍盾） |
| **T3 晚期瓦薩獨立軍** | `swe_t3_vasa_pikemen`<br>**瓦薩重甲長槍團** | `swe_t3_vasa_arquebus`<br>**瓦薩常備火繩銃手** | `swe_t3_smaland_horse`<br>**斯莫蘭中裝騎兵** |
| **T4 改制帝國 (`swe1`)**<br>*(古斯塔夫軍事革命，1611–1680)* | `swe1_t4_brigade_pikemen`<br>**瑞典藍黃旅長槍團 (`Swedish Brigade`)** | `swe1_t4_brigade_musketeers`<br>**古斯塔夫三段齊射火槍團** | `swe1_t4_hakkapeliitta`<br>**哈克佩里塔芬蘭突擊騎兵 (`Hakkapeliitta`)** *(衝鋒白刃極強)* |
| **歸化民族轉正** | *(僅直系可納入吸納丹麥／波蘭／德意志後的 `std_assim_*`)* | — | — |

### 4. 第四層：政權專屬精英（前期宗教/貴族團 → `swe1` 轉型皇家近衛）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 聖布里吉特／六芒星騎士團** *(前期)* → **古斯塔夫黃衣近衛團 (`Gula Brigaden`)** *(T4 改制)* | • `swe_guard_musket`（近衛齊射火槍手） | • `swe_guard_lifeguard`（**瑞典王室黃衣長槍與近衛騎兵**） | 斯德哥爾摩王都專屬；T4 改制為王牌常備旅 |
| **② 芬蘭皇家騎兵營** *(Turku)* | • `swe_fin_jaegers`（芬蘭火繩獵兵） | • `swe_fin_shock_cav`（**皇家哈克佩里塔精銳**） | 芬蘭領地專屬；與黃衣近衛同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：17 世紀全歐頂尖機動野戰砲兵，至 `T4` `std_culverin` 與 `grp_basilisk`。
- **海軍**：`std_longboat`、`grp_knarr`、`std_cog` → `grp_dragon_boat`、`std_holk` → `std_gun_holk` → `std_galleon`、`grp_fleute`、`grp_pinasse`。
- **單人君主／將軍 `.mesh`**：`viking_general_lod0.mesh`（早期）、`late_general_northern_lod0.mesh`（瓦薩／古斯塔夫時期）。
