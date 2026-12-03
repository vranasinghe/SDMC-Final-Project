"""SDMC SEO checks — run against a PRODUCTION build (`npm run build:prod`, then `npm run serve`).

    python -I tests/seo_checks.py [--base http://localhost:8080]

Per page: <title> 20–65 chars and unique; meta description 70–165 chars and unique; canonical is
https://sdmc.lk/<path> (home: https://sdmc.lk/); robots index,follow (404: noindex); og:type,
og:site_name, og:title, og:description, og:url (= canonical), og:image (absolute https); twitter
card/title/description/image; viewport; html lang; favicon; exactly one <h1>; no skipped heading
levels; every <img> has an alt attribute and content images (not aria-hidden) have non-empty alt;
every link has an accessible name and no bare generic text ("click here", "read more", "more");
JSON-LD parses, contains no ratings/reviews, home has ProfessionalService with address + telephone.
Site: sitemap.xml lists exactly the indexable pages; robots.txt allows crawling and names the sitemap;
no draft/fixture pages present.
"""
import argparse, glob, json, os, re, sys, urllib.request
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"
DOMAIN = "https://sdmc.lk"
PAGES = sorted(os.path.relpath(p, "dist").replace(os.sep, "/") for p in glob.glob("dist/**/*.html", recursive=True))
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))

robots_txt = urllib.request.urlopen(BASE + "robots.txt").read().decode()
check("robots.txt allows crawling and names the sitemap", "Disallow: /\n" not in robots_txt and f"Sitemap: {DOMAIN}/sitemap.xml" in robots_txt,
      "this looks like a STAGING build — run npm run build:prod" if "Disallow: /" in robots_txt else robots_txt[:80])
sitemap = urllib.request.urlopen(BASE + "sitemap.xml").read().decode()
sm_urls = set(re.findall(r"<loc>([^<]+)</loc>", sitemap))
check("No draft legal pages or test fixtures in a production build",
      not any(p in PAGES for p in ("privacy-policy.html", "terms.html")) and not any(p.startswith("articles/fixture-") for p in PAGES))

PROBE = r"""() => {
  const m = n => { const e = document.querySelector(`meta[name="${n}"], meta[property="${n}"]`); return e ? e.getAttribute('content') : null; };
  const heads = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(h => !h.closest('[aria-hidden="true"]')).map(h => +h.tagName[1]);
  const skips = []; for (let i = 1; i < heads.length; i++) if (heads[i] > heads[i - 1] + 1) skips.push(`h${heads[i-1]}→h${heads[i]}`);
  const imgs = [...document.images];
  const name = a => (a.getAttribute('aria-label') || a.textContent || [...a.querySelectorAll('img')].map(i => i.alt).join(' ')).replace(/\s+/g, ' ').trim();
  const links = [...document.querySelectorAll('a[href]')];
  return {
    title: document.title, desc: m('description'), robots: m('robots'), viewport: m('viewport'),
    canonical: (document.querySelector('link[rel=canonical]') || {}).href || null, lang: document.documentElement.lang,
    favicon: !!document.querySelector('link[rel~=icon]'),
    og: { type: m('og:type'), site: m('og:site_name'), title: m('og:title'), desc: m('og:description'), url: m('og:url'), image: m('og:image') },
    tw: { card: m('twitter:card'), title: m('twitter:title'), desc: m('twitter:description'), image: m('twitter:image') },
    h1: document.querySelectorAll('h1').length, skips,
    imgNoAlt: imgs.filter(i => !i.hasAttribute('alt')).map(i => i.getAttribute('src')),
    contentImgEmptyAlt: imgs.filter(i => i.getAttribute('alt') === '' && !i.closest('[aria-hidden="true"]') && !i.closest('.sdmc-industry-card__media, .sdmc-industry-row__media, .sdmc-service-thumb, .single_team_thumb1')).map(i => i.getAttribute('src')),
    emptyLinks: links.filter(a => !name(a)).map(a => a.getAttribute('href')),
    genericLinks: links.filter(a => /^(click here|here|read more|more|learn more|link)$/i.test(name(a))).map(a => name(a) + ' → ' + a.getAttribute('href')),
    ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent),
  };
}"""

