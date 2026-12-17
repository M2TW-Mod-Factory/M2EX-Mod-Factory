# `moo0` 穆拉比特／穆瓦希德／摩爾王朝（Moors）— 定案軍制藍圖

- **四碼代碼**：`moo0`（後期轉型：`moo1` 薩阿德王朝／摩洛哥蘇丹國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`middle_eastern` / **宗教**：`islam`（遜尼派）
- **民兵外觀群**：**群 8（伊斯蘭城鎮民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_berber`（馬格里布柏柏爾） + `eth_andalusi`（安達盧斯）
- **境內邊區／少數民族（`aor_`）**：撒哈拉圖阿雷格駝騎
- **對應正規軍特徵**：自古雙主體帶來 **撒哈拉長矛方陣 (`Lamtuna`) ＋ 柏柏爾標槍騎 (`Jinetes`)／駱駝騎 ＋ 安達盧斯重弩與薩阿德火繩槍** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 8 母體 ＋ 摩爾別名）
| 單位 ID | 摩爾顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_isl_levy_spear` | 柏柏爾部落矛兵 | T1 | 無甲 |
| `std_isl_levy_bow` | 安達盧斯輕弓手 | T1–T2 | 無甲–輕甲 |
| `std_isl_militia_pike` | 馬格里布長矛民兵 | T3 | 輕甲 |
| `std_isl_militia_musket` | 非斯火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_tuareg_camels` | 圖阿雷格沙漠駝騎 | 無甲–輕甲 | `eth_berber` 驚嚇戰馬專精 |
| `aor_` | `aor_andalusi_crossbow` | 安達盧斯城市弩／火槍手 | 輕甲 | `eth_andalusi` 依時代切換 |
| `merc_` | *(北非／西地中海池)* | 流亡伊比利基督教騎士 (`Farois`)、巴巴里海盜水兵 | 輕–重甲 | — |

### 3. 第三層：蘇丹直系（Sultanate Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（柏柏爾矛陣／黑衛隊） | 遠程壓制（安達盧斯重弩→火槍） | 機動突擊（標槍騎／重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期穆拉比特** | `moo_t1_lamtuna_spears`<br>**拉姆圖納長矛方陣 (`Lamtuna`)** | `moo_t1_andalusi_bows`<br>**安達盧斯常備弩手** | `moo_t1_berber_jinetes`<br>**柏柏爾標槍輕騎** |
| **T2 盛期穆瓦希德–格拉納達** | `moo_t2_christian_guard_foot`<br>**摩爾大盾劍盾衛** | `moo_t2_granadan_crossbow`<br>**格拉納達鋼製重弩團** | `moo_t2_andalusi_knights`<br>**安達盧斯重裝騎士**（＋下馬劍盾） |
| **T3 晚期阿爾卡薩爾前夕** | `moo_t3_hasham_halberds`<br>**馬格里布重甲戟衛** | `moo_t3_morisco_handgun`<br>**莫里斯科火繩銃手** | `moo_t3_christian_knights`<br>**蘇丹流亡基督教重騎 (`Farois`)** |
| **T4 改制薩阿德 (`moo1`)**<br>*(三王戰役火藥改革，1550–1680)* | `moo1_t4_abid_bukhari_pike`<br>**布哈里黑衛隊重步 (`Abid`)** | `moo1_t4_saadi_musketeers`<br>**薩阿德火繩槍團 & 駝載火槍** | `moo1_t4_saadi_heavy_cav`<br>**薩阿德馬穆魯克式重騎** |
| **歸化民族轉正** | *(僅直系可納入吸納伊比利／西西里／埃及後的 `std_assim_*`)* | — | — |

### 4. 第四層：蘇丹近衛軍團（取代西方騎士團，同城互斥）
| 軍事體系 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 布哈里黑衛隊 (`Abid al-Bukhari`)** *(馬拉喀什／梅克內斯)* | • `moo_abid_skirmish`（黑衛隊標槍/火銃手） | • `moo_abid_heavy`（**蘇丹忠誠黑人重步與重騎**） | 類似馬穆魯克的絕對忠誠奴隸軍 |
| **② 巴巴里海事私掠軍團** *(阿爾及爾／丹吉爾)* | • `moo_corsair_musket`（海盜火繩銃兵） | • `moo_corsair_raiders`（**重甲登陸私掠劍盾**） | 沿海港口專屬；與黑衛隊互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`islamic`）**：至 `T4` `std_culverin`。
- **海軍（西地中海私掠霸主）**：`std_dhow`、`std_galley`、`std_galiot` → `std_baghlah`、`std_war_galley`、**`grp_fusta`** → `std_fire_ship` → **`grp_xebec`**。
- **單人君主／蘇丹 `.mesh`**：`middle_eastern_sultan_lod0.mesh`、`islamic_captain_lod0.mesh`。
