# M2EX-Mod-Factory 收斂架構與路線圖基準（Build-Artifact Compiler）

> 本文件確立「開發期原始規格」與「遊戲執行期編譯產物」徹底分離的收斂架構，作為後續 Phase A+ 審計、Phase B/C/D 開發與重構的最高基準。

---

## 一、收斂後的核心架構定位

- **上游（儲存與規格）**：純 SHA-256 不可變 CAS 雙倉 + 可隨時重生的衍生唯讀索引（`index.db`）+ 宣告式 Mod JSON（`projects/`）。
- **下游（輸出給 `M2EX.exe`）**：視為類似 Webpack / Nix 的機器可執行編譯產物，透過**編譯期短雜湊改寫**直接消滅檔名衝突，省去執行期 VFS 覆蓋層。

```mermaid
flowchart TB
  L3["L3 介面與非同步任務層<br/>CLI / FastAPI Web / 3D Studio / Subprocess JobRunner (TTS, 3D減面)"]
  L2["L2 領域編譯與稽核層<br/>Hash-Rewriting Composer / Legacy Ingress Exporter / Limits Audit / CopyrightManifest"]
  L1["L1 儲存與唯讀索引層<br/>index.db (衍生唯讀快取) / 純 SHA-256 雙 CAS Vault (支援稀疏掛載)"]
  L0["L0 純粹編解碼與規格層<br/>M2TW 文字與二進位 Codec / Target Profile / m2tw-linter"]
  STATE["獨立可變狀態<br/>projects/ (Mod JSON) + runtime.db (任務紀錄/權限)"]
  OUT["編譯產物<br/>mods/my_mod/ (短雜湊資產) + build_sourcemap.json + copyright_manifest.json"]

  L3 --> L2
  L3 --> STATE
  L2 --> L1
  L2 --> L0
  L1 --> L0
  L2 --> OUT
```

---

## 二、六項核心架構邊界規範

### 1. 狀態分離：不可丟棄資料禁止進入 `index.db`
- **硬拆雙庫**：
  - **`index.db`**（原 `factory.db`）：100% 由 CAS 掃描衍生的唯讀索引，執行期以 `mode=ro` 掛載，重建時採原子替換（Atomic Swap）。
  - **`runtime.db` + `projects/`**：存放 `FetchJobManager` 任務紀錄、使用者草稿、Mod 規格 JSON（預留 `schema_version` 與 `revision`/`etag`）與未來 Phase E 權限／鎖定狀態，絕不因 `db rebuild` 被洗掉。
- **增量重建**：預留以 Namespace（來源 `mod_id`）為單位的增量索引，避免匯入大型社群 Mod 時每次重掃原版與 4 個 DLC。

### 2. 四層單向依賴（Strict DAG）
- 嚴格禁止下層 import 上層：`L3 -> L2 -> L1 -> L0`。
- `L0` 維持純函數化：不碰資料庫、網路與檔案系統狀態，讓編解碼、Round-Trip 驗證與 `m2tw-linter` 可獨立測試或單獨釋出。

### 3. 純 CAS 契約與稀疏 Vault 容錯
- **維持 CAS 純度**：`asset-vault` 保持 100% 純 SHA-256 內容尋址（`objects/<2-char>/<sha256>`）；`unit_cards/` 等依路徑分類的特例移出 CAS 內部（改用邏輯標籤或獨立暫存／輸出目錄），不破壞 GC 與 Phase E 差異同步邏輯。
- **稀疏掛載（Sparse Vault）**：儲存層區分 Blob 狀態（`Local` / `Missing` / `Remote`），確保 Mode B（純文字倉）與 Mode C（OCI Showcase 精選素材）在缺少部分媒體檔時，純文字編譯與 Limits Audit 仍可運作，3D 預覽則優雅降級為佔位提示。

