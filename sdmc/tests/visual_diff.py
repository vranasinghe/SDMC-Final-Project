"""SDMC visual regression: capture every page, or compare two captures pixel by pixel.

    python -I tests/visual_diff.py capture <dir> [--widths 375,1024,1440]
    python -I tests/visual_diff.py compare <dirA> <dirB> [--threshold 0.1]

capture: full-page PNGs of every built page (animations disabled, reveal blocks forced visible so
         captures are deterministic).
compare: per page, the share of pixels that differ (any channel by more than 16/255) and whether the
         page height changed. Fails if any page differs by more than --threshold percent.
"""
import argparse, glob, os, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ap = argparse.ArgumentParser()
ap.add_argument("mode", choices=["capture", "compare"])
ap.add_argument("dirs", nargs="+")
ap.add_argument("--widths", default="375,1024,1440")
ap.add_argument("--threshold", type=float, default=0.1)
ap.add_argument("--base", default="http://localhost:8080")
args = ap.parse_args()

if args.mode == "capture":
    from playwright.sync_api import sync_playwright
    out = pathlib.Path(args.dirs[0]); out.mkdir(parents=True, exist_ok=True)
    pages = sorted(os.path.relpath(p, "dist").replace(os.sep, "/") for p in glob.glob("dist/**/*.html", recursive=True))
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch()
        for w in (int(x) for x in args.widths.split(",")):
            ctx = browser.new_context(viewport={"width": w, "height": 900}, reduced_motion="reduce")
            page = ctx.new_page()
            for rel in pages:
                page.goto(args.base.rstrip("/") + "/" + rel, wait_until="networkidle")
                page.add_style_tag(content="*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}")
                page.evaluate("document.fonts.ready")
                page.wait_for_timeout(200)
                page.screenshot(path=str(out / f"{rel.replace('/', '_').replace('.html', '')}_{w}.png"), full_page=True)
            ctx.close()
        browser.close()
    print(f"captured {len(list(out.glob('*.png')))} screenshots into {out}")
    sys.exit(0)

import numpy as np
from PIL import Image
a, b = pathlib.Path(args.dirs[0]), pathlib.Path(args.dirs[1])
worst, fails = [], []
for fa in sorted(a.glob("*.png")):
    fb = b / fa.name
    if not fb.exists():
        fails.append(f"{fa.name}: missing in {b}"); continue
    ia, ib = np.asarray(Image.open(fa).convert("RGB")).astype(int), np.asarray(Image.open(fb).convert("RGB")).astype(int)
    h = min(ia.shape[0], ib.shape[0])
    diff = (np.abs(ia[:h] - ib[:h]).max(axis=2) > 16)
    pct = diff.mean() * 100
    hdelta = ib.shape[0] - ia.shape[0]
    worst.append((pct, fa.name, hdelta))
    if pct > args.threshold or hdelta != 0:
        fails.append(f"{fa.name}: {pct:.3f}% pixels differ, height change {hdelta}px")
worst.sort(reverse=True)
print(f"compared {len(worst)} screenshots; worst: " + ", ".join(f"{n} {p:.3f}%" for p, n, _ in worst[:5]))
for f in fails:
    print("FAIL", f)
print("visual diff:", "FAILED" if fails else "passed")
sys.exit(1 if fails else 0)
