#!/usr/bin/env python3
"""Browser QA for the CAIN-42 frontier homepage.

Serves the portal repo over localhost HTTP, drives headless Chromium via
Playwright, and emits:

- reports/screenshots/homepage-desktop.png   (1440x900 full-page)
- reports/screenshots/homepage-mobile.png    (375x812 full-page)
- reports/screenshots/lab-desktop.png        (lab/ demo, 1440x900 full-page)
- reports/BROWSER_QA.json                    (measured a11y / perf / console data)

This is a static, best-effort check. It does NOT prove scientific claims and
does NOT replace a human accessibility / security audit.
"""
import json
import os
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "reports")
SCREENSHOTS = os.path.join(OUT, "screenshots")
os.makedirs(SCREENSHOTS, exist_ok=True)

PORT = 8931
URL = f"http://127.0.0.1:{PORT}/"


def serve():
    handler = SimpleHTTPRequestHandler
    os.chdir(ROOT)
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    srv.serve_forever()


def run():
    threading.Thread(target=serve, daemon=True).start()
    time.sleep(0.5)

    result = {"checked_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # ---------------- Desktop ----------------
        ctx = browser.new_context(viewport={"width": 1440, "height": 900},
                                  device_scale_factor=1)
        page = ctx.new_page()
        console_errors = []
        page_errors = []
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: page_errors.append(str(e)))

        failures = []
        response = page.goto(URL + "index.html", wait_until="networkidle", timeout=60000)
        page.wait_for_timeout(6000)  # allow dashboard fetch/render to settle

        desktop = page.evaluate("""() => {
            const imgs = [...document.querySelectorAll('img')];
            const noAlt = imgs.filter(i => !i.hasAttribute('alt') || i.alt.trim()==='').length;
            const links = [...document.querySelectorAll('a')];
            const linksNoName = links.filter(a => (a.innerText||'').trim()==='' && !a.getAttribute('aria-label') && !a.getAttribute('title')).length;
            const btns = [...document.querySelectorAll('button')];
            const btnsNoName = btns.filter(b => (b.innerText||'').trim()==='' && !b.getAttribute('aria-label') && !b.getAttribute('title')).length;
            const inputs = [...document.querySelectorAll('input,select,textarea')];
            const inputsNoLabel = inputs.filter(x => !x.id || !document.querySelector(`label[for="${x.id}"]`)).length;
            const h1 = document.querySelectorAll('h1').length;
            const headings = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h=>parseInt(h.tagName[1]));
            let headingOrderOk = true, prev = 0;
            for (const n of headings) { if (prev && n > prev + 1) headingOrderOk = false; prev = n; }
            const nav = performance.getEntriesByType('navigation')[0] || {};
            const resources = performance.getEntriesByType('resource');
            const totalBytes = resources.reduce((s,r)=> s + (r.transferSize||0), 0);
            const langs = document.documentElement.lang || null;
            const viewport = !!document.querySelector('meta[name=viewport]');
            const title = document.title;
            return {
                imgs, noAlt, links: links.length, linksNoName,
                btns: btns.length, btnsNoName,
                inputs: inputs.length, inputsNoLabel,
                h1, headingOrderOk,
                lang: langs, viewport, title,
                resources: resources.length,
                totalBytes,
                domContentLoaded: Math.round(nav.domContentLoadedEventEnd || 0),
                load: Math.round(nav.loadEventEnd || 0),
                httpStatus: document.readyState,
            };
        }""")
        page.screenshot(path=os.path.join(SCREENSHOTS, "homepage-desktop.png"), full_page=True)
        result["desktop"] = {
            "http_status": response.status if response else None,
            "a11y": desktop,
            "console_errors": list(console_errors),
            "page_errors": list(page_errors),
        }
        ctx.close()

        # ---------------- Mobile ----------------
        mctx = browser.new_context(viewport={"width": 375, "height": 812},
                                   device_scale_factor=1, is_mobile=True, has_touch=True)
        mpage = mctx.new_page()
        mconsole = []
        mpage.on("console", lambda m: mconsole.append(m.text) if m.type == "error" else None)
        mpage.goto(URL + "index.html", wait_until="networkidle", timeout=60000)
        mpage.wait_for_timeout(6000)
        overflow = mpage.evaluate("""() => ({
            scrollWidth: document.documentElement.scrollWidth,
            clientWidth: document.documentElement.clientWidth,
            overflowX: document.documentElement.scrollWidth > document.documentElement.clientWidth,
        })""")
        mpage.screenshot(path=os.path.join(SCREENSHOTS, "homepage-mobile.png"), full_page=True)
        result["mobile"] = {"overflow": overflow, "console_errors": list(mconsole)}
        mctx.close()

        # ---------------- Lab demos ----------------
        lctx = browser.new_context(viewport={"width": 1440, "height": 900})
        lpage = lctx.new_page()
        lconsole = []
        lpage.on("console", lambda m: lconsole.append(m.text) if m.type == "error" else None)
        lresp = lpage.goto(URL + "lab/index.html", wait_until="networkidle", timeout=60000)
        lpage.wait_for_timeout(4000)
        lpage.screenshot(path=os.path.join(SCREENSHOTS, "lab-desktop.png"), full_page=True)
        result["lab"] = {"http_status": lresp.status if lresp else None,
                         "console_errors": list(lconsole)}
        lctx.close()

        browser.close()

    outpath = os.path.join(OUT, "BROWSER_QA.json")
    with open(outpath, "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result, indent=2))
    print(f"\nBrowser QA complete. JSON -> {outpath}")


if __name__ == "__main__":
    run()
