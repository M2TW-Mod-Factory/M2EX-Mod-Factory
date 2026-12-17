# `lit0` 立陶宛大公國（Lietuvos Didžioji Kunigaikštystė）— 定案軍制藍圖

- **四碼代碼**：`lit0`（後期合併選項：`plc2` 波蘭-立陶宛聯邦）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`pagan`（可改宗 `catholic`）
- **民兵外觀群**：**群 6（東歐斯拉夫／波羅的海民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_prussian_baltic`（立陶宛／波羅的人）
- **境內邊區／少數民族（`aor_`）**：`eth_rus`（白俄羅斯/羅斯諸省）、`eth_cuman_kipchak` / `eth_mongol_tatar`
- **對應正規軍特徵**：**多神教森林伏擊起家 → 改宗天主教融合羅斯重步與草原輕騎**；改宗後須連動切換宗教建築線。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 6 母體 ＋ 立陶宛別名）
| 單位 ID | 立陶宛顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_eeu_levy_spear` | 波羅的部落矛兵 | T1 | 無甲 |
| `std_eeu_levy_bow` | 立陶宛森林獵弓兵 | T1–T2 | 無甲–輕甲 |
| `std_eeu_militia_pike` | 大公國長槍民兵 | T3 | 輕甲 |
| `std_eeu_militia_musket` | 立陶宛火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_samogitian_axes` | 薩莫吉希亞森林斧／標槍手 | 無甲–輕甲 | `eth_prussian_baltic` 抗條頓游擊主力 |
| `aor_` | `aor_tatar_scouts` | 立陶宛歸化韃靼弓騎 | 輕甲 | `eth_mongol_tatar` 草原邊區 |
| `merc_` | *(東歐／波羅的海池)* | 克里米亞韃靼傭兵、波希米亞胡斯傭兵 | 輕–中甲 | — |

### 3. 第三層：大公直系（Ducal Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（戰斧／羅斯重步） | 遠程壓制（標槍→火槍） | 機動突擊（大公騎兵＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期森林大公國** | `lit_t1_baltic_axemen`<br>**立陶宛戰斧武士** | `lit_t1_javelineers`<br>**大公標槍獵兵** | `lit_t1_bajorai_light`<br>**巴約萊輕裝標槍騎 (`Bajorai`)** |
| **T2 盛期格迪米納斯** | `lit_t2_ducal_sword`<br>**大公重裝劍盾步兵 (`Ducal Sword`)** | `lit_t2_rus_archers`<br>**白俄羅斯常備弓弩手** | `lit_t2_ducal_cavalry`<br>**大公親衛重騎 (`Ducal Cavalry`)**（＋下馬重斧） |
| **T3 晚期維陶塔斯** | `lit_t3_armoured_halberds`<br>**立陶宛重甲戟衛** | `lit_t3_lit_arquebus`<br>**立陶宛早期火繩銃手** | `lit_t3_petyhorcy`<br>**皮特霍爾奇札甲中騎 (`Petyhorcy`)** |
| **T4 近代聯邦時期** | `lit_t4_lit_pikemen`<br>**大公國近代長槍團** | `lit_t4_lit_musketeers`<br>**立陶宛王室火槍團** | `lit_t4_lit_hussars`<br>**立陶宛重裝翼騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納羅斯／哥薩克／波蘭後的 `std_assim_*`)* | — | — |

### 4. 第四層：宗教政體精銳（隨 `pagan` → `catholic` 改宗切換）
| 宗教時期 | 輔助人員層 | 核心衛隊（含 `dismount`） | 切換規則 |
| :--- | :--- | :--- | :--- |
| **① 多神教時期 (`pagan`)**<br>*聖火神殿衛隊* | • `lit_perkunas_hunters`（聖林伏擊標槍手） | • `lit_dievas_guard`（**聖火迪瓦斯重裝衛隊** `Dievas Guard`） | 開局建造聖火神殿解鎖；改宗天主教後轉為歷史絕版或紀念建築 |
| **② 改宗天主教後 (`catholic`)**<br>*維爾紐斯十字軍/大公騎士團* | • `lit_cross_spears`（維爾紐斯盾矛護衛） | • `lit_radziwill_knights`（**立陶宛公侯重裝騎士**） | 改宗後自動切換宗教建築線解鎖 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`east_eu`）**：至 `T4` `std_culverin`。
- **海軍**：`std_cog`、`grp_ladya` → `aor_chaika`（佔領黑海/波羅的海港後）。
- **單人君主／大公 `.mesh`**：`lithuanian_duke_bodyguard/aztec_bodyguard_lod0.mesh`（維陶塔斯大公模型）、`eastern_chris_gen_lod0.mesh`。
