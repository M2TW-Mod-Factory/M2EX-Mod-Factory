# `factory/catalog.py` 說明文件

- **原始碼路徑**：`factory/catalog.py`
- **所屬層級**：Layer 1 語意兵種目錄補全與雙維度 CAS 重算（`factory catalog enrich`）
- **相依模組**：`cas`, `config`, `reconstruct`, `parsers.edu`, `parsers.mesh`, `parsers.modeldb`, `parsers.quality`

## 1. 設計原理
當新 Mod 支解進 CAS 後，透過本模組可**完全不重新解壓或碰觸 Steam 原始檔**，直接從本機 CAS 物件高速補全 `m2ex-data-vault/catalog/units_catalog.json`（升級至 `m2ex-units-catalog/v3`）：
1. **依 `source_mod` 分組快取**：每個 Mod 只從 CAS 讀取一次 `EDU`、`battle_models.modeldb`、`export_units.txt`；對 `.mesh` 與 `.texture` 另設 SHA-256 記憶體快取，避免多兵種共享模型時重複解碼。
2. **官方 `.pack` 回退查驗（`_load_official_fallback_paths`）**：彙整所有 `tier == "official_base"` 索引路徑，徹底解決像 `DLV_ext` 這類沿用原版 `.mesh`/貼圖的 Mod 被誤判為缺檔的問題。
3. **雙維度評級（`Mesh × Skin`）**：對每個兵種直接解析 LOD0 `.mesh` 單兵三角面數給出 `mesh_grade`（S/A/B/C），同時讀取貼圖尺寸與法線圖給出 `skin_grade`（A/B/C），並標記 `reskin_candidate`（`Mesh S/A + Skin B/C`）。
4. **圖卡精準配對**：優先比對該兵種第一所屬勢力的 `data/ui/units/<faction>/#<dict>.tga`，若無則退回任一勢力同名兵種卡，並同步收錄 `<dict>_info.tga`。

## 2. 主要函式 API
| 函式 | 說明 |
| :--- | :--- |
| `_decode_m2_text(raw)` / `_parse_text_kv(raw)` | 自動偵測 UTF-16LE / UTF-8 / CP1252 解析 `export_units.txt` 與 `expanded.txt` 的 `{key}value` 對照表 |
| `_read_cas_tex_dims(obj_p, orig_rel_low)` | 直接對無副檔名的 CAS 雜湊物件讀取 DDS / TGA 寬高 |
| `enrich_units_catalog_from_cas(config)` | 全庫補全數值、原名說明、TGA 圖卡 SHA-256 與雙維度 `Mesh×Skin` 評分，回傳統計字典 |
| `list_base_factions_and_mounts(mod_id, config)` | 從指定基底索引解析 `descr_sm_factions.txt`（使用 `(?m)^(?=faction\s+)` 容錯切分，搭配 `expanded.txt` 譯名）與 `descr_mount.txt` 全部坐騎名稱，供 GUI Unit Studio 動態渲染 |

## 3. 實測效能與維護注意事項
- 實測 1,208 個兵種（ROCSS + DLV_ext）全庫重算僅需數秒，產出 1,113 張 TGA 圖卡對應與精確面數統計。
- 若未來調整 `mesh_grade` 門檻，只需修改 `parsers/mesh.py` 後重新執行 `python -m factory catalog enrich` 即可全庫更新。
