# `egy0` 法蒂瑪／阿尤布／馬穆魯克王朝（Egypt）— 定案軍制藍圖

- **四碼代碼**：`egy0`（後期轉型：`egy1` 馬穆魯克蘇丹國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`middle_eastern` / **宗教**：`islam`（開局什葉派 → 可轉遜尼派）
- **民兵外觀群**：**群 8（伊斯蘭城鎮民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：埃及阿拉伯核心 + `eth_nubian`（上埃及/努比亞）
- **境內邊區／少數民族（`aor_`）**：`eth_bedouin_arab`、`eth_cuman_kipchak` / `eth_georgian`（奴隸兵源）
- **對應正規軍特徵**：`egy0` 早期擁有 **努比亞長弓與黑人衛隊**；轉型 `egy1` 後透過 **首都奴隸軍事營（開羅大城堡）** 直接產出全能的 **皇家馬穆魯克**（不須先佔領高加索／欽察省份）。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 8 母體 ＋ 埃及別名）
| 單位 ID | 埃及顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_isl_levy_spear` | 尼羅河鄉鎮矛兵 (`Ahdath`) | T1 | 無甲 |
| `std_isl_levy_bow` | 埃及民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_isl_militia_pike` | 開羅長槍民兵 | T3 | 輕甲 |
| `std_isl_militia_musket` | 埃及火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_nubian_archers` | 努比亞長弓手 | 無甲–輕甲 | `eth_nubian` 高射程弓箭輔兵 |
| `aor_` | `aor_bedouin_camels` | 沙漠貝都因駝騎 | 輕甲 | `eth_bedouin_arab` 驚嚇戰馬＋沙漠機動 |
| `merc_` | *(埃及／紅海／黎凡特池)* | 貝都因傭兵、阿薩辛刺客 (`Hashishim`)、地中海海盜水兵 | 輕–重甲 | — |

### 3. 第三層：蘇丹直系（Sultanate Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（阿比德／重裝步） | 遠程壓制（努比亞長弓→火銃團） | 機動突擊（馬穆魯克全能重騎 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期法蒂瑪王朝** | `egy_t1_abid_spears`<br>**阿比德重裝長矛衛 (`Abid`)** | `egy_t1_naffatun`<br>**埃及納法頓投火兵 (`Naffatun`)** | `egy_t1_fatimid_cav`<br>**法蒂瑪重裝槍騎兵** |
| **T2 盛期薩拉丁阿尤布** | `egy_t2_halqa_foot`<br>**哈勒卡重裝盾劍衛 (`Halqa`)** | `egy_t2_ayyubid_archers`<br>**阿尤布常備複合弓手** | `egy_t2_tawashi_cav`<br>**塔瓦希重裝弓騎 (`Tawashi`)**（＋下馬劍盾） |
| **T3 晚期馬穆魯克 (`egy1`)** | `egy1_t3_dismounted_mamluk`<br>**下馬馬穆魯克重步衛** | `egy1_t3_fifth_corps_gun`<br>**第五軍團火銃手 (`Fifth Corps`)** | `egy1_t3_royal_mamluks`<br>**皇家馬穆魯克重騎 (`Royal Mamluks`)** *(騎射＋重衝)* |
| **T4 近代馬穆魯克軍改** | `egy1_t4_mamluk_pikemen`<br>**開羅近衛長槍團** | `egy1_t4_mamluk_musket`<br>**馬穆魯克火繩槍團** | `egy1_t4_armoured_mamluks`<br>**蘇丹全甲鐵騎馬穆魯克**（＋下馬馬刀） |
| **歸化民族轉正** | *(僅直系可納入吸納敘利亞／阿拉伯／北非／塞爾柱後的 `std_assim_*`)* | — | — |

### 4. 第四層：開羅首都奴隸軍事營（取代西方騎士團）
| 軍事體系 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 開羅大城堡哈薩基亞親衛 (`Khassakiya`)** | • `egy_tabardiyya`（大城堡雙手巨斧護衛） | • `egy_khassakiya`（**蘇丹御前哈薩基亞重騎**） | 首都專屬最高奴隸騎士精英 |
| **② 亞歷山大港紅海海防團** | • `egy_alexandria_crossbow`（港防重弩／火槍） | • `egy_bahriyya_marines`（**巴赫里亞海戰重步**） | 沿海港口專屬；與大城堡親衛互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`islamic`）**：至 `T4` `std_culverin`。
- **海軍（地中海與紅海雙線）**：`std_dhow`、`std_galley`、`std_galiot` → `std_baghlah`、`std_war_galley`、`grp_fusta` → `grp_galleass`、`grp_lanternas`、`std_fire_ship` → `grp_xebec`。
- **單人君主／蘇丹 `.mesh`**：`middle_eastern_sultan_lod0.mesh`、`eastern_captain_lod0.mesh`。
