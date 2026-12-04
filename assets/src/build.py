"""Render the README graphics: HTML (this folder) -> PNG (../). Needs: pip install playwright && playwright install chromium"""
import sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
jobs = {  # html -> (output, width, height)
    "banner.html": ("banner.jpg", 1600, 620),
    "social-preview.html": ("social-preview.jpg", 1280, 640),
    "architecture.html": ("architecture.jpg", 1100, 690),
    "defense-in-depth.html": ("defense-in-depth.jpg", 1200, 960),
    "soc-workflow.html": ("soc-workflow.jpg", 1200, 590),
}
only = set(sys.argv[1:])
with sync_playwright() as p:
    b = p.chromium.launch()
    for src, (out, w, h) in jobs.items():
        if only and src not in only: continue
        f = here / src
        if not f.exists(): continue
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
        pg.goto(f.as_uri()); pg.wait_for_timeout(300)
        target = here.parent / out
        raw = pathlib.Path("/tmp") / (out + ".raw.png")
        pg.screenshot(path=str(raw), clip={"x": 0, "y": 0, "width": w, "height": h})
        pg.close()
        from PIL import Image
        im = Image.open(raw).convert("RGB")
        if out.endswith(".jpg"): im.save(target, quality=92, subsampling=0, optimize=True)
        else: im.save(target, optimize=True)
        print("rendered", out, target.stat().st_size // 1024, "KB")
    b.close()
