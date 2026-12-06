# 01 — 共用核心架構、CAS 與資料模型 v2

> **定位**：Monorepo 三大子系統共用的底層基礎建設，包含四層倉庫架構、SHA-256 內容定址（CAS）、資產原子模型（Asset Atoms）、SQLite＋JSON＋CUE 雙軌資料層，以及未來 `GameAdapter` 多引擎邊界。

---

## 1. 四層解耦架構、目標目錄結構與開發紅線

| 層級 | 預設路徑 | 可見性 | 職責 |
| :--- | :--- | :--- | :--- |
| **Layer 1：工廠引擎** | `D:\M2TW_Dev\M2EX-Mod-Factory\` | **Public Git** | 通用 Python 3.11+ 核心（`packages/`、`orchestrator/`、`shells/`）、`schema/`、`docs/`、`tests/`（**嚴禁任何第三方遊戲資產**） |
| **Layer 2：純文字資產庫** | `D:\M2TW_Dev\m2ex-data-vault\` | **Private Git** | 可逆索引（`indexes/<mod>@<ver>.json`）、純文字／腳本模板 CAS 池（`objects/<2字元前綴>/<sha256>`）、`catalog/`、`manifests/`、`db/factory.db` |
| **Layer 3：二進位素材庫** | `D:\M2TW_Dev\asset-vault\` | **Local + Cloud** | SHA-256 去重二進位 CAS（`objects/<2字元前綴>/<sha256>`）、獨立標記兵牌（`unit_cards/`）、字型（`fonts/`）與 ≤ 2GB `.7z` 雲端分卷（`cloud_backups/`） |
| **Layer 4：魔改專案** | `D:\M2TW_Dev\projects\<name>\` | **Private Git** | `factory init` 產出的私人專案（`project.yaml`、`profiles/`、`layers/`、自寫 `.nut`） |

- **目標目錄清理規範（立即整併）**：
  - `M2EX-Mod-Factory/` **立即整併**為純淨的 `packages/m2tw-*`、`orchestrator/`、`shells/`、`schema/`、`docs/`、`tests/` 架構（將 `factory/` 與 `gui/` 內有用程式安全暫存、洗淨並遷入新架構後移除舊目錄，不延後保留過渡層）。
  - `m2ex-data-vault/` 與 `asset-vault/` 內所有 CAS 物件一律採 **`objects/<sha256[:2]>/<sha256>`** 分桶儲存，禁止以原始檔名階層作為內部儲存路徑；`asset-vault/unit_cards/` 用於隔離／匯出兵牌存放（原庫內亦以 `assets.role_tag = 'derived_unit_card'` 標記區分）。
- **臨時消化區**：`D:\M2TW_Dev\inbox\` 供投入待消化 Mod，100% SHA-256 校驗入庫後可安全 `--purge`。
- **純 SHA-256 內部連結紅線**：**整個專案內部（DB、Catalog、Recipe、紙娃娃與 Composer API）一律以 `sha256` 作為唯一連結與查詢主鍵，全面放棄檔名／相對路徑連結**。原始虛擬路徑（如 `unit_models/_Units/...`）僅作為匯出 Mod 或原樣還原時的外顯中繼資料。
- **永不破壞原版**：所有輸出透過 `factory build` / `reconstruct` 增量寫入目標目錄，嚴禁直接修改既有遊戲或參考 Mod。

---

## 2. CAS 可逆消化、來源優先序與版權宣告（Provenance & Copyright）

1. **雙倉分類與兵牌隔離**：
   - **純文字／腳本模板**（`.txt` / `.xml` / `.cfg` / `.nut` / `.lua` / `.json`）進 `m2ex-data-vault/objects/`；
   - **二進位素材**（`.mesh` / `.texture` / `.dds` / `.cas` / `.spr` / `.wav` / `.mp3`）進 `asset-vault/objects/`；
   - **大小戰術兵牌**（`#unit.tga` / `unit_info` `_info.tga`）於萃取／入庫時獨立標記為 **`derived_unit_card`** 並單獨存放於 `asset-vault/unit_cards/`（由 `m2ex-data-vault` 索引標記）。未來合成 Mod 改由 `m2tw-studio` 固定視角／距離／打光無頭自動拍攝產生，故生成新 Mod 時可直接剔除入庫兵牌，僅於 `reconstruct --mode raw` 還原原版／老 Mod 時取用。
