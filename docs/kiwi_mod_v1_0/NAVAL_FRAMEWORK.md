# 海軍船艦架構與 38 勢力配置總表（`kiwi_mod` Naval Framework）

> 本文件鎖定 **`1080–1680`（`turns_per_year 4` 四季制）** 時間軸，將先前盤點的 42 種歷史船艦去重整併（合併底線/空白異名、剔除 `bismark` 與奇幻項），並補上 **4 種歷史關鍵缺口船型**（`Knarr`、`Galleon`、`Fusta`、`Xebec`），最終定案為 **31 種船艦母體（`T1–T4`）**，完整對應 `kiwi_mod` 全部 **38 個固定四碼勢力**。
> 結構化藍圖檔：[`naval_roster_blueprint.json`](naval_roster_blueprint.json)

---

## 一、船艦母體清單（31 種，依分類與時代排序）

### 1. 通用標準艦隊（`std_` — 文化圈共有常備艦）
| 母體 ID | 中文名稱 | 時代 | DB 來源鍵值 | 授權勢力（四碼） | 國家在地化別名範例 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `std_cog` | 柯克帆船 (Cog) | T1 | `cog` | 西歐、北歐、伊比利、波羅的海、義大利、十字軍、匈牙利（24 國） | `hre0`→Kogge, `fla0`→Kog, `cas0`→Coca |
| `std_holk` | 霍爾克大帆船 (Holk) | T2 | `holk` | `eng0`, `sco0`, `fra0`, `fla0`, `hre0`, `den0`, `nor0`, `swe0`, `pol0`, `teu0`, `cas0`, `por0` | `hre0`→Kraweel / Holk |
| `std_gun_holk` | 武裝火砲霍爾克 | T3 | `gun holk` | `eng0`, `sco0`, `fra0`, `fla0`, `hre0`, `den0`, `swe0`, `pol0`, `teu0` | — |
| `std_caravel` | 卡拉維爾快帆船 | T2 | `caravel` | `por0`, `cas0`, `ara0`, `eng0`, `fra0`, `fla0`, `ven0`, `gen0`, `sic0`, `pap0`, `hos0` | `por0`→Caravela, `cas0`→Carabela |
| `std_carrack` | 克拉克帆船 | T3 | `carrack` | 西歐、伊比利、義大利、十字軍（15 國） | `por0`→Nau, `ven0`→Nave Tonda |
| `std_galleon` | **蓋倫戰艦 (Galleon)** *(補缺)* | T4 | *(新增)* | `eng0`, `sco0`, `fra0`, `fla0`, `cas0`, `ara0`, `por0`, `hre0`, `den0`, `swe0`, `ven0`, `gen0`, `pol0` | `cas0`→Galeón, `por0`→Galeão |
| `std_galley` | 地中海漿帆戰艦 | T1 | `galley`, `italic galley` | 義大利、伊比利、法國、拜占庭、十字軍、伊斯蘭地中海、匈/高加索（20 國） | `ven0`→Galea Sottile, `tur0`→Kadırga |
| `std_galiot` | 輕型快槳船 (Galiot) | T1 | `galiot`, `Galiot` | `ven0`, `gen0`, `sic0`, `ara0`, `byz0`, `hos0`, `tur0`, `egy0`, `moo0` | `tur0`→Kalita, `ven0`→Galeotta |
| `std_war_galley` | 重裝漿帆戰艦 | T2 | `war galley`, `galea bastarda` | `ven0`, `gen0`, `sic0`, `pap0`, `ara0`, `cas0`, `fra0`, `byz0`, `elo0`, `hos0`, `tem0`, `tur0`, `egy0`, `moo0` | `ven0`→Galea Bastarda, `tur0`→Baştarda |
| `std_dhow` | 阿拉伯單桅三角帆船 | T1 | `dhow` | `tur0`, `egy0`, `moo0`, `hed0`, `ilk0`, `tim0`, `mon0` | — |
| `std_baghlah` | 大型阿拉伯帆船 | T2 | `baghlah` | `tur0`, `egy0`, `moo0`, `hed0`, `ilk0`, `tim0` | — |
| `std_fire_ship` | 縱火船 | T3 | `fire ship` | `eng0`, `fra0`, `fla0`, `cas0`, `ara0`, `por0`, `ven0`, `gen0`, `sic0`, `byz0`, `tur0`, `egy0`, `hos0` | `byz0`→Greek Fire Ship |

