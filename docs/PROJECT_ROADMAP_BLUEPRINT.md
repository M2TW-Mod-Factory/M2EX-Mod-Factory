# M2EX-Mod-Factory 專案規劃藍圖（Roadmap & Architecture Blueprint）

> 本文件彙整目前架構定位、三種部署運行模式、資料流設計，以及從 **75% → 100%（含 OCI Showcase 與內網協作擴充）** 的分階段推進藍圖與驗收閘門。

---

## 一、核心架構與資料流（為什麼同時支援單機、跨平台與內網協作）

```mermaid
flowchart LR
  SRC["原版 / 4 Kingdoms DLC / M2EX / 社群 Mod"] -->|ingest + ingest-m2ex| CAS["CAS 倉庫<br/>m2ex-data-vault (文字/索引)<br/>asset-vault (媒體/unit_cards)"]
  CAS -->|db rebuild (表驅動分派)| DB["factory.db<br/>(衍生 SQLite 快取, 可隨時重生)"]
  DB --> STUDIO["3D 工作室 & 編輯器<br/>Paperdoll / 建築工坊 / Campaign"]
  JSON["Mod 規格 JSON<br/>(units_spec / EDB / Campaign)"] --> COMP["組裝編譯器 + Limits Audit<br/>(Vanilla vs M2EX 1.5.3.0)"]
  DB --> COMP
  COMP --> OUT["可進遊戲 Mod 資料夾<br/>(+ copyright_manifest.json)"]
```

### 三種運行模式對照

| 模式 | 適用對象 | 資料來源 | 特點 |
| :--- | :--- | :--- | :--- |
| **Mode A（單機玩家版）** | 一般 Mod 玩家 / 創作者（Windows） | 掃描本機已安裝遊戲目錄 | 一鍵 `ingest` + `db rebuild`，使用者無需理解雙 Vault 結構 |
| **Mode B（跨平台開發版）** | 開發者（Windows ↔ Linux） | 攜帶精簡去重 CAS | 免搬 15GB 遊戲目錄，程式碼走 GitHub，CAS 直接複製、`db rebuild` 重生 |
| **Mode C（Showcase / 內網協作）** | 對外展示（OCI VM）或團隊內網 | 唯讀鎖定副本 或 集中 CAS 伺服器 | OCI 跑 `showcase-bundle`（`0.0.0.0:8765`）；內網支援 SHA-256 差異上傳 |

---

## 二、分階段推進藍圖與 Checkpoint 驗收閘門

### ✅ Phase A（已完成 · Checkpoint 1 PASS · `134/134` 測試）
- **表驅動 `db.py`**：以 `CONFIG_DISPATCH_TABLE` 取代 23 分支 `if/elif`，接線 `m2ex_configs`、`sounds`、`voice_semantics`（`136` 種 `vocal` 事件語意庫）。
- **規格落差 P0 修補**：`CopyrightManifest`（`copyright_manifest.json` + `.md`）、`unit_cards/` 實體隔離、`FetchJobManager` 消除全域變數、`resolve_case_insensitive` 跨平台路徑修正。
- **Paperdoll 3-Way 模式**：`Unlit（純 Diffuse）` / `Vanilla（原版光影）` / `Enhanced（棚拍強化 Normal）` + `rig_family` 自動篩選。

---

### 🔄 Phase A+（進行中 · 官方 DLC 收攏、審計與 GitHub 整併）
1. **4 個官方 Kingdoms DLC 納入**：`americas`、`british_isles`、`crusades`、`teutonic`（`packs/` + `data/`）以 `official_base` 隔離匯入，與 `vanilla@m2tw` SHA-256 去重並執行 `db rebuild`。
2. **納入異常與違規特例審計**：
   - 驗證 `blob_vault_conflicts = 0`、`non_sha256_edges = 0`、`vanilla@m2tw` 未被覆寫污染、`unit_cards/` 隔離正常、跨 DLC 兵種/模型關聯無斷鏈。
   - **同名檔案跨 DLC Namespace 優先序審計**：確保四部資料片同名路徑依 `mod_id` 隔離，不會互相覆蓋或污染查詢結果。
