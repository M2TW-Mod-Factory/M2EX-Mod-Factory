# `kiwi_mod` 長期目標與進階系統藍圖（`v1.1+`）

> 本文件記錄 **`v1.0` 上線後，預計逐版實測導入的進階機制與長期願景**。
> `v1.0` 純傳統 Mod 縫合規格請見獨立文件：[KIWI_MOD_V1_0_SPEC.md](file:///home/kiwi/M2TW_Dev/M2EX-Mod-Factory/docs/planning/KIWI_MOD_V1_0_SPEC.md)。

---

## 零、版本分期路線圖（`v1.1+` 演進規劃）

| 版本 | 定位 | 納入範圍 |
| :--- | :--- | :--- |
| **`v1.0`（獨立文件）** | **純傳統 Mod 縫合基線** | 見 [KIWI_MOD_V1_0_SPEC.md](file:///home/kiwi/M2TW_Dev/M2EX-Mod-Factory/docs/planning/KIWI_MOD_V1_0_SPEC.md)（`world_a` 981 省、`1086–9999`、勢力／兵種／建築縫合、上下馬、對齊時間軸之純時事事件） |
| **`v1.1`** | **改宗轉生＋後勤實驗** | 導入國家更換／轉生（`reincarnation`）＋ `m2ex_logistics.nut`（`EQUIP_GATED_UNITS` 卡裝備招募）＋ `m2ex_rearm_ui.nut`（Re-arm 換裝）＋ `m2ex_ai_refit.nut` |
| **`v1.2`** | **永久化要塞實驗** | 導入 `m2ex_fort_upgrade.nut`（`m_permanent_fort`＋`fortFortificationLevel`＋要塞徵召/整編 UI） |
| **`v1.3`** | **帝國與附庸外交實驗** | 導入 `m2ex_hre_empire.nut`（神羅 11～12 國分封聯防＋選舉＋4 種內部兼併）＋ 蒙古三擇一與背景附庸控制力復國 |
| **`v1.4`** | **AOR 民族融合＋全量事件** | 導入 `world_a` 18 區 `hidden_resources`＋`aor_ethnicity` 動態融合標準化＋從 15 支歷史 Mod 挑選之大量腳本／二擇一事件包 |

---

## 一、專案基底與時間軸

| 項目 | 規格 | 現況／備註 |
| :--- | :--- | :--- |
| **目標 Mod 名稱** | `kiwi_mod-ver_1_0`（原 `DLV-ver.kiwi`） | 基於 M2EX 引擎架構 |
| **基底地圖** | `ROCSS_M2EX_1_00` 地圖 | 已完整入庫 `rocss_m2ex@1.00` |
| **時間軸** | `1086 – 9999` | 需設定 `descr_strat.txt` 起訖年份與回合比例 |
| **宗教體系** | 天主教 (`catholic`)、東正教 (`orthodox`)、回教-遜尼 (`sunni`)、回教-什葉 (`shia`)、新教 (`protestant`)（含 `pagan` / `heretic`） | 需於 `descr_beliefs.txt` 補齊 5 大宗教＋異端／多神與教改轉換 |
| **開發策略** | **v1.0 最小縫合先跑通，v1.1 起逐項實測併入** | 已驗證基線：國家更換（`reincarnation`）、上下馬（`refit_dismount`）、換裝 UI（`::UI.window`） |

---

## 二、勢力規劃與改宗／合併／分裂路線表（開局 39 國）

> [!NOTE]
> 白板中目標與原 ID 相同但需切換國名／旗幟／宗教者（如 `egypt`、`ilkhanate`、`france`、`teutons`→`prussia` 等），實作時統一配置獨立目標 `faction` tag 走 Tag-Switch，以確保國名、旗幟與稱號同步切換。

| # | 開局 `faction` | 開局顯示名稱 | 中文參考 | 初始宗教 | 目標新生 Tag / 合併關係 | 轉型／合併後顯示名稱 | 目標宗教 | 觸發條件摘要 |
| ---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `england` | Normand Royaume de Angleterre | 英格蘭王國 | `catholic` | `britain` (2→1) | Kingdom of Great Britain (大不列顛王國) | `protestant` | 路徑 A：1534 後改宗新教且與蘇格蘭同盟／附庸＋控英蘇核心城。路徑 B：蘇格蘭已滅亡且完全控制不列顛核心城。 |
| 2 | `scotland` | Rìoghachd na h-Alba | 蘇格蘭王國 | `catholic` | `britain` (2→1) | Kingdom of Great Britain (大不列顛王國) | `protestant` | 同上（由主導方或玩家接管為 `britain`，雙國同步退場）。 |
| 3 | `france` | Royaume de France | 法蘭西王國 | `catholic` | `france` (或波旁線 Tag) | Royaume de France (波旁集權線) | `catholic` | 16 世紀後半葉結束宗教內戰，且控制巴黎、里昂、波爾多等核心城。 |
| 4 | `hre` | Heiliges Römisches Reich | 神聖羅馬帝國 | `catholic` | `hre` ＋ `protestant_league` (1→2) | Erzherzogtum Österreich (奧地利哈布斯堡) | `catholic` | 1531 宗教改革後，北德新教比例過半或與教宗交惡，自動裂變出北德新教同盟。 |
| 5 | `protestant_league` | *(1531 分裂新生)* | 德意志新教同盟 | — | `protestant_league` | Schmalkaldischer Bund | `protestant` | 由 `hre` 北德省份（薩克森、布蘭登堡等）在宗教改革後獨立接管新生。 |
| 6 | `spain` | El Reino de Castilla y Leon | 卡斯提爾王國 | `catholic` | `spain_empire` (2→1) | Monarquía Hispánica (西班牙帝國) | `catholic` | 路徑 A：1492 後伊比利無穆斯林政權且與亞拉岡同盟／附庸。路徑 B：亞拉岡已滅亡且全控伊比利核心城。 |
| 7 | `aragon` | Corona d'Aragó | 亞拉岡王國 | `catholic` | `spain_empire` (2→1) | Monarquía Hispánica (西班牙帝國) | `catholic` | 同上（兩國和平合併或武力統一後，雙國同步交接給 `spain_empire`）。 |
| 8 | `portugal` | El Reino de Gallaecia y Portucal | 葡萄牙王國 | `catholic` | `portugal` | Império Português | `catholic` | 15 世紀末控制里斯本、波多及直布羅陀海峽周邊貿易港。 |
| 9 | `venice` | Serenìsima Repùblica Vèneta | 威尼斯共和國 | `catholic` | `venice` (或架空 `Regnum Italiae`) | Serenìsima Repùblica Vèneta | `catholic` | 維持海洋共和國；若任一義大利派系佔齊羅馬、米蘭、威尼斯、那不勒斯可架空建國。 |
| 10 | `milan` | Lega Lombarda | 倫巴底同盟（米蘭） | `catholic` | `milan` | Ducato di Milano | `catholic` | 14 世紀末維斯孔蒂家族集權，控制倫巴底平原核心城鎮。 |
| 11 | `genoa` | Repubblica di Genova | 熱那亞共和國 | `catholic` | `genoa` | Repubblica di Genova | `catholic` | 掌控熱那亞與克里米亞（卡法）黑海貿易據點。 |
| 12 | `sicily` | Royaume de Sicile | 西西里王國 | `catholic` | `sicily` | Regno di Napoli | `catholic` | 15 世紀後控制那不勒斯與巴勒莫，解鎖南義文藝復興雇傭軍。 |
| 13 | `papal_states` | Patrimonium Sancti Petri | 教宗國 | `catholic` | `papal_states` | Patrimonium Sancti Petri | `catholic` | 1545 特倫托大公會議事件觸發，解鎖耶穌會建築與瑞士火槍近衛。 |
| 14 | `denmark` | Ríki Danmaurk | 丹麥王國 | `catholic` | `denmark_norway` (2→1) | Danmark-Norge (丹麥-挪威) | `protestant` | 路徑 A：1536 後改宗新教且與挪威同盟／附庸。路徑 B：挪威已滅亡且全控丹麥海峽與挪威核心城。 |
| 15 | `norway` | Ríki Norvegh | 挪威王國 | `catholic` | `denmark_norway` (2→1) | Danmark-Norge (丹麥-挪威) | `protestant` | 同上（兩國同步交接給 `denmark_norway`）。 |
| 16 | `sweden` | Konungariket Sverige | 瑞典王國 | `catholic` | `sweden` | Stormaktstiden Sverige | `protestant` | 1523 脫離丹麥影響並改宗新教，且控制斯德哥爾摩與芬蘭核心城。 |
| 17 | `flanders` | Graafschap Vlaanderen | 法蘭德斯伯國 | `catholic` | `flanders` | Republiek der Zeven Nederlanden | `protestant` | 1568 宗教改革後低地新教比例過半，起義轉型為荷蘭七省共和國。 |
| 18 | `ireland` | Tuaithe of Éire | 愛爾蘭 | `catholic` | `ireland` | Ríocht Éireann | `catholic` | 統一愛爾蘭四省且在英格蘭改宗新教後仍堅守天主教。 |
| 19 | `poland` | Królestwo Polskie | 波蘭王國 | `catholic` | `commonwealth` (2→1) | Rzeczpospolita Obojga Narodów (波立聯邦) | `catholic` | 路徑 A：1569 後立陶宛已改宗天主教且兩國同盟／附庸。路徑 B：立陶宛已滅亡且全控華沙、克拉科夫與維爾紐斯。 |
| 20 | `lit` | Lietuvos Didžioji Kunigaikštystė | 立陶宛大公國 | `pagan` | `commonwealth` (2→1) | Rzeczpospolita Obojga Narodów (波立聯邦) | `catholic` | 1386 透過克雷沃事件由 `pagan` 轉 `catholic`，1569 再與波蘭合併。 |
| 21 | `hungary` | Magyar Királyság | 匈牙利王國 | `catholic` | `hungary` | Magyar Királyság (黑軍改革) | `catholic` | 15 世紀後半葉控制布達與佩斯，解鎖匈牙利黑軍早期火器部隊。 |
| 22 | `teutons` | Deutscher Ritterorden | 條頓騎士團 | `catholic` | `prussia` (1→1) | Herzogtum Preußen (普魯士公國) | `protestant` | 4 選 3 觸發：宗教改革爆發、控柯尼斯堡與馬林堡、周邊異教肅清、與波蘭和平或教宗好感低。 |
| 23 | `hospitallers` | Ordo Hospitalis | 醫院騎士團 | `catholic` | `hospitallers` | Principatus Melitae (或 Rhodi) | `catholic` | 聖地失守後轉進羅得島或馬爾他島，1530 後還俗轉型為海島主權親王國。 |
| 24 | `templars` | Ordo Templi | 聖殿騎士團 | `catholic` | `templars` | Principatus Antiochenus (或 Comitatus Provinciae) | `protestant` | 熬過 1307 法王清算事件並控制安條克或普羅旺斯，16 世紀還俗脫離教宗。 |
| 25 | `elo` | Regnum Hierosolimitanum | 耶路撒冷王國 | `catholic` | `elo` | Regnum Hierosolimitanum | `catholic` | 15 世紀後仍控制耶路撒冷與阿卡，解鎖黎凡特本土火槍軍團。 |
| 26 | `byzantium` | Basileia tōn Rōmaiōn | 拜占庭帝國 | `orthodox` | `byzantium` | Basileia tōn Rōmaiōn (中興線) | `orthodox` | 熬過 1453 大劫並控制君士坦丁堡與希臘核心區，解鎖改良希臘火砲。 |
| 27 | `bulgaria` | Tsarstvo Balgariya | 保加利亞沙皇國 | `orthodox` | `bulgaria` | Tsarstvo Balgariya | `orthodox` | 15 世紀後仍保有大特爾諾沃等核心省，解鎖巴爾幹山地火槍防禦軍。 |
| 28 | `russia` | Novgorodskoe Knyazhestvo | 諾夫哥羅德共和國 | `orthodox` | `russia` | Novgorodskaya Respublika | `orthodox` | 保持獨立未遭莫斯科吞併，且控制波羅的海貿易港口。 |
| 29 | `kiev` | Kievskoe Knyazhestvo | 基輔羅斯公國 | `orthodox` | `kiev` | Tsartsvo Russkoye (俄羅斯沙皇國) | `orthodox` | 1453 君士坦丁堡陷落後，控制莫斯科與基輔／弗拉基米爾，繼承第三羅馬。 |
| 30 | `georgia` | Sakartvelos Samepho | 喬治亞王國 | `orthodox` | `georgia` | Sakartvelos Samepho | `orthodox` | 控制提比里斯與高加索核心關隘，解鎖山地堡壘火器守備隊。 |
| 31 | `armenia` | Kilikioh Haikakan Takavorootiunuh | 奇里乞亞亞美尼亞王國 | `orthodox` | `armenia` | Kilikioh Haikakan Takavorootiunuh | `orthodox` | 15 世紀後仍保有奇里乞亞沿海要塞，解鎖山地弩手與火繩槍傭兵。 |
| 32 | `turks` | Türkiye Selçukluları | 塞爾柱／鄂圖曼帝國 | `sunni` | `turks` | Devlet-i Aliyye-i Osmâniyye (崇高鄂圖曼國) | `sunni` | 攻克君士坦丁堡（或小亞細亞全境），升級耶尼切里火槍軍團與巨砲。 |
| 33 | `egypt` | al-Ayyubiyyun | 阿尤布／馬穆魯克王朝 | `sunni` | `egypt` | Dawlat al-Mamālīk (馬穆魯克蘇丹國) | `sunni` | 1250 奴隸兵團政變事件觸發改朝換代，控制開羅與大馬士革。 |
| 34 | `moors` | Addawla Al Muwahhidiya | 穆瓦希德哈里發國 | `sunni` | `moors` | al-Dawla al-Sa'diyya (摩洛哥薩阿德王朝) | `sunni` | 16 世紀控制馬拉喀什與非斯，引進火槍軍團反擊歐洲勢力。 |
| 35 | `hedjaz` | The Desert Tribes | 沙漠部落（漢志） | `sunni` | `hedjaz` | Sharifat Makka (麥加謝里夫國) | `sunni` | 16 世紀後控制麥加與麥地那，解鎖沙漠駱駝火繩槍游擊隊。 |
| 36 | `mongols` | Mongol Uls | 金帳汗國 | `pagan` | `mongols` | Altan Ord (克里米亞／喀山汗國) | `sunni` | 1313 月即別汗事件由 `pagan` 轉 `sunni`；控制薩萊與克里米亞後引進火器。 |
| 37 | `ilkhanate` | Hülegü Ulus | 伊兒汗國 → 薩非波斯 | `pagan` | `ilkhanate` | Dawlat-i Safaviyya (薩非波斯帝國) | `shia` | 兩階段：1295 合贊汗轉 `sunni`；1501 控制大不里士與伊斯法罕轉 `shia`。 |
| 38 | `timurids` | Gūrkāniyān | 帖木兒帝國 | `sunni` | `timurids` | Gūrkāniyān | `sunni` | 14 世紀末空降中亞與波斯東線，解鎖重裝火砲與象砲軍團。 |
| 39 | `slave` | Independent Sovereignties | 獨立勢力（叛軍） | `heretic` | `slave` | Independent Sovereignties | `heretic` | 全局中立城邦、海盜與異端起義軍（不參與國家合併）。 |

---

## 三、五大核心遊戲系統設計

### 1. 改宗改國、現代化與西歐化
- **技術基礎**：`reincarnation`（1→1 Tag-Switch）＋ `m2ex_hoi_choice_ui.nut`（`::UI.modal` 決議彈窗）＋ `expanded.txt` 頭銜覆寫。
- **待補實作**：
  - 擴充 `render_reincarnation_module_nut()` 支援 **2→1 合併**（吸收盟友城池＋軍隊，雙國退場轉交新 Tag）與 **1→2 分裂**（北德省份獨立為 `protestant_league`）。
  - 補齊 5 大宗教 `descr_beliefs.txt` 與歷史改宗事件鏈（1313 月即別汗、1295 合贊汗、1386 克雷沃聯合、1501 薩非王朝、1531 施馬爾卡爾登同盟、1534 至尊法案等）。
  - 現代化／西歐化：達成條件後切換兵種解鎖時代／旗標，開放火槍與近代常備軍。

### 2. 蒙古（遊牧）三擇一 ＋ 背景附庸自治與低控制力復國
- **核心設計（採直轄佔領＋背景控制力計算）**：
  - 當蒙古（或指定征服者）攻陷目標國核心城／滅國時，透過 `::UI.modal` 觸發 **三擇一**：
    1. **納入背景附庸／自治區**：城池由宗主直轄（可直接點城招募當地 AOR 僕從軍／攻城單位），但背景維護該區「自治度與控制力」；每回合自動收取附庸貢金與**軍武配額**（用來武裝蒙古本土沒有的砲兵與重甲單位）。
    2. **自己定居化**：觸發 Tag-Switch 轉型為定居政權，解鎖完整定居建築、火器與砲兵。
    3. **不定居也不附庸（純遊牧掠奪）**：保持純游牧架構（無砲兵等定居建築，僅產原生蒙古騎兵），以掠奪戰利品維持高機動軍團。
- **低控制力反叛復國**：背景持續監控宗主控制力與戰損；當控制力跌破門檻時，自動將原自治區省份切割交還給原國家 Tag（或新生起義軍）獨立復國。

### 3. AOR 地區徵兵 → 民族融合標準化軍隊
- **前期（AOR 地方軍制）**：透過 `export_descr_buildings.txt` 的 `hidden_resources` 限制各省份只能招募當地特色兵種（如羅斯輔兵、波斯弓騎、義大利雇傭弩手）。
- **後期（民族融合標準化）**：隨時代推進、西歐化／集權改革或建築等級達標，逐步解鎖國家標準化常備軍，並透過現有 `rearm_chains` / `m2ex_rearm_ui.nut`（`::UI.window`）將舊 AOR 部隊整編為標準化編制。

### 4. 永久化要塞（搭配 M2EX 內建升級機制）
- **引擎基礎**：直接使用 M2EX C++ 既有介面（[fort.h](file:///home/kiwi/M2TW_Dev/m2tw/src/game/fort.h#L85-L120)）：
  - `m_permanent_fort`（`permanent_fort_get()` / `create_fort(..., permanent_fort)`）：部隊全數撤離後**不消失**。
  - `fortStruct.creatorFactionID`、`creatorCultureID`、`fortFortificationLevel`（`fortification_level_set()`）：直接升級要塞城防等級與換膚。
- **待補實作**：Squirrel 升級介面（`::UI.window`）與要塞駐軍／徵兵連動規則。

### 5. 補給與 Refit（兼顧「卡裝備招募」）
- **引擎基礎**：工廠已有 `m2ex_logistics.nut`（`UNIT_MAX_ARMOUR`、`attemptEquipmentUpgrade()`）、`m2ex_rearm_ui.nut` 與 `m2ex_ai_refit.nut`。
- **待補實作**：
  - 若完整即時 Refit 暫時來不及收斂平衡，先強制啟用**「卡裝備招募」**規則（無對應鐵匠／工坊／武器庫存或附庸軍武配額時，鎖定高階重甲／火器兵種的招募或盔甲升級）。

---

## 四、美術與資料補齊清單（待逐項填入）

- [ ] **新增／轉生國家美術**：先以 `template` 佔位確保可跑，再依 [NEW_FACTION_ART_AND_UNIT_BUILDING_GUIDE.md](file:///home/kiwi/M2TW_Dev/M2EX-Mod-Factory/docs/specs/NEW_FACTION_ART_AND_UNIT_BUILDING_GUIDE.md) 逐步替換歷史旗幟、`FE_*` 徽章與兵牌。
- [ ] **歷史事件抽取**：從已入庫的 `dlv_ext@6.2`、`rocss_m2ex@1.00`、`bellum_crucis@7.0` 挑選歷史事件並改寫為 M2EX 事件驅動格式。
- [ ] **AOR 與標準化兵種對照表**：待補各區 `hidden_resource` 與兵種池清單。
- [ ] **實機測試驗收序**：
  1. `ROCSS_M2EX` 地圖 + 39 國開局過回合壓測
  2. 5 宗教 + 改宗換國實測
  3. 2→1 合併 & 1→2 分裂實測
  4. 永久要塞（`m_permanent_fort` + `fortFortificationLevel`）與戰場載入實測
  5. 蒙古三擇一 + 附庸軍武配額 + 低控制力復國實測
  6. 補給 + 卡裝備招募 + AI Refit 多回合演進實測

---

## 五、神聖羅馬帝國（`world_a` 80 省）分封與內部兼併設計（`m2ex_hre_empire.nut`）

結合 `fall_of_constantinople@2.0.13`（皇帝選舉＋帝國軍役）與 `1648_thirty_years_of_war@2.0`（對外集體聯防）機制，於 `custom/world_a` 上將原 `hre` 80 省拆為 **11～12 個核心諸侯**（每國 4～12 省）：

| # | 諸侯 `faction` | 省數 | 涵蓋省份 (`world_a`) |
| ---: | :--- | ---: | :--- |
| 1 | `hre`（奧地利／皇帝核心） | 10 | `Austria`, `Vienna_Gaul`, `Lower_Austria`, `Linz`, `Innsbruck`, `Salzburg`, `Klagenfurt`, `Carniola`, `Ptuj`, `Trent` |
| 2 | `bohemia`（波希米亞） | 12 | `Bohemia`, `Moravia`, `Ceske_Budejovice`, `Pisek`, `Jihlava`, `Saaz`, `Opava`, `Opole`, `Wroclaw`, `Legnica`, `Glogow`, `Glatz` |
| 3 | `bavaria`（巴伐利亞） | 6 | `Upper_Bavaria`, `Lower_Bavaria`, `Passau`, `Nuremberg`, `Wurzburg`, `Bamberg` |
| 4 | `swabia`（士瓦本／符騰堡） | 4 | `Swabia`, `Rothenburg`, `Kempten`, `Freiburg` |
| 5 | `saxony`（薩克森） | 6 | `Meissen`, `Osterland`, `Thuringia`, `Magdeburg`, `Halle`, `Lusatia` |
| 6 | `brandenburg`（布蘭登堡） | 8 | `Brandenburg`, `Neumark`, `Uckermark`, `Walcz`, `Stettin`, `Stralsund`, `Pomerelia`, `Schwerin` |
| 7 | `hanover`（漢諾威／漢薩） | 8 | `Lubeck`, `Hamburg`, `Kiel`, `Hanover`, `Brunswick`, `Luneburg`, `Bremen`, `Oldenburg` |
| 8 | `palatinate`（萊茵選侯／黑森） | 10 | `Cologne`, `Trier`, `Koblenz`, `Frankfurt`, `Worms`, `Kassel`, `Westphalia`, `Paderborn`, `Lingen`, `East_Frisia` *(後 4 省可視需求獨立為第 12 國威斯特法倫)* |
| 9 | `flanders`（低地／法蘭德斯） | 5 | `Holland`, `Utrecht`, `Guelders`, `Hainaut`, `Liege` |
| 10 | `lorraine`（洛林／勃艮第） | 6 | `Alsace`, `Metz`, `Barrois`, `Franche_Comte`, `Dauphine`, `Turin` |
| 11 | `switzerland`（瑞士） | 5 | `Bern`, `Zurich`, `Geneva`, `Chur`, `Sion` |

### 運作與內部兼併規則
1. **對外集體聯防（`Reichskrieg`）**：外敵對任一帝國諸侯宣戰時，現任皇帝＋忠誠諸侯自動進入共同防禦；內戰不觸發對外聯防。
2. **皇帝選舉與帝國軍役**：維護 `hre_emperor_faction` 與 `Holy_Roman_Emperor` 特質；諸侯每回合上供帝國軍役配額，皇帝遇外敵時可透過 `::UI.modal` 召集「帝國軍（Reichsarmee）」。
3. **四種內部兼併管道**：
   - **武力兼併＋非法領土懲罰**：累積 `unlawful_territory`、降皇帝與諸侯好感；皇帝可透過 `::UI.modal` 要求歸還，拒還則發布**帝國禁令（Reichsacht）**視同公敵討伐。
   - **絕嗣聯姻繼承**：諸侯無合法繼承人時，由高好感／聯姻盟友付費和平繼承（免懲罰）。
   - **奉旨討伐兼併**：對被處以帝國禁令或叛教的新教同盟諸侯，佔領其城池合法且不計非法領土。
   - **後期集權整合（多對一合併）**：皇帝或北德霸主後期達成條件後，可合併吸收忠誠附庸／小諸侯。
4. **1531 宗教改革裂變**：北德新教諸侯（`saxony` 等）組成 `protestant_league` 脫離皇帝聯防，形成 1648 式雙聯盟內戰。

---

## 六、`world_a`（981 省）全球勢力平衡與跨 Mod 勢力引入藍圖

針對 `rocss_m2ex@1.00` `custom/world_a` 原始 30 國（`slave` 232、`kwarezm` 121、`mongols` 80、`hre` 80、`egypt` 64、`turks` 46、`france` 36、`england` 34 等）進行拆分平衡，可由已入庫 Mod 引入資產擴充至 **55～65 國**：

| 區域 | 平衡與跨 Mod 勢力引入規劃 | 資產參考來源（已入庫） |
| :--- | :--- | :--- |
| **西歐（防法國過強）** | `france`（36 省）劃出 `Flanders` 給 `flanders`、部分邊境省還原 `england`（諾曼／安茹／阿基坦）或設 `burgundy` 牽制，降至 **15～20 省**；`england`（34 省）切出 **`ireland`（愛爾蘭）**。 | `dlv_ext@6.2`、`rocss_m2ex@1.00` |
| **北歐** | 從 `norway`（16 省）切出 **`sweden`（瑞典王國）**。 | `1648_thirty_years_of_war@2.0` |
| **義大利** | `milan`（9 省）拆為 **`milan`（米蘭）**＋**`genoa`（熱那亞）**，並可視需要補入 **`florence`（佛羅倫斯）**。 | `fall_of_constantinople@2.0.13`、`bellum_crucis@7.0` |
| **東歐／巴爾幹** | 自 `hungary`（29 省）、`byzantium`（32 省）與 `slave` 切出 **`serbia`**、**`bosnia`**、**`croatia`**、**`wallachia`**、**`athens` / `achaia`**。 | `fall_of_constantinople@2.0.13`、`tsardoms@3.0.15` |
| **黎凡特／高加索／阿拉伯** | 自 `slave`（232 省）、`egypt`（64 省）、`kwarezm`（121 省）切出 **`armenia`**、**`georgia`**、**`elo`（耶路撒冷）**、**`hospitallers`**、**`templars`**、**`hedjaz`**、阿巴斯／贊吉／魯姆蘇丹國。 | `dlv_ext@6.2`、`broken_crescent_kingdoms@2.4` |
| **北非／草原** | 北非切出 **突尼斯哈夫斯王朝**；1086 開局時原 `mongols`（80 省）西部交給 **欽察／庫曼** 與羅斯諸公，待 13 世紀再觸發蒙古西征事件。 | `bellum_crucis@7.0`、`broken_crescent_kingdoms@2.4` |

---

## 七、`world_a` AOR 軍事文化區切分與動態民族融合（`aor_ethnicity`）

採用 **「`hidden_resources` 靜態區域閘門 ＋ `aor_ethnicity` 動態民族比例」** 雙層機制（對接 [features_bundle.cue](file:///home/kiwi/M2TW_Dev/M2EX-Mod-Factory/schema/engines/m2ex/features_bundle.cue#L34-L40) 與 [squirrel_logistics.py](file:///home/kiwi/M2TW_Dev/M2EX-Mod-Factory/orchestrator/squirrel_logistics.py#L28-L56) `INIT_SETTLEMENT_ETHNICITY`）：

### 1. 雙層運作架構
1. **第一層（靜態 AOR 區域閘門：`hidden_resources`）**：`world_a` 共 **532** 個區域（`descr_regions.txt`），不逐省設標籤，而是劃分為 **18 個 AOR 軍事文化區**，讓玩家點開任何城鎮面板時能直接看到當地 AOR 兵種。
2. **第二層（動態民族融合：`aor_ethnicity` / `settlement_ethnicity`）**：
   - 每座城鎮記錄動態民族比例（加總 `1.0`），對應 `faction_ethnicity`、`aor_units` 與 `aor_to_standard_map`。
   - 異族比例高時以徵召當地 AOR 地方軍／僕從軍為主，並受控制力影響；當本國主體民族比例隨同化提升達標（或完成現代化／集權改革）後，透過 `aor_to_standard_map` 與 `m2ex_rearm_ui.nut` 將舊 AOR 部隊整編為國家標準化常備軍。

### 2. `world_a` 18 個 AOR 軍事文化區建議切分表

| # | `hidden_resource` 標籤 | 涵蓋地理範圍 | 代表性 AOR 兵種方向 |
| ---: | :--- | :--- | :--- |
| 1 | `aor_britain` | 英格蘭、蘇格蘭、愛爾蘭 | 撒克遜／盎格魯步兵、威爾斯長弓手、高地戰士、愛爾蘭標槍兵 |
| 2 | `aor_france` | 法蘭西、勃艮第、布列塔尼 | 法蘭西重裝騎士、法蘭克弩手、布列塔尼騎兵 |
| 3 | `aor_lowlands` | 法蘭德斯、荷蘭、列日 | 佛蘭芒長矛民兵、低地城市弩手／早期火槍 |
| 4 | `aor_iberia` | 卡斯提爾、亞拉岡、葡萄牙、格拉納達 | 伊比利標槍騎兵（Jinetes）、阿爾莫加瓦爾輕步兵、葡西火繩槍 |
| 5 | `aor_italy` | 米蘭、熱那亞、威尼斯、教宗、南義西西里 | 熱那亞巨盾弩手、義大利城市長矛兵、南義諾曼騎士／雇傭兵（Condottieri） |
| 6 | `aor_north_germany` | 薩克森、布蘭登堡、漢諾威、條頓普魯士 | 北德漢薩市民矛兵、普魯士／波美拉尼亞騎兵、早期火繩槍手 |
| 7 | `aor_south_germany` | 奧地利、巴伐利亞、士瓦本、萊茵、瑞士 | 瑞士長戟兵（Swiss Pikemen）、德意志雙手劍士／蘭茨克內希特（Landsknecht） |
| 8 | `aor_bohemia` | 波希米亞、摩拉維亞、西里西亞 | 波希米亞弩手、胡斯派戰車與早期火器手 |
| 9 | `aor_scandinavia` | 丹麥、挪威、瑞典 | 北歐維京／斧兵後裔、瑞典火槍長矛混編兵 |
| 10 | `aor_poland_baltics` | 波蘭、立陶宛、波羅的海 | 立陶宛森林輕騎與標槍手、波蘭翼騎兵前身與貴族騎兵 |
| 11 | `aor_balkans_hungary` | 匈牙利、塞爾維亞、保加利亞、克羅埃西亞、瓦拉幾亞 | 匈牙利輕騎兵（Hussars）、巴爾幹山地弩手、黑軍火器步兵 |
| 12 | `aor_greece_byzantium` | 希臘、色雷斯、愛琴海群島 | 拜占庭軍區步兵、瓦蘭吉衛隊、特拉比松弓箭手 |
| 13 | `aor_rus` | 基輔、諾夫哥羅德、莫斯科 | 羅斯親兵（Druzhina）、城市民兵斧兵、斯特列爾齊射擊軍前身 |
| 14 | `aor_anatolia` | 小亞細亞全境 | 土庫曼遊騎兵、安納托利亞加齊步兵、早期耶尼切里 |
| 15 | `aor_caucasus` | 喬治亞、奇里乞亞亞美尼亞 | 喬治亞重甲騎士、亞美尼亞山地弩手與重裝矛兵 |
| 16 | `aor_levant_arabia` | 敘利亞、巴勒斯坦、漢志、兩河 | 黎凡特十字軍輔兵、貝都因駱駝騎兵、達伊拉姆標槍兵 |
| 17 | `aor_egypt_maghreb` | 埃及、突尼斯、摩洛哥 | 馬穆魯克騎射手、努比亞長弓手、柏柏爾山地騎兵 |
| 18 | `aor_iran_steppe` | 波斯、花剌子模、伏爾加／欽察草原 | 欽察弓騎兵、呼羅珊具裝重騎（Cataphracts）、薩非火繩槍手 |


