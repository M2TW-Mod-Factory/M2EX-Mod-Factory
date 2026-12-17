# `hre0` 神聖羅馬帝國／奧地利（Heiliges Römisches Reich）— 定案軍制藍圖

- **四碼代碼**：`hre0`（後期分裂選項：`plg9` 德意志新教同盟）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 3（日耳曼／北歐民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：日耳曼核心 + `eth_bohemian`（波希米亞）
- **境內邊區／少數民族（`aor_`）**：`eth_swiss`、`eth_flemish_walloon`、`eth_croat_dalmatian`、`eth_italian_maritime`
- **對應正規軍特徵**：自古主體帶來 **帝國哥德重騎 ＋ `Landsknechte` 雙手劍長槍 ＋ 波希米亞 `wagon_fort` 大車堡** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 3 母體 ＋ 神羅別名）
| 單位 ID | 神羅顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ger_levy_spear` | 帝國自由市矛兵 (`Bürgerwehr`) | T1 | 無甲 |
| `std_ger_levy_crossbow` | 市鎮民兵弩手 (`Armbrustschützen`) | T1–T2 | 無甲–輕甲 |
| `std_ger_militia_pike` | 德意志長槍民兵 (`Stadtpikeniere`) | T3 | 輕甲 |
| `std_ger_militia_musket` | 地方火繩民兵 (`Landwehr`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_bohemian_wagon_crossbow` | 波希米亞大車堡弩手 (`wagon_fort`) | 輕甲 | `eth_bohemian` 可部署大車堡（火藥後解鎖手銃版） |
| `aor_` | `aor_croat_border_horse` | 克羅埃西亞邊防輕騎 | 輕甲 | `eth_croat_dalmatian` 東南抗鄂圖曼前線 |
| `merc_` | *(中歐／神羅核心熱區)* | **`Landsknechte` 雙餉大劍與長槍**、**`Reiters` 黑騎士**、瑞士方陣 | 輕–重甲 | 全歐最大傭兵出產地 |

### 3. 第三層：皇室直系（Imperial Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（戰戟／雙手劍／長槍） | 遠程壓制（鋼弩→火繩槍） | 機動突擊（帝國重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期薩利安–霍亨斯陶芬** | `hre_t1_ministeriales_foot`<br>**帝國皇室家臣矛衛 (`Ministeriales`)** | `hre_t1_imperial_crossbow`<br>**帝國常備弩手** | `hre_t1_imperial_knights`<br>**帝國騎士 (`Reichsritter`)**（＋下馬劍盾） |
| **T2 盛期哈布斯堡初興** | `hre_t2_forlorn_hope`<br>**日耳曼雙手劍與戟衛** | `hre_t2_heavy_crossbow`<br>**維也納鋼製重弩手** | `hre_t2_gothic_knights`<br>**帝國哥德板甲騎士**（＋下馬雙手劍） |
| **T3 文藝復興馬克西米利安** | `hre_t3_landsknecht_pikes`<br>**帝國蘭茨克內希特方陣** | `hre_t3_landsknecht_handgun`<br>**帝國常備火繩銃團** | `hre_t3_maximilian_knights`<br>**馬克西米利安全板甲重騎** |
| **T4 近代三十年戰爭** | `hre_t4_imperial_pikemen`<br>**華倫斯坦帝國長槍團** | `hre_t4_imperial_musketeers`<br>**帝國齊射火繩槍團** | `hre_t4_pappenheimers`<br>**帕彭海姆胸甲重騎**（＋下馬手槍/馬刀） |
| **歸化民族轉正** | *(僅直系可納入波希米亞大車堡手銃、`std_assim_swiss` / `std_assim_hungarian` / `std_assim_italian`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 條頓／聖喬治帝國騎士團**<br>*(Order of St. George in Carinthia)* | • `hre_george_halberds`（帝國戟兵護衛）<br>• `hre_george_crossbow`（騎士團重弩） | • `hre_george_knights`（**帝國聖喬治板甲重騎**） | 奧地利／南德邊疆抗鄂圖曼專用 |
| **② 金羊毛／皇室近衛團**<br>*(Habsburg Court Order)* | • `hre_court_zweihander`（皇室雙手巨劍衛隊） | • `hre_court_knights`（**哈布斯堡皇室重騎**） | 維也納／布拉格皇都專屬；與邊疆團互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：至 `T4` `std_culverin` 與 `grp_basilisk`（含 T3 *Faule Metze* 巨砲 `grp_grand_bombard`）。
- **海軍**：`std_cog` → `std_holk`、`grp_kaffenkahn` → `std_gun_holk`、`std_carrack` → `std_galleon`、`grp_fleute`、`grp_pinasse`。
- **單人君主／將軍 `.mesh`**：`roman_emperor_lod0.mesh`、`late_general_northern_lod0.mesh`、`teutonic_general_lod0.mesh`。
