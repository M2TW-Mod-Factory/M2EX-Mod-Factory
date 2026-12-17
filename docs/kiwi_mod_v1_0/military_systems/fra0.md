# `fra0` 法蘭西王國（Royaume de France）— 定案軍制藍圖

- **四碼代碼**：`fra0`（後期集權轉型：`fra1` 波旁王權集權）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`northern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 2（西歐／低地民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：法蘭西主體
- **境內邊區／少數民族（`aor_`）**：`eth_basque`（加斯科涅/庇里牛斯）、布列塔尼/奧克西坦
- **對應正規軍特徵**：自古主體帶來 **全歐最強重裝騎槍衝擊＋1445 常備勅令軍團＋皇家野戰砲兵** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 2 母體 ＋ 法蘭西別名）
| 單位 ID | 法蘭西顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_weu_levy_spear` | 市鎮徵召矛兵 (`Milice Communale`) | T1 | 無甲 |
| `std_weu_levy_crossbow` | 城鎮民兵弩手 (`Arbalétriers`) | T1–T2 | 無甲–輕甲 |
| `std_weu_militia_pike` | 城市長槍民兵 (`Piquiers`) | T3 | 輕甲 |
| `std_weu_militia_musket` | 地方火繩銃民兵 (`Milice Royale`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_gascon_javelins` | 加斯科涅山地標槍／弩手 | 無甲–輕甲 | `eth_basque` 西南邊區輔兵 |
| `aor_` | `aor_breton_spears` | 布列塔尼沿海矛兵 | 無甲–輕甲 | 西北半島輔兵 |
| `merc_` | *(西歐與義大利熱區池)* | **熱那亞大盾重弩手**、**瑞士長槍方陣**、蘇格蘭弓衛、自由連隊 | 輕–重甲 | 歷史上法軍步兵/遠程核心外援 |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（步兵線） | 遠程壓制（弓弩／火槍線） | 機動突擊（重騎核心，含 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期卡佩王室軍** | `fra_t1_sergeants`<br>**王室軍士矛兵 (`Sergents à Pied`)** | `fra_t1_crossbowmen`<br>**法蘭西常備弩手** | `fra_t1_feudal_knights`<br>**法蘭西封建騎士**（＋下馬劍盾） |
| **T2 盛期百年戰爭** | `fra_t2_vougiers`<br>**王室戰斧戟兵 (`Vougiers`)** | `fra_t2_franc_archers`<br>**自由弓手團 (`Franc-Archers`)** | `fra_t2_chivalric_knights`<br>**法蘭西重甲槍騎 (`Chevaliers`)**（＋下馬戰錘/劍） |
| **T3 文藝復興勅令常備** | `fra_t3_aventuriers`<br>**法蘭西長槍重步 (`Aventuriers`)** | `fra_t3_scots_guard`<br>**法王蘇格蘭衛隊 (`Garde Écossaise`)** | `fra_t3_gendarmes`<br>**王家勅令重騎 (`Gendarmes d'Ordonnance`)**（＋下馬雙手劍） |
| **T4 改制集權 (`fra1`)**<br>*(波旁王權擴編，1580–1680)* | `fra1_t4_vieux_corps_pike`<br>**法國老團長槍兵 (`Vieux Corps`)** | `fra1_t4_mousquetaires`<br>**王室近衛火槍手 (`Mousquetaires du Roi`)** | `fra1_t4_maison_du_roi`<br>**王家近衛胸甲騎 (`Maison du Roi`)**（＋下馬火槍/馬刀） |
| **歸化民族轉正** | *(僅君主直系可納入征服佛蘭芒/義大利/日耳曼/西班牙後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
> **改制路線 B（集權擴編）**：`fra0` 前期擁有強大的十字軍與王室騎士團；轉型 `fra1` 後騎士團退場／併編，轉而全面擴編上述 `T4` 王家直系常備軍。

| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 聖米迦勒／聖靈王室騎士團**<br>*(Order of Saint Michael)* | • `fra_michael_squires`（王室騎士團弩手）<br>• `fra_michael_guards`（扈從戟衛） | • `fra_michael_knights`（**聖米迦勒重甲騎士**＋下馬重步） | 巴黎／羅亞爾河王室重鎮專屬，與聖殿分館互斥 |
| **② 聖殿騎士團法蘭西總部**<br>*(Paris Temple Preceptory)* | • `fra_temple_sergeants`（聖殿軍士矛兵）<br>• `fra_temple_crossbow`（聖殿重弩） | • `fra_temple_knights`（**法蘭西聖殿騎士**） | 法蘭西是聖殿騎士團最大兵源地（1307 年解散事件可觸發轉型） |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：15 世紀起擁有全歐頂尖野戰砲兵線，至 `T4` `std_culverin` 與 `grp_basilisk`。
- **海軍**：`std_cog` → `std_holk`、`std_caravel`、`std_war_galley` → `std_gun_holk`、`std_carrack`、`grp_grande_carrack`、`std_fire_ship` → `std_galleon`、`grp_fleute`、`grp_pinasse`、`grp_xebec`。
- **單人君主／將軍 `.mesh`**：`fra_general_lod0.mesh`、`early_general_normans_king_lod0.mesh`、`fancy_general_lod0.mesh`。
