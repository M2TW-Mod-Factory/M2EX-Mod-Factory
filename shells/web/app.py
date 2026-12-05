"""Desktop (pywebview) and LAN Web Browser launcher for M2EX-Mod-Factory GUI."""

from __future__ import annotations

import socket
import threading
import time
import webbrowser

import uvicorn

from .api import create_app


def _find_free_port(host: str = "127.0.0.1") -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, 0))
        return int(s.getsockname()[1])


def detect_lan_ips() -> list[str]:
    """Return best-effort local LAN IPv4 addresses for tablet/remote browser access."""
    ips: list[str] = []
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            if ip and not ip.startswith("127."):
                ips.append(ip)
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if ip and not ip.startswith(("127.", "169.254.")) and ip not in ips:
                ips.append(ip)
    except OSError:
        pass
    return ips


def launch_gui(
    config_path: str | None = None,
    *,
    browser_only: bool = False,
    web_server: bool = False,
    host: str = "127.0.0.1",
    port: int = 0,
) -> int:
    app = create_app(config_path=config_path)
    if port <= 0:
        port = 8765 if (web_server or host == "0.0.0.0") else _find_free_port("127.0.0.1")

    bind_host = host
    local_url = f"http://127.0.0.1:{port}/"

    if web_server:
        print("=== M2EX-Mod-Factory Web GUI (Headless / LAN Mode) ===", flush=True)
        print(f"  Local : {local_url}", flush=True)
        if bind_host == "0.0.0.0":
            for ip in detect_lan_ips():
                print(f"  LAN   : http://{ip}:{port}/", flush=True)
        print("  Press Ctrl+C to stop.", flush=True)
        uvicorn.run(app, host=bind_host, port=port, log_level="info")
        return 0

    server = uvicorn.Server(uvicorn.Config(app, host=bind_host, port=port, log_level="warning"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()

    for _ in range(40):
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                break
        except OSError:
            time.sleep(0.1)

    if browser_only:
        print(f"M2EX-Mod-Factory GUI running at {local_url}", flush=True)
        if bind_host == "0.0.0.0":
            for ip in detect_lan_ips():
                print(f"  LAN URL: http://{ip}:{port}/", flush=True)
        webbrowser.open(local_url)
        try:
            while thread.is_alive():
                time.sleep(0.5)
        except KeyboardInterrupt:
            server.should_exit = True
        return 0

    try:
        import webview

        webview.create_window(
            title="M2EX-Mod-Factory — Medieval II Mod Studio",
            url=local_url,
            width=1420,
            height=900,
            min_size=(1100, 700),
            background_color="#0f1219",
        )
        webview.start(gui="edgechromium")
    except Exception as exc:
        print(f"pywebview unavailable ({exc}); falling back to browser at {local_url}", flush=True)
        webbrowser.open(local_url)
        try:
            while thread.is_alive():
                time.sleep(0.5)
        except KeyboardInterrupt:
            pass
    finally:
        server.should_exit = True
    return 0


if __name__ == "__main__":
    raise SystemExit(launch_gui())
