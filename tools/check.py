"""Open index.html in headless Chrome, screenshot every screen and reveal stage,
open each flash card, and report console errors and any network requests.

Usage:  python tools/check.py            (from the site folder)
Output: checks/<size>/<screen>.<step>.png  and  checks/<size>/card<n>.png
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = ROOT.joinpath("index.html").as_uri()
SIZES = [(1920, 1080), (1366, 768)]

errors, requests = [], []
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    for w, h in SIZES:
        out = ROOT / "checks" / f"{w}x{h}"
        out.mkdir(parents=True, exist_ok=True)
        page = browser.new_page(viewport={"width": w, "height": h})
        page.on("console", lambda m: m.type == "error" and errors.append(m.text))
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("request", lambda r: not r.url.startswith(("file:", "data:")) and requests.append(r.url))
        page.goto(URL + "#1.0")
        page.wait_for_timeout(300)
        n = page.evaluate("screens.length")
        for i in range(n):
            steps = page.evaluate(f"maxStep[{i}]")
            for st in range(steps + 1):
                page.evaluate(f"go({i},{st})")
                page.wait_for_timeout(1000)  # let reveal/sort animations finish
                page.screenshot(path=str(out / f"{i+1:02d}.{st}.png"))
            if i == page.evaluate("SI('Feedback loop')"):  # feedback loop: click through days
                page.click("#tenDays"); page.click("#tenDays"); page.click("#tenDays")
                page.wait_for_timeout(600)
                page.screenshot(path=str(out / f"{i+1:02d}.played.png"))
            if i == page.evaluate("SI('My questions')"):  # flash cards
                for c in range(page.evaluate("Q.length")):
                    page.keyboard.press(str(c + 1))
                    page.wait_for_timeout(700)
                    page.screenshot(path=str(out / f"card{c+1}.png"))
                    page.keyboard.press("Escape")
                page.screenshot(path=str(out / f"{i+1:02d}.seen.png"))
        # a term popover and the notes panel
        page.evaluate("go(SI('The paper'),1)")
        page.wait_for_timeout(600)
        page.hover(".screen.on g.t[data-t=aci]")
        page.wait_for_timeout(300)
        page.screenshot(path=str(out / "popover.png"))
        page.keyboard.press("n"); page.keyboard.press("t")
        page.wait_for_timeout(300)
        page.screenshot(path=str(out / "notes.png"))
        page.close()
    browser.close()

print("console errors:", errors or "none")
print("network requests:", requests or "none")
sys.exit(1 if errors or requests else 0)
