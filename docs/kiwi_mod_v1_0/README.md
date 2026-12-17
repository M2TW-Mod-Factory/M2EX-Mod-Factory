# `kiwi_mod_v1_0` 專案文件總覽

## 1. 專案目標與定位
- **版本定位 (`v1.0`)**：以 `rocss_m2ex@1.00` 為基底，套用 `custom/world_a`（981 省）大地圖與 **38 個固定四碼勢力**（37 個可玩勢力 `eng0`–`tim0` + `slave`），先完成純傳統 Mod 縫合、時間軸對齊（`1086 summer`–`9999 winter`，701 條純時事新聞）與 M2EX x64 穩定開局。
- **長期規劃 (`v1.1+`)**：附庸/定居化、神羅拆分與兼併、AOR 民族徵召、軍備補給與改宗國家轉生等進階系統集中於 [`DLV_KIWI_MASTER_PLAN.md`](../planning/DLV_KIWI_MASTER_PLAN.md)。

## 2. 文件索引
- [`KIWI_MOD_V1_0_SPEC.md`](KIWI_MOD_V1_0_SPEC.md)：`v1.0` 範圍鎖定與架構規格。
- [`NAMING_AND_TAXONOMY.md`](NAMING_AND_TAXONOMY.md)：固定四碼勢力代碼規範，兵種 4 大分類（傭兵／地區民族／通用標準／國家專屬）與建築 3 大分類（基礎／宗教／國家專屬）。
- [`FACTIONS_MAPPING.md`](FACTIONS_MAPPING.md)：38 勢力代碼對照表、來源 Mod 與美術資產映射。
- [`BUILDING_TREES.md`](BUILDING_TREES.md) 與 [`UNIT_TREES.md`](UNIT_TREES.md)：建築與兵種分類總覽。
- [`UNIT_MATRIX_AND_TECH_BIAS.md`](UNIT_MATRIX_AND_TECH_BIAS.md)：**去 AOR 四層軍制、7 大文化 4×8 兵種矩陣與 38 勢力開局科技偏置／騎士團總表**。
- [`TECH_GOODS_AND_REARM_SPEC.md`](TECH_GOODS_AND_REARM_SPEC.md)：**5 類物資、8 科技線每回合累積、大學發明／戰術與 M2EX `ImGui` Re-arm 技術規格**。
- [`FACTION_UNIQUE_MECHANICS.md`](FACTION_UNIQUE_MECHANICS.md)：**37 勢力專屬軍事機制與「騎士團爭權」設計總表**。
- [`ETHNICITIES.md`](ETHNICITIES.md)：**全圖 30 大軍事民族（`eth_*`）與時代演進總表**。
- [`MERCENARIES_FRAMEWORK.md`](MERCENARIES_FRAMEWORK.md)：**12 個區域傭兵池設計框架**。
- [`NAVAL_FRAMEWORK.md`](NAVAL_FRAMEWORK.md)、[`SIEGE_FRAMEWORK.md`](SIEGE_FRAMEWORK.md) 與 [`SHIPS_AND_SIEGE_CATALOG.md`](SHIPS_AND_SIEGE_CATALOG.md)：**海軍（31 船艦母體）與攻城器械框架總表**。
- [`KING_HERO_MESHES.md`](KING_HERO_MESHES.md)：**單一國王／皇帝／英雄／將軍人物 `.mesh` 盤點（`factory.db` 實測）**。
- [`military_systems/README.md`](military_systems/README.md)：**38 勢力歷史軍事特色與軍隊基礎文檔（`1080–1680`）**。
- `factions/*.md`：各勢力獨立說明文件（38 份）。

## 3. 實機測試與關鍵經驗（M2EX x64）
1. **`data/descr_ex.txt` 必須設定 `max_factions 38`**：M2EX 支援超過 31 個勢力，但預設 `g_max_factions = 31`；若未調高，第 32 國之後會被忽略並導致 EDU 讀取失敗。
2. **清除 `data/text/*.strings.bin`**：舊版 Mod 殘留的 `.strings.bin` 會優先於 `.txt` 被引擎讀取；`Launch_M2EX.bat` 現已內建啟動時自動清除 `*.strings.bin` 與 `map.rwm`。
3. **`descr_regions.txt` 只改第 4 行勢力歸屬**：不可全文替換聚落名稱（例如 `Venice`、`Milan`、`Genoa`、`Jerusalem`）。
4. **`descr_win_conditions.txt` 語法**：`hold_regions <省份名>` 後接 `take_regions <省數>`，不可顛倒。
5. **開局繼承人 (`heir`)**：`world_a` 原始 `descr_strat.txt` 各國僅有單一領袖，需為各國補上 `heir`，避免開局數回合內因領袖過世直接滅國。
6. **自動健檢**：可使用 `m2tw_linter.rocss_audit.audit_mod_with_rocss()` 或 [`rocss_audit_rules.cue`](../../schema/engines/m2ex/rocss_audit_rules.cue) 在打包前執行自動化檢查。
