"""Avvio finestra app desktop dedicata per BLOODER (senza console su Windows)."""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

if sys.stdout is None:
    sys.stdout = open(os.devnull, "w", encoding="utf-8")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w", encoding="utf-8")

from app import BlooderHandler  # noqa: E402
from blooder_db import init_db, sync_blooderskills_disk  # noqa: E402

HOST = "127.0.0.1"
PORT = 8766  # Porta dedicata BLOODER Desktop (non collide con COCHAST 8765)
URL = f"http://{HOST}:{PORT}"


def _port_open(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.3)
        return sock.connect_ex((HOST, port)) == 0


def _find_app_browser() -> str | None:
    candidates = [
        Path(os.environ.get("ProgramFiles", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("LocalAppData", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("ProgramFiles(x86)", "")) / "Microsoft/Edge/Application/msedge.exe",
        Path(os.environ.get("ProgramFiles", "")) / "Microsoft/Edge/Application/msedge.exe",
    ]
    for path in candidates:
        if path.is_file():
            return str(path)
    return None


def main() -> None:
    already_running = _port_open(PORT)
    server: ThreadingHTTPServer | None = None

    if not already_running:
        init_db()
        sync_blooderskills_disk()
        server = ThreadingHTTPServer((HOST, PORT), BlooderHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        for _ in range(60):
            if _port_open(PORT):
                break
            time.sleep(0.1)

    browser = _find_app_browser()
    if browser:
        profile_dir = Path(os.environ.get("LocalAppData", str(HERE))) / "BLOODER" / "web-profile"
        profile_dir.mkdir(parents=True, exist_ok=True)
        started = time.monotonic()
        proc = subprocess.Popen([
            browser,
            f"--app={URL}",
            "--new-window",
            "--window-size=1360,880",
            f"--user-data-dir={profile_dir}",
            "--disable-background-mode",
            "--no-first-run",
            "--no-default-browser-check",
        ])
        proc.wait()
        # Se Chrome/Edge ha delegato la finestra a un'istanza gia aperta (< 3s),
        # NON chiudere il server locale.
        if time.monotonic() - started >= 3.0:
            if server is not None:
                server.shutdown()
                server.server_close()
            os._exit(0)
        if server is not None:
            try:
                while True:
                    time.sleep(0.5)
            except KeyboardInterrupt:
                server.shutdown()
                server.server_close()
        return

    webbrowser.open(URL)
    if server is not None:
        try:
            while True:
                time.sleep(0.5)
        except KeyboardInterrupt:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    main()