3. **Git 歷史清理與防誤推守門員**：
   - `M2EX-Mod-Factory`（約 `3.8 MB`）：以 `--orphan` 建立乾淨初始 Commit，加入 **Git pre-commit / CI 守門員**（攔截 `.pack`/`.tga`/`.dds`/`.cas`/`.mesh` 或 `> 5 MB` 二進位檔）後推上 GitHub。
   - `m2ex-data-vault`（約 `258 MB`）與 `asset-vault`（約 `9.65 GB`）：不上公開 Git，直接打包 / 複製遷移至 Linux 或 OCI。

---

### 📦 Phase B（85% → 92% · 前置重構 + 全 Mod JSON 雙向閉環與 Capsule 匯出）
**前置重構（進入 Phase B 前先完成，避免在肥大函式疊加功能）：**
- 依 `docs/ATOMICITY_AUDIT.md` 拆分 `composer_service.py`（1356L）與 `limits_audit.py`（342L），並清除 `reconstruct.py:133` 的跨層 `orchestrator.convert` import。

**Checkpoint 2 驗收標準：**
1. **Campaign & Text 反向序列化匯出（`mod_exporter.py`）**：
   - 補齊 `descr_strat.txt`、`descr_regions.txt`、`descr_sm_factions.txt`、`descr_cultures.txt`、`export_descr_character_traits.txt`、`export_descr_ancillaries.txt` 與 UTF-16LE `export_units.txt` 寫回。
   - **二次 Round-Trip 冪等性驗收**（匯出 JSON → 編譯 Mod → 再匯出 JSON，兩份 JSON Diff 為零），並在 `m2tw-linter` 強制檢查 `export_units.txt` 的 UTF-16LE BOM + CRLF。
   - **Mod 專案 JSON 預留 `schema_version` 與 `revision`（或 `etag`）欄位**，為未來 Phase E 樂觀鎖鋪路。
2. **紙娃娃一鍵輸出獨立 Asset Capsule & 美術包匯出**：
   - 支援從雙軌（步兵／騎兵）直接匯出 `layers/02_custom_units/`（`.mesh` + `.texture` + 32-bit TGA 兵牌 + `ModelDBPatch` + `EDU` + 自動跑 `m2tw-linter`）。
   - **獨立「美術包（Art Pack）」產出**：可單獨匯出兵種外觀、建築 `.cas` 或語音 `.wav` 的純素材包（含 `copyright_manifest.json` 與預覽圖），不綁死戰役數值，方便跨 Mod 分享複用。
   - 補齊**盾徽 UV 拖曳貼合**（含 UV 島重疊偵測警告，避免染到頭盔/護腕，並優先支援標準化獨立 UV 盾牌模板）。
3. **一鍵「釋出 Mod（Mod Release Packager）」**：
   - 通過 `m2tw-linter`（0 Error）與 Target Profile 審核後，將編譯產物、啟動批次檔、`copyright_manifest.json` 與自動產生的 `RELEASE_NOTES.md`（排除 `build_sourcemap` 等內部除錯檔）一鍵打包成可對外發佈的 `.7z` / `.zip` 發行包。

---

### 🏛️ Phase C（92% → 97% · 建築工坊重構 + AI 轉檔、離線配音與 OCI Showcase 打包）
**前置重構（進入 Phase C 前先完成）：**
- 拆分 `building_service.py` 過長函式，再串接 `building_checker.py` 與 `navmesh_math.py`。

**Checkpoint 3 驗收標準：**
1. **建築檢查與 AI 轉檔管線**：
   - 將 `building_checker.py`（`.world` 槽位超界／浮空／重疊）與 `navmesh_math.py`（斜率／垂直牆／淨空／尋路連通圖）串接進建築工坊 UI，並補齊全城市 3D 貼圖與城牆顯示。
   - 建立 AI 3D（`.glb`/`.obj`）自動減面、對齊槽位尺寸並轉為靜態 `.cas` 的管線，**將視覺 Mesh 與簡化 Collision / Navmesh Proxy 分開產生**，防止減面拉裂 UV 或破壞尋路。
