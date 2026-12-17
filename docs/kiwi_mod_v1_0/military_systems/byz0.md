# `byz0` 拜占庭帝國（Βασιλεία Ῥωμαίων）— 定案軍制藍圖

- **四碼代碼**：`byz0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`greek` / **宗教**：`orthodox`
- **民兵外觀群**：**群 7（拜占庭／巴爾幹／高加索民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_greek`（拜占庭希臘人）
- **境內邊區／少數民族（`aor_`）**：`eth_armenian`、`eth_vlach_bulgar`、`eth_albanian`、`eth_turcoman`（安納托利亞）
- **對應正規軍特徵**：自古主體帶來 **塔格馬具裝重騎 (`Kataphraktoi`) ＋ 帝國大盾長矛 (`Skutatoi`) ＋ 希臘火艦隊** 正規軍特徵，並極擅長將歸化外族編入帝國軍團。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 7 母體 ＋ 拜占庭別名）
| 單位 ID | 拜占庭顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_balk_levy_spear` | 軍區農民矛兵 (`Psiloi / Akritai`) | T1 | 無甲 |
| `std_balk_levy_bow` | 拜占庭軍區弓手 | T1–T2 | 無甲–輕甲 |
| `std_balk_militia_pike` | 君士坦丁堡長槍民兵 | T3 | 輕甲 |
| `std_balk_militia_musket` | 羅馬火繩銃民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_cretan_archers` | 克里特精銳弓手 | 無甲–輕甲 | `eth_greek` 全地中海知名射程弓手 |
| `aor_` | `aor_tourkopouloi` | 安納托利亞突厥輕弓騎 | 輕甲 | `eth_turcoman` 帝國邊疆歸順騎兵 |
| `merc_` | *(巴爾幹／愛琴海池)* | **瓦蘭吉戰斧傭兵**、拉丁騎士 (`Latinikon`)、庫曼／阿蘭騎兵、`Stradioti` | 輕–重甲 | 帝國傳統核心外援 |

### 3. 第三層：皇帝直系（Tagmata Imperial Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（軍區大盾矛戟） | 遠程壓制（弓弩→火槍） | 機動突擊（具裝重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期科穆寧中興** | `byz_t1_skutatoi`<br>**帝國大盾長矛兵 (`Skutatoi`)** | `byz_t1_toxotai`<br>**帝國軍區複合弓手 (`Toxotai`)** | `byz_t1_kavallarioi`<br>**科穆寧重騎兵 (`Kavallarioi`)** |
| **T2 盛期尼西亞–巴列奧略** | `byz_t2_menavlatoi`<br>**重裝長柄破騎兵 (`Menavlatoi`)** | `byz_t2_byzantine_crossbow`<br>**帝國重裝十字弩手 (`Tzagkratores`)** | `byz_t2_kataphraktoi`<br>**帝國具裝重騎 (`Kataphraktoi`)**（＋下馬札甲重步） |
| **T3 晚期守城復興** | `byz_t3_palaiologan_halberd`<br>**巴列奧略重裝戟衛** | `byz_t3_imperial_handgun`<br>**君士坦丁堡火銃衛隊** | `byz_t3_pronoia_lancers`<br>**普羅尼亞板甲重騎 (`Pronoia`)** |
| **T4 近代假想中興** | `byz_t4_roman_pikemen`<br>**新羅馬帝國長槍團** | `byz_t4_roman_musketeers`<br>**塔格馬齊射火槍團** | `byz_t4_modern_kataphraktoi`<br>**近代具裝胸甲重騎**（＋下馬馬刀） |
| **歸化民族轉正** | *(僅直系可納入吸納亞美尼亞／阿爾巴尼亞／保加利亞／義大利後的 `std_assim_*`)* | — | — |

### 4. 第四層：皇帝專屬宮廷軍團（東正教皇室體制，同城互斥）
| 軍團系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 瓦蘭吉皇帝親衛軍**<br>*(Varangian Guard)* | • `byz_varangian_shields`（北歐盾矛侍衛） | • `byz_varangian_axes`（**瓦蘭吉雙手戰斧親衛**） | 君士坦丁堡皇宮專屬，最高近戰破甲與士氣 |
| **② 斯帕塔里／拉丁重騎團**<br>*(Spatharioi / Latinikon)* | • `byz_guard_archers`（禁衛複合弓手） | • `byz_spatharioi_cav`（**皇帝金甲禁衛具裝騎**） | 偏野戰突擊重騎；與瓦蘭吉軍營同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`greek_caucasus`）**：早期保留經典希臘火與扭力砲，至 `T4` `std_culverin`。
- **海軍（東地中海古典體系）**：`grp_ousiakon`、`std_galley`、`std_galiot` → **`grp_dromon`**、**`grp_pamphilon`**、`std_war_galley` → **`std_fire_ship` (*Greek Fire Ship*)**。
- **單人君主／皇帝 `.mesh`**：`emperor_lod0.mesh`、`andronicus_cape_lod0.mesh`、`byz_emperor_lod0.mesh`、`byzantine_unit_officer_lod0.mesh`。
