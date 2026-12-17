# `hed0` 漢志／阿拉伯哈里發宗室（Hejaz）— 定案軍制藍圖

- **四碼代碼**：`hed0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`middle_eastern` / **宗教**：`islam`（遜尼派）
- **民兵外觀群**：**群 8（伊斯蘭城鎮民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_bedouin_arab`（漢志／阿拉伯人）
- **境內邊區／少數民族（`aor_`）**：`eth_nubian`（紅海對岸）、也門山民
- **對應正規軍特徵**：沙漠機動戰與駝騎專家——擅長 **純種阿拉伯騎槍 ＋ 耐力極強的沙漠戰鬥駝騎（近代化為駝載火槍手）**，聖城謝里夫衛隊維持高宗教士氣。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 8 母體 ＋ 漢志別名）
| 單位 ID | 漢志顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_isl_levy_spear` | 阿拉伯城鎮矛兵 | T1 | 無甲 |
| `std_isl_levy_bow` | 沙漠民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_isl_militia_pike` | 吉達長矛民兵 | T3 | 輕甲 |
| `std_isl_militia_musket` | 漢志火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_bedouin_raiders` | 貝都因沙漠標槍駝騎 | 無甲–輕甲 | `eth_bedouin_arab` |
| `aor_` | `aor_yemeni_archers` | 也門山民短弓手 | 無甲–輕甲 | 南阿拉伯高地輔兵 |
| `merc_` | *(紅海邊緣／敘利亞池)* | 努比亞雇傭弓手、突厥／馬穆魯克教官團 | 輕–中甲 | 沙漠腹地幾乎無商業傭兵 |

### 3. 第三層：謝里夫直系（Sharifate Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（長刀盾兵／聖城衛士） | 遠程壓制（沙漠弓→駝載火槍） | 機動突擊（阿拉伯騎槍＋駝騎 `dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期麥加謝里夫** | `hed_t1_arab_shields`<br>**哈希姆盾矛衛隊** | `hed_t1_desert_archers`<br>**阿拉伯常備弓手** | `hed_t1_arab_lancers`<br>**純種阿拉伯騎槍手** |
| **T2 盛期紅海貿易時期** | `hed_t2_sharif_swords`<br>**聖城鎖甲長刀盾兵** | `hed_t2_camel_archers`<br>**阿拉伯戰鬥弓駝騎** | `hed_t2_heavy_arab_cav`<br>**漢志重甲騎槍衛隊**（＋下馬劍盾） |
| **T3 晚期抗葡萄牙封鎖** | `hed_t3_jeddah_halberds`<br>**吉達港重甲戟衛** | `hed_t3_camel_handgun`<br>**早期的駝載火銃兵** | `hed_t3_royal_camels`<br>**沙漠重裝駝甲騎兵** |
| **T4 近代紅海防線** | `hed_t4_hejaz_pikemen`<br>**漢志近代長槍團** | `hed_t4_camel_musketeers`<br>**沙漠火繩槍駝騎 (`Zamburak` 前身)** | `hed_t4_arab_cuirassiers`<br>**阿拉伯胸甲騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納埃及／波斯／伊拉克後的 `std_assim_*`)* | — | — |

### 4. 第四層：聖城近衛軍團（取代西方騎士團）
| 軍事體系 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位 |
| :--- | :--- | :--- | :--- |
| **① 麥加／麥地那哈里發宗室親衛** | • `hed_caliph_archers`（聖城重弓衛士） | • `hed_caliph_guard`（**哈里發鎖甲金盔重騎**） | 最高宗教士氣、守衛聖地核心 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`islamic`）**：吉達港岸防重砲為主（至 `T3` 加農）。
- **海軍（紅海／印度洋）**：`std_dhow` → `std_baghlah`。
- **單人君主／謝里夫 `.mesh`**：`abbasid_caliphs_guard`、`middle_eastern_sultan_lod0.mesh`。
