"""SDMC interaction + accessibility checks for shared layout (Python Playwright).

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/interaction_checks.py [--base http://localhost:8080] [--page index.html]

Checks: skip link, keyboard focus ring, desktop dropdown via keyboard + Escape,
sticky header, back-to-top, mobile menu disclosure (open/submenu/Escape/focus return),
reduced-motion handling, and measured WCAG contrast of key text elements.
Exits 1 on any failure. Prints a result table.
"""
import argparse, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
ap.add_argument("--page", default="index.html")
args = ap.parse_args()
URL = f"{args.base}/{args.page}"
results = []

def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))

CONTRAST_JS = r"""
(selectors) => {
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}; };
  const lum = ({r,g,b}) => { const f = v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b); };
  const blend = (top, bot) => ({ r: top.r*top.a + bot.r*(1-top.a), g: top.g*top.a + bot.g*(1-top.a), b: top.b*top.a + bot.b*(1-top.a), a: 1 });
  const bgOf = el => { const stack = []; let hasImage = false;
    for (let n = el; n; n = n.parentElement) { const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') hasImage = true;
      const c = parse(cs.backgroundColor); if (c && c.a > 0) { stack.push(c); if (c.a >= 1) break; } }
    let bg = {r:255,g:255,b:255,a:1}; for (let i = stack.length-1; i>=0; i--) bg = blend(stack[i], bg); return {bg, hasImage}; };
  return selectors.map(sel => { const el = document.querySelector(sel); if (!el) return {sel, missing: true};
    const cs = getComputedStyle(el); let fg = parse(cs.color); const {bg, hasImage} = bgOf(el);
    const op = parseFloat(cs.opacity); if (fg.a < 1 || op < 1) fg = blend({...fg, a: fg.a*op}, bg);
    const L1 = lum(fg), L2 = lum(bg); const ratio = (Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const size = parseFloat(cs.fontSize), weight = parseInt(cs.fontWeight);
    const large = size >= 24 || (size >= 18.66 && weight >= 700);
    return {sel, ratio: Math.round(ratio*100)/100, need: large ? 3 : 4.5, hasImage, fg: cs.color}; });
}
"""

DESKTOP_CONTRAST = [
    ".sdmc-topbar li", ".sdmc-topbar a", ".sdmc-topbar-tagline",
    ".consen_menu .nav_scroll > li:nth-child(2) > a", ".consen_menu .nav_scroll > li > a[aria-current]",
    ".sdmc-header-cta a", ".sdmc-page-banner h1", ".sdmc-page-banner p",
    ".consen-section-title h5", ".consen-section-title h2", ".consen-section-title h2 span", ".consen-section-title p",
    ".sdmc-surface-grey p:not(.h3):not(.sdmc-type-display)",
    ".sdmc-card p", ".sdmc-card .sdmc-link-arrow", ".sdmc-btn", ".sdmc-btn--outline",
    ".consen-section-title.white h5", ".consen-section-title.white p", ".consen-section-title.white h2 span",
    ".sdmc-empty-state p", ".sdmc-field label", ".sdmc-field__hint", ".sdmc-field__error", ".sdmc-notice p",
    ".sdmc-optional", ".company-info-desc p", "ul.footer-menu li a", ".sdmc-footer-contact a",
    ".footer-middle .widget-title", ".footer-bottom-content-copy p",
]

