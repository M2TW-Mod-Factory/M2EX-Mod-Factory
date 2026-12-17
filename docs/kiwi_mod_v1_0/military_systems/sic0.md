# `sic0` 西西里王國（Regno di Sicilia）— 定案軍制藍圖

- **四碼代碼**：`sic0`（後期轉型：`sic1` 那不勒斯王國 / `ita2` 義大利王國）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 4（伊比利／南義／十字軍民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體（自古核心）**：`eth_italian_maritime`（南義諾曼-義大利）
- **境內邊區／少數民族（`aor_`）**：`eth_greek`（卡拉布里亞）、`eth_berber` / `eth_andalusi`（西西里島薩拉森遺民）
- **對應正規軍特徵**：地中海最獨特的 **「諾曼重騎 × 薩拉森弓騎 × 拜占庭希臘水師」** 三元混血軍制。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 4 母體 ＋ 西西里別名）
| 單位 ID | 西西里顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ib_levy_spear` | 南義鄉鎮矛兵 | T1 | 無甲 |
| `std_ib_levy_crossbow` | 西西里民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ib_militia_pike` | 那不勒斯長槍民兵 | T3 | 輕甲 |
| `std_ib_militia_musket` | 兩西西里火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_sicilian_saracens` | 西西里薩拉森弓手 | 無甲–輕甲 | 島嶼阿拉伯遺民高射速弓手 |
| `aor_` | `aor_calabrian_greek` | 卡拉布里亞希臘矛兵 | 無甲–輕甲 | `eth_greek` 南義海濱民兵 |
| `merc_` | *(中地中海熱區)* | `Almogávares`、阿爾巴尼亞 `Stradioti`、義大利 `Condottieri` | 輕–重甲 | — |

### 3. 第三層：君主直系（Crown Corps — `T1–T4` 獨立晉級兵牌，含 `Re-arm`）
| 階級時代 | 近戰抗線（諾曼步兵→那不勒斯方陣） | 遠程／弓騎混編（薩拉森傳統→火槍） | 機動突擊（諾曼重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期歐特維爾** | `sic_t1_norman_foot`<br>**諾曼鎖甲步戰軍士** | `sic_t1_saracen_bow`<br>**王室薩拉森常備弓手** | `sic_t1_norman_knights`<br>**南義諾曼騎士**（＋下馬劍盾） |
| **T2 盛期腓特烈二世** | `sic_t2_swabian_guard`<br>**霍亨斯陶芬重戟衛隊** | `sic_t2_lucera_archers`<br>**魯切拉薩拉森弓騎 (`Lucera`)** | `sic_t2_sicilian_knights`<br>**西西里重裝封建騎士**（＋下馬重武） |
| **T3 晚期安茹／亞拉岡** | `sic_t3_neapolitan_heavy`<br>**那不勒斯重甲矛戟團** | `sic_t3_italian_crossbow`<br>**南義大盾重弩團** | `sic_t3_naples_lancers`<br>**那不勒斯貴族槍騎** |
| **T4 改制那不勒斯 (`sic1`)** | `sic1_t4_naples_tercio_pike`<br>**那不勒斯大方陣長槍** | `sic1_t4_naples_musketeers`<br>**那不勒斯王室火繩槍團** | `sic1_t4_naples_cuirassiers`<br>**兩西西里胸甲騎兵** |
| **歸化民族轉正** | *(僅直系可納入吸納希臘／北非柏柏爾／亞拉岡後的 `std_assim_*`)* | — | — |

### 4. 第四層：多層次騎士團編制（輔助＋核心，同城互斥）
| 騎士團系統 | 輔助人員層 | 核心騎士層（含 `dismount`） | 定位與建築互斥 |
| :--- | :--- | :--- | :--- |
| **① 魯切拉御前衛隊**<br>*(Royal Guard of Lucera，皇室專屬)* | • `sic_lucera_foot`（魯切拉薩拉森步弓衛士） | • `sic_lucera_knights`（**魯切拉御前重弓騎**） | 皇帝／國王私人直轄，完全忠於王室 |
| **② 聖約翰／聖殿西西里分館**<br>*(Messina Priory)* | • `sic_messina_crossbow`（墨西拿海防弩手） | • `sic_messina_knights`（**墨西拿十字軍重騎**） | 十字軍轉運樞紐；與魯切拉衛隊同城互斥 |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu` / 南義）**：至 `T4` `std_culverin`。
- **海軍（中央地中海樞紐）**：`std_galley`、`std_galiot` → `std_war_galley`、`grp_dromon`、`std_caravel`、`grp_fusta` → `std_carrack`、`grp_galleass`、`grp_lanternas`、`std_fire_ship` → `grp_xebec`。
- **單人君主／將軍 `.mesh`**：`early_general_normans_king_lod0.mesh`、`early_general_normans_lod0.mesh`。
