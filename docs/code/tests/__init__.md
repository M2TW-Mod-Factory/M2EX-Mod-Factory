# `tests/__init__.py` 說明文件

- **原始碼路徑**：`tests/__init__.py`
- **所屬層級**：自動化單元測試套件宣告

## 職責與執行方式
標記 `tests/` 為標準 Python `unittest` 探索套件。可於倉庫根目錄以零外部測試框架執行全部測試：
```bash
python -W default -m unittest discover -s tests -v
```
所有測試皆使用 `tempfile.TemporaryDirectory()` 在隔離暫存目錄執行，絕不碰觸真實 `D:\M2TW_Dev` 或 Steam 遊戲目錄。
