# `kiwi_mod-ver_1_0` 實作規格書（純傳統 Mod 縫合基線）

> 本文件只包含 **`v1.0` 必須完成且可穩定開局遊玩的傳統 Mod 縫合內容**。所有進階實驗系統（改宗轉生、卡裝備、Re-arm、永久要塞、神羅內政、蒙古附庸、AOR 民族融合）已全數抽離至長期藍圖：[DLV_KIWI_MASTER_PLAN.md](file:///home/kiwi/M2TW_Dev/M2EX-Mod-Factory/docs/planning/DLV_KIWI_MASTER_PLAN.md)。

---

## 一、鎖定基底規格

| 項目 | `v1.0` 鎖定規格 | 來源 / 備註 |
| :--- | :--- | :--- |
| **Mod 名稱** | `kiwi_mod-ver_1_0` | 基於 M2EX 引擎（破 31 國／500 兵種／區域上限） |
| **鎖定地圖** | **`rocss_m2ex@1.00` 的 `custom/world_a`**（981 省／532 區） | 全庫最大地圖，不改地形，只調整開局勢力歸屬 |
| **時間軸** | `1086 – 9999` | `descr_strat.txt` `start_date 1086`、`end_date 9999` |
| **宗教** | 天主教、東正教、遜尼派、什葉派、新教（含異端／多神） | 先於 `descr_beliefs.txt` 建好基礎宗教定義，不綁複雜轉生腳本 |
| **腳本範圍** | **只放純傳統元素**：已驗證上下馬（`refit_dismount`）＋ 對齊 1086+ 時間軸的純歷史時事新聞（`descr_events.txt`） | **不放**：轉生、合併裂變、裝備卡招募、Re-arm、永久要塞、神羅內政、背景附庸、AOR 民族融合 |

---

## 二、`v1.0` 四大縫合工作項目

### 1. `world_a`（981 省）勢力切分與開局設定（`descr_strat.txt`）
- 將 `world_a` 原本失衡的 `slave` (232)、`kwarezm` (121)、`mongols` (80)、`hre` (80)、`egypt` (64)、`france` (36) 切分給目標勢力（39 國開局名單見長期藍圖第二章，含 `sweden`、`ireland`、`flanders`、`armenia`、`georgia`、`elo`、`hospitallers`、`templars`、`hedjaz` 等，神羅可先維持較大塊或精簡拆分）。
- `france` 開局直轄領適度縮減至約 15～20 省，避免開局失衡。

### 2. 勢力定義與美術縫合（`descr_sm_factions.txt` ＋ Vault 資產）
- 直接從已入庫的 `rocss_m2ex@1.00`、`dlv_ext@6.2`、`fall_of_constantinople@2.0.13`、`bellum_crucis@7.0`、`1648_thirty_years_of_war@2.0` 抽取對應勢力徽章、`FE_*` 按鈕、兵牌與旗幟。
- 尚未有獨立旗幟的新設勢力，先使用 `template` 自動佔位（確保不閃退、無菱形缺圖），後續再逐步替換歷史旗幟。

### 3. 兵種樹與建築樹縫合（`export_descr_unit.txt` / `custom_units` ＋ `export_descr_buildings.txt`）
- 以 `rocss_m2ex@1.00`（或 `dlv_ext@6.2`）為基底，合併各新增勢力的特色兵種與招募池（`merge_unit_recruits_into_edb`），保留傳統城鎮招募流程。
- 啟用已實機驗證通過的上下馬（`refit_dismount`）。

### 4. 純歷史時事事件對齊（`descr_events.txt`）
- 從 [PURE_NEWS_EVENTS_TIMELINE.md](file:///home/kiwi/M2TW_Dev/M2EX-Mod-Factory/docs/inbox_digest/PURE_NEWS_EVENTS_TIMELINE.md)（701 條已換算西元年的編年史事件）挑選要收錄的歷史時事新聞。
- 依 `date = (目標西元年 - 1086) / timescale` 重新計算回合偏移量，寫入 `descr_events.txt` 與 `data/text/historic_events.txt`。

---

## 三、`v1.0` 驗收標準
- [ ] `world_a`（981 省）＋ 目標勢力開局可正常進入戰略地圖，無座標／歸屬錯誤。
- [ ] 過回合穩定（連跑 10+ 回合無閃退、`system.log` 無嚴重缺圖或腳本報錯）。
- [ ] 歷史時事事件依 `1086+` 時間軸正常彈出且標題／內文正常顯示。
- [ ] 騎兵上下馬正常運作。
