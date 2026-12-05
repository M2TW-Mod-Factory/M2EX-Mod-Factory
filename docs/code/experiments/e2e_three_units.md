# `experiments/e2e_three_units.py` 說明文件

- **原始碼路徑**：`experiments/e2e_three_units.py`
- **性質**：端到端貫通實驗（可獨立執行：`python -m experiments.e2e_three_units`；同時被單元測試呼叫）
- **相依模組**：`db`, `canonical`, `config`, `ingest`, `schema_check`

## 1. 目的
以「**1 隊封建騎士 ＋ 1 隊下馬騎士 ＋ 1 門砲兵**」在拋棄式倉庫中驗證新資料層的完整鏈路。

## 2. 驗證項目（34 項）
| 面向 | 內容 |
| :--- | :--- |
| 入庫 | 索引寫成 v2 並通過 `core/index.schema.json`；`db rebuild` 的 blob 與檔案計數正確 |
| 確定性 ID | 鍵／陣列順序不影響 `unit_id`；下馬版衍生重複執行得相同 ID；衍生文件指向父 ID；ID 等於儲存文件的規範化 sha256 |
| Schema 閘 | 三單位通過 `unit_playable`；空動作集、畸形 sha256 被拒；引用未知 blob 屬完整性錯誤 |
| 配對規則 | 衍生下馬版通過；`upkeep` 不等、雙方皆可招募被拒；被拒配對不寫入資料庫 |
| `->>` 萃取 | 經 `v_units` 視圖與直接 `doc_json ->> '$.…'`；`json_each` 展開陣列 |
| 關聯反查 | 共用皮膚貼圖 → 反查出騎士與下馬騎士；檔案路徑與原子分類（`surface`）正確 |
| 推薦 | **動作集硬過濾**（不符者不出現、多動作缺一即空）＋**文化標籤加權計分** |
| 冪等 | 重複 `upsert` 得相同 ID、不新增；兩次重建主鍵集合一致 |

## 3. 已知限制
- 驗證使用 JSON Schema 軌道；`cue` CLI 未安裝（結果摘要含 `cue_cli.available`）。
- 「動作集」目前以骨骼名（`fs_*`）作為識別；真正的 `.cas` 動作檔原子將於 M2 加入。
