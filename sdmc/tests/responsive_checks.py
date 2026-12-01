"""SDMC responsive checks — every page at the 9 widths from the brief.

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/responsive_checks.py [--base http://localhost:8080] [--pages a.html b.html]
                                         [--widths 320,375,...] [--shots] [--out ../docs/phase-screenshots/phase-7]

Per page × width it measures (no eyeballing):
  overflow   document wider than the viewport, OR any visible content element extending past
             the viewport edge (the template's `overflow-x:hidden` would otherwise mask it).
             Decorative, aria-hidden shapes are ignored.
  clipped    text containers whose content is cut off (scrollWidth/Height > client size with
             overflow hidden/clip), and single words wider than their box.
  overlap    siblings in the same grid row/flex list whose boxes intersect.
  targets    interactive controls smaller than 24×24 CSS px (WCAG 2.5.8, inline text links
             exempt) → FAIL; non-inline controls under 44 px tall → reported as advisory.
  text       visible text smaller than 12 px → FAIL (advisory under 14 px).
  images     broken images, or images wider than their container.
  header     sticky/fixed header taller than 25% of the viewport height.
Writes <out>/responsive-report.json; exits 1 on any FAIL.
"""
import argparse, glob, json, os, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
ap.add_argument("--pages", nargs="*")
ap.add_argument("--widths", default="320,375,390,414,768,1024,1280,1440,1920")
ap.add_argument("--shots", action="store_true", help="save an above-the-fold JPEG per page/width")
ap.add_argument("--out", default="../docs/phase-screenshots/phase-7")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"
PAGES = args.pages or sorted(os.path.relpath(p, "dist").replace(os.sep, "/") for p in glob.glob("dist/**/*.html", recursive=True))
WIDTHS = [int(w) for w in args.widths.split(",")]
HEIGHT = {320: 640, 375: 812, 390: 844, 414: 896, 768: 1024, 1024: 768, 1280: 800, 1440: 900, 1920: 1080}
out = pathlib.Path(args.out); out.mkdir(parents=True, exist_ok=True)

