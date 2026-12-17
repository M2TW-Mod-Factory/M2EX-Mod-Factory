# 砲兵與攻城武器架構及 38 勢力對照表（`kiwi_mod` Siege Framework）

> 時間軸鎖定 **`1080–1680`（`turns_per_year 4`）**，將全庫歷史攻城與火砲單位整理為 **14 種器械母體（`T1–T4`）**。
> 依 M2TW/M2EX 引擎結構，明確拆分為 **「器械本體（`descr_engines.txt` `.cas`）」** ＋ **「文化圈砲手（`soldier_model` `.mesh`）」** ＋ **「各國在地化稱呼（`faction_aliases`）」**。
> 結構化藍圖檔：[`siege_roster_blueprint.json`](siege_roster_blueprint.json)

---

## 一、14 種器械母體清單（`T1–T4`）

| 母體 ID | 中文名稱 | 時代 | 器械類型 (`engine`) | 文化砲手對應 | 授權勢力範圍 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `std_ballista` | 重型弩砲 | T1 | `ballista` | 西歐/東歐/希臘/伊斯蘭/草原 5 套 | 全 38 勢力 |
| `std_catapult` | 扭力投石機 | T1 | `catapult` | 西歐/東歐/希臘/伊斯蘭/草原 5 套 | 全 38 勢力 |
| `std_trebuchet` | 配重投石機 | T2 | `trebuchet` | 西歐/東歐/希臘/伊斯蘭/草原 5 套 | 除純海盜/部分邊緣部落外皆有（33 國） |
| `grp_rocket_launcher` | 火藥火箭發射架 | T2 | `rocket_launcher` | 草原/東歐 | `mon0`, `ilk0`, `tim0`, `tur0`, `rus0`, `kie0`, `pol0`, `hun0` |
| `std_bombard` | 早期射石砲 | T2 | `bombard` | 西歐/東歐/希臘/伊斯蘭/草原 5 套 | 主流定居勢力（30 國） |
| `grp_grand_bombard` | 巨型攻城射石砲 | T3 | `huge_bombard` | 西歐/東歐/伊斯蘭/草原 4 套 | `tur0` *(Şahi)*, `sco0` *(Mons Meg)*, `hre0`, `fra0`, `cas0`, `ven0`, `gen0`, `hun0`, `pol0`, `rus0`, `egy0`, `tim0` |
| `std_ribault` | 多管管風琴砲 | T3 | `ribault` | 西歐/東歐/伊斯蘭 3 套 | 歐陸各國與鄂圖曼（17 國） |
| `grp_monster_ribault` | 重型多管排砲 | T3 | `monster_ribault` | 西歐/東歐/伊斯蘭 3 套 | `fra0`, `fla0`, `hre0`, `ven0`, `mil0`, `pol0`, `hun0`, `tur0` |
| `std_serpentine` | 輕型長管蛇形砲 | T3 | `serpentine` | 西歐/東歐/伊斯蘭 3 套 | 歐陸、騎士團與地中海伊斯蘭（24 國） |
| `std_mortar` | 攻城臼砲 | T3 | `mortar` | 西歐/東歐/伊斯蘭 3 套 | 歐陸主要王國與鄂圖曼/埃及（19 國） |
| `std_cannon` | 標準加農野戰砲 | T3 | `cannon` | 西歐/東歐/伊斯蘭/草原 4 套 | 歐陸與主要火藥帝國（28 國） |
| `std_culverin` | 長管重砲 (Culverin) | T4 | `culverin` | 西歐/東歐/伊斯蘭 3 套 | 16–17 世紀近代化歐陸與鄂圖曼/埃及（22 國） |
| `grp_basilisk` | 超重型長管巨砲 | T4 | `basilisk` | 西歐/東歐/伊斯蘭 3 套 | `eng0`, `fra0`, `fla0`, `hre0`, `swe0`, `cas0`, `por0`, `ven0`, `gen0`, `pol0`, `rus0`, `tur0` |
| `merc_siege_train` | 僱傭兵砲隊 | T2 | `cannon` | 西歐傭兵砲手 | `slave` / 區域傭兵池 |

---

## 二、砲手文化化與「棄砲轉步兵」規格
- **依國家／文化配置專屬砲手**：不沿用原版單一通用砲手外觀，每個文化／勢力可掛載各自的 `.mesh` 砲手（或低階守備兵外觀）。
- **捨棄火砲後可充當步兵（副武器作戰）**：
  - 在 EDU 中為砲手配置完整的近戰副武器（`stat_pri` 劍／戰斧／短矛）與基礎護甲／盾牌防禦屬性，確保點擊「棄置攻城器械（Drop Engines）」或火砲被毀後，砲手小隊仍具備實戰步兵戰力，而不是毫無防禦的靶子。

---

## 三、科技推進與建築掛載建議（誰蓋得快誰先拿到）
- **T1（`1080` 起）**：基礎攻城營即可建造 `std_ballista`、`std_catapult`。
- **T2（高階城堡／早期火藥）**：誰先蓋出 T2 攻城工坊即可招 `std_trebuchet`、`std_bombard`（草原與東歐可點出 `grp_rocket_launcher`）。
- **T3（文藝復興砲兵鑄造廠）**：解鎖 `std_cannon`、`std_mortar`、`std_serpentine`、`std_ribault` 及專屬 `grp_grand_bombard`。
- **T4（17 世紀近代軍工／三十年戰爭標準）**：解鎖長射程高穿甲的 `std_culverin` 與 `grp_basilisk`。
