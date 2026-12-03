"""M0 baseline browser capture of a served SDMC static site (read-only).

    python -I capture.py <dist-dir> <base-url> <out-dir> [--widths 375,768,1440]

For every HTML page and width: full-page screenshot (animations off, reduced motion, fonts ready,
same normalisation as sdmc/tests/visual_diff.py), console messages, page errors, failed requests,
non-GET requests, third-party requests and horizontal overflow. Lossless PNGs go to
<out-dir>/png (kept local); a JPEG copy (quality 70; WebP cannot hold pages taller than 16,383 px) goes to <out-dir>/jpg for review in Git.
"""
import argparse, json, pathlib, sys
from urllib.parse import urlparse
from PIL import Image
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ap = argparse.ArgumentParser()
ap.add_argument("dist"); ap.add_argument("base"); ap.add_argument("out")
ap.add_argument("--widths", default="375,768,1440")
a = ap.parse_args()

dist, out = pathlib.Path(a.dist), pathlib.Path(a.out)
(out / "png").mkdir(parents=True, exist_ok=True); (out / "jpg").mkdir(parents=True, exist_ok=True)
pages = sorted(p.relative_to(dist).as_posix() for p in dist.rglob("*.html"))
host = urlparse(a.base).netloc
log = []

with sync_playwright() as pw:
    try:
        browser = pw.chromium.launch(channel="msedge")
    except Exception:
        browser = pw.chromium.launch()
    for w in (int(x) for x in a.widths.split(",")):
        ctx = browser.new_context(viewport={"width": w, "height": 900}, reduced_motion="reduce", device_scale_factor=1)
        page = ctx.new_page()
        for rel in pages:
            rec = {"page": rel, "width": w, "console": [], "errors": [], "failed": [], "non_get": [], "third_party": []}
            page.on("console", lambda m, r=rec: r["console"].append(f"{m.type}: {m.text}") if m.type in ("warning", "error") else None)
            page.on("pageerror", lambda e, r=rec: r["errors"].append(str(e)))
            page.on("requestfailed", lambda q, r=rec: r["failed"].append(q.url))
            page.on("request", lambda q, r=rec: (r["non_get"].append(f"{q.method} {q.url}") if q.method != "GET" else None,
                                                  r["third_party"].append(q.url) if urlparse(q.url).netloc not in (host, "") and not q.url.startswith("data:") else None))
            resp = page.goto(a.base.rstrip("/") + "/" + rel, wait_until="networkidle")
            rec["status"] = resp.status if resp else None
            page.add_style_tag(content="*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}")
            page.evaluate("document.fonts.ready")
            # Lazy images load only near the viewport: scroll the page once, return to the top and wait
            # until every <img> has decoded, so repeated captures are pixel-identical (M0 finding F-02).
            page.evaluate("""async () => {
                for (let y = 0; y < document.documentElement.scrollHeight; y += 600) {
                    window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60));
                }
                window.scrollTo(0, 0);
            }""")
            # Images hidden at this width (display:none) never load when lazy, so only rendered ones count.
            page.wait_for_function("[...document.images].filter(i => i.getClientRects().length).every(i => i.complete && i.naturalWidth > 0)", timeout=15000)
            page.wait_for_timeout(400)
            rec["overflow_px"] = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            rec["fonts_loaded"] = page.evaluate("[...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight)")
            name = f"{rel.replace('/', '_').replace('.html', '')}_{w}"
            png = out / "png" / f"{name}.png"
            # Clip to the viewport width: decorative template shapes extend past the right edge but are
            # clipped by html/body overflow-x:hidden, so visitors never see them (M0 finding F-03).
            h = page.evaluate("document.documentElement.scrollHeight")
            page.screenshot(path=str(png), full_page=True, clip={"x": 0, "y": 0, "width": w, "height": h})
            with Image.open(png) as im:
                rec["height_px"] = im.height
                im.convert("RGB").save(out / "jpg" / f"{name}.jpg", "JPEG", quality=70, optimize=True, progressive=True)
            log.append(rec)
            page.close(); page = ctx.new_page()
        ctx.close()
    browser.close()

(out / "capture-log.json").write_text(json.dumps(log, indent=1, ensure_ascii=False), encoding="utf-8")
issues = [r for r in log if r["console"] or r["errors"] or r["failed"] or r["non_get"] or r["third_party"] or r["overflow_px"] > 0 or r["status"] != 200]
print(f"captured {len(log)} page/width combinations; {len(issues)} with console/error/request/overflow/status findings")
for r in issues:
    print(r["page"], r["width"], r["status"], r["overflow_px"], r["console"][:3], r["errors"][:2], r["failed"][:2], r["third_party"][:2])
