# `eng0` 英格蘭王國（Kingdom of England）— 定案軍制藍圖

- **四碼代碼**：`eng0`（後期合併轉型：`gbr2` 大不列顛）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`（可轉 `protestant` 聖公宗）
- **民兵外觀群**：**群 1（不列顛／凱爾特民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：英格蘭主體 + `eth_welsh`（威爾斯）
- **境內邊區／少數民族（`aor_`）**：威爾斯邊區（輕甲長弓／長矛）、康瓦爾輕步兵
- **對應正規軍特徵**：自古主體帶來 **長弓火力陣線＋比爾重戟步兵＋下馬騎士肉搏** 的整齊三階常備體系。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（共用「群 1：不列顛民兵」母體 ＋ 英格蘭別名）
| 單位 ID | 英格蘭顯示名稱 | 時代 | 甲級 | `factory.db` 實測 `.mesh` 候選 |
| :--- | :--- | :---: | :---: | :--- |
| `std_brit_levy_spear` | 郡徵矛兵 (`Fyrd / Shire Levy`) | T1 | 無甲 | `anglo-saxon/english_fyrd_spearmen_lod0.mesh` |
| `std_brit_levy_bow` | 郡徵弓手 (`Shire Archers`) | T1–T2 | 無甲–輕甲 | `daci/yeoman_archers_lod0.mesh` |
| `std_brit_militia_pike` | 郡鎮長槍民兵 (`Shire Pikemen`) | T3 | 輕甲 | *(不列顛 T3 長槍民兵)* |
| `std_brit_militia_musket` | 郡鎮火繩民兵 (`Trained Bands`) | T4 | 輕甲 | *(都鐸／斯圖亞特火繩民兵)* |

### 2. 第二層：地區民族（`aor_` 無甲～輕甲）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_welsh_bowmen` | 威爾斯邊區長弓手 | 無甲–輕甲 | `eth_welsh` 早期高機動林地長弓 |
| `aor_` | `aor_welsh_spearmen` | 威爾斯長矛輔兵 | 無甲–輕甲 | `eth_welsh` 山地抗騎輔兵 |
| `merc_` | *(不列顛群島池)* | 愛爾蘭 `Kern`、高地 `Gallowglass`、自由連隊長弓手、熱那亞弩手（早期） | 輕–中甲 | 海峽與邊境戰區高價聘用 |

### 3. 第三層：君主直系（Crown Corps — 依時代分階、整齊建制）
> **編制邏輯**：分為 **近戰抗線（斧/戟）**、**遠程壓制（長弓→火槍）**、**機動突擊（重騎＋`dismount`）** 三條齊整縱線；**不使用 `armour_models` 同兵牌換甲**，而是每晉升一個時代就解鎖**獨立的新兵種、新名稱與新兵牌**，帶來明確的軍階與科技晉級感。

| 階級時代 | 近戰抗線（步兵線） | 遠程壓制（弓／火槍線） | 機動突擊（騎兵線，含 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期王室衛戍**<br>*(諾曼–安茹，鎖子甲)* | `eng_t1_huscarls`<br>**王室撒克遜侍衛**（大斧/盾矛）<br>`english_kings_huscarls_lod0.mesh` | `eng_t1_royal_archers`<br>**王室徵召弓手**（短弓/早期長弓） | `eng_t1_sergeant_horse`<br>**王室騎馬軍士**（鎖甲輕重騎＋下馬劍盾） |
| **T2 盛期常備編制**<br>*(金雀花百年戰爭，鎖板混甲)* | `eng_t2_billmen`<br>**英格蘭常備比爾戟兵**<br>`new_serjeant_billmen_lod0.mesh` | `eng_t2_yeoman_longbow`<br>**王室自耕農長弓團**<br>`new_serjeant_longbowmen_lod0.mesh` | `eng_t2_feudal_knights`<br>**英格蘭王室騎士**（＋下馬重劍）<br>`adv_english_bodyguard_lod0.mesh` |
| **T3 晚期全甲精銳**<br>*(玫瑰戰爭–都鐸初，全板甲)* | `eng_t3_king_guard_bill`<br>**王室白盾重裝戟衛**（全板甲）<br>`heavy_billmen_ug1_lod0.mesh` | `eng_t3_guard_longbow`<br>**王室披甲精銳長弓**（全襯板甲）<br>`adv_longbowmen_ug2_lod0.mesh` | `eng_t3_chivalric_knights`<br>**英格蘭板甲重裝騎士**（全板甲＋下馬雙手劍） |
| **T4 近代改制 (`gbr2`)**<br>*(新模範軍–復辟，1550–1680)* | `gbr_t4_nma_pikemen`<br>**新模範軍長槍旅** | `gbr_t4_nma_musketeers`<br>**新模範軍齊射火槍團** | `gbr_t4_ironsides`<br>**鐵騎胸甲手槍騎 (`Ironsides`)**（含下馬火槍/馬刀） |
| **歸化民族轉正** | *(僅君主直系可納入征服後轉正的 `std_assim_scottish` / `std_assim_irish` / `std_assim_french`，補齊高地大劍／重斧／歐陸槍騎)* | — | — |

