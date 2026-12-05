# 04 — 子專案 3a：M2EX 引擎能力、Quirrel 實測與限制清單

> **定位**：記錄 **M2EX x64 引擎實測能力**、**Quirrel 4.41.0 戰略 Refit／上下馬原型規格**，以及獨立標記的**原生做不到／過渡期受限／已凍結項目**（`X1–X3`, `T1`, `F1`, `D1–D3`）。

---

## 1. M2EX 引擎核心能力與資源行為（已驗證）

| 項目 | 原版 M2TW | M2EX x64 實測能力 | 備註 |
| :--- | :---: | :--- | :--- |
| **架構與記憶體** | 32-bit（4GB LAA） | 原生 **64-bit**，解除 4GB 上限 | — |
| **勢力上限** | 31 | **已解除**（`descr_ex.txt` 設 `max_factions`） | 實戰建議 **45–65 勢力**（控管過回合耗時）；極小派系可搭 `slave.subFactionId` |
| **EDU 兵種上限** | 500 | **已解除**（`ROCSS` 已實證遠超 500） | 衍生兵種不進 `EDB` 以免招募列過長 |
| **宗教／文化／地圖** | 6 / 7 / 199 省 | **全面解除**（ROCSS 449 省正常運作） | 教廷硬綁 `catholic`、聖戰綁 `islam` |
| **VRAM 載入機制** | — | **戰略地圖不載戰場模型；進戰鬥才載參戰兵種** | 單場大型會戰仍須控制獨特 `2048px` 貼圖總量以防峰值爆 VRAM |
| **動態招募修正** | 開局 `EDB` 寫死 | **支援執行期動態修改**（詳見 `doc 05 §4`） | `UnitType.setOwnership`、`Settlement.setRecruitPool`、`::buildings.addRecruitPool` |

---

## 2. Quirrel 4.41.0 執行期與避坑實測（`2026-11-07` 建置版）

1. **版本門檻**：須使用含 Quirrel 4.41.0 之建置版（如 `2026-11-07`）；`2026-08-17` 公開版不含 `sq` / `script_run` / `daRg`。
2. **載入與熱重載**：根目錄 `script/manifest.nut` → `script/main.nut` 於 `campaignMapLoaded` / `battleTick` 自動 `require()` `script/modules/*.nut`；控制台支援 `script_run <path.nut>`、`script_reload`、`sq <expr>`；`println()` 直接寫入 `system.log.txt`（須設 `level = * info`）。
3. **沙盒避坑清單**：
   - 無 `file()` 與 `dofile()`；
   - 無 `string.find()`（改用 `==` / `slice()`）；
   - `::game.modPath()` 回傳**完整磁碟路徑**；
   - `local function` 採詞法作用域，必須先宣告後呼叫；
   - `::events.on(...)` 回呼統一用 `function(...)` 接不定參數。

---

## 3. 戰略 `UnitInfoScroll` Refit／上下馬實測規格與錯誤碼

> [!IMPORTANT]
> **狀態變更（Pending / 暫緩觀望）**：由於 **REX/M2EX HD** 測試版已原生實作 `dismounting / unit merging / unit splitting`（並包含 40 隊編制、HD UI／地形、PBR 光影等），**本專案自研之「上／下馬（Mount/Dismount）」開發暫時標記為 Pending**，待觀察 REX/M2EX HD 實測成果後再決定整合或接手策略。

- **入口位置**：戰略回合兵種詳情頁（`::ui.unitScroll()`）解散按鈕旁（非戰前畫面）。
- **規則**：
  - **上下馬**：城內／城外皆可，經驗不降級（`expDelta = 0`）。
  - **Refit**：**僅限城內（`army.inSettlement() != null`）**，經驗降 1 級（`max(0, exp - 1)`），只顯示當前可變更的下一目標選項。
- **一般兵種（`unit.general == null`）— 已於 `M2EX_Nut_Test` 實測通過**：
  - 記錄原兵牌 `experience`、`soldiers / soldiersMax` 比例、`armourLevel`、`weaponLevel`。
  - **`army.unitCount >= 2`**：**先砍再建**（`unit.kill()` → `army.createUnit(...)`，相容 20 隊滿編）。
  - **`army.unitCount == 1`**：**先建再砍**（`army.createUnit(...)` → `unit.kill()`，防孤軍蒸發）。
- **錯誤碼與檢查器**：定義 `E000–E999`（詳見 [test_refit_dismount.nut](../experiments/test_refit_dismount.nut)），配套 [refit_dismount.schema.json](../schema/engines/m2ex/refit_dismount.schema.json) 與 [refit_dismount.cue](../schema/engines/m2ex/refit_dismount.cue)。

---

## 4. 獨立標記：無法執行、受限與已凍結項目

### 4.1 原生做不到的項目（Hard Limitations）
| # | 原始需求 | 無法執行的原因 | 可行替代方案 |
| :-: | :--- | :--- | :--- |
| **X1** | 外交軍火交易直接塞進「原版外交捲軸」 | M2EX 無法在原版外交捲軸 UI 插入自訂交易項目。 | 改做**獨立覆層外交軍火視窗**，底層呼叫 `Faction.money` 結算。 |
| **X2** | 執行期一鍵讓某省「原版建築按鈕」灰掉鎖死 | 原版可建清單由開局 `EDB` 決定，無法動態灰化單省按鈕。 | **方案 A**：`EDB` 綁 `hidden_resource` 閘門；**方案 B**：`.nut` 偵測建造並以 `destroyBuilding` 退回退款。 |
| **X3** | AI 戰略尋路與戰術微操完全接管 | `.nut` 可下達高層指令，但無法改寫引擎底層尋路演算法。 | 採高層事件介入模式（Refit／合併／搶要塞／繞後指令）。 |

### 4.2 過渡期限制、已凍結與待決策項目
| # | 項目 | 狀態／限制說明 | 處理方向 |
| :-: | :--- | :--- | :--- |
| **T1** | 純 Squirrel 畫戰略按鈕 UI | `2026-11-07` 版已移除 `squi`（`::UI`），`daRg` 僅在 `script/ui/`，`ImGui` 在 LuaJIT。 | 邏輯留 `.nut`；UI 暫採**輕量 Lua ImGui 橋接**或等 `daRg` 開放給 `modules/`。 |
| **F1** | **將軍衛隊 Refit／上下馬** | **已凍結**：右鍵將軍會開啟人物頁而非 `UnitInfoScroll`，且多於野戰活動。 | 第一版僅處理一般兵種（`unit.general == null`）。 |
| **P1-MD** | **一般兵種 Mount / Dismount（上／下馬）** | **Pending（暫緩觀望）**：REX/M2EX HD 測試版已原生實作 `dismounting / unit merging / unit splitting`。 | 暫停自研擴充，觀望 REX/M2EX HD 實際成果再決定是否對接。 |
| **D1–D3** | 實驗 E1–E8 與數值參數 | 須實測要塞 3D 等級外觀（E1）、449 省耗時（E3）、存檔持久化（E6）、建築等級判讀（E8），並拍板省 `CAP`／稅率／蒙古折價率。 | 排入子專案 3 Demo 驗證。 |
