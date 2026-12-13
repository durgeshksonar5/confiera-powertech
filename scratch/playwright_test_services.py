# -*- coding: utf-8 -*-
"""
Fast Playwright browser verification across /services/*.html and /locations/*.html
on Desktop (1440x900) and Mobile (375x812).
Scrolls page to trigger lazy-loaded images, then verifies:
- HTTP 200 status for page & all local assets (0 failed requests)
- 0 console errors & 0 uncaught JS pageerrors
- All images loaded (naturalWidth > 0)
- Zero horizontal overflow (scrollWidth <= innerWidth + 1)
- Visible header, single H1, FAQ toggle, footer
"""

import functools
import http.server
import threading
from playwright.sync_api import sync_playwright

BASE_DIR = r"E:\Durgesh work\confiera-powertech"

LOC_SLUGS = [
    "pune", "mumbai", "pcmc", "viman-nagar", "balewadi",
    "chinchwad", "aundh", "baner", "wakad"
]

SVC_SLUGS = [
    "solar-epc",
    "solar-installation",
    "solar-pv-systems",
    "residential-solar-installation",
    "industrial-solar-installation",
    "commercial-solar-power-plant",
    "hybrid-solar-system",
    "subsidy-solar-installation",
    "industrial-rooftop-solar",
    "industrial-solar-power-plant"
]

SERVICE_URLS_DESKTOP = [f"/services/{s}-{l}.html" for s in SVC_SLUGS for l in LOC_SLUGS]
SERVICE_URLS_MOBILE = [f"/services/{SVC_SLUGS[i]}-{LOC_SLUGS[i % len(LOC_SLUGS)]}.html" for i in range(len(SVC_SLUGS))] + [
    "/services/solar-epc-mumbai.html",
    "/services/residential-solar-installation-wakad.html",
    "/services/industrial-solar-power-plant-chinchwad.html"
]
LOCATION_URLS = [f"/locations/{l}.html" for l in LOC_SLUGS]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def handle(self):
        try:
            super().handle()
        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            pass


def check_page(page, base_url, rel_url, test_interactions=False):
    url = f"{base_url}{rel_url}"
    console_errs = []
    page_errs = []
    failed_reqs = []

    def on_console(msg):
        if msg.type == "error":
            console_errs.append(msg.text)

    def on_pageerror(err):
        page_errs.append(str(err))

    def on_response(res):
        if res.url.startswith(base_url) and res.status >= 400:
            failed_reqs.append((res.status, res.url))

    page.on("console", on_console)
    page.on("pageerror", on_pageerror)
    page.on("response", on_response)

    try:
        resp = page.goto(url, wait_until="domcontentloaded", timeout=20000)
        # Scroll to bottom and back to trigger lazy images
        page.evaluate("() => window.scrollTo(0, document.body.scrollHeight)")
        try:
            page.wait_for_function(
                "() => Array.from(document.querySelectorAll('img')).every(i => i.complete && i.naturalWidth > 0)",
                timeout=8000,
            )
        except Exception:
            pass
        page.evaluate("() => window.scrollTo(0, 0)")

        status = resp.status if resp else 0
        broken_imgs = page.evaluate(
            "() => Array.from(document.querySelectorAll('img')).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src'))"
        )
        overflow = page.evaluate(
            "() => ({ scrollW: document.documentElement.scrollWidth, innerW: window.innerWidth, overflow: document.documentElement.scrollWidth > window.innerWidth + 1 })"
        )
        h1_count = page.locator("h1").count()
        header_vis = page.locator("#header").is_visible()
        footer_vis = page.locator("#footer").is_visible()

        faq_ok = True
        if test_interactions:
            first_q = page.locator(".faq-question").first
            if first_q.count() > 0:
                first_q.scroll_into_view_if_needed()
                first_q.click()
                page.wait_for_timeout(150)
                faq_ok = page.locator(".faq-item").first.locator(".faq-answer").is_visible()

        issues = []
        if status != 200:
            issues.append(f"HTTP {status}")
        if console_errs:
            issues.append(f"console errors: {console_errs}")
        if page_errs:
            issues.append(f"page errors: {page_errs}")
        if failed_reqs:
            issues.append(f"failed reqs: {failed_reqs}")
        if broken_imgs:
            issues.append(f"broken imgs: {broken_imgs}")
        if overflow["overflow"]:
            issues.append(f"horizontal overflow: {overflow}")
        if h1_count != 1:
            issues.append(f"h1 count {h1_count}")
        if not header_vis or not footer_vis:
            issues.append(f"header={header_vis}, footer={footer_vis}")
        if not faq_ok:
            issues.append("FAQ did not expand on click")
        return issues
    finally:
        page.remove_listener("console", on_console)
        page.remove_listener("pageerror", on_pageerror)
        page.remove_listener("response", on_response)


def main():
    handler = functools.partial(QuietHandler, directory=BASE_DIR)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    base_url = f"http://127.0.0.1:{port}"
    print(f"Serving {BASE_DIR} on {base_url}", flush=True)

    all_failures = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)

            ctx_d = browser.new_context(viewport={"width": 1440, "height": 900})
            page_d = ctx_d.new_page()
            desktop_targets = SERVICE_URLS_DESKTOP + LOCATION_URLS
            for i, rel in enumerate(desktop_targets, start=1):
                iss = check_page(page_d, base_url, rel, test_interactions=(i % 15 == 1))
                if iss:
                    all_failures.append((f"Desktop {rel}", iss))
                if i % 20 == 0 or i == len(desktop_targets):
                    print(f"Desktop progress: {i}/{len(desktop_targets)} checked", flush=True)
            ctx_d.close()

            ctx_m = browser.new_context(viewport={"width": 375, "height": 812})
            page_m = ctx_m.new_page()
            mobile_targets = SERVICE_URLS_MOBILE + LOCATION_URLS
            for i, rel in enumerate(mobile_targets, start=1):
                iss = check_page(page_m, base_url, rel, test_interactions=(i == 1))
                if iss:
                    all_failures.append((f"Mobile {rel}", iss))
                if i % 10 == 0 or i == len(mobile_targets):
                    print(f"Mobile progress: {i}/{len(mobile_targets)} checked", flush=True)
            ctx_m.close()

            browser.close()
    finally:
        httpd.shutdown()

    if all_failures:
        print(f"\nPLAYWRIGHT FAILURES ({len(all_failures)}):", flush=True)
        for target, iss in all_failures[:30]:
            print(f" - {target}: {iss}", flush=True)
        raise SystemExit(1)
    else:
        print("\nALL PLAYWRIGHT BROWSER CHECKS PASSED WITH ZERO ERRORS!", flush=True)


if __name__ == "__main__":
    main()
