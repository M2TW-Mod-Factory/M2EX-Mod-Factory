# `ara0` 亞拉岡王國（Corona de Aragón）— 定案軍制藍圖

- **四碼代碼**：`ara0`（後期合併選項：`spa2` 西班牙帝國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 4（伊比利／南義／十字軍民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：亞拉岡/加泰隆尼亞主體 + `eth_basque`
- **境內邊區／少數民族（`aor_`）**：`eth_italian_maritime`（薩丁尼亞/西地中海航點）、瓦倫西亞穆德哈爾民
- **對應正規軍特徵**：自古主體帶來 **`Almogávares` 山岳突擊重創歩兵 ＋ 地中海海軍陸戰重弩** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 4 母體 ＋ 亞拉岡別名）
| 單位 ID | 亞拉岡顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ib_levy_spear` | 巴塞隆納水手矛兵 (`Sometent`) | T1 | 無甲 |
| `std_ib_levy_crossbow` | 市鎮民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ib_militia_pike` | 亞拉岡長槍民兵 | T3 | 輕甲 |
| `std_ib_militia_musket` | 加泰隆尼亞火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_basque_javelins` | 庇里牛斯山地標槍手 | 無甲–輕甲 | `eth_basque` |
| `aor_` | `aor_sardinian_militia` | 薩丁尼亞輕盾矛兵 | 無甲–輕甲 | 西地中海島嶼輔兵 |
| `merc_` | *(伊比利／地中海池)* | 加泰隆尼亞自由連隊、熱那亞重弩、義大利 `Condottieri` | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰突擊（山岳破甲線） | 遠程壓制（海軍重弩→艦載火槍） | 機動突擊（騎兵線，含 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期庇里牛斯軍** | `ara_t1_almogavars`<br>**早期阿爾莫加瓦爾兵 (`Almogávares`)** | `ara_t1_naval_crossbow`<br>**巴塞隆納艦載弩手** | `ara_t1_aragonese_jinetes`<br>**亞拉岡邊境輕騎** |
| **T2 盛期地中海帝國** | `ara_t2_vet_almogavars`<br>**精銳阿爾莫加瓦爾突擊隊**（擲標槍＋短刀破騎） | `ara_t2_heavy_crossbow`<br>**加泰隆尼亞大盾重弩** | `ara_t2_aragonese_knights`<br>**亞拉岡王室騎士**（＋下馬劍盾） |
| **T3 晚期兩棲強權** | `ara_t3_marines_halberd`<br>**王家海軍重裝戟衛** | `ara_t3_tercio_marines_early`<br>**早期艦載火銃手** | `ara_t3_chivalric_knights`<br>**亞拉岡板甲重騎** |
| **T4 近代編制** | `ara_t4_catalan_pikemen`<br>**加泰隆尼亞長槍團** | `ara_t4_armada_musketeers`<br>**艦隊火繩槍手 (`Tercio de Armada`)** | `ara_t4_heavy_cuirassiers`<br>**亞拉岡胸甲騎兵** |
| **歸化民族轉正** | *(僅君主直系可納入征服西西里／義大利／希臘後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 蒙特薩騎士團**<br>*(Order of Montesa, 1317)* | • `ara_montesa_crossbow`（蒙特薩重弩護衛）<br>• `ara_montesa_spears`（修會盾矛手） | • `ara_montesa_knights`（**蒙特薩騎士團重騎**＋下馬劍盾） | 瓦倫西亞／巴塞隆納專屬（承接聖殿遺產） |
| **② 聖喬治亞拉岡分館**<br>*(Order of St. George of Alfama)* | • `ara_alfama_almogavars`（阿爾法馬輕裝斥候） | • `ara_alfama_knights`（**聖喬治海防重騎**） | 偏海岸與地中海遠征；與蒙特薩同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` / 南歐）**：全線至 `T4` `std_culverin`。
- **海軍（西地中海霸主）**：`std_cog`、`std_galley`、`std_galiot` → `std_caravel`、`std_war_galley` → `std_carrack`、`grp_galleass`、`grp_lanternas` → `std_galleon`、`grp_xebec`。
- **單人君主／將軍 `.mesh`**：`spanish_general_lod0.mesh`、`spanish_capn_lod0.mesh`。
