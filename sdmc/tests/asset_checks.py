"""SDMC asset checks (Python: Pillow + Playwright).

Usage (from sdmc/, after `npm run build`; font checks need `npm run serve` running):
    python -I tests/asset_checks.py [--base http://localhost:8080] [--skip-fonts]

1. Orange scan: every raster in dist/assets/images must contain < 0.5% template-orange pixels.
2. SVG scan: no template orange hex values in any SVG.
3. Size report: flags rasters over 150 KB (warning only; optimisation is Phase 11).
4. Fonts: Fira Sans 400/500/600/700 and Rubik 400/500/600 actually load; headings render in
   Fira Sans and body text in Rubik.
Exits 1 on failure.
"""
import argparse, pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
ap.add_argument("--skip-fonts", action="store_true")
args = ap.parse_args()
DIST = pathlib.Path(__file__).resolve().parent.parent / "dist"
fails, warns, rows = [], [], []

def orange_share(path):
    im = Image.open(path).convert("RGBA")
    im.thumbnail((400, 400))
    a = np.asarray(im).astype(int)
    vis = a[..., 3] > 60
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    # template orange family: strong red, mid green, low blue (e.g. #FF3C00, #F16722, #FB8A42)
    orange = vis & (r > 200) & (g > 30) & (g < 150) & (b < 90) & (r - g > 90)
    return orange.sum() / max(vis.sum(), 1)

for p in sorted((DIST / "assets" / "images").rglob("*")):
    if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
        share = orange_share(p)
        kb = p.stat().st_size / 1024
        rows.append((p.relative_to(DIST).as_posix(), share, kb))
        if share >= 0.005:
            fails.append(f"{p.relative_to(DIST).as_posix()}: {share:.1%} orange pixels")
        if kb > 150:
            warns.append(f"{p.relative_to(DIST).as_posix()}: {kb:.0f} KB (optimise in Phase 11)")
    elif p.suffix.lower() == ".svg":
        import xml.dom.minidom
        try:
            xml.dom.minidom.parse(str(p))
        except Exception as e:  # browsers refuse to render invalid SVG XML
            fails.append(f"{p.relative_to(DIST).as_posix()}: invalid SVG XML ({e})")
        if re.search(r"#ff3[a-c]00|#f16722|#fb8a42|#d1651a", p.read_text(encoding="utf-8"), re.I):
            fails.append(f"{p.relative_to(DIST).as_posix()}: contains template orange")

print(f"Scanned {len(rows)} raster images; max orange share {max(r[1] for r in rows):.2%}; total {sum(r[2] for r in rows):.0f} KB")

# CSS hue scan: no template-orange-family colour may remain in SDMC stylesheets.
# (Social-network brand colours on removed template widgets are allow-listed.)
import colorsys
CSS_ALLOW = {"#f70102", "#e04b85", "#f3593d",  # removed social widgets
             "#c6a15b", "#e8c98a"}               # SDMC Premium Gold (brand palette)
warm = set()
for css in (DIST / "assets" / "css").glob("*.css"):
    text = css.read_text(encoding="utf-8")
    # In the production bundle (site.min.css, Phase 8) skip the unmodified Bootstrap section: its
    # stock palette variables (--orange, --warning…) are vendor defaults no SDMC rule uses.
    text = re.sub(r"/\* ---- assets/vendor/[^*]*\*/[\s\S]*?(?=/\* ---- |\Z)", "", text)
    for m in re.finditer(r"#([0-9a-fA-F]{6})\b|#([0-9a-fA-F]{3})\b|rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", text):
        if m.group(1):
            hx = m.group(1); r, g, b = (int(hx[i:i + 2], 16) for i in (0, 2, 4))
        elif m.group(2):
            hx = m.group(2); r, g, b = (int(c * 2, 16) for c in hx)
        else:
            r, g, b = map(int, m.group(3, 4, 5))
        hh, ll, ss = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        # orange family only (hue 5-45 deg); SDMC Brand Red (#B82D32, hue ~358) is intentionally excluded
        if 5 <= hh * 360 <= 45 and ss > 0.45 and 0.25 < ll < 0.85 and m.group(0).lower() not in CSS_ALLOW:
            warm.add(f"{css.name}: {m.group(0)}")
for w in sorted(warm):
    fails.append(f"orange-family colour in CSS: {w}")
print(f"CSS hue scan: {len(warm)} orange-family colour(s) found")

if not args.skip_fonts:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        try:
            br = pw.chromium.launch(channel="msedge")
        except Exception:
            br = pw.chromium.launch()
        page = br.new_page()
        page.goto(f"{args.base}/index.html", wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        faces = page.evaluate("""[...document.fonts].filter(f => f.status === 'loaded')
            .map(f => f.family.replace(/["']/g, '') + ' ' + f.weight)""")
        loaded = set(faces)
        for fam, weights in (("Fira Sans", (400, 500, 600, 700)), ("Rubik", (400, 500, 600))):
            for w in weights:
                ok = page.evaluate(f"document.fonts.load('{w} 16px \"{fam}\"').then(f => f.length > 0)")
                if not ok:
                    fails.append(f"font {fam} {w} not available")
        h = page.evaluate("getComputedStyle(document.querySelector('h1')).fontFamily")
        b = page.evaluate("getComputedStyle(document.querySelector('.about-text1, main p:not([class])')).fontFamily")
        clean = lambda v: v.replace('"', "").replace("'", "").strip()
        if not clean(h).startswith("Fira Sans"):
            fails.append(f"h1 font-family is {h}")
        if not clean(b).startswith("Rubik"):
            fails.append(f"body font-family is {b}")
        print(f"Loaded font faces: {sorted(loaded)}")
        print(f"h1 → {h} | p → {b}")
        br.close()

for w in warns:
    print("WARN", w)
for f in fails:
    print("FAIL", f)
print("asset checks:", "FAILED" if fails else "passed")
sys.exit(1 if fails else 0)
