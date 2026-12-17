# `hos0` 醫院騎士團／聖約翰騎士團（Knights Hospitaller）— 定案軍制藍圖

- **四碼代碼**：`hos0`（後期轉型：`hos1` 馬爾他親王國／大團長艦隊政權）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 4（伊比利／南義／十字軍民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體**：聖約翰騎士團（多語言區西歐騎士）
- **境內邊區／少數民族（`aor_`）**：`eth_greek`（羅德島）、馬爾他／地中海島嶼水兵
- **對應正規軍特徵**：**騎士團國家**——**不設其他外來騎士團，醫院騎士團本身即等於君主直系**；偏重 **要塞下馬重甲守城、重弩／火槍防禦，以及東地中海最強兩棲艦隊**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 4 母體 ＋ 修會屬民別名）
| 單位 ID | 顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ib_levy_spear` | 修會朝聖矛兵 | T1 | 無甲 |
| `std_ib_levy_crossbow` | 島嶼民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ib_militia_pike` | 羅德島長槍民兵 | T3 | 輕甲 |
| `std_ib_militia_musket` | 馬爾他民兵火槍手 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_rhodes_sailors` | 羅德島希臘水兵／弓手 | 無甲–輕甲 | `eth_greek` 島嶼海軍輔兵 |
| `merc_` | *(東地中海池)* | 西班牙／義大利雇傭火槍手、地中海海盜獵人 | 輕–中甲 | — |

### 3. 第三層：君主直系（`hos0`＝醫院騎士團自身，含輔助軍士層＋核心騎士層；`T1–T4` 獨立兵牌）
| 階級時代 | 近戰抗線（要塞重步／下馬騎士） | 遠程壓制（修會重弩→火槍） | 機動突擊（騎士兄弟＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期聖地醫院** | `hos_t1_sergeants_spear`<br>**聖約翰修會盾矛軍士** | `hos_t1_order_crossbow`<br>**醫院騎士團弩手軍士** | `hos_t1_hospitaller_knights`<br>**醫院騎士團重騎**（＋下馬劍盾） |
| **T2 盛期羅德島時代** | `hos_t2_dismounted_knights`<br>**羅德島下馬白十字重步** | `hos_t2_caravana_crossbow`<br>**羅德島艦隊重裝弩手** | `hos_t2_heavy_knights`<br>**醫院騎士團鎖板重騎**（＋下馬戰斧） |
| **T3 晚期大圍城時代** | `hos_t3_fortress_halberds`<br>**聖埃爾莫堡重甲戟衛** | `hos_t3_order_arquebus`<br>**修會火繩銃手 (`Caravana`)** | `hos_t3_langue_knights`<br>**大團長板甲騎士團** |
| **T4 改制馬爾他 (`hos1`)**<br>*(大團長艦隊政權，1530–1680)* | `hos1_t4_maltese_pikemen`<br>**馬爾他近衛長槍團** | `hos1_t4_maltese_musketeers`<br>**馬爾他要塞火繩槍近衛** | `hos1_t4_order_cuirassiers`<br>**聖約翰胸甲騎士**（＋下馬火槍） |
| **歸化民族轉正** | *(修會直系可納入吸納希臘／敘利亞／西西里後的 `std_assim_*`)* | — | — |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：要塞攻防極強，全線至 `T4` `std_culverin`。
- **海軍（東地中海極強）**：`std_cog`、`std_galley`、`std_galiot` → `std_war_galley`、`std_caravel`、`grp_fusta` → `std_carrack`、**`grp_grande_carrack` (*Santa Anna*)**、`grp_galleass`、`grp_lanternas`、`std_fire_ship`。
- **單人君主／大團長 `.mesh`**：`hospitaller_general_lod0.mesh`、`hospitaller_captain_lod0.mesh`（`factory.db` 實測已有）。
