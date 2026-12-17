# `den0` 丹麥王國（Kongeriget Danmark）— 定案軍制藍圖

- **四碼代碼**：`den0`（後期合併選項：`dno2` 丹麥-挪威聯合王國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`（16 世紀轉 `protestant` 路德宗）
- **民兵外觀群**：**群 3（日耳曼／北歐民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_nordic`（丹麥諾斯人）
- **境內邊區／少數民族（`aor_`）**：荷爾斯泰因日耳曼、`eth_prussian_baltic`（愛沙尼亞領地）
- **對應正規軍特徵**：自古主體帶來 **維京雙手戰斧侍衛 ＋ 北海海軍霸權 ＋ 歐陸重騎** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 3 母體 ＋ 丹麥別名）
| 單位 ID | 丹麥顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ger_levy_spear` | 列丁徵召水手矛兵 (`Leding Levy`) | T1 | 無甲 |
| `std_ger_levy_crossbow` | 城鎮民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ger_militia_pike` | 丹麥長槍民兵 | T3 | 輕甲 |
| `std_ger_militia_musket` | 日德蘭火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_holstein_spears` | 荷爾斯泰因邊境矛兵 | 無甲–輕甲 | 日德蘭南部領地輔兵 |
| `aor_` | `aor_estonian_auxiliaries` | 愛沙尼亞林地獵兵 | 無甲–輕甲 | `eth_prussian_baltic` 波羅的海領地 |
| `merc_` | *(北歐／波羅的海池)* | 蘇格蘭僱傭旅、德意志 `Landsknechte`、漢薩傭兵船 | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（戰斧／重戟線） | 遠程壓制（弓弩→火槍線） | 機動突擊（丹麥重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期後維京王國** | `den_t1_huscarls`<br>**丹麥雙手斧侍衛 (`Huscarls`)** | `den_t1_norse_archers`<br>**丹麥長弓侍從** | `den_t1_danish_horsemen`<br>**丹麥王室騎兵**（＋下馬戰斧） |
| **T2 盛期瓦爾德馬霸權** | `den_t2_heavy_axemen`<br>**北歐重甲長柄斧衛** | `den_t2_nordic_crossbow`<br>**丹麥城防重弩手** | `den_t2_danish_knights`<br>**波羅的海十字軍騎士**（＋下馬劍盾） |
| **T3 晚期卡爾馬聯合** | `den_t3_kalmar_halberds`<br>**卡爾馬重裝戟衛 (`Obudshaer`)** | `den_t3_danish_handgun`<br>**丹麥海防手銃手** | `den_t3_holstein_knights`<br>**荷爾斯泰因板甲重騎** |
| **T4 近代克里斯蒂安四世** | `den_t4_danish_pikemen`<br>**皇家丹麥長槍團** | `den_t4_danish_musketeers`<br>**丹麥近衛火繩槍團** | `den_t4_elephant_cuirassiers`<br>**皇家胸甲騎兵 (`Lifeguard`)** |
| **歸化民族轉正** | *(僅直系可納入吸納挪威／瑞典／波羅的海後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 丹尼布羅格／大象騎士團**<br>*(Order of the Dannebrog / Elephant)* | • `den_dannebrog_axes`（白紅十字重斧衛）<br>• `den_dannebrog_crossbow`（騎士團重弩） | • `den_dannebrog_knights`（**丹尼布羅格十字軍重騎**） | 羅斯基勒／愛沙尼亞十字軍專屬 |
| **② 漢薩海軍陸戰衛隊**<br>*(Sound Toll Garrison)* | • `den_sound_handgun`（海峽砲台火銃手） | • `den_sound_marines`（**海峽重裝艦載戟衛**） | 厄勒海峽海防專屬；與大象騎士團同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：至 `T4` `std_culverin`。
- **海軍（北歐頂級）**：`std_longboat`、`grp_knarr`、`std_cog` → `grp_dragon_boat`、`std_holk` → `std_gun_holk` → `std_galleon`、`grp_fleute`、`grp_pinasse`。
- **單人君主／將軍 `.mesh`**：`viking_general_lod0.mesh`、`viking_captain_lod0.mesh`、`late_general_northern_lod0.mesh`。
