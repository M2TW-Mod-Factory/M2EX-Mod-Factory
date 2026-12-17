# `kie0` 基輔羅斯／加利西亞-沃里尼亞（Kievan Rus'）— 定案軍制藍圖

- **四碼代碼**：`kie0`（後期統一轉型：`kie1` 俄羅斯沙皇國／哥薩克政權）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`orthodox`
- **民兵外觀群**：**群 6（東歐斯拉夫／波羅的海民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_rus`（基輔/南羅斯）
- **境內邊區／少數民族（`aor_`）**：`eth_cossack`（第聶伯哥薩克）、`eth_cuman_kipchak`（黑帽部落）
- **對應正規軍特徵**：**「羅斯大盾長矛牆 × 歸順草原弓騎（黑帽部落） × 近代哥薩克馬車陣火槍」**。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 6 母體 ＋ 基輔別名）
| 單位 ID | 基輔顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_eeu_levy_spear` | 斯梅爾德農民矛兵 (`Smerdy`) | T1 | 無甲 |
| `std_eeu_levy_bow` | 南羅斯民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_eeu_militia_pike` | 基輔長槍民兵 | T3 | 輕甲 |
| `std_eeu_militia_musket` | 烏克蘭火繩銃民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_chorni_klobuky` | 黑帽部落草原弓騎 | 輕甲 | `eth_cuman_kipchak` 基輔南部防線常駐 |
| `aor_` | `aor_cossack_scouts` | 第聶伯哥薩克弓／火槍手 | 無甲–輕甲 | `eth_cossack` 依時代切換火槍 |
| `merc_` | *(第聶伯／草原邊緣池)* | 瓦蘭吉斧兵（早期）、克里米亞／扎波羅熱傭兵 | 輕–重甲 | — |

### 3. 第三層：大公直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（大盾矛牆／長槍） | 遠程壓制（弓弩→哥薩克車陣火槍） | 機動突擊（親兵重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期基輔黃金期** | `kie_t1_kievan_shields`<br>**基輔大盾矛牆 (`Kiev Militia`)** | `kie_t1_rus_archers`<br>**南羅斯常備弓手** | `kie_t1_druzhina_knights`<br>**大親兵重裝騎士 (`Senior Druzhina`)** |
| **T2 盛期加利西亞-沃里尼亞** | `kie_t2_galician_halberds`<br>**加利西亞重甲戰斧衛** | `kie_t2_heavy_crossbow`<br>**羅斯大盾重弩手** | `kie_t2_boyar_lancers`<br>**加利西亞波雅爾重騎**（＋下馬重劍） |
| **T3 晚期邊疆防線** | `kie_t3_tabor_pikemen`<br>**塔博爾車陣戟衛** | `kie_t3_cossack_matchlock`<br>**登記哥薩克火槍手 (`wagon_fort`)** | `kie_t3_cossack_cavalry`<br>**哥薩克高速輕中騎兵** |
| **T4 近代蓋特曼／沙皇 (`kie1`)** | `kie1_t4_serdiuk_guard`<br>**塞爾杜克近衛步兵 (`Serdiuks`)** | `kie1_t4_hetman_musketeers`<br>**哥薩克精銳齊射火槍團** | `kie1_t4_kievan_cuirassiers`<br>**南羅斯胸甲重騎** |
| **歸化民族轉正** | *(僅直系可納入吸納庫曼／蒙古／波蘭後的 `std_assim_*`)* | — | — |

### 4. 第四層：東正教與哥薩克政體精銳（同城互斥）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 聖米迦勒基輔大親衛團** | • `kie_guard_archers`（基輔御前重弓） | • `kie_guard_boyars`（**基輔大公金盔親衛重騎**） | 基輔王都專屬傳統東正教重騎 |
| **② 扎波羅熱營地（`Sich`）** *(河岸領地)* | • `kie_sich_chaika`（第聶伯兩棲火槍水兵） | • `kie_sich_hetman`（**塞爾杜克蓋特曼親衛**） | 與聖米迦勒衛隊互斥；專精火槍車陣與 `Chaika` 突襲 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`east_eu`）**：至 `T4` `std_culverin`，含 `grp_rocket_launcher`。
- **海軍**：`std_longboat`、`grp_ladya` → **`aor_chaika`（黑海快艇核心）**。
- **單人君主／將軍 `.mesh`**：`rus_general_lod0.mesh`、`tsars_guard` 領主模型。
