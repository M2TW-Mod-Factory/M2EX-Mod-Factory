# `tur0` 塞爾柱／鄂圖曼帝國（Seljuk / Ottoman Empire）— 定案軍制藍圖

- **四碼代碼**：`tur0`（後期轉型：`tur1` 崇高鄂圖曼帝國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`middle_eastern` / **宗教**：`islam`（遜尼派）
- **民兵外觀群**：**群 8（伊斯蘭城鎮民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_turcoman`（塞爾柱／鄂圖曼突厥）
- **境內邊區／少數民族（`aor_`）**：`eth_greek`、`eth_vlach_bulgar`、`eth_albanian`、`eth_croat_dalmatian`、`eth_kurd_daylamite`
- **對應正規軍特徵**：`tur0` 早期為 **游牧弓騎＋波斯古拉姆重騎**；改制 `tur1` 後透過首都 `Devşirme` 奴隸近衛兵營直產 **耶尼切里近衛軍** 與 **達達尼爾巨砲 (`Şahi`)**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 8 母體 ＋ 鄂圖曼別名）
| 單位 ID | 鄂圖曼顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_isl_levy_spear` | 阿札布輕步兵 (`Azabs`) | T1 | 無甲 |
| `std_isl_levy_bow` | 突厥城鎮民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_isl_militia_pike` | 地方守備長矛兵 | T3 | 輕甲 |
| `std_isl_militia_musket` | 塞克班火繩銃民兵 (`Sekban`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_akinci_raiders` | 阿金奇邊境輕弓騎 (`Akıncı`) | 無甲–輕甲 | `eth_turcoman` 先鋒掠奪騎兵 |
| `aor_` | `aor_voynuks` | 巴爾幹沃伊努克輔兵 (`Voynuks`) | 輕甲 | `eth_vlach_bulgar` 基督教附屬輔助兵 |
| `merc_` | *(安納托利亞／巴爾幹池)* | **克里米亞韃靼弓騎**、巴巴里海盜水兵、`Stradioti` | 輕–中甲 | — |

### 3. 第三層：蘇丹直系（Sultanate Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（蘇丹衛隊／耶尼切里重步） | 遠程壓制（複合弓→耶尼切里火槍） | 機動突擊（古拉姆→西帕希 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期塞爾柱蘇丹國** | `tur_t1_daylam_spears`<br>**塞爾柱宮廷重矛衛** | `tur_t1_turcoman_archers`<br>**土庫曼常備步弓手** | `tur_t1_turcoman_cav`<br>**塞爾柱突厥弓騎兵** |
| **T2 盛期鄂圖曼初興** | `tur_t2_ghulam_foot`<br>**蘇丹古拉姆下馬重甲衛** | `tur_t2_early_janissary_bow`<br>**早期耶尼切里複合弓團** | `tur_t2_ghulam_heavy`<br>**塞爾柱古拉姆重裝弓騎 (`Ghulams`)** |
| **T3 晚期法提赫帝國 (`tur1`)** | `tur1_t3_janissary_heavy`<br>**耶尼切里近衛軍刀戟手** | `tur1_t3_janissary_handgun`<br>**耶尼切里早期火銃團** | `tur1_t3_timariot_sipahi`<br>**蒂馬爾西帕希重弓騎 (`Sipahi`)** |
| **T4 近代崇高帝國 (`tur1`)**<br>*(蘇萊曼–1680)* | `tur1_t4_deli_halberds`<br>**巴爾幹-鄂圖曼重裝戟衛** | `tur1_t4_janissary_musket`<br>**耶尼切里重型火繩槍團** | `tur1_t4_kapikulu_sipahi`<br>**宮廷卡皮庫魯重裝西帕希**（＋下馬軍刀） |
| **歸化民族轉正** | *(僅直系可納入吸納希臘／保加利亞／亞美尼亞／埃及後的 `std_assim_*`)* | — | — |

### 4. 第四層：蘇丹首都奴隸軍營 ＆ 加齊／西帕希軍事團（取代西方騎士團）
> **伊斯蘭政體對齊**：不設西方騎士團；`tur1` 的核心 **耶尼切里** 與 **卡皮庫魯** 直接綁定 **首都奴隸／德夫希爾梅宮廷兵營**（不須先佔領高加索才招得到），並與地方采邑軍營（`Timar` / `Ghazi`）形成分工：

| 軍事體系 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 首都耶尼切里軍團 (`Devşirme`)**<br>*(伊斯坦堡／艾迪爾內宮廷)* | • `tur1_acemi_oglan`（耶尼切里見習新兵） | • `tur1_solak_guard`（**蘇丹御前索拉克親衛弓／火槍**） | 首都直屬最高忠誠度職業軍 |
| **② 邊境加齊／德利死士營 (`Ghazi / Deli`)** | • `tur_yaya_musket`（步兵先鋒火銃） | • `tur_deli_cavalry`（**德利無畏狂熱突擊騎**） | 巴爾幹/安納托利亞前線營地；與首都近衛營互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`islamic` 文化砲手）**：全遊戲最強攻城火砲之一，含 `T3` **達達尼爾巨砲 (`Şahi Topu` / `grp_grand_bombard`)** 至 `T4` `grp_basilisk`。
- **海軍（東地中海與黑海強權）**：`std_galley`、`std_galiot`、`std_dhow` → `std_war_galley`、`std_baghlah`、`grp_fusta` → `grp_galleass`、`grp_lanternas`、`std_fire_ship` → `grp_xebec`。
- **單人君主／蘇丹 `.mesh`**：`turk_sultan_lod0.mesh`、`turk_general_lod0.mesh`、`turk_captain_lod0.mesh`。