### 4. 編譯期短雜湊改寫與老引擎護欄
1. **短雜湊防 Buffer 溢位**：針對 32-bit 老引擎避開 64 碼 SHA 與 260 字元路徑上限，輸出檔名與內部識別碼採 **12–16 碼短雜湊加前綴**（如 `u_a1b2c3d4e5f6`、`t_9f8e7d6c5b4a.texture`），並自動重算 `battle_models.modeldb` 字串長度前綴。
2. **資產二元分類**：
   - **可全面雜湊化**：`modeldb` 指向的 `.mesh`/`.texture`、語音 `.wav` 等外顯引用。
   - **保留目錄約定**：引擎固定入口檔（`export_descr_unit.txt`、`descr_strat.txt` 等）與隱式拼接路徑（`ui/units/{faction}/#{dictionary}.tga`）；`dictionary` 可採短雜湊並由 `export_units.txt` 映回人類可讀名稱。
3. **二進位內嵌路徑例外**：建築與戰略模型 `.cas` 內部寫死貼圖檔名；編譯器明確選擇對 `.cas` 執行二進位字串修補，或將其內嵌貼圖列為不改名例外。
4. **輸出 `build_sourcemap.json`**：隨編譯產物附帶（不進遊戲），記錄 `短雜湊 <-> 完整 SHA-256 <-> 來源 mod_id 與原始路徑`，用於反查 `M2EX.exe` `system.log.txt` 錯誤。
5. **僅保留兩處極輕量來源判定**：
   - **匯入邊界（Ingress）**：`mod_exporter.py` 讀取外部人類路徑 Mod 轉成 SHA-based JSON 時，依來源堆疊決定舊路徑綁定哪個 SHA。
   - **版權歸屬反查**：同 SHA 多來源並存時，`CopyrightManifest` 固定優先歸屬給 `official_base`，避免原版共用資產被誤判為社群 Mod 侵權。

### 5. 引擎版本差異資料驅動（Target Profile）
- 將引擎限制與擴充規格抽成宣告式 Profile（`profiles/vanilla_1.5.json`、`profiles/m2ex_1.5.3.0.json`），涵蓋派系／兵種／模型上限、`.nut` 與 `descr_ex.txt` Schema；Limits Audit 與編譯器唯讀 Profile。

### 6. 重型外掛依賴分包與進程隔離
- 依賴拆包為輕量核心 `core` 與選配外掛 `extras`（`tts`、`mesh3d`），避免 OCI ARM Showcase 映像檔肥大。
- 統一 `JobRunner`：AI 3D 減面、批次 TTS、7z/ffmpeg 一律透過子進程或獨立 Worker 執行，不阻塞 FastAPI Event Loop。

---

## 三、落地優先序總表（P0 → P2）

| 優先級 | 項目 | 切入點 |
| :---: | :--- | :--- |
| **P0** | 切分 `index.db`（唯讀衍生）與 `runtime.db` + `projects/`（可變狀態） | Phase A+ 結束前 |
| **P0** | 確立四層單向依賴，前置清理 `reconstruct.py` 跨層 import 與 `composer_service`/`limits_audit` 拆分 | 進 Phase B 之前 |
| **P0** | 建立 GitHub 二進位防誤推守門員（`.gitignore` + pre-commit 攔截 `.pack/.tga/.dds/.cas/.mesh` 與 `> 5 MB`） | Phase A+ 推上 GitHub 前 |
| **P1** | 定案短雜湊命名規範、資產二元分類、`.cas` 內嵌路徑策略與 `build_sourcemap.json` | Phase B 開工初期 |
| **P1** | 抽出宣告式 Target Profile（Vanilla / M2EX `1.5.3.0`）與二次 Round-Trip 冪等測試 | Phase B 實作期間 |
| **P2** | `unit_cards/` 脫離 CAS 內部並定義稀疏 Vault 缺失狀態契約 | Phase B–C 之間 |
| **P2** | 前置拆分 `building_service.py`，實作 `core`/`extras` 分包與子進程 `JobRunner` | Phase C 開工前 |
