# `factory/__main__.py` 說明文件

- **原始碼路徑**：`factory/__main__.py`
- **所屬層級**：Layer 1 CLI 執行入口
- **相依模組**：`factory.cli.main`

## 職責與運作原理
允許使用者或批次腳本（如 `Launch_GUI.bat`、`setup_env.bat`、`setup_env.sh`）直接以模組形式啟動工廠：
```bash
python -m factory <subcommand> [options]
```
程式僅呼叫 `from .cli import main` 並將其回傳的整數結束碼（`0` 成功、非 `0` 失敗）交給 `raise SystemExit(main())`，確保 CI 與批次腳本能正確捕捉錯誤碼（`errorlevel`）。
