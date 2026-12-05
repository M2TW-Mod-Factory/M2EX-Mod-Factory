# `factory/fetch_url.py` 說明文件

- **原始碼路徑**：`factory/fetch_url.py`
- **所屬層級**：Layer 1 遠端 Mod 直連網址抓檔與背景自動消化引擎（`factory fetch-url` & GUI Inbox）
- **相依模組**：`catalog`, `config`, `ingest`

## 1. 設計原理與安全合規紅線
專為平板／手機遠端透過區網網頁操作設計：貼上壓縮包直連 URL 後，於背景執行緒完成「串流下載 → 自動支解入庫 → 重算 3D 面數與圖卡目錄」，前端每 2 秒輪詢進度條。
- **反人機／反 HTML 安全防呆**：
  - 若遠端伺服器回傳 HTTP `403` / `429` / `503`（如 Cloudflare 防護），立即拋出 `PermissionError` 並標記任務為 `blocked`；
  - 若回應標頭 `Content-Type` 包含 `text/html`，或首個 256 KB 分塊開頭為 `<!doctype html` / `<html`，立即中斷並刪除 `.part` 暫存檔，回報需改由瀏覽器手動下載——**絕不嘗試繞過任何存取控制或驗證機制**。
- **原子寫檔**：下載中寫入 `.<filename>.part`，完整收完後才以 `os.replace()` 改名為正式檔案，避免不完整壓縮包污染 `inbox/`。

## 2. 資料結構與公開函式
- `FetchJob`：`job_id`, `url`, `mod_name`, `version`, `auto_ingest`, `commit`, `purge`, `patch_of`, `status`（`queued|downloading|ingesting|done|blocked|failed`）, `phase_message`, `downloaded_bytes`, `total_bytes`, `saved_path`, `ingest_report`, `error`, `progress_pct`。
- `download_mod_url(url, dest_dir, *, job=None, timeout=60) -> Path`：僅允許 `http://` / `https://`，支援 `Content-Disposition` 檔名解析與 256 KB 分塊串流。
- `start_fetch_and_ingest_job(...) -> FetchJob`：啟動背景守護執行緒執行下載與選用自動入庫，受 `_JOBS_LOCK` 執行緒鎖保護。
- `list_fetch_jobs()` / `get_fetch_job(job_id)`：供 FastAPI 進度輪詢 API 讀取。
