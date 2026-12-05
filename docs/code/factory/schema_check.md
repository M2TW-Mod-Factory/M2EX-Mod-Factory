# `factory/schema_check.py` 說明文件

- **原始碼路徑**：`factory/schema_check.py`
- **所屬層級**：Layer 1 核心（入庫閘／建置閘的驗證引擎）
- **外部依賴**：無（標準庫）。`cue` CLI 為選用。

## 1. 設計原理
驗證規範集中於 `schema/`（見 [doc 12 §6](../../12_engine_abstraction_and_asset_atoms_spec.md)）：
- `schema/base.schema.json`：共用原語（`Sha256`、`EngineId`、`ModId`、`RelPath`、`Vault`、`Tag`），其他規範一律 `$ref` 引用，不得重複定義。
- `schema/core/*.schema.json`：引擎無關規範（`index`、`unit`、`unit_playable`）。
- 引擎專屬規範將置於 `schema/engines/<id>/`。

**現況（誠實說明）**：本機尚未安裝 `cue` CLI，因此目前「可執行的規範」是 **JSON Schema**，由本模組以純標準庫實作的子集驗證器執行。`cue_status()` 回報 CUE 是否可用；日後安裝後可加入 `.cue` 鏡像並以 `cue vet` 交叉驗證，兩條軌道並存。

## 2. 支援的 JSON Schema 子集
`type`（含多型別）、`enum`、`const`、`pattern`、`minLength`/`maxLength`、`minimum`/`maximum`、`required`、`properties`、`additionalProperties`、`items`、`minItems`/`maxItems`、`uniqueItems`、`$ref`（`檔名#/路徑`，相對 `schema/` 根目錄）、`allOf`。

## 3. 公開 API
| 函式 | 說明 |
| :--- | :--- |
| `validate(instance, schema_name, schema_dir=None) -> list[SchemaIssue]` | 空清單代表通過；`schema_name` 如 `core/unit.schema.json` |
| `check_dismount_pair(mounted, foot) -> list[SchemaIssue]` | 跨文件規則：同引擎、`upkeep` 相等（防下馬逃稅）、騎乘版必須有坐騎、步戰版不得有坐騎、恰好一方可招募 |
| `cue_status() -> dict` | `{available, path}` |
| `SchemaIssue(path, message, rule)` | `rule` 為機器可讀代碼（如 `pattern`、`minItems`、`pair.upkeep`） |

## 4. 為何配對規則不在 JSON Schema 內
配對涉及**兩份文件**的交叉比較，且關係不得存在於單位文件內（會造成雜湊循環），因此以 Python 規則實作，配對本身存於 `unit_pairs` 表。
