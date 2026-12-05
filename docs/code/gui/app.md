# `gui/app.py` 說明文件

- **原始碼路徑**：`gui/app.py`
- **所屬層級**：Layer 1 桌面視窗與區網無頭網頁伺服器啟動器
- **外部依賴**：`uvicorn`（必須），`pywebview`（僅 Windows 桌面視窗模式選用，採延遲匯入）
- **相依模組**：`gui.api.create_app`

## 1. 設計原理（三種運作模式）
同一套 FastAPI 應用透過 `launch_gui()` 支援三種執行形態，兼顧 Windows 單機體驗與 Linux / 平板遠端開發：
1. **無頭區網網頁模式（`web_server=True`，對應 `--web --host 0.0.0.0 --port 8765`）**：
   - 不匯入 `pywebview`、不呼叫系統瀏覽器，直接於主執行緒啟動 `uvicorn.run()`；
   - 透過 `detect_lan_ips()` 自動列印本機與區網連線網址（如 `http://192.168.31.31:8765/`），完美支援 Linux 主機 / NAS 與家裡平板瀏覽器。
2. **本機瀏覽器模式（`browser_only=True`，對應 `--browser`）**：
   - 背景執行緒啟動 Uvicorn，待 Socket 就緒後自動呼叫 `webbrowser.open()`。
3. **Windows 原生桌面視窗模式（預設）**：
   - 以 `pywebview`（Edge WebView2 `edgechromium` 核心）開啟 1420×900 暗黑桌面視窗；若缺少 `pywebview` 或 WebView2 則自動優雅退回本機瀏覽器模式。

## 2. 公開函式 API
- `_find_free_port(host="127.0.0.1") -> int`：綁定 Port 0 取得作業系統分配的閒置連接埠。
- `detect_lan_ips() -> list[str]`：利用 UDP socket 路由探測與 `socket.getaddrinfo` 列出非 `127.*` / `169.254.*` 的真實區網 IPv4 位址。
- `launch_gui(config_path=None, *, browser_only=False, web_server=False, host="127.0.0.1", port=0) -> int`。