2. **來源優先序與原版先行原則**：
   - **嚴格優先順序**：**`vanilla`（原版） > `official_dlc`（官方 DLC） > `third_party_mod`（第三方 Mod）**。
   - **原版先行 Debug 基準（本階段鎖定 `vanilla@m2tw`）**：現階段捨棄所有非原版／DLC／第三方 Mod 資料，100% 專注於 `vanilla@m2tw` 鎖定架構與正確性；`vanilla@m2tw` 衝突覆蓋嚴格遵循 M2TW 引擎載入順序：**`loose data/ > data_4.pack > data_3.pack > data_2.pack > data_1.pack > data_0.pack`**，僅保留最終勝出之有效資產／紀錄。
3. **版權驗證狀態與可匯出版權申明（Copyright Manifest）**：
   - `vanilla` 與 `official_dlc` 預設具備已驗證版權狀態（`verified_vanilla` / `verified_dlc`）。
   - `third_party_mod` 素材在未經人工考古補入原作者授權前，狀態一律標為 `unverified`，僅記錄該 `sha256` 曾於哪些模組被引用（`observed_in_mods`）。
   - 任何合成 Mod 產出時，編譯器皆可匯出一份 **`copyright_manifest.json`（及可讀 `.md`）**，每筆紀錄須包含 `sha256`、`source_tier`、`copyright_status`、`observed_in_mods`、**`generated_at`（檔案生成／mtime 日期）**、**`mod_declared_credits`（原模組附帶之授權／致謝／README 聲明）** 與 **`imported_mod_filename`（匯入 Mod 之檔名／壓縮包名）**。
4. **可逆索引（`indexes/<mod>@<ver>.json`）**：記錄每個檔案的匯出相對路徑、`vault`、`sha256`、`size`、`source_tier`、`patch_of` 血統鏈（支援 `--from-packs` 官方 `.pack` 純索引供回退驗證）。
5. **消化流程**：`factory ingest <src> --name --ver --tier <vanilla|official_dlc|third_party_mod> [--dry-run] [--commit] [--purge] [--patch-of]`；支援 `remove-mod`（具專案引用保護）與 `gc`（孤兒回收）。

---

## 3. M2TW 三層資料模型（3-Tier Data Model）與資產原子

為完整涵蓋 M2TW 所有資料型態並確保可無損重組，資料模型劃分為**三層**：

### Tier 1｜不可再分割的原子素材（Atomic SHA-256 Assets）
以位元組內容計算 `sha256` 作為唯一主鍵，搭配來源紀錄與版權認證存入 CAS 與索引：

| 原子 `kind` | M2TW / M2EX 實例 | 備註 |
| :--- | :--- | :--- |
| `geometry` | 士兵／坐騎本體 `.mesh` | 含 Rig 簽章（`max_bone`、頭骨/武器骨位）供相容性檢查 |
| `weapon_part` | 武器／盾牌／隨身配件 submesh（`primaryactive*`、`shield*`、`quiver` 等） | 連同壓縮頂點緩衝獨立抽出與 `sha256` 去重 |
| `surface` | 漫反射貼圖 `.texture`（48B + DDS，如 `*_hre.texture`、`*_diff.texture`） | 勢力色塊／徽章／外觀貼圖，AI 換皮主要替換目標 |
| `normal_map` | 法線與光澤貼圖 `*_normal.texture` / `*_norm.texture` | **RGB 通道＝Normal 法線、Alpha 通道＝Gloss 鏡面反光強度** |
| `sprite` | `.spr`（如 `unit_sprites/*_sprite.spr`） | **遠距 LOD 紙片精靈（Billboard Sprite），非骨架** |
| `skeleton` | `descr_skeleton.txt` 骨架定義與 `_skeletons/*.cas` | 動作骨架階層（如 `MTW2_Slow_2HSwordsman`） |
| `animation` | `.cas` 動作檔 | 與 `skeleton` 具 `compatible_with` 邊 |
| `script_template` | 可參數化腳本模板（`.nut` 模組或解析後之原版／Mod 腳本模板） | 抽離數值參數後的純邏輯模板，以 `sha256` 存檔 |
| `derived_unit_card` | `#unit.tga`、`_info.tga` | 獨立標記與存放於 `asset-vault/unit_cards/`，生成新 Mod 時可剔除 |

