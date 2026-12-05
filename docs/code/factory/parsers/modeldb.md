# `factory/parsers/modeldb.py` 說明文件

- **原始碼路徑**：`factory/parsers/modeldb.py`
- **所屬層級**：Layer 1 `battle_models.modeldb` Boost 文字檔解析器
- **外部依賴**：無（標準庫 `re`, `pathlib`）

## 1. 設計原理
`battle_models.modeldb` 採 Boost `serialization::archive 3` 文字序列化格式，一個大型 Mod 的檔案可達數十萬行。本模組以三行結構特徵定位每個模型區塊起點：
1. 第 `i` 行：`<expected_len> <name>` 且 `len(name) == expected_len`
2. 第 `i+1` 行：`<int> <int>`（LOD 標頭）
3. 第 `i+2` 行：可由 `_extract_len_path()` 成功擷取之 `unit_models/... | unit_sprites/... | models_unit/...` 資產路徑

### 含空格路徑與手改長度容錯（`_extract_len_path`）
- 歷史社群 Mod 常見含空白字元的貼圖路徑（例如 `68 unit_models/AttachmentSets/Final European CB Gun_russia_diff.texture`）。
- 演算法優先依 Boost 前綴整數 `expected_len` 精確切片並檢查副檔名（`.mesh`/`.texture`/`.dds`/`.tga`/`.spr`）；若遇人工編輯造成的 off-by-1 長度偏差，則自動回退至副檔名正則 `_ASSET_EXT_RE` 完整擷取，不再因空白字元截斷。

### 資產自動分類（含雙貼圖槽）
找到所有區塊 `[start_line, end_line]` 後（可供 `unit_compiler.py` 原封不動跨 Mod 移植單一模型區塊），內部路徑會自動分類為：
- `meshes`（`.mesh`）
- `textures`（所有漫反射 `.texture`/`.dds`/`.tga`）
- `att_textures`（路徑含 `attachmentset` / `_att.` / `_att_` 之武器與盾牌配件漫反射貼圖，供 WebGL 3D 雙貼圖槽渲染）
- `normals`（路徑含 `normal` / `_n.` / `_nm` / `_norm` 之法線貼圖）
- `sprites`（遠景精靈 `.spr`）
- `skeletons`（長度前綴且以 `fs_` 開頭之動作骨骼名，如 `fs_pike`, `fs_musketeer`）

## 2. 公開函式 API
- `parse_modeldb_text(text: str) -> dict[str, dict[str, Any]]`（以小寫模型名為鍵，回傳 `name`, `start_line`, `end_line`, `meshes`, `textures`, `att_textures`, `normals`, `sprites`, `skeletons`）
- `parse_modeldb_file(path: Path) -> dict[str, dict[str, Any]]`
