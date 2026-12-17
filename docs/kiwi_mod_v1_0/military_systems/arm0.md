# `arm0` 奇里乞亞亞美尼亞王國（Կիլիկիոյ Հայկական Թագաւորութիւն）— 定案軍制藍圖

- **四碼代碼**：`arm0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`orthodox`（亞美尼亞使徒教會）
- **民兵外觀群**：**群 7（拜占庭／巴爾幹／高加索民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_armenian`（亞美尼亞人）
- **境內邊區／少數民族（`aor_`）**：`eth_maronite_syrian`、托羅斯山民
- **對應正規軍特徵**：融合 **波斯-拜占庭重騎 (`Ayrudzi`) ＋ 拉丁十字軍鎖板裝備 ＋ 托羅斯山區堡壘重弩**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 7 母體 ＋ 亞美尼亞別名）
| 單位 ID | 亞美尼亞顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_balk_levy_spear` | 奇里乞亞山地矛兵 | T1 | 無甲 |
| `std_balk_levy_bow` | 亞美尼亞民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_balk_militia_pike` | 西斯城防長槍民兵 | T3 | 輕甲 |
| `std_balk_militia_musket` | 高原火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_taurus_archers` | 托羅斯山區伏擊弓手 | 無甲–輕甲 | `eth_armenian` 山岳守城兵 |
| `aor_` | `aor_cilician_syrians` | 敘利亞基督教輕步 | 無甲–輕甲 | `eth_maronite_syrian` |
| `merc_` | *(黎凡特／安納托利亞池)* | 十字軍自由騎士、熱那亞水手弩兵、喬治亞高加索步兵 | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（山岳盾矛／重步） | 遠程壓制（山地重弩→梅利克火槍） | 機動突擊（亞美尼亞重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期魯本王朝** | `arm_t1_armenian_spears`<br>**亞美尼亞山岳盾矛兵** | `arm_t1_cilician_archers`<br>**奇里乞亞常備弓手** | `arm_t1_ayrudzi`<br>**艾魯齊重裝貴族騎 (`Ayrudzi`)** |
| **T2 盛期海屯與拉丁化** | `arm_t2_naxarar_guard`<br>**納哈拉爾重甲盾劍衛 (`Naxarar`)** | `arm_t2_heavy_crossbow`<br>**奇里乞亞大盾重弩團** | `arm_t2_azatavrear`<br>**阿扎塔夫雷亞爾騎士 (`Azatavrear`)**（十字軍化重騎） |
| **T3 晚期山岳守衛** | `arm_t3_heavy_halberds`<br>**西斯城堡重甲戟衛** | `arm_t3_melik_handgun`<br>**亞美尼亞早期火銃手** | `arm_t3_noble_lancers`<br>**亞美尼亞板甲騎槍手** |
| **T4 近代梅利克自治線** | `arm_t4_melik_pikemen`<br>**高地自治領長槍團** | `arm_t4_melik_musketeers`<br>**梅利克山岳火槍團 (`Meliks`)** | `arm_t4_armenian_cuirassiers`<br>**高原胸甲騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納喬治亞／希臘／敘利亞後的 `std_assim_*`)* | — | — |

### 4. 第四層：政權專屬精銳（東正教王室團 vs 十字軍駐防團，同城互斥）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 魯本王室「納哈拉爾」近衛團** | • `arm_royal_crossbow`（王宮重弩護衛） | • `arm_royal_ayrudzi`（**王室鐵甲艾魯齊重騎**） | 西斯王都專屬本土核心 |
| **② 巴格拉斯十字軍同盟駐地** *(Bagras)* | • `arm_crusader_sergeants`（拉丁盾矛軍士） | • `arm_crusader_knights`（**奇里乞亞拉丁重騎**） | 敘利亞門戶要塞；與王室團互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`greek_caucasus`）**：至 `T3` 加農／臼砲。
- **海軍**：`std_galley`、`grp_dromon`、`grp_pamphilon`（奇里乞亞沿海港）。
- **單人君主／將軍 `.mesh`**：`eastern_chris_gen_lod0.mesh`、`e_chris_captain_lod0.mesh`。