2. **免費多語系 AI 配音工坊（\$0 成本，離線優先）**：
   - 串接 `voice_semantics.json`（136 種戰場語音事件），**以本地離線引擎（Kokoro / Piper）為一級預設，`edge-tts` 列為選配**（避免雲端端點變動失效），支援多男女聲、口音與批次輸出 `.wav` + `export_descr_sounds_units_voice.txt`。
3. **OCI Showcase 鎖定打包（`showcase-bundle` + 版權/唯讀邊界）**：
   - 產出可部署到 Oracle Cloud (OCI) Linux VM 的容器/systemd 包，**容器層強制 `:ro` 唯讀掛載 + SQLite `mode=ro`**；展示資料集僅納入自製或授權明確之展示資產（或限制原始 `.mesh`/`.texture`/`.cas` 下載並加上存取驗證）。

---

### 🚀 Phase D（97% → 100% · 環境精靈與 M2EX 實機閉環）
**Final Checkpoint 驗收標準：**
1. **`factory configure` 環境健檢與免費依賴安裝精靈**：
   - 擴充 `doctor.py`，自動偵測遊戲路徑、檢查 Python 套件與 `7z` / `ffmpeg` / 免費離線 TTS 工具，經使用者確認後自動補裝缺漏套件，並對終端使用者隱藏雙 Vault 細節。
2. **M2EX 實機閉環與對外提案**：
   - 於 Windows 實測產出 Mod 進入 `M2EX.exe`（驗證 `E1–E8` 實驗與 `logistics` / `mongol_ai` `.nut` 腳本）。
   - 整理 Showcase 與 **4 組純視覺 `descr_ex.txt` Shader 參數提案**（`unit_normal_strength`、`unit_specular_scale`、`unit_albedo_scale`、`tone_mapping_mode`）提交給 M2EX 作者。

---

## 三、延伸擴充：網路共用／內網協作完整版（Optional Phase E · Docker + Traefik SSL）
若未來要部署成「網路共用協作版」，以 **Docker + Traefik** 作為標準部署方案，並於 FastAPI / `runtime.db` 疊加以下模組：
1. **使用者與認證（Users + Auth / RBAC）**：`runtime.db` 建立 `users` / `sessions` 表（安全密碼雜湊 + HTTP-only Cookie / JWT），區分管理員（Admin）、編輯者（Editor）與唯讀訪客（Viewer）；所有寫入、上傳與匯出端點強制驗證身分。
2. **Docker + Traefik SSL 反代架構**：
   - `Dockerfile`（支援 CI/CD 自動打包推送 GHCR，`amd64`/`arm64`）+ `docker-compose.yml`（`traefik` + `m2ex-mod-factory` 服務）。
   - Traefik 負責 80/443 入口與自動 Let's Encrypt / 內網 SSL 憑證，FastAPI 啟用 `--proxy-headers` 正確識別 HTTPS 與來源 IP；持久層獨立掛載 `m2ex-data-vault`、`asset-vault`、`projects/` 與 `runtime.db`。
3. **SHA-256 差異上傳 API（`POST /api/cas/has-blobs` + `upload`）**：`has-blobs` 限制單次查詢上限（如每次 `1,000` 筆 hash），`upload` **強制由伺服器端重算 SHA-256**（不信任前端傳入雜湊），原版檔案 0 bytes 跳過。
4. **專案樂觀鎖 / Git-backed `projects/`**：利用 Phase B 預留的 `schema_version` + `revision` / `etag` 實作樂觀鎖，避免多人覆寫同一份 Mod JSON。
5. **寫入排隊與共享任務佇列**：SQLite WAL 寫入排隊（或升級 PostgreSQL）與背景任務佇列。
