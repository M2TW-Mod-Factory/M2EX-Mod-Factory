# `por0` 葡萄牙王國（Reino de Portugal）— 定案軍制藍圖

- **四碼代碼**：`por0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 4（伊比利／南義／十字軍民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：葡萄牙主體
- **境內邊區／少數民族（`aor_`）**：`eth_andalusi`（阿爾加維南部降服民）
- **對應正規軍特徵**：自古主體帶來 **常備重弩手 (`Besteiros do Conto`) ＋ 方陣反騎陣地防禦 ＋ 大航海遠洋艦隊** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 4 母體 ＋ 葡萄牙別名）
| 單位 ID | 葡萄牙顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ib_levy_spear` | 郡鎮徵召矛兵 (`Peões`) | T1 | 無甲 |
| `std_ib_levy_crossbow` | 城鎮弩手 (`Besteiros`) | T1–T2 | 無甲–輕甲 |
| `std_ib_militia_pike` | 葡萄牙民兵長槍 (`Ordenanças Pikemen`) | T3 | 輕甲 |
| `std_ib_militia_musket` | 地方火繩民兵 (`Ordenanças Musketeers`) | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_algarve_crossbow` | 阿爾加維降服輕弩手 | 無甲–輕甲 | `eth_andalusi` 南部輔兵 |
| `merc_` | *(伊比利／英葡同盟池)* | 英格蘭長弓手（1385 阿爾茹巴羅塔援軍）、熱那亞重弩 | 輕–中甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（長矛／盾劍） | 遠程壓制（常備重弩→遠征火槍） | 機動突擊（輕騎／騎士＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期勃艮第建國** | `por_t1_portuguese_spears`<br>**葡萄牙王室矛兵** | `por_t1_besteiros`<br>**常備徵募弩手 (`Besteiros`)** | `por_t1_jinetes`<br>**葡萄牙邊境標槍騎** |
| **T2 盛期阿維什王朝** | `por_t2_piqueiros`<br>**阿爾茹巴羅塔長矛兵 (`Piqueiros`)** | `por_t2_heavy_besteiros`<br>**王室鋼製重弩團** | `por_t2_portuguese_knights`<br>**葡萄牙貴族騎士**（＋下馬方陣） |
| **T3 晚期大航海遠征** | `por_t3_terco_pikemen`<br>**塞巴斯蒂安長槍團** | `por_t3_conquistador_arc`<br>**大航海火繩銃手 (`Arcabuzeiros`)** | `por_t3_royal_lancers`<br>**葡萄牙板甲槍騎** |
| **T4 近代王政復辟** | `por_t4_reformed_pike`<br>**復辟戰爭長槍旅** | `por_t4_fuzileiros`<br>**王家海軍陸戰火槍手 (`Fuzileiros`)** | `por_t4_portuguese_cuirassiers`<br>**葡萄牙胸甲騎兵** |
| **歸化民族轉正** | *(僅君主直系可納入征服北非摩爾／卡斯提爾後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 基督騎士團**<br>*(Order of Christ, 1319)* | • `por_christ_marines`（遠洋艦隊弩／火槍扈從）<br>• `por_christ_spears`（團部重盾矛衛） | • `por_christ_knights`（**基督騎士團重騎**＋下馬重步） | 托馬爾總部／海外航海基地專屬，兼顧遠征登陸 |
| **② 阿維什騎士團**<br>*(Order of Aviz)* | • `por_aviz_crossbow`（阿維什重弩） | • `por_aviz_knights`（**阿維什本土重騎**） | 偏重抗卡斯提爾本土防禦；與基督騎士團同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：至 `T4` `std_culverin` 與 `grp_basilisk`（兼顧船艦砲兵）。
- **海軍（大航海先驅）**：`std_cog`、`std_galley` → `std_holk`、`std_caravel`（*Caravela*）→ `std_carrack`（*Nau*）、`grp_grande_carrack` → `std_galleon`（*Galeão*）、`std_east_indiaman` *(若啟用貿易船)*。
- **單人君主／將軍 `.mesh`**：`spanish_general_lod0.mesh`、南歐騎士領主模型。