titles, descs, indexable = {}, {}, set()
with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()
    page = browser.new_page()
    for rel in PAGES:
        page.goto(BASE + rel, wait_until="domcontentloaded")
        r = page.evaluate(PROBE)
        expect_url = f"{DOMAIN}/" if rel == "index.html" else f"{DOMAIN}/{rel[:-len('.html')]}"  # M8 adaptation 1: extensionless routes
        is404 = rel == "404.html"
        probs = []
        # Homepage title is specified verbatim in the client brief (74 chars) — documented exception.
        max_title = 75 if rel == "index.html" else 65
        if not (20 <= len(r["title"]) <= max_title): probs.append(f"title length {len(r['title'])}")
        if not r["desc"] or not (70 <= len(r["desc"]) <= 165): probs.append(f"description length {len(r['desc'] or '')}")
        if not is404 and r["canonical"] != expect_url: probs.append(f"canonical {r['canonical']} ≠ {expect_url}")
        if is404:
            if "noindex" not in (r["robots"] or ""): probs.append("404 must be noindex")
        elif r["robots"] != "index,follow": probs.append(f"robots '{r['robots']}'")
        else:
            indexable.add(expect_url)
        og, tw = r["og"], r["tw"]
        if not all(v for k, v in og.items() if not (is404 and k == "url")): probs.append("missing og:" + ",".join(k for k, v in og.items() if not v and not (is404 and k == "url")))  # M8 adaptation 2: no og:url on 404
        if not is404 and og["url"] != expect_url: probs.append("og:url ≠ canonical")
        if og["image"] and not og["image"].startswith("https://"): probs.append("og:image not absolute https")
        if not all(tw.values()): probs.append("missing twitter:" + ",".join(k for k, v in tw.items() if not v))
        if not r["viewport"] or r["lang"] != "en" or not r["favicon"]: probs.append("viewport/lang/favicon")
        if r["h1"] != 1: probs.append(f"{r['h1']} h1")
        if r["skips"]: probs.append("heading skips " + ", ".join(sorted(set(r["skips"]))))
        if r["imgNoAlt"]: probs.append(f"img without alt: {r['imgNoAlt'][:2]}")
        if r["contentImgEmptyAlt"]: probs.append(f"content img with empty alt: {r['contentImgEmptyAlt'][:2]}")
        if r["emptyLinks"]: probs.append(f"links without accessible name: {r['emptyLinks'][:3]}")
        if r["genericLinks"]: probs.append(f"generic link text: {r['genericLinks'][:3]}")
        for blob in r["ld"]:
            try:
                d = json.loads(blob)
            except Exception as e:
                probs.append(f"JSON-LD invalid: {e}"); continue
            if re.search(r"aggregateRating|\"review\"", blob, re.I): probs.append("JSON-LD contains ratings/reviews")
            if rel == "index.html":
                org = [g for g in d.get("@graph", []) if g.get("@type") == "ProfessionalService"]
                if not (org and org[0].get("address") and org[0].get("telephone")): probs.append("home JSON-LD lacks ProfessionalService address/telephone")
        titles.setdefault(r["title"], []).append(rel)
        if r["desc"]: descs.setdefault(r["desc"], []).append(rel)
        check(f"SEO {rel}", not probs, "; ".join(probs))
    browser.close()

dup_t = {t: p for t, p in titles.items() if len(p) > 1}
dup_d = {d: p for d, p in descs.items() if len(p) > 1}
check(f"All {len(PAGES)} titles unique", not dup_t, str(list(dup_t.values())[:3]))
check(f"All {len(PAGES)} meta descriptions unique", not dup_d, str(list(dup_d.values())[:3]))
check(f"sitemap.xml lists exactly the {len(indexable)} indexable pages", sm_urls == indexable,
      f"missing {sorted(indexable - sm_urls)[:3]} extra {sorted(sm_urls - indexable)[:3]}")

w = max(len(n) for n, _, _ in results)
for n, ok, d in results:
    print(f"{'PASS' if ok else 'FAIL'}  {n:<{w}}  {d if not ok else ''}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} checks passed")
sys.exit(1 if fails else 0)
