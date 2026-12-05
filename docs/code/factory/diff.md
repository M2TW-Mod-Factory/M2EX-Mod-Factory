# `factory/diff.py` 說明文件

- **原始碼路徑**：`factory/diff.py`
- **所屬層級**：Layer 1 Mod 版本差異比對（`factory diff`）
- **相依模組**：`config`, `reconstruct.load_mod_index`

## 1. 設計原理
由於每個版本的 Mod 索引 JSON 已記錄所有檔案的相對路徑、倉別（`data`/`media`）與 SHA-256，比對兩個大型 Mod 版本（例如 `1648@2.0` vs `1648@2.1`）**完全不需讀取任何實體檔案**，在毫秒等級即可精確產出：
- `added`：僅存在於新版本的路徑
- `removed`：被新版本刪除的路徑
- `modified_data`：兩版皆有但 SHA-256 改變的文字／腳本設定檔
- `modified_media`：兩版皆有但 SHA-256 改變的二進位模型／貼圖／音效檔
- `unchanged_count`：完全未變動的檔案數

## 2. 資料結構與函式 API
- `DiffReport`：上述 5 個欄位加上 `from_mod`, `to_mod`，支援 `to_dict()`。
- `diff_mod_indexes(mod_a, mod_b, config) -> DiffReport`：純記憶體集合運算，零磁碟寫入。
