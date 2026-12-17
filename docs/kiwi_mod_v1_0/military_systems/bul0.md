# `bul0` 保加利亞第二帝國（Второ българско царство）— 定案軍制藍圖

- **四碼代碼**：`bul0`
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`eastern_european` / **宗教**：`orthodox`
- **民兵外觀群**：**群 7（拜占庭／巴爾幹／高加索民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_vlach_bulgar`（保加利亞／瓦拉幾亞）
- **境內邊區／少數民族（`aor_`）**：`eth_greek`（色雷斯）、`eth_cuman_kipchak`（多瑙河北岸盟友）
- **對應正規軍特徵**：自古主體帶來 **巴爾幹山岳弓斧伏擊 ＋ 拜占庭式沙皇重甲衛隊 ＋ 草原弓騎協同** 正規軍特徵。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 7 母體 ＋ 保加利亞別名）
| 單位 ID | 保加利亞顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_balk_levy_spear` | 巴爾幹山民矛兵 (`Voynuks`) | T1 | 無甲 |
| `std_balk_levy_bow` | 多瑙河民兵弓手 | T1–T2 | 無甲–輕甲 |
| `std_balk_militia_pike` | 特爾諾沃長槍民兵 | T3 | 輕甲 |
| `std_balk_militia_musket` | 巴爾幹火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_vlach_archers` | 弗拉赫山區獵弓手 | 無甲–輕甲 | `eth_vlach_bulgar` 山地伏擊兵 |
| `aor_` | `aor_cuman_aux` | 多瑙河庫曼輕弓騎 | 輕甲 | `eth_cuman_kipchak` 阿森王朝關鍵機動力 |
| `merc_` | *(巴爾幹與黑海池)* | 庫曼／阿蘭雇傭重弓騎、`Stradioti`、熱那亞重弩 | 輕–重甲 | — |

### 3. 第三層：沙皇直系（Tsar Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（山岳斧盾／重步） | 遠程壓制（巴爾幹弓手→`Hajduks` 火槍） | 機動突擊（沙皇重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期阿森復國軍** | `bul_t1_balkan_axemen`<br>**巴爾幹山岳戰斧兵** | `bul_t1_bulgar_archers`<br>**保加利亞常備弓手** | `bul_t1_boljari_light`<br>**博利亞里貴族輕騎 (`Boljari`)** |
| **T2 盛期伊凡·阿森二世** | `bul_t2_tsar_infantry`<br>**沙皇札甲大盾步兵** | `bul_t2_heavy_archers`<br>**特爾諾沃重裝弓手** | `bul_t2_boljari_heavy`<br>**保加利亞重裝具裝騎 (`Boljari`)**（＋下馬重斧） |
| **T3 晚期抗鄂圖曼時期** | `bul_t3_balkan_halberds`<br>**巴爾幹要塞戟衛** | `bul_t3_bulgar_handgun`<br>**巴爾幹早期火銃手** | `bul_t3_balkan_lancers`<br>**沙皇鐵甲騎槍手** |
| **T4 近代巴爾幹復興** | `bul_t4_bulgar_pikemen`<br>**保加利亞近代長槍團** | `bul_t4_hajduk_musketeers`<br>**哈伊杜克精銳火槍團 (`Hajduks`)** | `bul_t4_balkan_hussars`<br>**巴爾幹重裝驃騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納希臘／塞爾維亞／匈牙利／突厥後的 `std_assim_*`)* | — | — |

### 4. 第四層：沙皇專屬精銳（東正教政體，無西方騎士團）
| 系統 | 輔助人員層 | 核心精銳層（含 `dismount`） | 定位與互斥 |
| :--- | :--- | :--- | :--- |
| **① 特爾諾沃沙皇親衛 (`Tsar's Guard`)** | • `bul_guard_crossbow`（皇城重弩護衛） | • `bul_guard_kataphraktoi`（**沙皇重裝具裝親衛騎**） | 首都專屬重裝精銳 |
| **② 巴爾幹聖山邊防衛隊** | • `bul_mountain_skirmish`（隘口標槍/火銃） | • `bul_mountain_heavy`（**巴爾幹山岳重甲盾斧**） | 與沙皇親衛互斥；專精山地守城 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`east_eu`）**：至 `T4` `std_culverin`。
- **海軍**：`grp_ousiakon`、`std_galley`、`grp_ladya` → `grp_dromon`。
- **單人君主／將軍 `.mesh`**：`bul_captain_lod0.mesh`、`eastern_chris_gen_lod0.mesh`。
