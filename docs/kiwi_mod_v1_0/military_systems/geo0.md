# `geo0` 喬治亞王國（საქართველოს სამეფო）— 定案軍制藍圖

- **四碼代碼**：`geo0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`orthodox`
- **民兵外觀群**：**群 7（拜占庭／巴爾幹／高加索民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_georgian`（喬治亞／高加索人）
- **境內邊區／少數民族（`aor_`）**：`eth_armenian`、`eth_cuman_kipchak`（欽察歸化部落）
- **對應正規軍特徵**：自古主體帶來 **高加索鎖甲劍盾士 (`Khevsur`) ＋ 重裝貴族騎兵 (`Aznauri` / `Monaspa`) ＋ 欽察弓騎傳統**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 7 母體 ＋ 喬治亞別名）
| 單位 ID | 喬治亞顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_balk_levy_spear` | 高加索山地矛兵 (`Georgian Levy`) | T1 | 無甲 |
| `std_balk_levy_bow` | 卡爾特利山區弓手 | T1–T2 | 無甲–輕甲 |
| `std_balk_militia_pike` | 第比利斯長槍民兵 | T3 | 輕甲 |
| `std_balk_militia_musket` | 喬治亞火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_circassian_riders` | 切爾克斯高加索輕騎 | 輕甲 | `eth_georgian` 北高加索機動騎兵 |
| `aor_` | `aor_kipchak_aux` | 欽察定居弓騎輔兵 | 輕甲 | `eth_cuman_kipchak` 大衛四世遷入部落 |
| `merc_` | *(高加索／黎凡特池)* | 北高加索阿蘭重騎、羅斯／瓦蘭吉斧兵（早期） | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（高加索鎖甲盾劍） | 遠程壓制（高山弓手→火繩槍） | 機動突擊（貴族重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期大衛四世中興** | `geo_t1_mountain_shields`<br>**高加索山岳盾矛手** | `geo_t1_highland_archers`<br>**高加索高山長弓手** | `geo_t1_aznauri_cav`<br>**阿茲瑙里貴族騎兵 (`Aznauri`)** |
| **T2 盛期塔瑪拉女王** | `geo_t2_khevsur_swords`<br>**赫夫蘇爾鎖甲劍盾 (`Khevsur`)** | `geo_t2_kipchak_guard_bow`<br>**欽察歸化重弓騎** | `geo_t2_monaspa_knights`<br>**莫納斯帕王室親衛重騎 (`Monaspa`)** |
| **T3 晚期抗蒙古／帖木兒** | `geo_t3_heavy_khevsur`<br>**卡爾特利重裝劍斧衛隊** | `geo_t3_georgian_handgun`<br>**高加索早期火銃手** | `geo_t3_tadzreuli_lancers`<br>**塔茲雷烏利重甲槍騎** |
| **T4 近代抗薩非／鄂圖曼** | `geo_t4_georgian_pikemen`<br>**喬治亞邊防長槍團** | `geo_t4_tofekchi`<br>**卡爾特利火繩槍兵 (`Tofekchi`)** | `geo_t4_georgian_cuirassiers`<br>**喬治亞近衛胸甲騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納亞美尼亞／土庫曼／欽察後的 `std_assim_*`)* | — | — |

### 4. 第四層：東正教王室精銳（同城互斥）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 巴格拉季昂王室親衛 (`Monaspa`)** | • `geo_monaspa_foot`（親衛重裝劍盾） | • `geo_monaspa_heavy`（**女王御前全甲親衛騎**） | 第比利斯專屬皇家核心 |
| **② 斯瓦涅季高加索山岳團** | • `geo_svan_archers`（雪山重弓手） | • `geo_svan_champions`（**鎖甲高山戰斧衛士**） | 專精高加索隘口防禦；與王室親衛互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`greek_caucasus`）**：偏山岳輕砲與守城砲（至 `T3` 加農）。
- **海軍**：`grp_ousiakon`、`std_galley` → `grp_dromon`、`grp_pamphilon`。
- **單人君主／將軍 `.mesh`**：`eastern_chris_gen_lod0.mesh`、`e_chris_captain_lod0.mesh`。
