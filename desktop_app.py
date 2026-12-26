#!/usr/bin/env python3
"""
TailorFlow Desktop App Wrapper
Launches the local SQLite TailorFlow server inside a native desktop window (pywebview),
with automatic fallback to your default browser if pywebview is not installed.
"""
import threading
import time
import webbrowser

import server as tf_server

URL = f"http://{tf_server.HOST}:{tf_server.PORT}"


def run_backend():
    tf_server.main()


def main():
    t = threading.Thread(target=run_backend, daemon=True)
    t.start()
    time.sleep(0.9)
    try:
        import webview  # type: ignore
        webview.create_window(
            "TailorFlow — Tailor Shop & Inventory Desktop",
            URL,
            width=1280,
            height=820,
            min_size=(960, 620),
        )
        webview.start()
    except Exception:
        webbrowser.open(URL)
        try:
            while t.is_alive():
                time.sleep(1.0)
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