### Tier 2｜可透過記錄聚合產生的關聯（`sha256 <-> sha256` Relations）
以純 **`sha256 <-> sha256`** 邊與可重複利用的關聯／組裝邏輯物件儲存於資料庫，由編譯器（Compiler）輸出為 `battle_models.modeldb` 等引擎檔案：
- **Edge 關係**：`uses`、`compatible_with`、`derived_from`、`variant_of`、`binds_normal`（漫反射 `sha256` 綁定法線 `sha256`）、`binds_sprite`、`has_attachment`。
- **Assembly**：引擎專屬組裝描述（M2TW 為 `battle_models.modeldb` 區塊），內部全數引用 `sha256`，僅於編譯輸出時映射為引擎路徑。

### Tier 3｜結構化數值與可調參數（Structured Tunables & Config Parameters）
補齊「不可單純視為二進位原子、亦非資產間拓撲關係」的**第三類資料**——純數值設定與抽離後的腳本參數（`config_records` + `mod_record_refs`）：
- **真相／快取分層**：CAS 位元組、`indexes/<mod_id>.json`、`project.yaml` 為事實來源；`m2ex-data-vault/db/factory.db` 為衍生查詢快取（`.gitignore`，隨時可由 `factory db rebuild` 重建）。
- **結構化條目去重與來源追蹤**：
  - `factory db rebuild` 將純數值／設定檔（`descr_mount.txt`、`descr_skeleton.txt`、`battle_models.modeldb`、`export_descr_unit.txt`、`EDB` 等）及**腳本抽出參數**正規化為 JSON，計算 `record_sha256 = canonical_sha256({"kind", "key", "doc"})` 存入 `config_records`。
  - `mod_record_refs(mod_id, rel_path, kind, record_key, record_sha256, source_file_sha256)` 記錄各模組引用版本，支援反查共用與差異。
  - 合成器與編譯器直讀 `factory.db`（Tier 1 模板 + Tier 2 關聯 + Tier 3 參數），即可完美重新合成原始或自訂 Mod。

### 3.4 修訂版 `factory.db` Schema 與重洗遷移規則（Clean-Wash Migration）

1. **核心資料表結構（Pure `sha256` 主鍵與外鍵）**：
   - **Tier 1 原子表 `assets`**：
     - `sha256 TEXT PRIMARY KEY`、`vault TEXT NOT NULL`（`asset-vault` / `m2ex-data-vault`）、`size INTEGER NOT NULL`
     - `role_tag TEXT NOT NULL`（`geometry | weapon_part | surface | normal_map | sprite | skeleton | animation | script_template | derived_unit_card | static_ui | audio` — 明確隔離 `derived_unit_card` 與 `script_template`）
     - `source_tier TEXT NOT NULL`（優先權：`vanilla` > `official_dlc` > `third_party_mod`）
     - `copyright_status TEXT NOT NULL`（`verified_vanilla | verified_dlc | verified_third_party | unverified`）、`attribution TEXT`
   - **來源引用表 `asset_mod_refs`**：`(sha256, mod_id, export_rel_path, is_primary)` — 僅記錄外顯匯出路徑與被哪些 Mod 引用（`observed_in_mods`），**禁止以 `export_rel_path` 作為內部關聯鍵**。
   - **Tier 2 關聯表 `asset_relations`**：
     - `relation_sha256 TEXT PRIMARY KEY`、`src_sha256 TEXT NOT NULL`、`dst_sha256 TEXT NOT NULL`、`rel_type TEXT NOT NULL`（`uses | compatible_with | derived_from | variant_of | binds_normal | binds_sprite | has_attachment`）、`meta_json TEXT`（純 `sha256 <-> sha256` 邊）。
   - **Tier 3 數值與腳本參數表 `config_records` & `mod_record_refs`**：
     - `config_records(record_sha256 TEXT PRIMARY KEY, kind TEXT NOT NULL, record_key TEXT NOT NULL, doc_json TEXT NOT NULL, source_tier TEXT NOT NULL)`（涵蓋 EDU、EDB、`descr_mount`、`descr_skeleton`、`script_params` 等）。
     - `mod_record_refs(mod_id, rel_path, kind, record_key, record_sha256, source_file_sha256)`。
