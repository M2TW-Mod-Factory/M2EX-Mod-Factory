# 06 — 歷史世界觀企劃藍圖與 Mod 素材來源

> **定位**：彙整 Layer 4 私人歷史魔改企劃（宗教、HRE、普魯士、宗教改革與三十年戰爭、地圖與 6GB VRAM 基線）以及外部歷史 Mod 素材來源與消化指令。

---

## 1. 擴充多宗教體系（10–12 宗教）

- 利用 M2EX 解除 6 宗教上限，建議規劃 12 種歷史宗教（如 `catholic`、`lutheran`、`calvinist`、`hussite`、`orthodox`、`sunni`、`shia`、`pagan` 等；可依 Profile 精簡）。
- 教廷與聖戰仍硬綁 `catholic` / `islam`；新教與異端互動統一由 Squirrel 模組接管。
- 每種新宗教須配套：`descr_religions.txt` 條目、神職人員／傳教士、專屬宗教圖示 `.tga`（正方／小圖示）、建築與事件字串。

---

## 2. 寫實神聖羅馬帝國（HRE）與擴充勢力（45–65 勢力）

- 透過 `descr_ex.txt` 設定 `max_factions 64`（或 45–65）與 `client_status_enable true`，將神羅諸侯拆分為真實獨立勢力（如奧地利、布蘭登堡、薩克森、巴伐利亞、萊茵普法爾茨、科隆／美因茨／特里爾選帝侯、漢薩／自由市等），補齊外部關鍵勢力。
- 以 `hre_empire.nut` 實作七大選帝侯選舉、皇帝加冕、帝國禁令（Imperial Ban）、諸侯互不侵犯與外敵自動協防（`FactionDiplomacy`）。

---

## 3. 事件驅動「條頓騎士團 → 普魯士」與「宗教改革 & 三十年戰爭」

- **條頓 → 普魯士轉國（`prussia_event.nut`）**：
  - 動態局勢觸發世俗化為普魯士公國 → 王國（沿用原勢力代碼，動態執行 `Faction.displayName`、`setBannerFrom`、`setColour`、`religionId`、`UnitType.setOwnership` 解鎖普魯士藍精銳），提供 `sq ::debug_prussia()` 除錯指令。
- **宗教改革 & 三十年戰爭（`reformation_core.nut` / `thirty_years_war.nut`）**：
  - 改革中心沿鄰省自然擴散 → 各國 AI 依局勢／開明度抉擇是否改宗 → 累積歐洲宗教緊張度爆發新教聯盟 vs 天主教聯盟大戰 → 動態觸發威斯特伐利亞和約。

---

## 4. 地圖擴展與硬體效能紅線（RTX 2060 6GB VRAM 基線）

- **基底**：沿用 `ROCSS` 449 省地圖為起點；未來擴圖控在 **550–650 省**。
- **效能紅線**：雖然 M2EX 進戰鬥才載入該場參戰模型，大型會戰仍須控管獨特 `2048px` 貼圖數量（一般兵種以 `1024px` 為主、僅將軍／精銳用 `2048px`，共數值兵種盡量共享 `mesh + texture`），並保持過回合 BFS／省級結算在 1 秒內。

---

## 5. 歷史 Mod 素材來源與標準消化指令

- **本機已索引基底**：`vanilla@m2tw`、4 套 `kingdoms_*@official`、`ROCSS@2026-11-25`、`DLV@6.0 → DLV@6.2 → DLV_ext@custom`。
- **建議擴充消化清單**（投入 `inbox/`）：*1648 – Thirty Years of War (v2.0)*、*Tsardoms Total War*、*The Italian Wars*、*Bulat Steel / Broken Crescent / SSHIP*、華文圈經典（*HTB 易北河之鷹*、大明系列、*帝國餘輝*、*紹定入洛*、*漢之殤*）。
- **標準消化範本**：
  ```bash
  python -m factory ingest inbox/<mod>.7z --name <mod> --ver <ver> --dry-run
  python -m factory ingest inbox/<mod>.7z --name <mod> --ver <ver> --commit --purge
  python -m factory ingest inbox/<patch>.7z --name <mod> --ver <pver> --patch-of <mod>@<ver> --commit --purge
  ```