### 4. 第四層：多層次騎士團編制（含輔助人員，同城建築互斥）
> **英格蘭歷史背景**：英格蘭騎士團極為興盛——既有倫敦聖殿／聖約翰修會分館（嚴格「軍士輔助＋騎士兄弟」三層制），也有愛德華三世創立的王室「嘉德騎士團」（偏榮譽與王家精英）。在遊戲中設為 **兩條互斥的騎士團分部建築線**，皆包含 **「輔助人員層 ＋ 核心騎士層」**：

| 騎士團系統 | 輔助人員層（扈從／修會軍士） | 核心騎士層（含 `dismount` 下馬重武） | 建築互斥與定位 |
| :--- | :--- | :--- | :--- |
| **① 嘉德王室騎士團**<br>*(Order of the Garter，1348)*<br>偏王室榮譽與長弓比爾傳統 | • **`eng_garter_squires`（嘉德扈從長弓手）**：披藍金罩袍的王室扈從精銳弓手<br>• **`eng_garter_billguard`（溫莎騎士團戟衛）**：`english_guard_billmen_lod0.mesh`（保護騎士團兩翼） | • **`eng_garter_knights`（嘉德重裝騎士）**：`english_guard_lod0.mesh`＋板甲重騎（最高衝鋒與下馬重步士氣） | 溫莎／王室重鎮專屬，與宗教騎士團分館同城互斥 |
| **② 聖殿／聖約翰英格蘭分館**<br>*(English Langue / Temple Church)*<br>偏十字軍修會體制 | • **`eng_order_sergeants`（修會盾矛軍士）**：中甲抗線與護衛<br>• **`eng_order_crossbow`（修會重弩手）**：彌補騎士團遠程火力 | • **`eng_order_knights`（英格蘭修會騎士兄弟）**：狂熱高防重騎＋下馬劍盾 | 聖地／港口／修會領地分館；改制為新教 `gbr2` 時可轉為儀式性「巴斯榮譽近衛」或併入王家直系 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` 文化砲手）**：`T1` 弩砲/投石機 → `T2` 配重/射石砲 → `T3` 加農/臼砲 → `T4` 長管重砲（`std_culverin`）與重型長砲（`grp_basilisk`）；砲手配單手劍副武器以便棄砲步戰。
- **海軍（依 `naval_faction_table.json`）**：`std_longboat`、`std_cog` → `std_holk`、`std_caravel` → `std_gun_holk`、`std_carrack`、`grp_grande_carrack`、`std_fire_ship` → `std_galleon`、`grp_fleute`、`grp_pinasse`。
- **單人君主／將軍模型（`descr_character.txt`）**：
  - 早期國王：`early_general_saxons_king_lod0.mesh`、`early_general_normans_king_lod0.mesh`
  - 威爾斯親王／將領：`welsh_king_lod0.mesh`、`llywelyn_general_lod0.mesh`
  - 中晚期將領：`late_general_northern_lod0.mesh`
