# -*- coding: utf-8 -*-
"""
Fast, unbuffered Playwright verification across all 9 /locations/*.html pages
on Desktop (1440x900) and Mobile (375x812).
"""
import functools
import http.server
import sys
import threading
from playwright.sync_api import sync_playwright

BASE_DIR = r"E:\Durgesh work\confiera-powertech"
SLUGS = [
    "pune", "mumbai", "pcmc", "viman-nagar", "balewadi",
    "chinchwad", "aundh", "baner", "wakad"
]

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass
    def handle(self):
        try:
            super().handle()
        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            pass

handler = functools.partial(QuietHandler, directory=BASE_DIR)
httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
port = httpd.server_address[1]
thread = threading.Thread(target=httpd.serve_forever, daemon=True)
thread.start()

base_url = f"http://127.0.0.1:{port}"
print(f"Serving {BASE_DIR} on {base_url}", flush=True)

issues = []

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for vp_name, vp in [("Desktop", {"width": 1440, "height": 900}), ("Mobile", {"width": 375, "height": 812})]:
            context = browser.new_context(viewport=vp)
            for slug in SLUGS:
                url = f"{base_url}/locations/{slug}.html"
                page = context.new_page()
                console_errs = []
                page_errs = []
                failed_reqs = []

                page.on("console", lambda msg: console_errs.append(msg.text) if msg.type == "error" else None)
                page.on("pageerror", lambda err: page_errs.append(str(err)))
                page.on("response", lambda res: failed_reqs.append((res.status, res.url)) if res.url.startswith(base_url) and res.status >= 400 else None)

                resp = page.goto(url, wait_until="domcontentloaded", timeout=30000)
                # Wait up to 20s for all local images to finish loading
                try:
                    page.wait_for_function("() => Array.from(document.querySelectorAll('img')).every(i => i.complete && i.naturalWidth > 0)", timeout=20000)
                except Exception:
                    pass
                page.wait_for_timeout(300)

                status = resp.status if resp else 0
                broken_imgs = page.evaluate("""() => {
                    return Array.from(document.querySelectorAll('img')).filter(img => {
                        return !img.complete || img.naturalWidth === 0;
                    }).map(img => img.getAttribute('src'));
                }""")

                overflow = page.evaluate("""() => {
                    return {
                        scrollW: document.documentElement.scrollWidth,
                        innerW: window.innerWidth,
                        overflow: document.documentElement.scrollWidth > window.innerWidth + 1
                    };
                }""")

                h1_text = page.locator("h1").inner_text().strip()
                header_vis = page.locator("#header").is_visible()
                footer_vis = page.locator("#footer").is_visible()
                appoint_bg = page.evaluate("""() => {
                    var el = document.querySelector('.main-div-appoint');
                    return el ? getComputedStyle(el).backgroundImage : '';
                }""")

                faq_ok = True
                calc_ok = True
                mobile_menu_ok = True
                if slug in ("pune", "mumbai", "wakad"):
                    first_q = page.locator(".faq-question").first
                    first_q.click()
                    page.wait_for_timeout(150)
                    faq_ok = page.locator(".faq-item").first.locator(".faq-answer").is_visible()

                    calc_btn = page.locator("#solarCalculateBtn")
                    calc_btn.click()
                    page.wait_for_timeout(150)
                    calc_ok = page.locator("#solarReportContainer").is_visible()

                if vp_name == "Mobile" and slug == "pune":
                    menu_btn = page.locator(".menu-design")
                    if menu_btn.is_visible():
                        menu_btn.click()
                        page.wait_for_timeout(200)
                        mobile_menu_ok = page.locator("#menu").evaluate("el => el.classList.contains('active') || getComputedStyle(el).display !== 'none'")

                bg_ok = "../assets/imagess/DSC00008.JPG" in appoint_bg or "DSC00008.JPG" in appoint_bg

                print(f"[{vp_name:<7}] {slug + '.html':<18} | status={status} | overflow={overflow['overflow']} ({overflow['scrollW']}/{overflow['innerW']}) | broken_imgs={len(broken_imgs)} | local_404={len(failed_reqs)} | page_err={len(page_errs)} | bg={bg_ok} | faq={faq_ok} | calc={calc_ok} | menu={mobile_menu_ok}", flush=True)

                if status != 200:
                    issues.append(f"{vp_name} {slug}: HTTP {status}")
                if overflow["overflow"]:
                    issues.append(f"{vp_name} {slug}: horizontal overflow {overflow['scrollW']} > {overflow['innerW']}")
                if broken_imgs:
                    issues.append(f"{vp_name} {slug}: broken imgs {broken_imgs}")
                if failed_reqs:
                    issues.append(f"{vp_name} {slug}: local 404s {failed_reqs}")
                if page_errs:
                    issues.append(f"{vp_name} {slug}: page errors {page_errs}")
                if console_errs:
                    local_console = [c for c in console_errs if "gtag" not in c and "google" not in c]
                    if local_console:
                        issues.append(f"{vp_name} {slug}: console errors {local_console}")
                if not header_vis or not footer_vis or not h1_text or not faq_ok or not calc_ok or not mobile_menu_ok or not bg_ok:
                    issues.append(f"{vp_name} {slug}: check failed (header={header_vis}, footer={footer_vis}, bg={bg_ok}, faq={faq_ok}, calc={calc_ok}, menu={mobile_menu_ok})")

                page.close()
            context.close()
        browser.close()
finally:
    httpd.shutdown()

if issues:
    print("\nISSUES DETECTED:", flush=True)
    for i in issues:
        print(" -", i, flush=True)
    sys.exit(1)
else:
    print("\nPLAYWRIGHT VERIFICATION PASSED FOR ALL 9 PAGES ON DESKTOP & MOBILE!", flush=True)
