# `factory/doctor.py` 說明文件

- **原始碼路徑**：`factory/doctor.py`
- **所屬層級**：Layer 1 開發環境與依賴套件開工體檢（`factory doctor`）
- **相依模組**：`archive.find_7z`, `config.FactoryConfig`

## 1. 設計原理
落實「先確認依賴與開發環境就緒，才啟用完整工廠功能」原則，以 `importlib.util.find_spec()` 輕量檢測套件而不實際載入重型模組，同時將檢查結果分為 **Core CLI 就緒度（`core_ready`）** 與 **Windows/Web GUI 就緒度（`gui_ready`）**。

## 2. 資料結構與 9 項檢查清單
- `GUI_REQUIRED_PACKAGES`：`fastapi`, `uvicorn`, `pywebview` (`webview`), `Pillow` (`PIL`), `pydantic`。
- `CheckItem(id, category, status, message, detail)`：`status` 為 `"pass"` / `"warn"` / `"fail"`。
- `DoctorReport(core_ready, gui_ready, checks, next_actions)`：`ok` 屬性檢查 `core_ready` 且無任何 `"fail"`。
- `run_doctor(config, *, fix=False) -> DoctorReport`：
  1. `python_version`（≥ 3.11）
  2. `gui_packages`（檢查 `requirements.txt` 五大套件）
  3. `git_cli`（`shutil.which("git")`）
  4. `seven_zip`（`find_7z()`）
  5. `local_config`（`factory.config.local.json`；`fix=True` 時自動從範本複製）
  6. `vault_dirs`（4 大目錄；`fix=True` 時自動建立含 `asset-vault/fonts/`）
  7. `game_root`（檢查 `packs/`）
  8. `m2ex_exe`（檢查 `M2EX.exe`）
  9. `vault_indexes`（統計已消化索引數與目錄檔狀態）

## 3. CLI 整合
- `python -m factory doctor`：人類可讀紅綠燈報告
- `python -m factory doctor --fix`：自動修復本機設定檔與缺漏目錄（`setup_env.bat` / `setup_env.sh` 預設呼叫）
- `python -m factory doctor --strict --json`：CI／腳本嚴格模式，有任何 `warn` 即回傳非零結束碼
