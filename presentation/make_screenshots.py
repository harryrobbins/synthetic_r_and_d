"""Regenerate the presentation screenshots from the live caseworker UI.

Needs the UI server running:  cd /home/harry/containers/r_and_d && uv run kg/serve.py
Then:                         uv run --with playwright python presentation/make_screenshots.py
Writes presentation/img/*.png (element screenshots at 1366 px viewport, 2x scale for sharpness).
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8768/"
OUT = Path(__file__).resolve().parent / "img"
OUT.mkdir(exist_ok=True)

# (file name, page, CSS selector, max height in CSS px or None, optional page action)
SHOTS = [
    ("worklist", "index.html", "#main-content", 900, None),
    ("c09-summary", "case/C09.html", "#summary", 760, None),
    ("c09-connections", "case/C09.html", "#connections", 1110, None),
    ("c09-same-work", "case/C09.html", "#same-work", 770, None),
    ("ost2022-same-work", "case/OST-2022.html", "#same-work", 330, None),
    ("kes2020-history", "case/KES-2020.html", "#history", 222, None),
    ("kes2020-continuations", "case/KES-2020.html", "#history table >> nth=1", None, None),
    ("c11-is-it-rd", "case/C11.html", "#is-it-rd", 520, None),
    ("n067-history", "case/N067.html", "#history", None, None),
    ("n077-history", "case/N077.html", "#history", None, None),
    ("ost2025-costs", "case/OST-2025.html", "#costs", 640, None),
    ("c05-scheme", "case/C05.html", "#scheme", None, None),
    ("c06-scheme", "case/C06.html", "#scheme", 205, None),
    ("c04-agent", "case/C04.html", "#agent", None, None),
    ("n012-summary", "case/N012.html", "#summary", None, None),
    ("c09-how-found", "case/C09.html", "#connections details.app-how", 760, "open_how"),
    ("query-console", "query.html", "#main-content", 980, "run_query"),
]


def open_how(page, sel):
    page.locator(f"{sel} > summary").first.click()
    page.wait_for_timeout(300)


def run_query(page, sel):
    page.select_option("#q-example", "ex2")
    page.wait_for_timeout(200)
    page.evaluate("document.getElementById('q-text').rows = 6")
    page.click("#q-run")
    page.wait_for_selector("#q-result table", timeout=30000)
    page.wait_for_timeout(300)


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1366, "height": 900}, device_scale_factor=2)
        for name, url, sel, max_h, action in SHOTS:
            page.goto(BASE + url)
            page.wait_for_load_state("networkidle")
            page.wait_for_timeout(1200)  # let the network view settle
            if action:
                globals()[action](page, sel)
            el = page.locator(sel).first
            el.scroll_into_view_if_needed()
            box = el.bounding_box()
            if max_h and box["height"] > max_h:
                # clip in page coordinates (full_page so clips below the fold work)
                sy = page.evaluate("window.scrollY")
                clip = {"x": box["x"], "y": box["y"] + sy, "width": box["width"], "height": max_h}
                page.screenshot(path=str(OUT / f"{name}.png"), clip=clip, full_page=True)
            else:
                el.screenshot(path=str(OUT / f"{name}.png"))
            print(f"{name}: {url} {sel} {int(box['width'])}x{int(min(box['height'], max_h or 1e9))}")
        browser.close()


if __name__ == "__main__":
    main()
