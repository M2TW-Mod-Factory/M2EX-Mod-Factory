# `pol0` 波蘭王國（Królestwo Polskie）— 定案軍制藍圖

- **四碼代碼**：`pol0`（後期合併轉型：`plc2` 波蘭-立陶宛聯邦）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 6（東歐斯拉夫／波羅的海民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_polish`（波蘭斯拉夫人）
- **境內邊區／少數民族（`aor_`）**：`eth_cossack`（烏克蘭邊區）、`eth_prussian_baltic`、`eth_rus`
- **對應正規軍特徵**：東歐最強騎兵國度——自古主體帶來 **貴族全騎作戰傳統（`Strzelcy` 弓騎 → `Pancerni` 鎖甲騎 → `Husaria` 翼騎兵）**，搭配邊區哥薩克火槍與王室選拔步兵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 6 母體 ＋ 波蘭別名）
| 單位 ID | 波蘭顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_eeu_levy_spear` | 鄉鎮矛兵 (`Piechota Łanowa`) | T1 | 無甲 |
| `std_eeu_levy_bow` | 森林弓手 (`Łucznicy`) | T1–T2 | 無甲–輕甲 |
| `std_eeu_militia_pike` | 波蘭長槍民兵 | T3 | 輕甲 |
| `std_eeu_militia_musket` | 選拔火繩民兵 (`Piechota Wybraniecka`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_cossack_levy` | 烏克蘭哥薩克弓／火槍手 | 無甲–輕甲 | `eth_cossack` 依火藥時代切換 |
| `aor_` | `aor_lipka_tatars` | 利普卡歸化韃靼輕弓騎 | 輕甲 | 波蘭長期編制的穆斯林/草原輕騎 |
| `merc_` | *(東歐／中歐池)* | 哥薩克自由連隊、匈牙利 `Hajduks`、蘇格蘭／德意志火槍團 | 輕–中甲 | 彌補波蘭常備步兵火力 |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（親兵／外國制步兵） | 遠程壓制（弓弩騎射→火槍） | 機動突擊（騎兵核心，含 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期皮雅斯特** | `pol_t1_druzyna_foot`<br>**波蘭領主親衛矛斧手** | `pol_t1_forest_archers`<br>**波蘭王室長弓手** | `pol_t1_druzyna_cav`<br>**波蘭貴族騎兵 (`Drużyna`)** |
| **T2 盛期格倫瓦德時代** | `pol_t2_noble_halberds`<br>**波蘭重裝戰戟衛士** | `pol_t2_strzelcy_horse`<br>**斯特熱爾齊披甲弩騎 (`Strzelcy`)** | `pol_t2_polish_knights`<br>**波蘭封建重裝騎士**（＋下馬劍盾） |
| **T3 晚期巴托里改革** | `pol_t3_royal_hajduks`<br>**王室哈伊杜克火槍／斧衛** | `pol_t3_wybraniecka_musket`<br>**王室選拔火繩槍團** | `pol_t3_pancerni`<br>**潘策爾尼鎖甲弓/槍騎 (`Pancerni`)** |
| **T4 改制聯邦 (`plc2`)**<br>*(波立聯邦巔峰，1569–1680)* | `plc2_t4_foreign_pikemen`<br>**外國軍制長槍團 (`Autorament`)** | `plc2_t4_foreign_musketeers`<br>**外國軍制齊射火槍團** | `plc2_t4_winged_hussars`<br>**波蘭翼騎兵 (`Husaria`)** *(全歐最強衝擊重騎)* |
| **歸化民族轉正** | *(僅直系可納入吸納立陶宛／羅斯／普魯士／哥薩克後的 `std_assim_*`)* | — | — |

### 4. 第四層：政權專屬精銳（波蘭無宗教騎士團，採「王室白鷹親衛 ／ 亞蓋隆貴族旗隊」）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 克拉科夫王室白鷹旗隊**<br>*(Chorągiew Nadworna)* | • `pol_court_hajduks`（宮廷火槍戟衛） | • `pol_court_hussars`（**國王近衛翼騎兵團**） | 克拉科夫／華沙王都直轄最高榮譽旗隊 |
| **② 邊疆堡壘防禦軍團** *(Kamieniec)* | • `pol_border_cossacks`（邊疆登記哥薩克火槍） | • `pol_border_pancerni`（**邊防重裝潘策爾尼**） | 東南抗鄂圖曼/韃靼前線；與王室旗隊互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`east_eu`）**：至 `T4` `std_culverin` 與 `grp_basilisk`。
- **海軍**：`std_cog`、`grp_ladya` → `std_holk`、`aor_chaika`、`grp_kaffenkahn` → `std_gun_holk` → `std_galleon`。
- **單人君主／將軍 `.mesh`**：`hussaria_general_lod0.mesh`（波蘭翼騎兵將軍，實測已有獨立模型）。