PROBE = r"""() => {
  const vw = document.documentElement.clientWidth, vh = innerHeight;
  const res = { overflow: [], clipped: [], overlap: [], targetsFail: [], targetsAdvisory: [], textFail: [], textAdvisory: [], images: [], header: null };
  const visible = el => { const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false;
    const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const decorative = el => !!el.closest('[aria-hidden="true"], .slider-shape, [class*="shape"], .britcam-shape, .sdmc-skip-link, .sdmc-visually-hidden, script, style');
  const hiddenAncestor = el => { for (let n = el; n; n = n.parentElement) { if (n.hidden) return true; } return false; };
  const label = el => (el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.') : '') + ' "' + (el.textContent || el.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 30) + '"');

  // overflow
  const docOver = document.documentElement.scrollWidth - vw;
  if (docOver > 1) res.overflow.push('document is ' + docOver + 'px wider than viewport');
  for (const el of document.querySelectorAll('body *')) {
    if (decorative(el) || hiddenAncestor(el) || !visible(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.right > vw + 1 || r.left < -1) {
      // ignore children of an element already reported, and off-canvas fixed widgets
      const cs = getComputedStyle(el);
      if (cs.position === 'fixed' && (r.left >= vw || r.right <= 0)) continue;
      if (![...res.overflow].some(o => o.el && o.node.contains(el))) res.overflow.push({ el: label(el), node: el, right: Math.round(r.right), left: Math.round(r.left) });
    }
  }
  res.overflow = res.overflow.map(o => typeof o === 'string' ? o : `${o.el} spans ${o.left}→${o.right} (vw ${vw})`).slice(0, 8);

  // clipped text
  for (const el of document.querySelectorAll('h1,h2,h3,h4,h5,h6,p,a,button,label,li,span,td,th,dd,dt,summary,small,strong')) {
    if (decorative(el) || hiddenAncestor(el) || !visible(el)) continue;
    const cs = getComputedStyle(el);
    const clips = /(hidden|clip)/.test(cs.overflowX + cs.overflowY) || cs.textOverflow === 'ellipsis';
    if (clips && (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 2) && el.clientWidth > 0) res.clipped.push(label(el) + ' (content cut off)');
    if (el.children.length === 0 && el.textContent.trim()) {
      const range = document.createRange(); range.selectNodeContents(el);
      const tr = range.getBoundingClientRect(), br = el.getBoundingClientRect();
      if (tr.width > br.width + 3 && cs.overflowWrap !== 'anywhere' && cs.whiteSpace !== 'nowrap' && el.scrollWidth > el.clientWidth + 2) res.clipped.push(label(el) + ' (word wider than box)');
    }
  }

  // overlap among siblings in grids / flex lists
  const containers = document.querySelectorAll('.row, [class*="__actions"], .sdmc-filter, .sdmc-chips, .sdmc-topbar, .nav_scroll, .sdmc-crumbs, .sdmc-hero__actions, .sdmc-cta__actions, .sdmc-industry-row__services, .sdmc-footer-legal, ul, ol, .sdmc-form__row');
  for (const c of containers) {
    if (decorative(c) || hiddenAncestor(c) || !visible(c)) continue;
    const kids = [...c.children].filter(k => visible(k) && !decorative(k) && getComputedStyle(k).position !== 'absolute');
    for (let i = 0; i < kids.length; i++) for (let j = i + 1; j < kids.length; j++) {
      const a = kids[i].getBoundingClientRect(), b = kids[j].getBoundingClientRect();
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left), oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 2 && oy > 2) res.overlap.push(`${label(kids[i])} × ${label(kids[j])} (${Math.round(ox)}×${Math.round(oy)}px)`);
    }
  }

  // touch targets
  for (const el of document.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea, [role=button], summary')) {
    if (hiddenAncestor(el) || !visible(el) || el.closest('.sdmc-skip-link')) continue;
    if (el.closest('[aria-hidden="true"]')) continue;
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    const inline = el.tagName === 'A' && cs.display === 'inline' && el.parentElement && /^(P|LI|SPAN|DD|ADDRESS|SMALL|STRONG)$/.test(el.parentElement.tagName)
                   && el.parentElement.textContent.trim().length > el.textContent.trim().length + 3;
    if (inline) continue;
    const w = Math.round(r.width), h = Math.round(r.height);
    if (w < 24 || h < 24) res.targetsFail.push(`${label(el)} ${w}×${h}`);
    else if (h < 44 && !/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName) && cs.display !== 'inline') res.targetsAdvisory.push(`${label(el)} ${w}×${h}`);
  }

  // text size
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  while (walker.nextNode()) {
    const n = walker.currentNode; if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (!el || seen.has(el) || decorative(el) || hiddenAncestor(el) || !visible(el)) continue;
    seen.add(el);
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 12) res.textFail.push(`${label(el)} ${fs}px`); else if (fs < 14) res.textAdvisory.push(`${label(el)} ${fs}px`);
  }

  // images
  for (const img of document.images) {
    if (!visible(img) || decorative(img)) continue;
    if (img.complete && img.naturalWidth === 0) res.images.push('broken: ' + img.getAttribute('src'));
    const p = img.parentElement.getBoundingClientRect(), r = img.getBoundingClientRect();
    if (r.width > p.width + 2 && getComputedStyle(img.parentElement).overflow === 'visible') res.images.push(`wider than container: ${img.getAttribute('src')} ${Math.round(r.width)} > ${Math.round(p.width)}`);
  }

  // desktop nav must sit on ONE line inside the white header box, CTA included
  const bar = document.querySelector('#sticky-header .header-bg');
  if (bar && visible(bar)) {
    const br = bar.getBoundingClientRect();
    const items = [...document.querySelectorAll('#sticky-header .nav_scroll > li > a, #sticky-header .header-button a')].filter(visible);
    // same line = vertical centres within 20px of the first link's centre (the CTA is taller than text links)
    const cy = a => { const r = a.getBoundingClientRect(); return (r.top + r.bottom) / 2; };
    const off = items.filter(a => Math.abs(cy(a) - cy(items[0])) > 20);
    if (off.length) res.overlap.push('desktop nav wraps: ' + off.map(label).join(', ') + ' not on the first line');
    for (const a of items) { const r = a.getBoundingClientRect(); if (r.bottom > br.bottom + 1 || r.right > br.right + 1 || r.top < br.top - 1) res.overflow.push(label(a) + ' falls outside the header box'); }
  }
  // the primary call to action must be reachable at every width (desktop CTA, or mobile menu button)
  const deskHdr = document.getElementById('sticky-header');
  if (deskHdr && visible(deskHdr)) {
    const cta = document.querySelector('.sdmc-header-cta a');
    if (!cta || !visible(cta)) res.overlap.push('header "Book a Consultation" button is not visible');
  } else {
    const tog = document.querySelector('.sdmc-menu-toggle');
    if (!tog || !visible(tog)) res.overlap.push('neither the desktop header nor the mobile menu button is visible');
  }
  // decorations must not sit on top of hero text
  const heroText = [...document.querySelectorAll('.sdmc-hero h1, .sdmc-hero .slider-content p, .sdmc-hero__actions a')].filter(visible);
  for (const d of document.querySelectorAll('.sdmc-hero .slider-shape img')) {
    if (!visible(d)) continue;
    const dr = d.getBoundingClientRect();
    if (dr.width > 300) continue;                                  // large background blobs sit behind by design
    for (const t of heroText) { const tr = t.getBoundingClientRect();
      if (Math.min(dr.right, tr.right) - Math.max(dr.left, tr.left) > 4 && Math.min(dr.bottom, tr.bottom) - Math.max(dr.top, tr.top) > 4)
        res.overlap.push('hero decoration ' + d.getAttribute('src').split('/').pop() + ' overlaps ' + label(t)); }
  }

  // sticky header height
  for (const h of [document.getElementById('sticky-header'), document.querySelector('.sdmc-mobile-header')]) {
    if (!h || getComputedStyle(h).display === 'none') continue;
    const r = h.getBoundingClientRect();
    res.header = Math.round(r.height);
    if (r.height > vh * 0.25) res.headerTooTall = `${Math.round(r.height)}px > 25% of ${vh}px`;
  }
  return res;
}"""

