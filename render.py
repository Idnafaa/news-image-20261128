"""Re-render entry.png from index.html.

Serves this folder over a throwaway local HTTP port (the page's inline
script that draws the dotted world map does not run from file:// in this
setup), opens it in headless Chromium at exactly 1024x1024, and saves the
screenshot as news.png and entry.png.
"""

import functools
import http.server
import os
import threading

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
CHROMIUM = os.path.expanduser(
    "~/.cache/ms-playwright/chromium-1187/chrome-linux/chrome"
)


def main() -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=HERE)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=CHROMIUM)
            page = browser.new_page(viewport={"width": 1024, "height": 1024})
            page.goto(f"http://127.0.0.1:{port}/index.html")
            page.wait_for_timeout(600)
            page.screenshot(path=os.path.join(HERE, "news.png"))
            browser.close()
    finally:
        server.shutdown()
    shutil_target = os.path.join(HERE, "entry.png")
    with open(os.path.join(HERE, "news.png"), "rb") as fh:
        data = fh.read()
    with open(shutil_target, "wb") as fh:
        fh.write(data)
    print(f"entry.png: {len(data)} bytes")


if __name__ == "__main__":
    main()
