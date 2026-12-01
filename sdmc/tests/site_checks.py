"""SDMC multi-page checks (Python Playwright).

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/site_checks.py [--base http://localhost:8080]

* Every service page: loads (200), one H1 equal to the service title, breadcrumb trail
  Home > Our Services > category > service, sidebar marks the current service with
  aria-current, 3 related services, FAQ accordion works, JSON-LD contains Service +
  BreadcrumbList and no ratings, unique <title> and meta description.
* Services page: 6 categories / 11 services, filter buttons work with aria-pressed and
  a live status, arriving at services.html#<category> pre-selects that category,
  every category anchor in the nav dropdown exists.
* Crawl: every internal link and asset on every built page returns 200, except pages
  that are planned for later phases (reported, not failed, in staging).
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sdmc_testlib import CONTRAST_JS
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from urllib.parse import urljoin, urlparse
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"
PLANNED = {"about.html", "consultation.html", "contact.html", "industries.html", "knowledge-centre.html",
           "privacy-policy.html", "terms.html"}
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))

services = json.load(open("src/config/services.json", encoding="utf-8"))
cats = {c["id"]: c for c in services["categories"]}

with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))

    titles, descs = {}, {}
    for s in services["services"]:
        url = f"{BASE}services/{s['slug']}.html"
        resp = page.goto(url, wait_until="networkidle")
        name = s["slug"]
        h1 = page.locator("h1")
        crumbs = page.eval_on_selector_all(".sdmc-crumbs li", "els => els.map(e => e.textContent.trim())")
        current = page.eval_on_selector_all(".sdmc-service-menu a[aria-current=page]", "els => els.map(e => e.textContent.trim())")
        related = page.locator(".sdmc-related article").count()
        ld = page.eval_on_selector_all('script[type="application/ld+json"]', "els => els.map(e => e.textContent)")
        types = []
        for blob in ld:
            data = json.loads(blob)
            types += [g.get("@type") for g in data.get("@graph", [])]
        ok = (resp.status == 200 and h1.count() == 1 and h1.inner_text().strip() == s["title"]
              and crumbs == ["Home", "Our Services", cats[s["categoryId"]]["title"], s["title"]]
              and current == [s["title"]] and related == 3
              and "Service" in types and "BreadcrumbList" in types
              and not any(re.search(r"aggregateRating|\"review\"", b, re.I) for b in ld))
        check(f"Service page {name}", ok, f"status={resp.status} h1={h1.count()} crumbs={len(crumbs)} current={current} related={related} ld={types}")
        titles[name] = page.title()
        descs[name] = page.eval_on_selector('meta[name="description"]', "e => e.content")
        # FAQ accordion on the page
        btns = page.locator(".sdmc-acc-btn")
        if btns.count() >= 2:
            btns.nth(1).click()
            check(f"Service FAQ toggles ({name})", btns.nth(1).get_attribute("aria-expanded") == "true"
                  and btns.nth(0).get_attribute("aria-expanded") == "false")
        # Scope notes on regulated services
        if s["slug"] in ("auditing", "investment-analysis"):
            check(f"Scope note shown ({name})", page.locator(".sdmc-service-scope-note").count() == 1)
    check("All 11 service <title>s unique", len(set(titles.values())) == 11, str(len(set(titles.values()))))
    check("All 11 service meta descriptions unique", len(set(descs.values())) == 11)
    check("No 'guarantee' promise wording (except explicit 'do not guarantee')",
          all("guarantee" not in d.lower() for d in descs.values()))

    # Services catalogue
    page.goto(f"{BASE}services.html", wait_until="networkidle")
    n_cat = page.locator("[data-category]").count()
    n_srv = page.locator("[data-category] article").count()
    check("Services page lists 6 categories and 11 services", n_cat == 6 and n_srv == 11, f"{n_cat}/{n_srv}")
    check("Filter revealed by JS", page.is_visible("[data-sdmc-filter]"))
    page.click("[data-filter=accounting]")
    vis = page.eval_on_selector_all("[data-category]", "els => els.filter(e => !e.hidden).map(e => e.id)")
    status = page.eval_on_selector("[data-sdmc-filter-status]", "e => e.textContent")
    check("Filter shows only the chosen category + announces count", vis == ["accounting"] and "2 services" in status, f"{vis} / {status}")
    check("Filter aria-pressed reflects selection",
          page.get_attribute("[data-filter=accounting]", "aria-pressed") == "true" and page.get_attribute("[data-filter=all]", "aria-pressed") == "false")
    page.click("[data-filter=all]")
    check("'All services' restores all categories", page.eval_on_selector_all("[data-category]", "els => els.every(e => !e.hidden)"))
    page.evaluate("location.hash = '#training'")
    page.wait_for_timeout(300)
    vis = page.eval_on_selector_all("[data-category]", "els => els.filter(e => !e.hidden).map(e => e.id)")
    check("In-page hash change (#training) selects that category", vis == ["training"], str(vis))
    page.goto(f"{BASE}index.html", wait_until="domcontentloaded")
    page.goto(f"{BASE}services.html#erp", wait_until="networkidle")
    vis = page.eval_on_selector_all("[data-category]", "els => els.filter(e => !e.hidden).map(e => e.id)")
    check("Fresh load of services.html#erp pre-selects ERP", vis == ["erp"], str(vis))
    dropdown = page.eval_on_selector_all(".consen_menu .sub-menu a", "els => els.map(e => e.getAttribute('href'))")
    ids = page.eval_on_selector_all("[data-category]", "els => els.map(e => e.id)")
    check("Every nav dropdown anchor exists on services page", all(h.split("#")[1] in ids for h in dropdown), str(dropdown))

    # Contrast on inner pages
    INNER = {
        "services/investment-analysis.html": [".sdmc-crumbs a", ".sdmc-crumbs [aria-current]", ".breadcumb-content h1",
            ".sdmc-britcam-text", ".sdmc-service-eyebrow a", ".service-page-title h2", ".serivce-details-desc p",
            ".sdmc-service-scope-note p", ".sdmc-scope-box h3", ".sdmc-scope-box p", ".sdmc-ticks li span",
            ".widget-service-details-icon span", ".service-work-process-number span", ".service-work-process-title h3",
            ".service-work-process-desc p", ".sdmc-service-faq .sdmc-acc-btn", ".sdmc-service-faq .sdmc-acc-btn[aria-expanded=true]",
            ".sdmc-service-faq .sdmc-acc-panel p", ".sdmc-service-menu__group", ".sdmc-service-menu li:not(.active) a",
            ".sdmc-service-menu li.active a", ".widget-categories-box h2", ".widget-title2 h2", ".sdmc-sidebar-text",
            ".sdmc-sidebar-contact a", ".sdmc-card__meta", ".sdmc-related .sdmc-card p", ".sdmc-related .sdmc-link-arrow"],
        "services.html": [".sdmc-filter__btn[aria-pressed=false]", ".sdmc-filter__btn[aria-pressed=true]",
            ".sdmc-service-category__count", ".sdmc-service-category__head h2", ".sdmc-service-category__head p:last-child",
            ".sdmc-service-category:nth-of-type(even) .sdmc-service-category__head p:last-child", ".sdmc-service-tile h3",
            ".sdmc-service-tile p", ".sdmc-service-tile .sdmc-link-arrow"],
    }
    for rel, sels in INNER.items():
        page.goto(BASE + rel, wait_until="networkidle")
        bad = []
        for r in page.evaluate(CONTRAST_JS, sels):
            if r.get("missing") or r["ratio"] < r["need"]:
                bad.append(f"{r['sel']}: {'missing' if r.get('missing') else str(r['ratio']) + ':1'}")
        check(f"Contrast on {rel} ({len(sels)} elements)", not bad, "; ".join(bad))

    # Crawl internal links/assets
    seen, pending, broken = set(), set(), []
    queue = ["index.html", "services.html"] + [f"services/{s['slug']}.html" for s in services["services"]]
    pages_crawled = 0
    for rel in queue:
        page.goto(BASE + rel, wait_until="domcontentloaded")
        pages_crawled += 1
        refs = page.eval_on_selector_all("a[href], link[href], img[src], script[src]",
                                         "els => els.map(e => e.getAttribute('href') || e.getAttribute('src'))")
        for r in refs:
            if not r or r.startswith(("mailto:", "tel:", "#", "data:")):
                continue
            absu = urljoin(BASE + rel, r).split("#")[0]
            if urlparse(absu).netloc != urlparse(BASE).netloc or absu in seen:
                continue
            seen.add(absu)
            target = urlparse(absu).path.lstrip("/")
            st = ctx.request.get(absu).status
            if st != 200:
                if target in PLANNED:
                    pending.add(target)
                else:
                    broken.append(f"{st} {target} (from {rel})")
    check(f"Crawl: {pages_crawled} pages, {len(seen)} unique internal URLs — no broken links/assets", not broken, "; ".join(broken[:5]))
    print(f"(planned pages not built yet: {sorted(pending)})")
    check("No JavaScript errors across pages", not errors, "; ".join(errors[:3]))
    browser.close()

w = max(len(n) for n, _, _ in results)
for n, ok, d in results:
    print(f"{'PASS' if ok else 'FAIL'}  {n:<{w}}  {d if not ok else ''}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} checks passed")
sys.exit(1 if fails else 0)