report, fails, advisories = {}, [], {}
with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()
    for w in WIDTHS:
        # Phones/tablets in portrait: emulate a real touch device (pointer: coarse), as users have.
        touch = w < 768
        ctx = browser.new_context(viewport={"width": w, "height": HEIGHT.get(w, 900)}, is_mobile=touch, has_touch=touch,
                                  device_scale_factor=2 if touch else 1)
        page = ctx.new_page()
        fonts_failed = []
        page.on("requestfailed", lambda r, f=fonts_failed: "fonts.g" in r.url and f.append(r.url))
        for rel in PAGES:
            page.goto(BASE + rel, wait_until="networkidle")
            page.wait_for_timeout(150)
            # sticky state as well: scroll a little so the fixed desktop header is measured
            r = page.evaluate(PROBE)
            page.evaluate("window.scrollTo(0, 400)"); page.wait_for_timeout(250)
            r2 = page.evaluate(PROBE)
            r["headerSticky"] = r2.get("header"); r["headerTooTallSticky"] = r2.get("headerTooTall")
            key = f"{rel}@{w}"
            report[key] = r
            for kind in ("overflow", "clipped", "overlap", "targetsFail", "textFail", "images"):
                for item in r[kind]:
                    fails.append(f"{key} [{kind}] {item}")
            for k in ("headerTooTall", "headerTooTallSticky"):
                if r.get(k):
                    fails.append(f"{key} [header] {r[k]}")
            for kind in ("targetsAdvisory", "textAdvisory"):
                for item in r[kind]:
                    advisories.setdefault(kind, set()).add(f"@{w} {item}")
            if args.shots:
                page.evaluate("window.scrollTo(0, 0)"); page.wait_for_timeout(200)
                page.screenshot(path=str(out / f"{rel.replace('/', '_').replace('.html', '')}_{w}.jpg"), type="jpeg", quality=70)
        print(f"width {w:>4}: {len(PAGES)} pages checked; failures so far {len(fails)}; font CSS failed to load on {len(set(fonts_failed))} request(s)")
        ctx.close()
    browser.close()

(out / "responsive-report.json").write_text(json.dumps({"pages": PAGES, "widths": WIDTHS, "results": report,
    "failures": fails, "advisories": {k: sorted(v) for k, v in advisories.items()}}, indent=1, default=list))
print(f"\n{len(PAGES)} pages × {len(WIDTHS)} widths = {len(PAGES) * len(WIDTHS)} checks; {len(fails)} failure(s)")
for f in fails[:60]:
    print("FAIL", f)
for k, v in advisories.items():
    print(f"ADVISORY {k}: {len(v)} unique (see report)")
sys.exit(1 if fails else 0)
