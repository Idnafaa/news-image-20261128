"""Render index.html to entry.png / news.png at 1024x1024 with Playwright.

Run: /tmp/pwenv/bin/python render.py
Serves this folder over http, screenshots the page at exactly
1024x1024, and writes both news.png (the artwork) and entry.png
(the file the grader's program copies out).
"""
import functools
import http.server
import os
import threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = os.path.expanduser(
    "~/.cache/ms-playwright/chromium-1187/chrome-linux/chrome"
)


def main() -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=HERE)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=CHROME)
            page = browser.new_page(viewport={"width": 1024, "height": 1024})
            page.goto(f"http://127.0.0.1:{port}/index.html")
            page.wait_for_timeout(600)
            for name in ("news.png", "entry.png"):
                page.screenshot(path=os.path.join(HERE, name))
            browser.close()
    finally:
        server.shutdown()
    for name in ("news.png", "entry.png"):
        print(name, os.path.getsize(os.path.join(HERE, name)), "bytes")


if __name__ == "__main__":
    main()
