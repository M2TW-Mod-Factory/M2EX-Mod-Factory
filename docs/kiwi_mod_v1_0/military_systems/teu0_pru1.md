# `teu0` → `pru1` 條頓騎士團國 → 普魯士公國 — 定案軍制藍圖

- **四碼代碼**：`teu0`（1525 年世俗化改制：`pru1` 普魯士公國／早期勃蘭登堡-普魯士）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`（`pru1` 轉 `protestant` 路德宗）
- **民兵外觀群**：**群 3（日耳曼／北歐民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：日耳曼十字軍核心 + `eth_prussian_baltic`（古普魯士／波羅的人）
- **境內邊區／少數民族（`aor_`）**：古普魯士／庫爾蘭／立陶宛邊區原住民
- **對應正規軍特徵**：**騎士團國家**——**不設其他外來騎士團，騎士團本身即等於君主直系**；改制 `pru1` 後以「路線 A 替換制」解散宗教騎士團、改編為普魯士公國近代常備軍。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 3 母體 ＋ 條頓／普魯士別名）
| 單位 ID | 顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ger_levy_spear` | 德意志殖民農勇 (`Kolonisten`) | T1 | 無甲 |
| `std_ger_levy_crossbow` | 城鎮民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ger_militia_pike` | 普魯士長槍民兵 | T3 | 輕甲 |
| `std_ger_militia_musket` | 柯尼斯堡火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_` 無甲～輕甲）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | `factory.db` 實測 `.mesh` |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_prussian_infantry` | 古普魯士林地戰士 | 無甲–輕甲 | `bi_ostomen_gwent/prussian_infantry_lod0.mesh` |
| `aor_` | `aor_prussian_rangers` | 古普魯士叢林獵兵 | 無甲–輕甲 | `bi_saethwyr/prussian_rangers_lod0.mesh` |
| `merc_` | *(波羅的海池)* | 漢薩同盟重弩手、德意志 `Landsknechte` | 輕–中甲 | — |

### 3. 第三層：君主直系（`teu0` 時期＝條頓騎士團自身；`pru1` 改制為普魯士近代軍制）
> **改制路線 A（替換制）**：不使用 `armour_level` 偷換皮，而是每個階級各自一張獨立兵牌（支援 `Re-arm` 老兵換裝晉升）；`teu0` 騎士團同時具備 **「修會輔助層（半兄弟）＋ 核心騎士層」**。

| 階級時代 | 近戰抗線（半兄弟→方陣） | 遠程壓制（弩手→火槍團） | 機動突擊（騎士團重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期團部編制** | `teu_t1_halbbrueder_spear`<br>**條頓半兄弟長矛衛 (`Halbbrüder`)**<br>`cm_standard_teutonic_lod0.mesh` | `teu_t1_order_crossbow`<br>**騎士團弩手輔助隊** | `teu_t1_knecht_horse`<br>**騎士團見習騎馬從士**（＋下馬劍盾） |
| **T2 盛期馬爾堡全盛** | `teu_t2_dismounted_ritter`<br>**下馬騎士兄弟重步**<br>`dismounted_ritterbruder_lod0.mesh` | `teu_t2_heavy_order_bow`<br>**條頓城堡重裝鋼弩手** | `teu_t2_ritterbrueder`<br>**條頓騎士兄弟 (`Ritterbrüder`)**（＋下馬大劍）<br>`ritterbruder_lod0.mesh` |
| **T3 晚期板甲精銳** | `teu_t3_plate_foot`<br>**大團長親衛重甲步兵**<br>`cm_plate_teutonic_lod0.mesh` | `teu_t3_order_handgun`<br>**瑪麗恩堡火銃衛隊** | `teu_t3_hochmeister_knights`<br>**大團長全板甲重騎 (`Hochmeister`)**<br>`teutonic_knights_ug3_lod0.mesh` |
| **T4 改制普魯士 (`pru1`)**<br>*(1525 世俗化後替換，1525–1680)* | `pru1_t4_brandenburg_pike`<br>**普魯士近代長槍方陣** | `pru1_t4_prussian_musket`<br>**勃蘭登堡-普魯士火槍團** | `pru1_t4_ducal_cuirassiers`<br>**普魯士公爵胸甲騎兵**（＋下馬馬刀） |
| **歸化民族轉正** | *(君主直系可納入 `std_assim_prussian_nobles` / `prussian_noble_archers` / `std_assim_polish`)* | — | — |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`east_eu`）**：至 `T4` `std_culverin`。
- **海軍**：`std_cog` → `std_holk`、`grp_kaffenkahn` → `std_gun_holk` → `std_galleon`。
- **單人君主／大團長 `.mesh`**：`teutonic_hochmeister_lod0.mesh`、`teutonic_general_lod0.mesh`、`teutonic_captain_lod0.mesh`、`russia_captain_royal_prussi_lod0.mesh`（`pru1` 時期）。
