# `tim0` 帖木兒帝國（Timurid Empire）— 定案軍制藍圖

- **四碼代碼**：`tim0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`middle_eastern` / **宗教**：`islam`（遜尼派）
- **民兵外觀群**：**群 8（伊斯蘭城鎮民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_mongol_tatar` / `eth_turcoman`（河中察合台-突厥）
- **境內邊區／少數民族（`aor_`）**：`eth_tajik_afghan`（塔吉克/阿富汗）、`eth_kurd_daylamite`
- **對應正規軍特徵**：**「草原重騎機動 × 撒馬爾罕鏡面重甲工藝 × 印度披甲戰象與攻城火砲」** 的中亞終極毀滅打擊力量。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 8 母體 ＋ 河中別名）
| 單位 ID | 帖木兒顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_isl_levy_spear` | 河中城鎮矛兵 | T1 | 無甲 |
| `std_isl_levy_bow` | 撒馬爾罕民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_isl_militia_pike` | 布哈拉長槍民兵 | T3 | 輕甲 |
| `std_isl_militia_musket` | 中亞火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_afghan_javelinmen` | 阿富汗帕坦擲矛／戰斧手 | 無甲–輕甲 | `eth_tajik_afghan` 山地高爆發步兵 |
| `aor_` | `aor_chagatai_bow` | 察合台草原輕弓騎 | 輕甲 | 河中草原主力游擊騎兵 |
| `merc_` | *(中亞／波斯東南邊疆)* | 烏茲別克僱傭弓騎、**印度戰象／火砲象傭兵** | 輕–重甲 | — |

### 3. 第三層：大埃米爾直系（Timurid Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰／戰象突擊線 | 遠程壓制（弓手→巴布爾火槍車陣） | 機動突擊（鏡面甲重騎 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期察合台河中** | `tim_t1_sogdian_spears`<br>**河中重裝盾矛兵** | `tim_t1_transoxiana_archers`<br>**察合台常備步弓手** | `tim_t1_chagatai_lancers`<br>**察合台札甲弓騎** |
| **T2 盛期帖木兒遠征** | `tim_t2_naftandaz`<br>**撒馬爾罕投火破城手 (`Naftandaz`)** | `tim_t2_heavy_horse_archers`<br>**帖木兒重裝複合弓騎** | `tim_t2_mirror_lancers`<br>**帖木兒鏡面胸甲重騎**（＋下馬雙手斧） |
| **T3 晚期戰象與火藥融合** | `tim_t3_war_elephants`<br>**印度披甲戰象 (`War Elephants`)** | `tim_t3_timurid_handgun`<br>**撒馬爾罕火銃手** | `tim_t3_gurkan_knights`<br>**古爾坎皇家重裝騎兵** |
| **T4 近代巴布爾火藥改革** | `tim_t4_elephant_artillery`<br>**砲象火砲象隊 (`Elephant Culverin`)** | `tim_t4_tufangchi_wagon`<br>**巴布爾馬車陣火繩槍團 (`wagon_fort`)** | `tim_t4_samarkand_cuirassiers`<br>**中亞鏡甲胸甲騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納波斯／印度邊界／阿拉伯後的 `std_assim_*`)* | — | — |

### 4. 第四層：大埃米爾宮廷親衛（取代西方騎士團）
| 軍事體系 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位 |
| :--- | :--- | :--- | :--- |
| **① 撒馬爾罕古爾坎親衛 (`Gurkan Guard`)** | • `tim_gurkan_foot`（宮廷重裝長斧衛） | • `tim_gurkan_keshig`（**帖木兒黃金鏡面甲親衛重騎**） | 撒馬爾罕皇城專屬，全中亞最高防護重騎 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`steppe` / `islamic`）**：攻城破壞力極強，含 `grp_grand_bombard`、`grp_rocket_launcher` 至 `T4` `std_culverin`。
- **海軍**：內陸起家，佔領波斯灣港口後配 `std_dhow`、`std_baghlah`。
- **單人君主／大汗 `.mesh`**：`timurid_khan_lod0.mesh`、`timurid_general_lod0.mesh`、`khan_elite_lod0.mesh`（`factory.db` 實測已有）。
