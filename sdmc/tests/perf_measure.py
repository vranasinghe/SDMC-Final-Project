"""SDMC page-weight measurement (Python Playwright, installed Edge).

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/perf_measure.py [--base http://localhost:8080] [--label baseline] [--out ../docs/perf]

For every built page at a mobile (375x812, touch) and a desktop (1440x900) viewport it records:
requests, bytes by type (document/css/js/font/image/other; uncompressed body sizes as served by
the local preview server, i.e. before any production gzip/brotli), third-party hosts,
Largest Contentful Paint and Cumulative Layout Shift (unthrottled local measurements — use
Lighthouse for throttled, comparable scores). Writes <out>/perf-<label>.json and prints totals.
"""
import argparse, glob, json, os, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
ap.add_argument("--label", default="baseline")
ap.add_argument("--out", default="../docs/perf")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"
PAGES = sorted(os.path.relpath(p, "dist").replace(os.sep, "/") for p in glob.glob("dist/**/*.html", recursive=True))
out = pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)

INIT = """
window.__lcp = 0; window.__cls = 0;
new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.renderTime || e.loadTime || e.startTime; }).observe({type: 'largest-contentful-paint', buffered: true});
new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({type: 'layout-shift', buffered: true});
"""

def kind(rt, url):
    if rt == "document": return "document"
    if rt == "stylesheet": return "css"
    if rt == "script": return "js"
    if rt == "font": return "font"
    if rt == "image": return "image"
    return "other"

results = {}
with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()
    for label, vp, mobile in (("mobile", {"width": 375, "height": 812}, True), ("desktop", {"width": 1440, "height": 900}, False)):
        for rel in PAGES:
            ctx = browser.new_context(viewport=vp, is_mobile=mobile, has_touch=mobile)
            ctx.add_init_script(INIT)
            page = ctx.new_page()
            reqs = []
            def on_resp(r, reqs=reqs):
                try:
                    size = len(r.body())
                except Exception:
                    size = int(r.headers.get("content-length", 0) or 0)
                reqs.append((r.request.resource_type, r.url, size, r.status))
            page.on("response", on_resp)
            page.goto(BASE + rel, wait_until="networkidle")
            page.wait_for_timeout(500)
            lcp = page.evaluate("Math.round(window.__lcp)")
            cls = page.evaluate("Math.round(window.__cls * 1000) / 1000")
            by = {}
            for rt, url, size, st in reqs:
                k = kind(rt, url); by[k] = by.get(k, 0) + size
            hosts = sorted({urlparse(u).hostname for _, u, _, _ in reqs if urlparse(u).hostname not in ("localhost", "127.0.0.1")})
            results[f"{rel}@{label}"] = {"requests": len(reqs), "bytes": by, "total": sum(by.values()), "thirdParty": hosts, "lcpMs": lcp, "cls": cls}
            ctx.close()
    browser.close()

(out / f"perf-{args.label}.json").write_text(json.dumps(results, indent=1))
for label in ("mobile", "desktop"):
    rows = {k: v for k, v in results.items() if k.endswith("@" + label)}
    tot = sum(v["total"] for v in rows.values()) / len(rows)
    req = sum(v["requests"] for v in rows.values()) / len(rows)
    worst_lcp = max(rows.items(), key=lambda kv: kv[1]["lcpMs"])
    worst_cls = max(v["cls"] for v in rows.values())
    agg = {}
    for v in rows.values():
        for k, b in v["bytes"].items(): agg[k] = agg.get(k, 0) + b
    agg = {k: round(b / len(rows) / 1024) for k, b in sorted(agg.items(), key=lambda kv: -kv[1])}
    hosts = sorted({h for v in rows.values() for h in v["thirdParty"]})
    print(f"[{args.label}] {label}: avg {tot/1024:.0f} KB/page, avg {req:.1f} requests, avg KB by type {agg}, "
          f"worst LCP {worst_lcp[1]['lcpMs']} ms ({worst_lcp[0]}), worst CLS {worst_cls}, third-party {hosts}")
    home = results[f"index.html@{label}"]
    print(f"    home: {home['total']/1024:.0f} KB, {home['requests']} requests, LCP {home['lcpMs']} ms, CLS {home['cls']}")