2. **重洗遷移規則（Migration Rule）**：
   - **不可變二進位 CAS 保留**：`asset-vault/objects/` 中既有的 `vanilla@m2tw` 不可變二進位 `sha256` 檔案可直接保留（無須重算下載），**非原版之二進位物件須執行 GC 清除**（`derived_unit_card` 依新規搬移／標記至 `asset-vault/unit_cards/`）。
   - **索引與資料庫強制重洗**：既有的 `m2ex-data-vault/indexes/`、`catalog/` 與 `db/factory.db` **必須全數清空**，並依新版 Schema 僅從 `vanilla@m2tw` 重新執行 `ingest` 與 `db rebuild` 完成乾淨重建。

---

## 4. `core/` vs `adapters/` 邊界與雙軌 Schema 閘門

- **目錄規劃（M0–M5 遷移）**：
  - `factory/core/`：引擎無關（CAS、DB、圖層、Schema 檢查、i18n），**測試強制禁止 `import adapters`**。
  - `factory/adapters/m2ex/`：M2EX 專屬（二進位解析器、`unit_compiler`、`convert`、`validate`、Squirrel 後端）。
  - 預留 `GameAdapter` 介面：`engine_id`、`capabilities`、`format_id` 註冊表、中立 `UnitIR` 與 `RuleSpec`；未來可擴充 `RTWRAdapter` / `RTWAdapter`（現階段不提前實作解析器）。
- **雙軌驗證（`factory/schema_check.py`）**：權威規則定義於 `schema/`（JSON Schema + CUE 鏡像），以零依賴 Python 檢查器作為 Ingest/Build 閘門，並支援 `cue` CLI 檢驗。

---

## 5. 次要資產域定義（Secondary Asset Domains Registry）

除兵種（`unit_models`）、建築（`models_building` / `EDB`）、戰役（`world`）、語音（`sounds`）與 UI 美術（`loading_screen` / `menu` / `ui_icon` / `ui_hd`）外，其餘所有原版與 Mod 目錄皆納入統一的 **SHA-256 次要資產域註冊表（`orchestrator/asset_domain_registry.py`）**，支援檢索、SHA-256 替換覆蓋、匯出重建與版權清冊追蹤：

| 資產域（`domain`） | 涵蓋 `data/` 路徑 | 主要子類型（`sub_type`） | 對應 `db.py` 分類 |
| :--- | :--- | :--- | :--- |
| **`settlements`** | `data/settlements/**`, `data/blockset/**` | `.world` / `.worldpkgdesc` 城市佈局與積木區塊 | `settlement_layout` / `geometry` |
| **`strat_models`** | `data/models_strat/**`, `data/banners/**`, `data/models_off_map/**`, `data/models/**` | 戰略人物模型、3D 派系旗幟與徽章貼圖 | `geometry` / `surface` / `animation` |
| **`siege_engines`** | `data/siege_engines/**` | 攻城器械模型、動畫與貼圖 | `geometry` / `surface` / `animation` |
| **`environment`** | `data/terrain/**`, `data/vegetation/**`, `data/new_vegetation/**`, `data/battlefield/**`, `data/models_terrain_blocks/**`, `data/models_landscape/**`, `data/overlaytextures/**`, `data/textures/**` | 地形材質、植被、戰場物件與地表疊加貼圖 | `surface` / `geometry` / `config` |
| **`lighting_fx`** | `data/globallighting/**`, `data/shaders/**`, `data/models_effects/**`, `data/cameras/**` | 全域打光表、`.fx/.vsh/.psh` Shader、特效與鏡頭 | `shader` / `config` / `geometry` |
| **`media_fonts`** | `data/fmv/**`, `data/cursors/**`, `data/fonts/**` | `.bik` 過場動畫、`.cur` 游標與字型檔 | `fmv` / `cursor` / `font` |

### 5.1 替換與重建合約
- 所有次要資產皆以 `rel_path`（小寫正規化）對應 `source_sha256` 與可選之 `replacement_sha256`（64 字元 SHA-256）。
- `mod_exporter.py` 於匯出完整規格時同步記錄 `asset_domains`，於編譯重建時套用 `asset_domain_overrides` 並從 CAS 複製對應二進位物件，同時寫入版權聲明清冊（`copyright_manifest`）。
- 透過 Web API（`GET/POST/DELETE /api/asset-domains`）與 `/asset-domains` 頁面提供查詢、替換與還原（`demo` 唯讀模式封鎖寫入）。
