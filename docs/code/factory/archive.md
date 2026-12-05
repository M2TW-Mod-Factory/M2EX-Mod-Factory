# `factory/archive.py` 說明文件

- **原始碼路徑**：`factory/archive.py`
- **所屬層級**：Layer 1 壓縮檔靜態解包與目錄對齊
- **外部工具相依**：優先使用 `7z`（Windows 7-Zip / Linux `p7zip-full`），選用 `innoextract`（針對 Inno Setup `.exe`），`.zip` 另備純 Python `shutil.unpack_archive` 備援。

## 1. 設計原理
許多歷史 Mod（例如 *1648*、*Stainless Steel*、*DLV*）以 `.7z`、`.rar` 或自解壓 `.exe` 安裝程式發布。本模組遵循「**只靜態解包、絕不執行未知 `.exe`**」的安全原則：
1. 呼叫 `7z x <archive> -o<temp_dir> -y` 靜態抽出所有內容。
2. 若為 Inno Setup 格式導致 `7z` 無法解開，自動嘗試 `innoextract`。
3. 解包完成後自動執行 `auto_detect_mod_root()`，剝除壓縮包常見的外層包裝資料夾（例如 `MyMod_v2/mods/MyMod/data/...` 或 `DLV_Patch_62.exe` 內的 `mods/DLV_ext/data/...`），精準對齊到包含 `data/` 的真實 Mod 根目錄。

## 2. 常數與函式 API
- `ARCHIVE_EXTENSIONS`：`{".zip", ".7z", ".rar", ".exe"}`。
- `find_7z(explicit=None) -> Path | None`：依序檢查明確參數、`PATH` 中的 `7z`、以及 Windows 預設安裝路徑 `C:\Program Files\7-Zip\7z.exe` 與 `Program Files (x86)`。
- `find_innoextract() -> Path | None`：於 `PATH` 尋找 `innoextract`。
- `extract_archive(archive_path, dest_dir, *, seven_zip_exe=None) -> Path`：靜態解壓至 `dest_dir` 並回傳自動對齊後的 Mod 根目錄。
- `auto_detect_mod_root(folder) -> Path`：
  - 若 `folder` 本身已有 `data/`、`packs/` 或 `configuration.cfg` 則直接回傳；
  - 否則向下搜尋最多 3 層找出含 `data/` 的候選目錄：
    - 若唯一找到 1 個，即回傳該目錄；
    - 若存在多個候選（例如同時含輔助工具目錄與 `mods/<ModName>/data/`），**優先選擇路徑位於 `mods/<ModName>/` 下的候選目錄**（修復 `DLV_Patch_62.exe` 類多目錄補丁對齊問題）；
    - 否則保留原 `folder`。

## 3. 跨平台與維護注意事項
- Linux 環境安裝 `sudo apt install p7zip-full` 後，`shutil.which("7z")` 會直接生效，不需修改任何程式碼。
- `ingest.py` 使用暫存資料夾呼叫本模組，並於 `finally` 區塊清理暫存檔，避免殘留數 GB 解壓垃圾。
