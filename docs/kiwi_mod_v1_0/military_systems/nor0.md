# `nor0` 挪威王國（Kongeriget Norge）— 定案軍制藍圖

- **四碼代碼**：`nor0`（後期合併選項：`dno2` 丹麥-挪威聯合王國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`（16 世紀轉 `protestant` 路德宗）
- **民兵外觀群**：**群 3（日耳曼／北歐民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_nordic`（挪威諾斯人）
- **境內邊區／少數民族（`aor_`）**：`eth_finnic`（拉普蘭/薩米極地）、`eth_scottish_gael`（奧克尼群島）
- **對應正規軍特徵**：**非重騎兩棲海洋文化**——鎖定基礎馬廄僅出輕騎；核心為 **極強重甲雙手斧步兵 (`Hird`) ＋ 山地滑雪獵兵 (`Birkebeiner`) ＋ 北大西洋遠洋長船**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 3 母體 ＋ 挪威別名）
| 單位 ID | 挪威顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ger_levy_spear` | 峽灣農民矛兵 (`Bonde Levy`) | T1 | 無甲 |
| `std_ger_levy_crossbow` | 北方民兵弓弩手 | T1–T2 | 無甲–輕甲 |
| `std_ger_militia_pike` | 奧斯陸長槍民兵 | T3 | 輕甲 |
| `std_ger_militia_musket` | 峽灣火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_sami_hunters` | 薩米極地滑雪獵弓手 | 無甲–輕甲 | `eth_finnic` 極寒無減益伏擊兵 |
| `aor_` | `aor_isles_axemen` | 奧克尼／赫布里底斧兵 | 無甲–輕甲 | `eth_scottish_gael` 群島戰士 |
| `merc_` | *(北海池)* | 蘇格蘭高地傭兵、北海僱傭船 | 輕–中甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰核心（雙手重斧／戟衛） | 遠程壓制（長弓→滑雪火槍獵兵） | 機動／兩棲突擊（無重騎，靠輕騎與登陸精銳） |
| :--- | :--- | :--- | :--- |
| **T1 早期哈拉爾時代** | `nor_t1_hirdmen`<br>**王室希爾德斧盾侍衛 (`Hird`)** | `nor_t1_norse_bowmen`<br>**挪威遠洋長弓手** | `nor_t1_birkebeiner`<br>**樺樹皮腿山地戰士 (`Birkebeiner`)** *(極速步兵)* |
| **T2 盛期哈康四世** | `nor_t2_skutilsvein`<br>**斯庫特爾斯溫重甲騎士步戰 (`Skutilsvein`)** | `nor_t2_heavy_crossbow`<br>**峽灣重裝弩手** | `nor_t2_fjord_scouts`<br>**挪威山地輕騎** *(僅輕騎)* |
| **T3 晚期卡爾馬時期** | `nor_t3_royal_halberds`<br>**卑爾根重甲戟衛** | `nor_t3_berg_arquebus`<br>**挪威早期火銃獵兵** | *(依賴步戰重裝兩棲登陸)* |
| **T4 近代丹挪時期** | `nor_t4_norwegian_pike`<br>**挪威邊防長槍團** | `nor_t4_skilopere`<br>**挪威滑雪火繩槍獵兵 (`Skiløpere`)** | `nor_t4_northern_dragoons`<br>**挪威北方龍騎兵**（下馬火槍） |
| **歸化民族轉正** | *(僅直系可納入征服丹麥／蘇格蘭／英格蘭後的 `std_assim_*` 補齊重騎)* | — | — |

### 4. 第四層：政權專屬精銳（挪威無大型宗教騎士團，採「王室戰團與極地獵兵營」）
| 系統 | 輔助人員層 | 核心精銳層 | 定位 |
| :--- | :--- | :--- | :--- |
| **① 王室希爾德巨斧團**<br>*(Royal Hird)* | • `nor_hird_archers`（希爾德精銳長弓） | • `nor_hird_berserkers`（**王室雙手丹麥巨斧親衛**） | 最高近戰劈砍與破甲步兵團 |
| **② 奧拉夫朝聖海防營** | • `nor_olaf_crossbow`（特隆赫姆弩手） | • `nor_olaf_marines`（**重甲兩棲登陸重步**） | 與希爾德巨斧團同城互斥；專精渡海攻堅 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：基礎攻城與海防砲（至 `T3` 加農）。
- **海軍（北大西洋航海）**：`std_longboat`、**`grp_knarr`（冰島／格陵蘭核心）**、`std_cog` → `grp_dragon_boat`、`std_holk`。
- **單人君主／將軍 `.mesh`**：`norwegian_king_lod0.mesh`、`haakon_general_lod0.mesh`、`viking_general_lod0.mesh`。
