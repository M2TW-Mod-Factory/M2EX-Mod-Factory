# `factory/config.py` 說明文件

- **原始碼路徑**：`factory/config.py`
- **所屬層級**：Layer 1 全域路徑與設定管理
- **外部依賴**：無（僅用標準庫 `dataclasses`, `json`, `os`, `pathlib`）

## 1. 設計原理
為了讓公開引擎倉庫（`M2EX-Mod-Factory`）**完全不寫死任何個人磁碟路徑（如 `D:\M2TW_Dev` 或 `E:\SteamLibrary`）**，所有外部倉庫與遊戲目錄一律透過 `FactoryConfig` 動態載入。

### 設定載入優先順序（`FactoryConfig.load()`）
1. CLI 明確傳入的 `--config <path>`
2. 環境變數 `M2EX_FACTORY_CONFIG`
3. 倉庫根目錄的 **`factory.config.local.json`**（已列於 `.gitignore`，專存本機路徑）
4. 倉庫根目錄的 `factory.config.example.json`（公開範本）
5. 內建預設值 `FactoryConfig.default()`（以 `M2EX_DEV_ROOT` 或倉庫上一層目錄為根）

## 2. 資料結構：`FactoryConfig`（不可變 `@dataclass(frozen=True)`）
| 欄位 | 型別 | 說明 |
| :--- | :--- | :--- |
| `factory_root` | `Path` | `M2EX-Mod-Factory` 引擎根目錄 |
| `data_vault` | `Path` | Private Git 文字倉（`m2ex-data-vault`） |
| `media_vault` | `Path` | 本機去重媒體倉（`asset-vault`） |
| `inbox_dir` | `Path` | 待消化外部 Mod 投放區（`inbox`） |
| `projects_dir` | `Path` | 私人專案根目錄（`projects`） |
| `game_root` | `Path \| None` | *Medieval II* 遊戲本體目錄（內含 `packs/`、`mods/`） |
| `m2ex_exe` | `Path \| None` | `M2EX.exe` 執行檔完整路徑 |
| `workers` | `int` | 預設多執行緒併發數（預設 `8`） |
| `min_grade_a_texture_px` | `int` | Skin A 最低貼圖解析度門檻（預設 `1024`） |
| `min_grade_b_texture_px` | `int` | Skin B 最低貼圖解析度門檻（預設 `512`） |
| `config_source` | `Path \| None` | 實際讀取的設定檔來源路徑 |

## 3. 主要方法與衍生屬性
- `FactoryConfig.from_file(config_path)`：讀取 JSON 並將所有非空路徑正規化為絕對路徑（`.resolve()`）。
- `to_dict()`：輸出 `schema: "m2ex-factory-config/v1"` 格式字典供 CLI `--json` 與 GUI `/api/status` 使用。
- `save_local(target_path=None)`：儲存至 `factory.config.local.json`，寫出前會移除動態欄位 `config_source` 與 `factory_root`。
- `ensure_dirs()`：一次建立 `indexes/`、`catalog/`、`data_vault/objects/`、`media_vault/objects/`、`cloud_backups/`、`inbox/`、`projects/`。
- 衍生屬性：`indexes_dir`、`catalog_dir`、`data_objects_dir`、`media_objects_dir`。

## 4. 維護注意事項
- 切勿將 `factory.config.local.json` 加入 Git 追蹤。
- Linux 與 Windows 皆透過 `pathlib.Path` 處理路徑，故設定檔只需填寫該作業系統對應路徑即可跨平台運作。
