# `ire0` 愛爾蘭王國（Kingdom of Ireland）— 定案軍制藍圖

- **四碼代碼**：`ire0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 1（不列顛／凱爾特民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_irish`（愛爾蘭蓋爾人）
- **境內邊區／少數民族（`aor_`）**：都柏林／沃特福德港市諾斯-愛爾蘭混血民（`Ostmen`）
- **對應正規軍特徵**：**非重騎文化**——鎖定基礎馬廄僅出輕騎（`Hobelars`），自古主體帶來 **`Kern` 標槍森林游擊＋`Gallowglass` 鎖甲雙手重斧** 的獨特近戰與消耗體系。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 1 母體 ＋ 愛爾蘭別名）
| 單位 ID | 愛爾蘭顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_brit_levy_spear` | 部落矛兵 (`Bonnacht Spearmen`) | T1 | 無甲 |
| `std_brit_levy_bow` | 蓋爾短弓民兵 (`Irish Archers`) | T1–T2 | 無甲–輕甲 |
| `std_brit_militia_pike` | 愛爾蘭長槍民兵 (`Irish Pikemen`) | T3 | 輕甲 |
| `std_brit_militia_musket` | 邦聯火繩民兵 (`Confederate Levy`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_irish_kern` | 凱恩標槍斥候 (`Kern`) | 無甲–輕甲 | `eth_irish` 高速投擲標槍＋森林隱藏 |
| `aor_` | `aor_ostmen_axemen` | 奧斯特曼港市斧兵 (`Ostmen`) | 輕甲 | 都柏林維京遺風沿海戰士 |
| `merc_` | *(群島／伊比利援軍)* | 高地重斧傭兵、西班牙火槍遠征兵（1600 年代） | 輕–中甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（重斧／長槍） | 遠程／游擊（標槍／火槍） | 機動支援（僅輕中騎，含 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期蓋爾衛隊** | `ire_t1_ostmen_guard`<br>**蓋爾王室戰斧衛士** | `ire_t1_veteran_kern`<br>**精銳凱恩標槍兵**（雙重標槍） | `ire_t1_irish_horse`<br>**蓋爾貴族輕騎**（標槍＋下馬劍盾） |
| **T2 盛期職業雇傭化** | `ire_t2_gallowglass`<br>**加洛格拉斯鎖甲重斧 (`Gallowglass`)** | `ire_t2_galloglass_skirmish`<br>**精銳飛斧標槍衛隊** | `ire_t2_hobelars`<br>**霍貝拉邊境輕騎 (`Hobelars`)**（高機動＋下馬偵察） |
| **T3 晚期重裝改革** | `ire_t3_heavy_gallowglass`<br>**高王親衛重裝巨斧兵** | `ire_t3_irish_calivermen`<br>**早期愛爾蘭輕火銃手 (`Calivermen`)** | `ire_t3_gaelic_lancers`<br>**蓋爾中裝騎槍手**（外援改編） |
| **T4 近代邦聯軍** | `ire_t4_oneill_pikemen`<br>**奧尼爾近代長槍團** | `ire_t4_oneill_musketeers`<br>**紅腿火繩槍團 (`Redshanks Musketeers`)** | `ire_t4_confed_dragoons`<br>**愛爾蘭邦聯龍騎兵**（下馬火槍） |
| **歸化民族轉正** | *(僅君主直系可納入征服英格蘭／蘇格蘭後的 `std_assim_welsh` / `std_assim_english` 重騎與長弓)* | — | — |

### 4. 第四層：政權專屬精銳（愛爾蘭聖約翰修會分館 ／ 蓋爾高王親衛團）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位 |
| :--- | :--- | :--- | :--- |
| **① 基爾梅納姆聖約翰分館**<br>*(Kilmainham Priory)* | • `ire_priory_sergeants`（修會盾矛手） | • `ire_priory_knights`（**愛爾蘭聖約翰重騎**） | 彌補本土極度缺乏重騎兵的結構弱點 |
| **② 蓋爾紅手騎士團**<br>*(Order of the Red Hand，阿爾斯特)* | • `ire_redhand_kern`（紅手扈從標槍手） | • `ire_redhand_champions`（**阿爾斯特重斧親衛**） | 與修會分館互斥；純步戰狂熱破甲核心 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：偏基礎攻城與要塞防禦（至 `T3` 加農）。
- **海軍**：`std_longboat`、`grp_knarr`、`std_cog`（島嶼基礎運輸與沿海護航）。
- **單人君主／將軍 `.mesh`**：`irish_king_lod0.mesh`、`oneill_general_lod0.mesh`。
