# `rus0` 諾夫哥羅德共和國／北羅斯（Novgorod Republic）— 定案軍制藍圖

- **四碼代碼**：`rus0`（後期統一選項：`kie1` 俄羅斯沙皇國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`orthodox`
- **民兵外觀群**：**群 6（東歐斯拉夫／波羅的海民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_rus`（諾夫哥羅德東斯拉夫）
- **境內邊區／少數民族（`aor_`）**：`eth_finnic`（卡累利阿/烏戈爾獵手）
- **對應正規軍特徵**：結合 **維京遺風內河水軍 (`Ushkuyniki`) ＋ 札甲重裝親衛 (`Druzhina`) ＋ 近代射擊軍 (`Streltsy`)**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 6 母體 ＋ 諾夫哥羅德別名）
| 單位 ID | 諾夫哥羅德顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_eeu_levy_spear` | 維契市民矛兵 (`Veche Militia`) | T1 | 無甲 |
| `std_eeu_levy_bow` | 北羅斯民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_eeu_militia_pike` | 諾夫哥羅德長槍民兵 | T3 | 輕甲 |
| `std_eeu_militia_musket` | 地方手銃民兵 (`Pishchalniki`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_karelian_hunters` | 卡累利阿極地獵弓手 | 無甲–輕甲 | `eth_finnic` 森林雪地優勢 |
| `aor_` | `aor_ushkuyniki` | 烏什庫伊內河戰斧掠兵 | 輕甲 | `eth_rus` 北方河道突襲步兵 |
| `merc_` | *(波羅的海／北羅斯池)* | 瓦蘭吉戰斧傭兵（早期）、德意志／蘇格蘭教官連隊（17 世紀） | 輕–重甲 | — |

### 3. 第三層：大公／共和國直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（札甲斧盾／月斧） | 遠程壓制（弓弩→射擊軍 `Streltsy`） | 機動突擊（親兵重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期商業共和國** | `rus_t1_gorodovye_spear`<br>**北羅斯城鎮盾矛兵** | `rus_t1_rus_archers`<br>**諾夫哥羅德常備弓手** | `rus_t1_junior_druzhina`<br>**小親兵騎兵 (`Mladshaya Druzhina`)** |
| **T2 盛期涅夫斯基時代** | `rus_t2_heavy_druzhina`<br>**札甲重裝步戰親衛** | `rus_t2_berdiche_crossbow`<br>**羅斯大盾弓弩手** | `rus_t2_dvor_cavalry`<br>**波雅爾重裝札甲騎 (`Dvor`)**（＋下馬月斧） |
| **T3 晚期莫斯科融合** | `rus_t3_berdiche_guard`<br>**貝克特札甲月斧衛隊 (`Berdiche`)** | `rus_t3_early_streltsy`<br>**早期羅斯手銃射擊手** | `rus_t3_pomestnye`<br>**波美斯季耶采邑弓騎 (`Pomestnye`)** |
| **T4 近代沙皇國 (`kie1`)** | `kie1_t4_new_order_pike`<br>**新制團長槍兵 (`New Order`)** | `kie1_t4_streltsy`<br>**沙皇近衛射擊軍 (`Streltsy` 火槍＋月斧)** | `kie1_t4_tsar_reiters`<br>**新制沙皇胸甲槍騎 (`Reiters`)** |
| **歸化民族轉正** | *(僅直系可納入吸納芬蘭／韃靼／哥薩克／波蘭後的 `std_assim_*`)* | — | — |

### 4. 第四層：東正教政體專屬精銳（非西方騎士團 — 「王公聖像旗隊 ＆ 商會保衛團」）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 聖索菲亞王公近衛團**<br>*(St. Sophia Guard)* | • `rus_sophia_archers`（宮廷護衛弓手） | • `rus_sophia_boyars`（**沙皇／大公札甲近衛重騎**） | 諾夫哥羅德／莫斯科最高皇室衛隊 |
| **② 白海商會河防軍團** | • `rus_guild_pishchal`（商會火銃手） | • `rus_guild_axemen`（**重甲瓦蘭吉式巨斧團**） | 偏重水陸商業防務；與王公近衛同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`east_eu`）**：16–17 世紀極為重視重砲，至 `T4` `std_culverin` 與 `grp_basilisk`。
- **海軍**：`std_longboat`、`grp_ladya`、`std_cog` → `std_holk` → `std_gun_holk`。
- **單人君主／將軍 `.mesh`**：`russian_general_lod0.mesh`、`russia_captain_flag_early_lod0.mesh`、`rus_general_lod0.mesh`。
