# `factory/__init__.py` 說明文件

- **原始碼路徑**：`factory/__init__.py`
- **所屬層級**：Layer 1 核心引擎套件初始化
- **外部依賴**：無（純 Python）

## 職責與內容
宣告 `factory` 為可匯入之 Python 套件，並提供單一版本常數：
- `__version__ = "0.5.0"`：供 CLI、API 狀態查詢與打包工具（`pyproject.toml`）對齊目前工廠版本。

## 維護注意事項
每次發佈新里程碑版本（如 `v0.6.0`）時，需同步更新 `factory/__init__.py`、`pyproject.toml` 與 `gui/api.py` 的版本號。