with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()

    # ---------------- desktop
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL, wait_until="networkidle")

    page.keyboard.press("Tab")
    focused = page.evaluate("document.activeElement.className")
    skip_top = page.evaluate("document.querySelector('.sdmc-skip-link').getBoundingClientRect().top")
    check("Skip link is first Tab stop and becomes visible", "sdmc-skip-link" in focused and skip_top >= 0, f"class={focused} top={skip_top}")
    page.keyboard.press("Enter")
    page.wait_for_timeout(200)
    check("Skip link moves focus to <main>", page.evaluate("document.activeElement.id") == "main")

    # focus ring on a nav link
    for _ in range(40):
        page.keyboard.press("Tab")
        if page.evaluate("!!document.activeElement.closest('.consen_menu')"):
            break
    ring = page.evaluate("(() => { const cs = getComputedStyle(document.activeElement); return cs.outlineStyle + ' ' + cs.outlineWidth; })()")
    check("Keyboard focus ring visible on nav link", not ring.startswith("none") and not ring.endswith(" 0px"), ring)

    # dropdown via keyboard
    page.focus(".consen_menu .nav_scroll > li:nth-child(3) > a")
    page.wait_for_timeout(600)
    vis = page.evaluate("getComputedStyle(document.querySelector('.consen_menu .sub-menu')).visibility")
    check("Services dropdown opens on keyboard focus", vis == "visible", vis)
    page.keyboard.press("Tab")
    in_sub = page.evaluate("!!document.activeElement.closest('.sub-menu')")
    check("Tab moves into dropdown items", in_sub)
    page.keyboard.press("Escape")
    page.wait_for_timeout(600)
    vis2 = page.evaluate("getComputedStyle(document.querySelector('.consen_menu .sub-menu')).visibility")
    back = page.evaluate("document.activeElement.textContent.trim()")
    check("Escape closes dropdown and returns focus to parent link", vis2 == "hidden" and back.startswith("Our Services"), f"{vis2}, focus={back}")
    n_children = page.evaluate("document.querySelectorAll('.consen_menu .sub-menu a').length")
    check("Dropdown lists the 6 service categories", n_children == 6, str(n_children))

    # sticky + back to top
    page.mouse.move(5, 600)
    page.evaluate("window.scrollTo(0, 800)")
    page.wait_for_timeout(500)
    check("Header becomes sticky after scrolling", page.evaluate("document.getElementById('sticky-header').classList.contains('sticky')"))
    btn_vis = page.evaluate("getComputedStyle(document.querySelector('.sdmc-back-to-top')).visibility")
    check("Back-to-top button appears after scrolling", btn_vis == "visible", btn_vis)
    page.click(".sdmc-back-to-top")
    page.wait_for_timeout(1200)
    check("Back-to-top returns to top", page.evaluate("window.scrollY") < 5, str(page.evaluate("window.scrollY")))

    # active nav state
    cur = page.evaluate("[...document.querySelectorAll('.consen_menu [aria-current=page]')].map(a => a.textContent.trim())")
    check("Exactly one desktop nav item has aria-current=page", len(cur) == 1, str(cur))

    # contrast
    page.evaluate("window.scrollTo(0,0)")
    for r in page.evaluate(CONTRAST_JS, DESKTOP_CONTRAST):
        if r.get("missing"):
            check(f"Contrast {r['sel']}", False, "element not found")
            continue
        note = f"{r['ratio']}:1 (need {r['need']})" + (" [bg image — verify visually]" if r["hasImage"] else "")
        check(f"Contrast {r['sel']}", r["ratio"] >= r["need"], note)
    check("No JavaScript errors (desktop)", not errors, "; ".join(errors))
    ctx.close()

    # ---------------- mobile
    ctx = browser.new_context(viewport={"width": 375, "height": 812}, has_touch=True)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL, wait_until="networkidle")
    check("Desktop nav hidden on mobile", not page.is_visible("#sticky-header"))
    check("Mobile header visible", page.is_visible(".sdmc-mobile-header"))
    toggle = page.locator(".sdmc-menu-toggle")
    box = toggle.bounding_box()
    check("Menu toggle touch target >= 44x44", box["width"] >= 44 and box["height"] >= 44, f"{box['width']}x{box['height']}")
    check("Mobile panel hidden initially", not page.is_visible("#sdmc-mobile-panel") and toggle.get_attribute("aria-expanded") == "false")
    toggle.click()
    check("Toggle opens panel (aria-expanded=true)", page.is_visible("#sdmc-mobile-panel") and toggle.get_attribute("aria-expanded") == "true")
    sub_btn = page.locator(".sdmc-subnav-toggle").first
    sub_btn.click()
    check("Services submenu expands", page.is_visible("#sdmc-subnav-services") and sub_btn.get_attribute("aria-expanded") == "true")
    links = page.evaluate("[...document.querySelectorAll('#sdmc-subnav-services a')].length")
    check("Mobile submenu lists 6 categories", links == 6, str(links))
    page.keyboard.press("Escape")
    check("Escape closes panel", not page.is_visible("#sdmc-mobile-panel"))
    check("Focus returns to toggle after Escape", page.evaluate("document.activeElement.classList.contains('sdmc-menu-toggle')"))
    small = page.evaluate("""[...document.querySelectorAll('.sdmc-mobile-nav a, .sdmc-mobile-nav button')]
        .filter(e => { const r = e.getBoundingClientRect(); return r.height && r.height < 44; }).length""")
    toggle.click()
    small = page.evaluate("""[...document.querySelectorAll('.sdmc-mobile-nav a, .sdmc-mobile-nav button')]
        .filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 44; }).map(e => e.textContent.trim())""")
    check("Mobile menu links/buttons >= 44px tall", not small, str(small))
    check("No horizontal overflow at 375px", page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"))
    check("No JavaScript errors (mobile)", not errors, "; ".join(errors))
    ctx.close()

    # ---------------- reduced motion
    ctx = browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
    page = ctx.new_page()
    page.goto(URL, wait_until="networkidle")
    sb = page.evaluate("getComputedStyle(document.documentElement).scrollBehavior")
    check("Reduced motion: smooth scrolling disabled", sb == "auto", sb)
    ctx.close()
    browser.close()

w = max(len(n) for n, _, _ in results)
for name, ok, detail in results:
    print(f"{'PASS' if ok else 'FAIL'}  {name:<{w}}  {detail}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} checks passed")
sys.exit(1 if fails else 0)
