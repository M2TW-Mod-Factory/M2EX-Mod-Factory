# `ilk0` 伊兒汗國／薩非波斯體系（Ilkhanate → Safavid Persia）— 定案軍制藍圖

- **四碼代碼**：`ilk0`（後期轉型：`per1` 薩非波斯帝國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`middle_eastern` / **宗教**：`pagan`（可改宗 `islam` 什葉派）
- **民兵外觀群**：**群 8（伊斯蘭城鎮民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_mongol_tatar`（蒙古伊兒汗）
- **境內邊區／少數民族（`aor_`）**：`eth_kurd_daylamite`、`eth_turcoman`、`eth_georgian`、`eth_armenian`
- **對應正規軍特徵**：`ilk0` 時期為 **蒙古怯薛弓騎 ＋ 波斯攻城火器**；改宗轉型 `per1` 薩非帝國後，形成 **基茲爾巴什紅頭軍 (`Qizilbash`) ＋ 阿拔斯火繩槍團 (`Tofangchi`) ＋ 高加索古拉姆火銃騎**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 8 母體 ＋ 波斯別名）
| 單位 ID | 波斯顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_isl_levy_spear` | 伊朗城鎮矛兵 | T1 | 無甲 |
| `std_isl_levy_bow` | 呼羅珊民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_isl_militia_pike` | 大不里士長槍民兵 | T3 | 輕甲 |
| `std_isl_militia_musket` | 波斯火繩銃民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_daylamite_javelins` | 戴拉姆山地標槍兵 | 無甲–輕甲 | `eth_kurd_daylamite` 里海山脈抗騎步兵 |
| `aor_` | `aor_kurdish_horse` | 庫德山地輕弓騎 | 輕甲 | `eth_kurd_daylamite` 札格羅斯山脈 |
| `merc_` | *(伊朗／高加索池)* | 喬治亞／亞美尼亞雇傭重步、阿富汗部落傭兵 | 輕–重甲 | — |

### 3. 第三層：汗國／沙阿直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（戴拉姆→薩非步兵） | 遠程壓制（弓手→托凡奇火槍） | 機動突擊（具裝騎→紅頭軍 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期花剌子模–波斯** | `ilk_t1_daylam_heavy`<br>**戴拉姆重甲標槍衛** | `ilk_t1_persian_archers`<br>**呼羅珊常備步弓手** | `ilk_t1_khwarazmian_cav`<br>**花剌子模鎖札甲重騎** |
| **T2 盛期伊兒汗國** | `ilk_t2_ilkhan_foot`<br>**伊兒汗重甲盾步兵** | `ilk_t2_mongol_bow_horse`<br>**伊兒汗蒙古複合弓騎** | `ilk_t2_ilkhan_lancers`<br>**伊兒汗具裝重騎 (`Savaran`)** |
| **T3 晚期薩非建國 (`per1`)** | `per1_t3_georgian_ghulam_foot`<br>**高加索歸化重劍衛** | `per1_t3_early_tofangchi`<br>**早期薩非火繩銃手** | `per1_t3_qizilbash`<br>**基茲爾巴什紅頭重騎 (`Qizilbash`)** |
| **T4 近代阿拔斯改革 (`per1`)**<br>*(1587–1680)* | `per1_t4_shah_pikemen`<br>**波斯沙阿長槍近衛** | `per1_t4_tofangchi`<br>**托凡奇齊射火繩槍團 (`Tofangchi`)** | `per1_t4_safavid_ghulams`<br>**阿拔斯古拉姆火銃重騎 (`Ghulams`)** |
| **歸化民族轉正** | *(僅直系可納入吸納喬治亞／亞美尼亞／阿拉伯後的 `std_assim_*`)* | — | — |

### 4. 第四層：政體宗教專屬精銳（隨 `pagan` → `islam` 轉 `per1` 切換）
| 體系 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位 |
| :--- | :--- | :--- | :--- |
| **① 伊兒汗怯薛王帳** *(早期 `ilk0`)* | • `ilk_keshig_bow`（大汗親衛步弓） | • `ilk_keshig_heavy`（**伊兒汗金帳具裝怯薛**） | 大不里士／馬拉蓋王帳直屬 |
| **② 薩非十二伊瑪目「紅頭軍」** *(改制 `per1`)* | • `per1_sufi_guard`（蘇菲狂熱火銃衛士） | • `per1_qizilbash_elite`（**沙阿紅頭軍死士重騎**） | 改宗什葉派與轉型 `per1` 後替換解鎖 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`islamic` / `steppe`）**：`ilk0` 時期擅長 `grp_rocket_launcher` 與重投石機；`per1` 阿拔斯改革後解鎖 `std_cannon`、`std_culverin`（沙阿砲兵 `Tupchi`）。
- **海軍**：波斯灣港口配 `std_dhow`、`std_baghlah`。
- **單人君主／沙阿 `.mesh`**：`khan_elite_lod0.mesh`、`mongol_general_lod0.mesh`、`middle_eastern_sultan_lod0.mesh`。
