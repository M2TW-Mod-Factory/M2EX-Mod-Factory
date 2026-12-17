# `mon0` 金帳汗國／欽察汗國（Golden Horde）— 定案軍制藍圖

- **四碼代碼**：`mon0`（後期轉型／分裂：`mon1` 克里米亞／喀山汗國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`pagan`（14 世紀可改宗 `islam`）
- **民兵外觀群**：**群 9（草原游牧牧民）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_mongol_tatar`（蒙古／韃靼） + `eth_cuman_kipchak`（欽察草原）
- **境內邊區／少數民族（`aor_`）**：`eth_rus`、`eth_vlach_bulgar`、伏爾加保加爾
- **對應正規軍特徵**：**草原汗國政體（無騎士團文化）**——不定居化時不靠蓋建築解鎖火藥，而是透過 **附庸上供與掠奪** 取得攻城火器；核心為 **大汗直屬怯薛 (`Keshig`) ＋ 部落萬戶弓騎大軍**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎草原牧民（群 9 母體，極簡）
| 單位 ID | 顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_stp_herdsmen` | 草原牧民短弓手 | T1–T2 | 無甲 |
| `std_stp_tatar_levy` | 汗國定居步弓／矛兵 | T3–T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_cuman_archers` | 欽察草原輕弓騎 | 無甲–輕甲 | `eth_cuman_kipchak` 黑海草原主力 |
| `aor_` | `aor_volga_spears` | 伏爾加保加爾矛兵 | 輕甲 | 伏爾加定居城鎮輔兵 |
| `merc_` | *(草原／克里米亞邊緣)* | 諾蓋草原弓騎、哥薩克/切爾克斯傭兵 | 輕–中甲 | 腹地無商業傭兵 |

### 3. 第三層：大汗直系（Khan's Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰／下馬步戰（怯薛步戰／定居線） | 遠程游擊（草原複合弓騎→火槍） | 機動突擊（具裝弓騎核心＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期欽察草原** | `mon_t1_dismounted_nomads`<br>**下馬草原盾斧手** | `mon_t1_light_horse_archers`<br>**蒙古／欽察輕裝騎射手** | `mon_t1_steppe_lancers`<br>**草原鎖甲突擊弓騎** |
| **T2 盛期金帳西征** | `mon_t2_khorchi_foot`<br>**下馬怯薛札甲重弓步** | `mon_t2_mongol_horse_archers`<br>**金帳精銳複合弓騎** | `mon_t2_mongol_heavy_lancers`<br>**金帳重裝具裝騎槍手**（＋下馬重劍斧） |
| **T3 晚期薩萊定居化** | `mon_t3_vassal_halberds`<br>**附庸歸化重裝步兵** | `mon_t3_tatar_handgun`<br>**汗國早期火銃手** *(附庸上供解鎖)* | `mon_t3_tatar_heavy_bow`<br>**韃靼精銳札甲弓騎** |
| **T4 改制克里米亞 (`mon1`)**<br>*(1440–1680 鄂圖曼盟友)* | `mon1_t4_tabor_guard`<br>**韃靼馬車陣戟衛 (`wagon_fort`)** | `mon1_t4_tatar_sekban`<br>**克里米亞火繩槍衛隊 (`Sekban`)** | `mon1_t4_nogai_heavy`<br>**諾蓋／克里米亞精銳突襲弓騎** |
| **歸化民族轉正** | *(僅直系可納入定居後吸納羅斯／保加爾／高加索的 `std_assim_*`)* | — | — |

### 4. 第四層：大汗直屬怯薛萬戶（取代西方騎士團）
| 軍事體系 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位 |
| :--- | :--- | :--- | :--- |
| **① 薩萊大汗怯薛親衛 (`Keshig / Khorchi`)** | • `mon_keshig_bow`（下馬親衛重弓） | • `mon_keshig_heavy`（**金帳大汗鐵面具怯薛重騎**） | 薩萊王帳專屬，兼具重弓齊射與重騎破陣 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`steppe`）**：不靠自己蓋廠，依賴 **附庸進貢或定居化** 解鎖 `grp_rocket_launcher`（`Huo Jian Che`）與 `std_bombard` / `std_cannon`。
- **海軍**：黑海克里米亞港口解鎖 `std_dhow`、`aor_chaika`。
- **單人君主／大汗 `.mesh`**：`khan_elite_lod0.mesh`、`mongol_general_lod0.mesh`、`mongol_captain_lod0.mesh`。
