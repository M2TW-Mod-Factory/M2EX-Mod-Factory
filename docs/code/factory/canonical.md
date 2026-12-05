# `factory/canonical.py` 說明文件

- **原始碼路徑**：`factory/canonical.py`
- **所屬層級**：Layer 1 核心（引擎無關）
- **外部依賴**：無（標準庫 `hashlib`, `json`, `math`, `unicodedata`）

## 1. 設計原理
單位、組裝配方等「非檔案實體」沒有單一位元組檔案可雜湊，因此依 [doc 13 §5.0 R3](../../13_directory_and_data_model_v2_spec.md) 以**規範化 JSON 的 SHA-256**作為唯一 ID。規範化規則確保相同定義必得相同 ID：

| 規則 | 說明 |
| :--- | :--- |
| 鍵排序、無空白 | `sort_keys=True`、`separators=(",", ":")`、`ensure_ascii=False` |
| 字串 NFC | `e + 組合重音` 與 `é` 視為相同 |
| 數值固定格式 | 整數值浮點轉 `int`；其餘保留 10 位有效數字；拒絕 `NaN`/`Infinity` |
| 陣列順序保留 | 集合性質的陣列由呼叫端（`db.normalize_unit_doc`）先排序 |
| `exclude_keys` | 排除頂層揮發欄位（時間戳、來源 Mod 等） |

## 2. 公開函式
- `normalize(obj)`：回傳規範化後的結構。
- `canonical_json(obj, exclude_keys=())`：回傳規範化 JSON 字串。
- `canonical_sha256(obj, exclude_keys=())`：回傳 64 位小寫十六進位雜湊。