### 2. 群體與區域專屬艦（`grp_` / `aor_`）
| 母體 ID | 中文名稱 | 時代 | DB 來源鍵值 | 授權勢力（四碼） | 備註 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `std_longboat` | 北方長船 | T1 | `longboat` | `den0`, `nor0`, `swe0`, `sco0`, `ire0`, `eng0`, `rus0`, `kie0` | `rus0`→Ushkuy, `kie0`→Monoxyla |
| `grp_knarr` | **卡爾遠洋運輸船** *(補缺)* | T1 | *(新增)* | `den0`, `nor0`, `swe0`, `sco0`, `ire0` | 北大西洋／冰島／格陵蘭線 |
| `grp_dragon_boat` | 維京龍頭戰船 | T2 | `dragon boat` | `den0`, `nor0`, `swe0` | 北歐專屬精銳 |
| `grp_ladya` | 羅斯連桅划槳船 | T1 | `ladya` | `rus0`, `kie0`, `lit0`, `pol0`, `bul0` | 東歐內河與波羅的海／黑海 |
| `aor_chaika` | 哥薩克柴卡快艇 | T2 | `chaika` | `kie0`, `pol0`, `lit0`, `mon0` | 黑海／第聶伯河 AOR |
| `grp_grande_carrack` | 巨型克拉克旗艦 | T3 | `grande carrack` | `por0`, `cas0`, `eng0`, `fra0`, `fla0`, `ven0`, `gen0`, `hos0` | 含醫院騎士團 `Santa Anna` |
| `grp_fleute` | 弗萊特遠洋商戰船 | T4 | `Fleute` | `fla0`, `hre0`, `den0`, `swe0`, `eng0`, `fra0` | 荷蘭／北海近世主力 |
| `grp_pinasse` | 輕型三桅帆船 | T4 | `Pinasse` | `fla0`, `eng0`, `fra0`, `hre0`, `swe0`, `den0` | 近世護航偵察艦 |
| `grp_kaffenkahn` | 內河平底駁船 | T2 | `Kaffenkahn`, `Laedine` | `hre0`, `fla0`, `teu0`, `pol0` | 萊茵／易北／維斯瓦河運輸 |
| `grp_galleass` | 加萊賽重砲戰艦 | T3 | `galleass`, `galea grosa` | `ven0`, `gen0`, `sic0`, `pap0`, `ara0`, `cas0`, `hos0`, `tur0` | 地中海巨型槳帆砲艦 |
| `grp_lanternas` | 提燈旗艦漿帆船 | T3 | `lanternas` | `ven0`, `gen0`, `sic0`, `pap0`, `ara0`, `hos0`, `tur0` | 地中海海軍旗艦 |
| `grp_dromon` | 拜占庭德羅蒙戰艦 | T2 | `dromon` | `byz0`, `bul0`, `geo0`, `arm0`, `sic0`, `ven0` | 希臘火／東地中海系 |
| `grp_ousiakon` | 拜占庭奧西亞康輕船 | T1 | `ousiakon` | `byz0`, `bul0`, `geo0` | 拜占庭早期偵察槳帆 |
| `grp_pamphilon` | 拜占庭帕姆菲倫中船 | T2 | `pamphilon` | `byz0`, `geo0`, `arm0` | 拜占庭護衛艦 |
| `grp_fusta` | **地中海突擊快槳船** *(補缺)* | T2 | *(新增)* | `tur0`, `moo0`, `egy0`, `ara0`, `sic0`, `hos0`, `slave` | 北非／鄂圖曼輕型掠襲船 |
| `grp_xebec` | **謝貝克三角帆快船** *(補缺)* | T4 | *(新增)* | `tur0`, `moo0`, `egy0`, `ara0`, `cas0`, `sic0`, `fra0` | 晚期地中海高速帆船 |

