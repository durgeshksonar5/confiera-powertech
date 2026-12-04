import functools, http.server, os, threading
from playwright.sync_api import sync_playwright

BASE_DIR = r"E:\Durgesh work\confiera-powertech"

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass
    def handle(self):
        try:
            super().handle()
        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            pass

httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=BASE_DIR))
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
base_url = f"http://127.0.0.1:{port}"

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for vp_name, vp in [("Desktop", {"width": 1440, "height": 900}), ("Mobile", {"width": 375, "height": 812})]:
            ctx = browser.new_context(viewport=vp)
            page = ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.goto(f"{base_url}/index.html", wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(400)

            toggle = page.locator("#citySeoToggle")
            panel = page.locator("#citySeoPanel")
            assert toggle.is_visible(), f"{vp_name}: toggle not visible"
            assert not panel.is_visible(), f"{vp_name}: panel should start closed"

            toggle.scroll_into_view_if_needed()
            toggle.click()
            page.wait_for_timeout(400)
            assert panel.is_visible(), f"{vp_name}: panel did not open"
            assert toggle.get_attribute("aria-expanded") == "true"

            hrefs = page.eval_on_selector_all("#citySeoPanel a", "els => els.map(e => e.getAttribute('href'))")
            expected_files = sorted([f"locations/{fn}" for fn in os.listdir(os.path.join(BASE_DIR, "locations")) if fn.endswith(".html")])
            assert sorted(hrefs) == expected_files, f"Mismatch: {sorted(hrefs)} != {expected_files}"

            boxes = page.evaluate("""() => {
                var d = document.getElementById('citySeoDropdown').getBoundingClientRect();
                var f = document.querySelector('.footer-appointment-data').getBoundingClientRect();
                return { dBottom: d.bottom, fTop: f.top, scrollW: document.documentElement.scrollWidth, innerW: window.innerWidth };
            }""")
            assert boxes["dBottom"] < boxes["fTop"], f"{vp_name}: overlap dBottom={boxes['dBottom']} >= fTop={boxes['fTop']}"
            assert boxes["scrollW"] <= boxes["innerW"] + 1, f"{vp_name}: overflow {boxes['scrollW']} > {boxes['innerW']}"
            assert not errs, f"{vp_name}: page errors {errs}"
            print(f"[{vp_name}] PASS | links={len(hrefs)} | gap_above_footer={round(boxes['fTop'] - boxes['dBottom'], 1)}px | overflow=False | errs=0")
            ctx.close()
        browser.close()
finally:
    httpd.shutdown()
