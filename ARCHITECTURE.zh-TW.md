🌐 **語言**: [English](ARCHITECTURE.md) | **繁體中文** | [日本語](ARCHITECTURE.ja.md)

# M2EX-Mod-Factory 架構規格書

## 1. 核心架構原則
- **設計模式**：微核心（Microkernel）／編排器（Orchestrator）＋ 資料導向契約（Data-Oriented Contracts）。
- **嚴格解耦**：`packages/` 內所有子模組必須為無狀態、純 I/O 的 Python 套件。模組間**禁止**直接互相匯入業務實作，一律透過 `m2tw-core` 的共用資料契約或 JSON / SQLite 目錄溝通。
- **純 SHA-256 內部連結**：所有內部資產參照、關聯、配方與資料庫 Join **必須嚴格以 `sha256` 連結**（禁止以檔名或相對路徑作為內部主鍵）。M2TW 虛擬路徑（例如 `unit_models/_Units/...`）**僅作為匯出／輸出中繼資料**。
- **三層 M2TW 資料模型**：
  1. **Tier 1 — 原子資產（`sha256`）**：不可再分割的二進位或純文字原子（`.mesh`、`.texture`、`.cas`、`.spr` 告示牌精靈、音訊、可參數化腳本範本），以內容 `sha256` 建索引。
  2. **Tier 2 — 關聯與組裝圖（`sha256 <-> sha256`）**：可重用的關聯與組裝記錄（如 `modeldb` 勢力／身體／配件／骨架綁定、`uses`、`compatible_with`、`derived_from`、`variant_of`），編譯時輸出為引擎設定檔。
  3. **Tier 3 — 結構化可調參數（`config_records`）**：正規化 JSON 記錄（EDU 數值、`descr_mount`、`descr_skeleton`、EDB／戰役設定與獨立腳本參數），與原始檔案及腳本範本分離儲存。
- **來源優先序與版權清單**：掃描與去重嚴格遵守 **`vanilla` > `official_dlc` > `third_party_mod`**。原版與官方 DLC 具備已驗證版權狀態；第三方素材僅記錄 `observed_in_mods` 直到人工驗證。每個編譯產出的 Mod 皆可匯出 **Copyright Manifest**。
- **跨平台支援（Linux / Windows）**：透過 `m2tw-core` 的 `resolve_case_insensitive` 處理 M2TW 的大小寫不敏感與反斜線路徑。
- **兩階段輸出邊界**：
  1. **Factory（組裝器）**：讀取宣告式配方（SHA-256 參照），產出**獨立資產膠囊（Isolated Asset Capsule）**，絕不修改遊戲原版檔案。
  2. **Integrator（編譯器）**：將膠囊、靜態覆寫層、參數化腳本與 `config_records` 安全組進目標 Mod 資料夾，匯出版權清單並執行 Linter 驗證。

---

## 2. 資產分類與處理策略

| 層級 / 類別 | 範例 | 處理策略 |
| :--- | :--- | :--- |
| **Tier 1：合成與二進位原子** | `.mesh`、`.cas`（骨架／動作）、`.texture`（漫反射 + `_normal.texture`）、`.spr` | **深度處理**：SoA 二進位解析、鎖定標準骨架契約、子網格拆裝、圖集打包、UV 重映射、CAS `sha256` 去重。 |
| **Tier 1（標籤化）：戰術兵牌** | `#unit.tga`、`unit_info`（`_info.tga`） | **分離儲存 / 無頭 3D 渲染**：匯入之兵牌標記為 `derived_unit_card`；產出 Mod 時由 `m2tw-studio` 無頭 3D 渲染器統一重拍。 |
| **Tier 1：靜態 / 不透明原子** | 戰役地圖圖層、建築／事件 UI、旗幟、音效／音樂 | **索引與覆寫**：以 `sha256` 建立索引並於建置時覆寫複製。 |
| **Tier 1 + Tier 3：可參數化腳本** | `.nut`（Squirrel）模組、戰役與戰鬥腳本 | **範本 + 參數分離**：不可變腳本範本存為 `sha256` 原子；參數存於 Tier 3 `config_records`。 |
| **Tier 2：關聯與組裝圖** | `battle_models.modeldb` 綁定、Weapon Kits、`uses` | **純 SHA-256 圖譜**：組裝關係於編譯期轉譯為引擎文字檔。 |
| **Tier 3：結構化參數** | EDU、`descr_mount.txt`、EDB、行省與開局設定 | **正規化 `config_records`**：以 `record_sha256` 去重並透過 `mod_record_refs` 追蹤來源。 |

---

## 3. 目標目錄結構（Workspace & Monorepo）

```text
D:\M2TW_Dev\
├── M2EX-Mod-Factory/               # [公開 Git] 工具、套件、編排器、Web/CLI、Schema、文件（不含遊戲資產）
│   ├── packages/m2tw-*/            # 核心函式庫（core, linter, indexer, modeldb, mesh, atlas, studio）
│   ├── orchestrator/               # 流程編排（mod_exporter, m2ex_modules, nut_compiler, release_packager, recipe_builder）
│   ├── shells/                     # CLI（shells.cli.main）與 FastAPI Web Studio（shells.web.api）
│   ├── schema/                     # JSON Schema 與 CUE 契約
│   ├── scripts/                    # 維運與淨化匯出腳本（export_release_db.py）
│   └── tests/                      # 單元與整合測試
├── m2ex-data-vault/                # [私有 Git] 文字 CAS、可逆索引、SQLite（factory.db）、版權清單
├── asset-vault/                    # [本機] 二進位 CAS（objects/）、兵牌、開源字型
├── projects/                       # [私有 Git] Layer 4 Mod 專案圖層
└── inbox/                          # 待掃描 Mod 暫存區
```

---

## 4. 模組間資料契約（`m2tw-core`）

所有模組皆透過純 Python `dataclass`／可序列化 JSON 交換資料，內部主鍵一律為 `sha256`：
1. **`DiagnosticReport`（`m2tw-linter`）**：靜態檢查報告與逐行修正建議。
2. **`AssetIndexEntry`（`m2tw-indexer`）**：以 `sha256` 為主鍵之資產分類與來源驗證記錄。
3. **`MeshDescriptor`（`m2tw-mesh`）**：LOD、骨架家族與子網格描述。
4. **`AtlasResult`（`m2tw-atlas`）**：雙層漫反射／法線圖集與 UV 變換矩陣。
5. **`ModelDBPatch`（`m2tw-modeldb`）**：含精確字元長度前綴之 `battle_models.modeldb` 區塊。
6. **`CopyrightManifest`（`orchestrator`）**：所有引用 `sha256` 資產的來源層級與授權摘要。

---

## 5. 開發規範守則
1. **禁止全域狀態**：顯式傳遞 `Path` 或 `bytes`。
2. **純函式優先**：二進位解析與文字格式化盡量與磁碟 I/O 分離。
3. **嚴格型別標註**：全面使用 Python type hints。
4. **測試驅動驗證**：每個新規則或解析器皆須附帶 `unittest` 驗證。
5. **邊界紀律**：嚴格遵守 `packages/` -> `orchestrator/` -> `shells/` 分層。
