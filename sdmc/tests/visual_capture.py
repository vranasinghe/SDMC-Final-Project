"""SDMC visual capture + runtime guard checks (Python Playwright, installed Edge/Chrome).

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/visual_capture.py [--base http://localhost:8080] [--pages index.html ...]
                                       [--widths 1440,768,375] [--out ../docs/phase-screenshots/phase-1]

For each page and width it:
  * captures full-page + above-the-fold PNG screenshots,
  * records console errors / page errors / failed requests,
  * enforces the external-request allow-list (SECURITY_BASELINE.md §2.6),
  * checks for horizontal overflow (document wider than viewport),
  * checks for images that failed to load.
Writes <out>/capture-log.json and exits 1 if any check fails.
"""
import argparse, json, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ALLOWED_HOSTS = {"localhost", "127.0.0.1"}  # fonts are self-hosted since Phase 8: no third-party hosts at all
HEIGHTS = {320: 640, 375: 812, 390: 844, 414: 896, 768: 1024, 1024: 768, 1280: 800, 1440: 900, 1920: 1080}

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
ap.add_argument("--pages", nargs="*", default=["index.html"])
ap.add_argument("--widths", default="1440,768,375")
ap.add_argument("--out", default="../docs/phase-screenshots/phase-1")
ap.add_argument("--no-full", action="store_true", help="skip full-page screenshots")
args = ap.parse_args()

out = pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)
widths = [int(w) for w in args.widths.split(",")]
results, failures = {}, []

def launch(p):
    for ch in ("msedge", "chrome"):
        try:
            return p.chromium.launch(channel=ch), ch
        except Exception:
            pass
    return p.chromium.launch(), "bundled-chromium"

with sync_playwright() as p:
    browser, used = launch(p)
    for page_path in args.pages:
        for w in widths:
            key = f"{page_path}@{w}"
            ctx = browser.new_context(viewport={"width": w, "height": HEIGHTS.get(w, 900)})
            page = ctx.new_page()
            rec = {"console_errors": [], "failed_requests": [], "disallowed_hosts": set(), "post_requests": []}
            page.on("console", lambda m, r=rec: m.type == "error" and r["console_errors"].append(m.text[:300]))
            page.on("pageerror", lambda e, r=rec: r["console_errors"].append("pageerror: " + str(e)[:300]))
            page.on("requestfailed", lambda q, r=rec: r["failed_requests"].append(q.url[:200]))
            page.on("response", lambda s, r=rec: s.status >= 400 and r["failed_requests"].append(f"{s.status} {s.url[:200]}"))
            def on_req(q, r=rec):
                host = urlparse(q.url).hostname
                if q.url.startswith("http") and host not in ALLOWED_HOSTS:
                    r["disallowed_hosts"].add(host)
                if q.method not in ("GET", "HEAD"):
                    r["post_requests"].append(f"{q.method} {q.url[:200]}")
            page.on("request", on_req)
            page.goto(f"{args.base}/{page_path}", wait_until="networkidle", timeout=60000)
            # scroll through so lazy content and scroll-reveal animations settle
            h = page.evaluate("document.documentElement.scrollHeight")
            y = 0
            while y < h:
                page.evaluate(f"window.scrollTo(0,{y})"); page.wait_for_timeout(80); y += 400
                h = page.evaluate("document.documentElement.scrollHeight")
            page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(600)
            rec["overflow_px"] = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            rec["broken_images"] = page.evaluate(
                "[...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'))")
            rec["page_height"] = h
            stem = page_path.replace("/", "_").replace(".html", "")
            page.screenshot(path=str(out / f"{stem}_{w}_fold.png"))
            if not args.no_full:
                page.screenshot(path=str(out / f"{stem}_{w}_full.png"), full_page=True)
            rec["disallowed_hosts"] = sorted(h for h in rec["disallowed_hosts"] if h)
            for name in ("console_errors", "failed_requests", "disallowed_hosts", "broken_images", "post_requests"):
                if rec[name]:
                    failures.append(f"{key}: {name}: {rec[name]}")
            if rec["overflow_px"] > 0:
                failures.append(f"{key}: horizontal overflow {rec['overflow_px']}px")
            results[key] = rec
            status = "FAIL" if any(f.startswith(key + ":") for f in failures) else "ok"
            print(f"{status:4} {key:28} height={h:<6} overflow={rec['overflow_px']} errors={len(rec['console_errors'])}")
            ctx.close()
    browser.close()

(out / "capture-log.json").write_text(json.dumps({"browser": used, "base": args.base, "results": results,
                                                  "failures": failures}, indent=2, default=list))
print(f"browser: {used}; {len(failures)} failure(s)")
for f in failures:
    print("  -", f)
sys.exit(1 if failures else 0)
