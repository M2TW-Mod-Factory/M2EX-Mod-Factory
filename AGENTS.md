# AGENTS.md — Antigravity / AI Agent 協作憲章

本文件指導所有在本倉庫中工作的 AI Agent（包含 Antigravity）如何安全、模組化且合法地開發 `M2EX-Mod-Factory` 與協助使用者建構自訂 M2EX Mod。

---

## 1. 最高紅線（不可違反）

1. **Public Repo 零第三方資產**：
   - `M2EX-Mod-Factory` 是公開開源專案。**嚴禁**將任何原版遊戲檔、第三方 Mod 的 `.txt` 規則檔、腳本、`.mesh`、`.dds`、`.tga`、`.wav`、`.mp3`、`.dat`、`.exe` 提交到本倉庫。
   - 外部 Mod 的純文字核心設定與腳本一律存放於使用者的 Private Repo（`m2ex-data-vault/`）；二進位素材一律存放於本機/雲端（`asset-vault/`）。
2. **永不直接破壞原版基底 Mod**：
   - 禁止直接修改 `E:\SteamLibrary\...\mods\ROCSS\` 等原版參考目錄（除非使用者明確要求修復原版啟動問題）。所有魔改一律在 Project Layers 撰寫，並透過 `factory build` 輸出至獨立目標目錄（如 `mods/ROCSS_DEV`）。
3. **可逆消化安全原則**：
   - 執行 `factory ingest` 消化 `inbox/` 內的來源 Mod 時，必須先產出 `--dry-run` 質檢報告、確認檔案入庫與 SHA-256 校驗 100% 通過，且僅在使用者明確要求 `--purge` 時才刪除 `inbox/` 原檔。
4. **核心引擎與 GUI 徹底解耦**：
   - 所有邏輯（拆解、校驗、組裝、轉檔、打包）都必須實作在 `factory/` 的 Python 模組與 CLI 中，並支援 `--json` 結構化輸出；`gui/`（`pywebview` + FastAPI）只能透過呼叫 `factory/` API 運作，不可將業務邏輯寫死在前端。

---

## 2. 四層目錄對應關係

| 層級 | 預設路徑 | 可見性 | 職責 |
| :--- | :--- | :--- | :--- |
| Layer 1 | `D:\M2TW_Dev\M2EX-Mod-Factory\` | Public Git | 通用 Python 引擎、CLI、GUI、`AGENTS.md`、框架文件 |
| Layer 2 | `D:\M2TW_Dev\m2ex-data-vault\` | Private Git | 外部 Mod 的可逆索引（`indexes/`）、純文字 CAS 池（`objects/`）、語意原料目錄（`catalog/`） |
| Layer 3 | `D:\M2TW_Dev\asset-vault\` | Local + Cloud | 去重後的二進位模型/貼圖/UI/音效 CAS 池與雲端分卷備份 |
| Layer 4 | `D:\M2TW_Dev\projects\<name>\` | Private Git | 由 `factory init` 產生的具體魔改專案（`project.yaml`、`docs/`、`profiles/`、`layers/`） |

---

## 3. 標準開發工作流

1. **先改規格書，再動程式碼**：任何新增的遊戲系統（新宗教、寫實 HRE、動態事件、兵種規則）或工具介面變動，先更新對應的 `docs/` 規格書與使用者確認後再實作。
2. **用 M2EX Squirrel 取代硬改巨型 `campaign_script.txt`**：
   - 優先撰寫獨立的 M2EX Squirrel 模組（`script/modules/*.nut`），利用 `api.d.nut` 暴露的 86 個原生引擎類別，保持對基底 Mod 零侵入或極低耦合。
3. **所有組裝必經靜態校驗**：
   - 每次修改 Project Layer 後，執行 `factory build` → `factory validate`，確認 0 嚴重錯誤（`modeldb` 計數、缺貼圖、UTF-16 編碼、宗教/勢力索引、Squirrel 語法）後，才啟動 `M2EX.exe` 實機驗證。
4. **開發除錯捷徑**：
   - 每個複雜事件系統（宗教改革、普魯士轉國、三十年戰爭、HRE 選舉）都必須提供 `sq ::debug_*()` 控制台測試函數，讓驗證不用空等數百回合。

---

## 4. 必讀參考文件

- 技術紅線：[`.agents/rules/m2ex-modding-rules.md`](.agents/rules/m2ex-modding-rules.md)
- 共用核心與 CAS：[`docs/01_SHARED_CORE_AND_DATA_MODEL.md`](docs/01_SHARED_CORE_AND_DATA_MODEL.md)
- 資產合成器：[`docs/02_ASSET_COMPOSER_SPEC.md`](docs/02_ASSET_COMPOSER_SPEC.md)
- Mod 產生器與維運：[`docs/03_MOD_GENERATOR_AND_OPS_SPEC.md`](docs/03_MOD_GENERATOR_AND_OPS_SPEC.md)
- M2EX 能力、Quirrel 與限制清單：[`docs/04_M2EX_RUNTIME_AND_LIMITATIONS.md`](docs/04_M2EX_RUNTIME_AND_LIMITATIONS.md)
