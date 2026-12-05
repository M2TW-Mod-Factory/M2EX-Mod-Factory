# `factory/cas.py` 說明文件

- **原始碼路徑**：`factory/cas.py`
- **所屬層級**：Layer 1 內容尋址儲存（Content-Addressable Storage, CAS）原語
- **外部依賴**：無（標準庫 `hashlib`, `os`, `shutil`, `pathlib`）

## 1. 設計原理
CAS 的核心精神是「**以檔案內容的 SHA-256 雜湊值作為唯一檔名**」：
- 物件存放路徑採 2 碼前綴分片（類似 Git objects）：`<objects_root>/<sha256[:2]>/<sha256>`，避免單一資料夾塞入數十萬個檔案導致檔案系統效能崩潰。
- **跨 Mod 零重複儲存**：無論 10 個不同 Mod 裡有多少相同的原版或共享 `.mesh`、`.texture`、`.wav`，只要 SHA-256 相同就只存 1 份實體檔案。
- **原子寫入（Atomic Write）**：`store_object()` 先複製到同目錄的 `.{digest}.{pid}.tmp` 暫存檔，完成後再呼叫 `os.replace()` 原子改名；即使中途斷電或中斷，CAS 庫內也絕不會出現寫一半的壞檔。

## 2. 雙倉分流與忽略規則常數
- **`DATA_EXTENSIONS`**：`.txt`, `.cfg`, `.xml`, `.json`, `.yaml`, `.yml`, `.ini`, `.csv`, `.lua`, `.nut`, `.bat`, `.cmd`, `.py`, `.md`, `.modeldb`, `.strings`, `.sql`, `.gitignore`。
- **`MAX_DATA_FILE_BYTES = 25 MB`**：防止超大文字檔誤進 Git 倉庫。
- **`IGNORED_FILENAMES`**：`thumbs.db`, `desktop.ini`, `.ds_store`, `map.rwm`, `system.log.txt`。
- **`IGNORED_EXTENSIONS`**：`.log`, `.tmp`, `.bak`, `.dmp`。
- **`IGNORED_TOP_DIRS`**：`saves`, `logs`, `.git`, `__pycache__`。
- **`HASH_CHUNK_BYTES = 1 MB`**：串流雜湊緩衝區大小，避免讀取大檔時記憶體飆升。

## 3. 公開函式 API
| 函式 | 簽章與功能 |
| :--- | :--- |
| `sha256_file(path)` | 以 1 MB 分塊串流計算檔案 SHA-256 十六進位字串 |
| `should_ignore(rel_posix)` | 判斷相對 POSIX 路徑是否為執行期垃圾檔（如 `map.rwm`、存檔、日誌） |
| `classify_vault(rel_posix, size_bytes)` | 依副檔名與 25 MB 門檻回傳 `"data"`（進 Git 文字倉）或 `"media"`（進本機媒體倉） |
| `object_path(objects_root, digest)` | 計算分片物件路徑 `<objects_root>/<digest[:2]>/<digest>` |
| `store_object(src, objects_root, digest)` | 若物件不存在或大小不符則原子複製入庫；回傳 `True`（新寫入）或 `False`（已去重跳過） |
| `verify_object(objects_root, digest, expected_size=None)` | 檢查檔案存在、大小相符且重新計算 SHA-256 完全一致（`--purge` 刪檔前的最後防線） |

## 4. 維護注意事項
- `verify_object()` 是確保 `ingest --purge` 絕對不會誤刪資料的關鍵校驗原語，修改時務必維持完整重新雜湊，不可改為僅比對檔案大小。
