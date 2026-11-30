"""Render a 1080x1350 HTML visual to PNG.
Usage: python3 brand/render.py path/to/visual.html path/to/out.png
HTML should reference the logo as brand/logo.png relative to the repo root,
or copy logo.png next to the HTML file."""
import sys, pathlib
from playwright.sync_api import sync_playwright

src = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2]).resolve()
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    pg.goto(src.as_uri())
    pg.evaluate("document.fonts.ready.then(() => true)")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(out))
    b.close()
print("rendered", out)
