# M2EX-Mod-Factory — 目前已完成規格與功能總覽（Web Gemini 交接文件）

> **更新時間**：2026-11-29  
> **定位**：Medieval II: Total War / M2EX 模組工廠平台（Monorepo），涵蓋「CAS 雙倉與結構化資料庫」、「子專案 1：紙娃娃與 3D 資產合成器」、「子專案 2：Mod 產生器與一鍵轉檔」、「子專案 3：M2EX 戰役機制與模擬器」。  
> **驗證狀態**：`python -m unittest discover -s tests -v` **38 項測試全數通過**；`factory db rebuild` 實測成功。

---

## 1. 系統架構與目錄分層

| 層級 | 路徑 | 職責 |
| :--- | :--- | :--- |
| **Layer 1：工廠引擎** | `D:\M2TW_Dev\M2EX-Mod-Factory\` | Python 3.11+ 核心（`factory/`）、FastAPI + 純離線 WebGL 介面（`gui/`）、規則定義（`schema/`）、規格文件（`docs/`） |
| **Layer 2：純文字與索引倉** | `D:\M2TW_Dev\m2ex-data-vault\` | `indexes/<mod>@<ver>.json`、純文字 CAS（`objects/`）、`db/factory.db`（SQLite 衍生查詢庫） |
| **Layer 3：二進位素材倉** | `D:\M2TW_Dev\asset-vault\` | `.mesh` / `.texture` / `.dds` / `.tga` / `.cas` 去重 CAS 池、字型與雲端分卷備份 |
| **Layer 4：魔改專案** | `D:\M2TW_Dev\projects\<name>\` | `project.json`、`profiles/`、`layers/`（各層增量覆寫，嚴禁直接修改原版檔案） |

---

## 2. 資料庫與 CAS 內容定址（`factory/db.py`）

### 2.1 雙層去重：檔案級 CAS ＋ 結構化條目級 CAS
1. **檔案級 CAS（`mods`, `blobs`, `files`）**
   - 支援官方 `.pack` v3 免解壓索引與按需採集（`factory/pack_harvest.py`、`harvest-official`）。
   - 目前資料庫實測規模：`10` 個索引模組、`81,899` 個去重 `blobs`、`192,069` 筆 `files`（去重率 `2.345x`）。
2. **結構化設定條目去重與來源追蹤（`config_records`, `mod_record_refs`）**
   - `factory db rebuild` 會將遊戲純文字設定檔拆解為單筆正規化 JSON，並以 `canonical_sha256` 去重存入 `config_records`；同時以 `mod_record_refs(mod_id, rel_path, kind, record_key, record_sha256, source_file_sha256)` 追蹤每個模組使用哪一版數值，支援 `query_config_provenance()` 跨模組差異比對。
   - 目前資料庫實測條目數：
     - `edu` (`export_descr_unit.txt`)：`1,968` 組唯一雜湊（`2,205` 筆模組引用）
     - `modeldb` (`battle_models.modeldb`)：`3,972` 組唯一雜湊（`6,474` 筆模組引用）
     - `mount` (`descr_mount.txt`)：`83` 組唯一雜湊（`101` 筆模組引用）
     - `skeleton` (`descr_skeleton.txt`)：`385` 組唯一雜湊（`655` 筆模組引用）
3. **資產原子與相容圖（`atoms`, `atom_edges`, `units`）**
   - 實測：`8,291` 個 `atoms`、`2,335` 條 `compatible_with` 邊、`1,705` 個已評級 `units`（Mesh `S/A/B/C` 與 Skin `A/B/C`）、`915` 筆驗證紀錄。

---

## 3. 二進位解析器與核心模組（`factory/`）

| 模組 | 已完成功能 |
| :--- | :--- |
| `factory/parsers/packfile.py` | M2TW `.pack` v3 Little-Endian 標頭與 LZO1X-1 區塊解壓與單檔抽取 |
| `factory/parsers/mesh.py` | `.mesh` SoA 緩衝解析（Positions / Normals / UVs / BoneWeights / BoneIndices）、Rig 骨骼分類（`humanoid_std`、`humanoid_ext`、`non_humanoid_mount` 等）、Submesh 角色分類（`body` / `weapon_kit` / `cosmetic_attachment`） |
| `factory/parsers/cas_anim.py` | `_skeletons/*.cas` 骨骼階層（`world_pos` / `inv_bind`）解析、`pack.dat` 關鍵影格四元數解碼（`nframes × nbones`）、`descr_skeleton.txt` 槽位解析與 hit events 驗證 |
| `factory/parsers/modeldb.py` | `battle_models.modeldb` 解析（含 `Body` / `AttachmentSet` 雙貼圖槽、`MTW2_*|fs_*` 骨架綁定） |
| `factory/parsers/mount.py` | `descr_mount.txt` 解析（`rider_offset`、`y_offset`、`class`、`model` 等數值） |
| `factory/parsers/edu.py` | `export_descr_unit.txt` 解析（兵種屬性、武器、坐騎、勢力歸屬） |
| `factory/parsers/quality.py` | `.mesh` 面數與 `.texture` 解析度雙維度評級（`S/A/B/C`） |
| `factory/composer.py` | 武器／盾牌／配件 Submesh 抽出（`extract_mesh_parts`）、跨圖集自動合圖與 UV 重映射（`atlas_parts_and_remap_uvs`）、無損重組 `.mesh`（`reassemble_mesh_parts` / `build_m2tw_mesh_bytes`） |
| `factory/reskin.py` | `.texture` ↔ `.png` 雙向封裝、勢力色染色、`ug0/ug1/ug2` 升甲套件生成、32-bit `.tga` 兵種圖卡輸出 |
| `factory/convert.py` / `unit_compiler.py` / `validate.py` | 舊版 Mod 轉 M2EX 標準化重組（32-bit 衝突隔離、UTF-16 修補、靜態校驗）與 `units_spec.json` 編譯 |
| `factory/logistics_sim.py` / `mongol_ai_sim.py` / `schema_check.py` | 子專案 3 後勤／蒙古機制規格驗證與模擬器（支援上／下馬成對檢查、稅收分配、AI 重整與城堡優先邏輯） |

---

## 4. 已整合 Web GUI 與紙娃娃 3D 系統（`gui/api.py`, `gui/static/`）

伺服器啟動指令：`python -m factory gui --web --host 0.0.0.0 --port 8765`（同時支援本機與區網平板觸控操作）。

### 4.1 主頁統一導覽（`gui/static/index.html`）
1. **🏠 總覽與專案精靈**：統計面板、3 步驟建立專案、已消化 Mod 索引清冊、一鍵建置與啟動 M2EX。
2. **🛡 兵種工坊 (Unit Studio)**：全庫兵種篩選（Mesh/Skin 評級、來源 Mod、換皮潛力素體）、基底既有兵種微調（Base Overrides）、從任一兵種一鍵送入「紙娃娃 3D 合成與換皮」。
3. **📑 圖層與語系 (Layers)**：專案多圖層啟閉／順序管理與 i18n 語系設定。
4. **🧩 紙娃娃 3D 合成與換皮（整合 `/composer?embed=1`）**：
   - **Layer 1–2（外皮與升甲）**：切換主貼圖、`orig / ug0 / ug1 / ug2`、勢力色碼與染色強度，並支援 `💾 輸出 ug0/ug1/ug2 .texture 到目前專案`。
   - **Layer 3（武器／盾牌／本體零件）**：依武器類型（劍、槍矛、斧錘、弓、十字弓、火槍、盾牌、箭袋）或「相容士兵本體」即時挑選並執行跨圖集 3D 合圖預覽（`/api/composer/preview3d`）。
   - **Layer 4（獨立坐騎與遊戲級對位）**：獨立坐騎縮圖牆與「步戰（卸下坐騎）」按鈕；依 `config_records (kind='modeldb')` 精準載入該坐騎的專屬貼圖與多勢力塗裝下拉選單；依 `config_records (kind='mount')` 的 `rider_offset` 加上坐騎根骨骼座標（`bones[0].world_pos`）精準對位騎士（例如馬匹 `(0, 0.38, 0.70)`、駱駝 `(0, 0.60, -0.23)`）。
   - **Layer 5（即時 WebGL 骨架動畫）**：載入並同步播放騎士（`MTW2_*`）與坐騎（`fs_heavy_horse` / `fs_camel`，含 `fs_horse` 槽位繼承回退）關鍵影格動畫。
   - **📥 原版/DLC 素材採集子分頁**：Dry-Run 掃描與按需抽取官方 `.pack` 內的 `.mesh` / `.texture`。
5. **📦 Inbox 消化與轉 M2EX**：支援遠端 URL 下載（嚴守安全不繞過 Cloudflare）與舊 Mod 一鍵轉 M2EX。
6. **⚙ 路徑、字型與雲端備份**：環境檢查（`doctor`）、字型設定、CAS 孤兒回收（`gc`）與增量分卷備份。

---

## 5. 尚未實作／後續規劃重點（Next Backlog）

1. **紙娃娃輸出落地寫入專案圖層**：目前紙娃娃已完成「即時 3D 合成預覽 + `ug` 貼圖匯出專案」，下一步可將合成後的 `.mesh` + 合圖 `.texture` + `modeldb` / `EDU` 條目直接一鍵寫入專案 `layers/02_custom_units/`（並支援上／下馬成對輸出）。
2. **「相容士兵本體」依 `rig_family` 自動篩選**：後端 `/api/composer/parts` 已支援 `rig_family` 參數，前端切到 `body` 分頁時可自動帶入當前兵種骨架家族以過濾不相容模型。
3. **擴充全遊戲純文字設定入庫與編譯回寫**：將 `export_descr_buildings.txt` (EDB)、`descr_strat.txt`、`descr_regions.txt`、`descr_sm_factions.txt` 與 `strings.bin` 納入 `config_records` / `mod_record_refs`，並實作由 DB 直接重新編譯產出 `.txt` 的管線。
4. **M2EX Squirrel 戰役腳本整合**：將子專案 3（後勤／蒙古 AI 模擬器）輸出接進 `m2ex_runtime` 戰役腳本。
