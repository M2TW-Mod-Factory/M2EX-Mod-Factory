# `cas0` 卡斯提爾王國（Reino de Castilla）— 定案軍制藍圖

- **四碼代碼**：`cas0`（後期合併轉型：`spa2` 西班牙帝國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 4（伊比利／南義／十字軍民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：卡斯提爾主體 + `eth_basque`（納瓦拉/巴斯克）
- **境內邊區／少數民族（`aor_`）**：`eth_andalusi`（南部收復區莫里斯科人）
- **對應正規軍特徵**：自古主體帶來 **標槍輕騎 (`Jinetes`) ＋ 羅德萊羅斯盾劍 ＋ 16 世紀西班牙大方陣 (`Tercio`)** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 4 母體 ＋ 卡斯提爾別名）
| 單位 ID | 卡斯提爾顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ib_levy_spear` | 市鎮徵召矛兵 (`Peones`) | T1 | 無甲 |
| `std_ib_levy_crossbow` | 城鎮民兵弩手 (`Ballesteros de Milicia`) | T1–T2 | 無甲–輕甲 |
| `std_ib_militia_pike` | 伊比利長槍民兵 (`Piqueros de Milicia`) | T3 | 輕甲 |
| `std_ib_militia_musket` | 地方火繩民兵 (`Milicia Provincial`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_basque_javelins` | 巴斯克山地標槍手 | 無甲–輕甲 | `eth_basque` 北部山岳消耗兵 |
| `aor_` | `aor_andalusi_skirmish` | 莫里斯科輕弩／火槍手 | 無甲–輕甲 | `eth_andalusi` 依無火藥/火藥時代自動切換 |
| `merc_` | *(伊比利／地中海池)* | `Almogávares` 山岳兵、熱那亞重弩手、德意志 `Landsknechte`（哈布斯堡期） | 輕–中甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（盾劍／長槍） | 遠程壓制（弩→火槍） | 機動突擊（輕標槍騎＋重騎 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期收復失地** | `cas_t1_concejo_spears`<br>**自治市鎮重矛兵 (`Concejo`)** | `cas_t1_crossbowmen`<br>**卡斯提爾常備弩手** | `cas_t1_jinetes`<br>**希內特標槍輕騎 (`Jinetes`)**（高機動游擊） |
| **T2 盛期王國軍** | `cas_t2_rodeleros`<br>**羅德萊羅斯圓盾劍士 (`Rodeleros`)** | `cas_t2_heavy_crossbow`<br>**王室重裝鋼弩手 (`Ballesteros`)** | `cas_t2_caballeros`<br>**卡斯提爾貴族騎士 (`Caballeros`)**（＋下馬劍盾） |
| **T3 晚期哥德常備** | `cas_t3_hermandad_pikes`<br>**聖兄弟會長槍兵 (`Santa Hermandad`)** | `cas_t3_espingarderos`<br>**早期手銃火繩兵 (`Espingarderos`)** | `cas_t3_royal_lancers`<br>**卡斯提爾王室重裝槍騎**（＋下馬重劍） |
| **T4 改制帝國 (`spa2`)**<br>*(西班牙大方陣，1534–1680)* | `spa2_t4_tercio_pikemen`<br>**西班牙老團長槍手 (`Tercio Viejo`)** | `spa2_t4_tercio_musketeers`<br>**西班牙大方陣火繩槍團** | `spa2_t4_imperial_cuirassiers`<br>**帝國重裝胸甲騎兵**（＋下馬火槍/劍） |
| **歸化民族轉正** | *(僅君主直系可納入征服摩爾／亞拉岡／義大利／低地後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 聖地牙哥騎士團**<br>*(Order of Santiago)* | • `cas_santiago_crossbow`（聖地牙哥弩手）<br>• `cas_santiago_rodeleros`（團部盾劍護衛） | • `cas_santiago_knights`（**聖地牙哥紅十字重騎**＋下馬重劍） | 偏重衝擊突破與聖戰狂熱；卡斯提爾北部／中部專屬 |
| **② 卡拉特拉瓦／阿爾坎塔拉騎士團**<br>*(Order of Calatrava)* | • `cas_calatrava_spears`（邊境城堡長矛軍士）<br>• `cas_calatrava_jinetes`（團部標槍輕騎） | • `cas_calatrava_knights`（**卡拉特拉瓦黑十字重騎**） | 偏重南部邊境要塞防禦；與聖地牙哥同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` / 南歐砲手）**：全線至 `T4` `std_culverin` 與 `grp_basilisk`。
- **海軍**：`std_cog`、`std_galley` → `std_holk`、`std_caravel`、`std_war_galley` → `std_carrack`、`grp_grande_carrack`、`grp_galleass` → `std_galleon`、`grp_xebec`。
- **單人君主／將軍 `.mesh`**：`spanish_general_lod0.mesh`、`spanish_captain_lod0.mesh`。
