# 05 — 子專案 3b：核心戰役與 AI 機制規格

> **定位**：對應 Monorepo **Sub-project 3（Core Mechanics Demo & Validators）**。整合省級物資與王室庫存、王室角色調撥、三層動態招募、永久要塞、AI `.nut` 行為、蒙古雙路線與三層兵種體系。
> **對應 Schema / CUE**：[logistics.schema.json](../schema/engines/m2ex/logistics.schema.json)、[logistics.cue](../schema/engines/m2ex/logistics.cue)、[mongol_and_ai.schema.json](../schema/engines/m2ex/mongol_and_ai.schema.json)、[mongol_and_ai.cue](../schema/engines/m2ex/mongol_and_ai.cue)。

---

## 1. 省級獨立結算、`CAP` 溢流與王室庫存（`logistics_spec.json`）

1. **省級獨立參數**：每省獨立計算資源、加工品、人口、宗教、民族。
2. **省產出與稅率抽成**：建築成品＋天然資源增長，依 `Settlement.taxLevel` 抽取比例匯入**王室庫存（Royal Stockpile）**，其餘留在本省。
3. **省 `CAP` 與鄰省交通比例溢流**：
   - 累積量 ≦ 省 `CAP`（建築＋事件上限）→ 直接存於本省。
   - 累積量 ＞ 省 `CAP` → 本省保留至 `CAP`，超額依未受圍城之相鄰己方省（`Region.neighbour(i)`）的 `transport_weight`（道路／港口權重）比例分攤至各鄰省 `CAP`；若鄰省皆滿，剩餘全數灌入**王室庫存**。
4. **外交軍火交易**：透過獨立覆層視窗進行等價金錢買賣，單勢力可賣出上限 ＝ **王室庫存**（見限制 `X1`）。

---

## 2. 王室角色移動調撥與戰死懲罰

- **現場調撥上限**（角色進入 `CAP` 未滿的己方省時，從王室庫存補齊）：
  - **國王**（`isFamilyHead`）：**100%**｜**王儲**（`isHeir()`）：**50%**｜**家族將軍**（`isFamilyMember`）：**10%**｜**路人將軍**：**0%**。
- **國王死亡懲罰**：
  - 自然老死：資產和平轉移，無損失。
  - 戰死（`DeathType`）：**敗戰**扣除該省 `100% CAP` 等值物資；**勝戰**扣除該省 `50% CAP` 等值物資。

---

## 3. 三層動態招募閘門與 Refit

| 招募模式 | 動態驅動方式 |
| :--- | :--- |
| `free` | 原生招募（如農民兵）。 |
| `direct` | 1. **勢力資格**：`UnitType.setOwnership(factionId, owned)`（事件／轉國／融合動態開關）。<br>2. **省級物資與人口**：`Settlement.setRecruitPool(unitTypeIndex, available)` 每回合依省庫存／人口設為可招數或 `0`（原生隨存檔保存）。<br>3. **全域建築線**：`::buildings.addRecruitPool(...)` / `removeCapability(...)`（讀檔時依事件旗標重套）。 |
| `refit_only` | 不進 `EDB`，僅能透過戰略 `UnitInfoScroll` 城內 Refit 取得（僅一般兵種，經驗降 1 級）。 |

---

## 4. 永久要塞（倉儲、拆除與升級）

- **永久化與局部庫存**：玩家新建要塞登錄於腳本狀態不回收；庫存上限 ＝ `base_local_cap` ＋ `cap_per_fort_level × 等級`。
- **慢拆 vs 快拆**：慢拆等 1 回合將局部庫存轉回省／王室庫存；快拆立即刪除（`deleteFort`）並永久扣減該區要塞儲存上限。
- **升級**：記錄駐軍與庫存 → `setFortFortificationLevel` → `deleteFort` → 原地 `createFort` → 還原。

---

## 5. `.nut` 控制 AI 行為與蒙古雙路線（`mongol_and_ai_spec.json`）

1. **AI 戰略介入（`ai_policy`: `strict` / `relaxed` / `custom`）**：
   - `.nut` 每回合為 AI 駐城軍團執行輪替 Refit；
   - 以 `Army.moveTo` / `Army.mergeInto` 合併零散軍隊；
   - 導引搶佔／建立預設關鍵要塞座標（`fort_nodes`），進攻時以 `besiegeSettlement` 強攻或計算繞後牽制。
2. **蒙古滅首國雙路線**：
   - **徹底西化**：開放定居建築（從現況低等級慢慢蓋）＋ `UnitType` 解鎖新兵種。
   - **當地附庸**：建築等級鎖死（`hidden_resource` 閘門或 `destroyBuilding` 退回，見限制 `X2`），`.nut` 每回合將被滅國家的產能打折灌給蒙古；若蒙古領地／軍力跌破門檻，被滅國於原首都復活（`deadStatus = 0` ＋ `changeOwner` ＋ `spawnArmy`）反攻。

---

## 6. 世界模擬基石與三層兵種

- **事件驅動（取代巨型劇本）**：以 `RuleSpec`（`when` / `then` / `once` / `cooldown`）宣告世界條件觸發事件。
- **宗教 × 民族雙屬性**：宗教用原生擴充，民族以 `Region.setHiddenResource` 標記；搭配開明度數值與改宗事件。
- **三層兵種**：佔領區民族兵種 ＋ 事件後全領地融合兵種 ＋ 通用兵種（**同數值多 `mesh + texture`**）。
