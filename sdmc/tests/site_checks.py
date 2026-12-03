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
PLANNED = set()  # all pages exist from Phase 5
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))

services = json.load(open("src/config/services.json", encoding="utf-8"))
contact = json.load(open("src/config/contact.json", encoding="utf-8"))
industries = json.load(open("src/config/industries.json", encoding="utf-8"))["industries"]
consultants = json.load(open("src/config/consultants.json", encoding="utf-8"))["consultants"]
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

    # ---------------- Phase 5 pages
    def h1_and_status(rel):
        r = page.goto(BASE + rel, wait_until="networkidle")
        return r.status, page.locator("h1").count(), page.locator("h1").first.inner_text().strip()

    st, n, h = h1_and_status("about.html")
    check("About: loads with one H1", st == 200 and n == 1 and h == "About Us", f"{st} {n} {h}")
    check("About: mission + vision + 4 approach steps + 6 expertise links",
          page.locator(".sdmc-mission__card").count() == 2 and page.locator(".sdmc-approach__list li").count() == 4
          and page.locator(".sdmc-expertise-list a").count() == 6)
    check("About: consultant profile (name + designation, no stock photo)",
          page.locator("#consultants").count() == 1 and consultants[0]["name"] in page.inner_text("#consultants")
          and consultants[0]["designation"] in page.inner_text("#consultants")
          and page.locator("#consultants img[src*='consultants/']").count() == 1)
    check("About: no unverified claims (years, clients, certified, award)",
          not re.search(r"\b\d+\+?\s*(years|clients|companies)\b|certified|award", page.inner_text("main"), re.I))

    st, n, h = h1_and_status("industries.html")
    rows = page.locator(".sdmc-industry-row").count()
    links = page.eval_on_selector_all(".sdmc-industry-row__services a", "els => els.map(e => e.getAttribute('href'))")
    check("Industries: 6 segments, each with 3 service links that resolve", st == 200 and n == 1 and rows == 6 and len(links) == 18
          and all(ctx.request.get(urljoin(BASE + "industries.html", l)).status == 200 for l in set(links)), f"rows={rows} links={len(links)}")
    check("Industries: no case studies / client logos / project claims",
          not re.search(r"case stud|our clients include|completed project", page.inner_text("main"), re.I))

    st, n, h = h1_and_status("knowledge-centre.html")
    check("Knowledge Centre: empty state shown (no approved articles), no fabricated posts",
          st == 200 and n == 1 and page.locator(".sdmc-knowledge-empty").count() == 1 and page.locator("[data-kc-item]").count() == 0)

    st, n, h = h1_and_status("consultation.html")
    check("Consultation page: form + 3 next steps + contact alternatives + FAQ",
          st == 200 and n == 1 and page.locator("#consultation-form").count() == 1 and page.locator(".sdmc-next-steps li").count() == 3
          and page.locator(".sdmc-acc-btn").count() == 7)
    sent = []
    page.on("request", lambda r: r.method not in ("GET", "HEAD") and sent.append(r.url))
    page.fill("#cf-name", "Test Person"); page.fill("#cf-email", "test@example.lk"); page.fill("#cf-phone", "0771234567")
    page.select_option("#cf-service", "auditing"); page.check("#cf-privacy"); page.click("[data-sdmc-submit]"); page.wait_for_timeout(500)
    check("Consultation page: valid submit sends nothing and says not sent",
          not sent and "not been sent" in page.inner_text("#cf-status"))

    st, n, h = h1_and_status("contact.html")
    txt = page.inner_text("main")
    check("Contact: verified address, telephone, mobile and email shown",
          all(x in txt for x in (contact["address"]["lines"][0], contact["telephone"]["display"], contact["mobile"]["display"], contact["email"]["display"])))
    hrefs = page.eval_on_selector_all("main a[href^='tel:'], main a[href^='mailto:']", "els => els.map(e => e.getAttribute('href'))")
    check("Contact: click-to-call and mailto links use config values",
          contact["telephone"]["href"] in hrefs and contact["mobile"]["href"] in hrefs and contact["email"]["href"] in hrefs)
    check("Contact: no unverified map embed or opening hours",
          page.locator("iframe").count() == 0 and not re.search(r"opening hours|\b\d{1,2}[.:]\d{2}\s*(am|pm)?\s*(to|-)", txt, re.I))
    check("Contact: info@sdmc.lk not displayed (unverified)", "info@sdmc.lk" not in page.content())

    for rel in ("privacy-policy.html", "terms.html"):
        st, n, h = h1_and_status(rel)
        robots = page.eval_on_selector('meta[name="robots"]', "e => e.content")
        check(f"{rel}: draft notice shown and noindex", st == 200 and "Draft" in page.inner_text(".sdmc-notice") and "noindex" in robots)
    check("Footer does not link legal drafts while unapproved",
          page.locator("footer a[href$='privacy-policy.html'], footer a[href$='terms.html']").count() == 0)

    r = page.goto(BASE + "services/does-not-exist/page.html", wait_until="networkidle")
    broken_404 = page.evaluate("[...document.querySelectorAll('link[rel=stylesheet][href^=\"/\"]')].length")
    css_ok = page.evaluate("getComputedStyle(document.body).fontFamily.includes('Rubik')")
    links404 = page.eval_on_selector_all(".sdmc-404__actions a", "els => els.map(e => e.getAttribute('href'))")
    check("404 at a nested URL: status 404, styled (root-absolute assets), 3 working links",
          r.status == 404 and broken_404 > 0 and css_ok and len(links404) == 3
          and all(ctx.request.get(urljoin(BASE, l)).status == 200 for l in links404), f"status={r.status} links={links404}")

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
        "about.html": [".sdmc-mission__card h2", ".sdmc-mission__card p", ".sdmc-approach .sdmc-card p",
            ".sdmc-expertise-list strong", ".sdmc-expertise-list small", ".about-area .about-text1"],
        "industries.html": [".sdmc-industry-row__body h2", ".sdmc-industry-row__lead", ".sdmc-industry-row__body p:not(.sdmc-industry-row__lead)",
            ".sdmc-industry-row__label", ".sdmc-industry-row__services a"],
        "knowledge-centre.html": [".sdmc-knowledge-empty h3", ".sdmc-knowledge-empty p", ".sdmc-chips li"],
        "consultation.html": [".sdmc-next-steps h3", ".sdmc-next-steps p", ".sdmc-next-steps__num", ".sdmc-contact-card .sdmc-sidebar-contact a",
            ".sdmc-faq-band .sdmc-acc-btn", ".sdmc-faq-band .sdmc-acc-panel p", ".sdmc-form-panel label"],
        "contact.html": [".sdmc-contact-box h3", ".sdmc-contact-box address", ".sdmc-contact-box a", ".sdmc-person p", ".sdmc-person__initials"],
        "privacy-policy.html": [".sdmc-legal__tag", ".sdmc-legal__guide", ".sdmc-legal__outline h3", ".sdmc-legal__contact a"],
        "404.html": [".sdmc-404__code", ".sdmc-404 h1", ".sdmc-404__text", ".sdmc-404__actions .sdmc-btn--outline"],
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
    queue = ["index.html", "services.html", "about.html", "industries.html", "knowledge-centre.html",
             "consultation.html", "contact.html", "privacy-policy.html", "terms.html", "404.html"] + [f"services/{s['slug']}.html" for s in services["services"]]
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
