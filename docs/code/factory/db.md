# `factory/db.py` 說明文件

- **原始碼路徑**：`factory/db.py`
- **所屬層級**：Layer 1 核心（衍生 SQLite 查詢層）
- **外部依賴**：無（標準庫 `sqlite3`，需 SQLite ≥ 3.38 以使用 `->>`）
- **相依模組**：`canonical`, `cas`, `config`, `schema_check`, `catalog`（過渡期單位來源）

## 1. 設計原理
`m2ex-data-vault/db/factory.db` 是**可隨時整庫重建的衍生快取**，不進 Git。採「薄關聯骨架＋厚 JSON 文件」（[doc 13 §5.3](../../13_directory_and_data_model_v2_spec.md)）：
- **主鍵一律為 sha256**：`blobs`、`atoms`；單位 `unit_id` = 規範化身分文件的 sha256。
- **身分文件與揮發資料分離**：`units.doc_json`（身分，決定 ID）與 `units.quality_json`（`mesh_grade` 等會重算的指標，不影響 ID）。
- **關係不放文件內**：`unit_atoms`、`unit_pairs`、`unit_sources`、`atom_edges` 為實體表。配對放文件內會造成 ID 循環。
- **`v_units` 視圖**：以 `->>` 展開常用 JSON 路徑（`unit_key`、`mount`、`upkeep`、`mesh_grade`…）。

## 2. 資料表
`meta`, `mods`, `blobs`, `files`, `atoms`, `atom_edges`, `assemblies`, `units`, `unit_sources`, `unit_atoms`, `unit_pairs`, `projects`, `layers`, `layer_overrides`, `validations`，視圖 `v_units`。

## 3. 主要函式
| 函式 | 說明 |
| :--- | :--- |
| `connect(config, path=None, readonly=False)` | 開啟連線（外鍵開啟；唯讀使用 URI `mode=ro`） |
| `rebuild_db(config, db_file=None, include_catalog_units=True)` | 刪除並由 `indexes/*.json` 重建 `mods/blobs/files`；再由過渡期 `units_catalog.json` 匯入單位（每筆過 `core/unit.schema.json`，未過者寫入 `validations` 並略過）。同一 sha256 出現在不同 vault 時記錄 `blob.vault_conflict` 警告 |
| `normalize_unit_doc(doc)` / `unit_id_of(doc)` | 集合性陣列排序後計算 ID |
| `derive_dismounted_doc(mounted, anim_set, keep_atoms)` | 確定性衍生下馬版（`unit_key` 加 `_dismounted`、無坐騎、不可招募、`derived_from` 指向父 ID）；重複衍生得相同 ID（冪等） |
| `upsert_unit(conn, doc, mod_id, quality, schema_name)` | 驗證→規範化→`INSERT OR IGNORE`；回傳 `(unit_id, created, issues)`；引用未知 blob 會拋 `ValueError` |
| `link_pair(conn, mounted_id, foot_id)` | 以儲存的文件檢查配對規則後寫入 `unit_pairs` |
| `stats`, `reverse_lookup(sha256)` | 計數與去重統計；反查「誰使用此物件」（檔案路徑、原子、單位） |
| `recommend_assets(anim_set, culture_tags, culture_weights, limit)` | **硬過濾**：候選動作集必須包含全部所需動作；**軟計分**：文化標籤加權重合；平手依 `mesh_grade` 再依 `unit_id` |

## 4. 過渡期說明
單位目前由既有 `catalog/units_catalog.json` 匯入（它本身由 CAS 衍生）。M2 將改為由各索引內的 EDU／modeldb 直接推導，屆時移除此依賴。