### 3. 傭兵與海盜（`merc_` / `slave`）
| 母體 ID | 中文名稱 | 時代 | DB 來源鍵值 | 用途 |
| :--- | :--- | :---: | :--- | :--- |
| `merc_cog` | 傭兵柯克帆船 | T1 | `merc cog`, `m cog` | 北海／大西洋／波羅的海海上傭兵池 |
| `merc_galley` | 傭兵漿帆戰艦 | T1 | `merc galley`, `m galley` | 地中海／黑海海上傭兵池 |
| `pirate_ship` | 海盜船艦 | T1 | `pirate ship`, `cors cog`, `cors galley` | `slave`（獨立勢力／海盜刷新） |

---

## 二、38 勢力海軍線對照矩陣（文化圈總覽）

| 海軍文化圈 | 包含勢力（四碼） | 早期 (T1) | 中期 (T2) | 晚期 (T3) | 近世 (T4) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **大西洋／北海** | `eng0`, `sco0`, `ire0`, `fra0`, `fla0`, `hre0` | `std_cog`, `std_longboat` | `std_holk`, `std_caravel` | `std_gun_holk`, `std_carrack`, `grp_grande_carrack`, `std_fire_ship` | `std_galleon`, `grp_fleute`, `grp_pinasse` |
| **伊比利** | `cas0`, `ara0`, `por0` | `std_cog`, `std_galley` | `std_caravel`, `std_war_galley` | `std_carrack`, `grp_grande_carrack`, `grp_galleass` | `std_galleon`, `grp_xebec` |
| **義大利城邦** | `ven0`, `mil0`, `gen0`, `sic0`, `pap0` | `std_galley`, `std_galiot`, `std_cog` | `std_war_galley`, `std_caravel`, `grp_dromon` | `grp_galleass`, `grp_lanternas`, `std_carrack`, `std_fire_ship` | `std_galleon` *(威/熱)*, `grp_xebec` *(西西里)* |
| **十字軍騎士團** | `elo0`, `hos0`, `tem0` | `std_galley`, `std_cog` | `std_war_galley`, `std_caravel` | `std_carrack`, `grp_grande_carrack`, `grp_galleass`, `grp_lanternas` | — |
| **拜占庭／黑海** | `byz0`, `bul0`, `geo0`, `arm0` | `grp_ousiakon`, `std_galley`, `grp_ladya` | `grp_dromon`, `grp_pamphilon`, `std_war_galley` | `std_fire_ship` | — |
| **北歐波羅的海** | `den0`, `nor0`, `swe0` | `std_longboat`, `grp_knarr`, `std_cog` | `grp_dragon_boat`, `std_holk` | `std_gun_holk` | `std_galleon`, `grp_fleute`, `grp_pinasse` |
| **東歐／條頓** | `pol0`, `lit0`, `teu0`, `rus0`, `kie0` | `grp_ladya`, `std_longboat`, `std_cog` | `aor_chaika`, `std_holk`, `grp_kaffenkahn` | `std_gun_holk` | `std_galleon` *(波)* |
| **伊斯蘭地中海／紅海** | `tur0`, `egy0`, `moo0`, `hed0` | `std_dhow`, `std_galley`, `std_galiot` | `std_baghlah`, `std_war_galley`, `grp_fusta` | `grp_galleass`, `grp_lanternas`, `std_fire_ship` | `grp_xebec` |
| **草原／波斯灣** | `mon0`, `ilk0`, `tim0` | `std_dhow` | `std_baghlah`, `aor_chaika` *(金帳)* | — | — |
| **內陸中歐** | `hun0` *(若佔達爾馬提亞港)* | `std_cog`, `std_galley` | — | — | — |
| **系統保留** | `slave` | `pirate_ship`, `merc_cog`, `merc_galley` | `grp_fusta` | — | — |
