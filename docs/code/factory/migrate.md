# `factory/migrate.py` 說明文件

- **原始碼路徑**：`factory/migrate.py`
- **所屬層級**：Layer 1 核心（M0/M1 資料層遷移工具）
- **外部依賴**：無（標準庫；快照步驟呼叫系統 `git`）

## 1. 設計原理
依 [doc 13 §7](../../13_directory_and_data_model_v2_spec.md) 的遷移階段，並遵守「保留 CAS 物理資產池、不重算 SHA-256」的決策：

| 函式 | 階段 | 說明 |
| :--- | :-: | :--- |
| `preflight_cas(config)` | M0 | 只檢查每個索引物件**存在且大小一致**（`stat`，不重新雜湊）；官方 `.pack` 純索引（物件本來就不在 CAS）自動略過 |
| `snapshot_vault(config, tag)` | M0 | 在私有資料倉提交現況並打標籤（預設 `pre-v2-migration`），使 M1 可回退 |
| `migrate_indexes_to_v2(config, commit)` | M1 | 為 v1 索引**新增** `schema_version: 2` 與 `engine: "m2ex"`，並將 `schema` 改為 `m2ex-mod-index/v2`；絕不改動 `files`。預設 Dry-Run；原子替換寫入；可重複執行（已升級者略過） |

## 2. CLI
`factory migrate preflight` / `factory migrate snapshot [--tag]` / `factory migrate indexes [--commit]`。
