"""Exercise the Knowledge Centre search/filter and the article template with TEST FIXTURES.

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/fixture_checks.py [--base http://localhost:8080]

The script rebuilds dist/ with `--fixtures` (staging only), runs the checks, then rebuilds
dist/ WITHOUT fixtures so no fixture page is left behind. It also verifies that a
production build refuses `--fixtures`.
"""
import argparse, json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))

def build(*extra):
    return subprocess.run(["node", "build/build.mjs", *extra], capture_output=True, text=True, stdin=subprocess.DEVNULL)

prod = build("--env=production", "--fixtures")
check("Production build refuses --fixtures", prod.returncode != 0 and "not allowed" in (prod.stderr + prod.stdout))

fx = build("--fixtures")
check("Staging build with fixtures succeeds", fx.returncode == 0, fx.stderr[-300:])
try:
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="msedge")
        except Exception:
            browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BASE + "knowledge-centre.html", wait_until="networkidle")
        check("KC tools revealed when articles exist", page.is_visible("[data-sdmc-kc]"))
        items = page.locator("[data-kc-item]")
        check("KC shows 3 fixture articles, newest first", items.count() == 3
              and "Organising" in items.nth(0).inner_text(), str(items.count()))
        page.fill("#kc-search", "payroll"); page.wait_for_timeout(400)
        vis = page.eval_on_selector_all("[data-kc-item]", "els => els.filter(e => !e.hidden).length")
        check("KC keyword search filters results + announces count", vis == 1 and "1 article" in page.inner_text("#kc-status"), str(vis))
        page.fill("#kc-search", "zzzz-no-match"); page.wait_for_timeout(400)
        check("KC no-match shows empty state", page.is_visible("[data-kc-empty]"))
        page.fill("#kc-search", ""); page.wait_for_timeout(400)
        page.click("[data-kc-cat='Accounting']")
        vis = page.eval_on_selector_all("[data-kc-item]", "els => els.filter(e => !e.hidden).length")
        check("KC category filter + aria-pressed", vis == 1 and page.get_attribute("[data-kc-cat='Accounting']", "aria-pressed") == "true", str(vis))

        r = page.goto(BASE + "articles/fixture-preparing-for-a-consultation.html", wait_until="networkidle")
        meta = page.inner_text(".sdmc-article-meta")
        check("Article: loads, one H1, breadcrumb to Knowledge Centre", r.status == 200 and page.locator("h1").count() == 1
              and page.eval_on_selector_all(".sdmc-crumbs li", "e => e.length") == 3)
        check("Article: published, last reviewed, tax year and reviewer shown",
              all(k.lower() in meta.lower() for k in ("Published", "Last reviewed", "Applicable tax year", "Reviewed by")), meta.replace("\n", " | "))
        check("Article: related articles listed", page.locator(".sdmc-related-articles li").count() >= 1)
        check("Article: general-information disclaimer present", "not professional advice" in page.inner_text("main"))
        check("Fixture pages are noindex and labelled", "noindex" in page.eval_on_selector('meta[name="robots"]', "e => e.content")
              and "Test fixture" in page.inner_text("main"))
        page.goto(BASE + "articles/fixture-organising-business-records.html", wait_until="networkidle")
        ref = page.locator(".sdmc-references a")
        check("Article: official references open safely in a new tab", ref.count() == 1 and ref.get_attribute("target") == "_blank"
              and "noopener" in (ref.get_attribute("rel") or ""))
        check("No JavaScript errors", not errors, "; ".join(errors))
        browser.close()
finally:
    clean = build()
    check("dist/ rebuilt without fixtures afterwards", clean.returncode == 0)
    import pathlib
    check("No fixture pages left in dist/", not list(pathlib.Path("dist").glob("articles/fixture-*")))

w = max(len(n) for n, _, _ in results)
for n, ok, d in results:
    print(f"{'PASS' if ok else 'FAIL'}  {n:<{w}}  {d if not ok else ''}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} checks passed")
sys.exit(1 if fails else 0)
