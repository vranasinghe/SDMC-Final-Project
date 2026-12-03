"""SDMC keyboard focus checks — WCAG 2.4.11 Focus Not Obscured (Minimum), 2.4.7 Focus Visible,
2.1.2 No Keyboard Trap.

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/focus_checks.py [--base http://localhost:8080]

Tabs through whole pages at desktop (sticky floating header) and mobile (sticky bar) widths.
For each focus stop it checks that the focused element is visible on screen and NOT entirely
hidden behind the sticky header, that it shows a focus indicator (outline or box-shadow), and
that focus keeps moving (no trap). Also checks the mobile menu closes when focus leaves it.
"""
import argparse, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"
PAGES = ["index.html", "services.html", "services/tax-advisory.html", "contact.html", "knowledge-centre.html"]
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))

PROBE = r"""() => {
  const el = document.activeElement;
  if (!el || el === document.body) return null;
  const r = el.getBoundingClientRect();
  const cs = getComputedStyle(el);
  const hdr = [document.getElementById('sticky-header'), document.querySelector('.sdmc-mobile-header')]
    .filter(h => h && getComputedStyle(h).display !== 'none'
      && (h.classList.contains('sticky') || getComputedStyle(h).position === 'sticky' || getComputedStyle(h).position === 'fixed'));
  let covered = false, hdrBottom = 0;
  for (const h of hdr) {
    if (h.contains(el)) continue;
    const hr = h.getBoundingClientRect();
    if (hr.top <= 0 + 1) hdrBottom = Math.max(hdrBottom, hr.bottom);
  }
  if (hdrBottom && r.bottom <= hdrBottom) {
    // geometrically behind the header — but is the header actually painted on top of it?
    const cx = Math.min(Math.max(r.left + r.width / 2, 0), innerWidth - 1), cy = Math.min(Math.max(r.top + r.height / 2, 0), innerHeight - 1);
    const topEl = document.elementFromPoint(cx, cy);
    covered = !(topEl && (el === topEl || el.contains(topEl) || topEl.contains(el)));
  }
  const visibleOnScreen = r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight;
  const indicator = (cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2) || (cs.boxShadow && cs.boxShadow !== 'none');
  const label = (el.getAttribute('aria-label') || el.textContent || el.id || el.tagName).trim().slice(0, 40);
  return { covered, visibleOnScreen, indicator, label, tag: el.tagName, top: Math.round(r.top), hdrBottom: Math.round(hdrBottom) };
}"""

with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()
    for width, height in ((1440, 900), (375, 812)):
        ctx = browser.new_context(viewport={"width": width, "height": height})
        page = ctx.new_page()
        for rel in PAGES:
            page.goto(BASE + rel, wait_until="networkidle")
            page.evaluate("window.scrollTo(0, 0)")
            obscured, invisible, no_ring, stops, last = [], [], [], 0, None
            stuck = 0
            for _ in range(400):
                page.keyboard.press("Tab")
                page.wait_for_timeout(15)
                info = page.evaluate(PROBE)
                if info is None:
                    break
                if not info["visibleOnScreen"] or info["covered"] or not info["indicator"]:
                    # wait until smooth scrolling has actually stopped (long jumps can take > 700 ms)
                    prev_y = None
                    for _ in range(30):
                        page.wait_for_timeout(100)
                        y = page.evaluate("scrollY")
                        if y == prev_y:
                            break
                        prev_y = y
                    page.wait_for_timeout(150)
                    info = page.evaluate(PROBE)
                key = (info["label"], info["top"])
                stuck = stuck + 1 if key == last else 0
                last = key
                if stuck > 3:
                    break
                stops += 1
                if info["covered"]:
                    obscured.append(f"{info['tag']} '{info['label']}' top={info['top']} header={info['hdrBottom']}")
                if not info["visibleOnScreen"]:
                    invisible.append(f"{info['tag']} '{info['label']}'")
                if not info["indicator"]:
                    no_ring.append(f"{info['tag']} '{info['label']}'")
                if page.evaluate("document.activeElement.closest('footer') && document.activeElement.classList.contains('sdmc-back-to-top')"):
                    break
            tag = f"{rel} @{width}"
            check(f"Focus not obscured by sticky header — {tag} ({stops} stops)", not obscured, "; ".join(obscured[:4]))
            check(f"Focused element scrolled into view — {tag}", not invisible, "; ".join(invisible[:4]))
            check(f"Visible focus indicator on every stop — {tag}", not no_ring, "; ".join(no_ring[:4]))
            check(f"No keyboard trap — {tag}", stuck <= 3 and stops > 10, f"stops={stops}")
        # Everything a keyboard user should reach must accept focus at load — nothing may be
        # made unfocusable by scroll-reveal styling (the WOW.js visibility:hidden defect).
        for rel in PAGES:
            page.goto(BASE + rel, wait_until="networkidle")
            bad = page.evaluate("""() => {
              const skip = el => el.closest('[hidden], .sub-menu, #sdmc-mobile-panel, .sdmc-mobile-header, #sticky-header, .sdmc-skip-link')
                || getComputedStyle(el).display === 'none' || el.offsetParent === null && getComputedStyle(el).position !== 'fixed';
              const out = [];
              for (const el of document.querySelectorAll('main a[href], main button, main input, main select, main textarea, footer a[href]')) {
                if (skip(el) || el.disabled) continue;
                el.focus({ preventScroll: true });
                if (document.activeElement !== el) out.push((el.textContent || el.id || el.tagName).trim().slice(0, 40));
              }
              return out;
            }""")
            check(f"Every reachable control accepts focus at load — {rel} @{width}", not bad, "; ".join(bad[:5]))

        if width == 375:
            page.goto(BASE + "index.html", wait_until="networkidle")
            page.click(".sdmc-menu-toggle")
            n_links = page.evaluate("document.querySelectorAll('#sdmc-mobile-panel a, #sdmc-mobile-panel button').length")
            for _ in range(n_links + 2):
                page.keyboard.press("Tab")
            closed = page.get_attribute(".sdmc-menu-toggle", "aria-expanded") == "false" and not page.is_visible("#sdmc-mobile-panel")
            outside = page.evaluate("!document.activeElement.closest('.sdmc-mobile-header')")
            check("Mobile menu closes when focus tabs out of it", closed and outside)
        ctx.close()
    browser.close()

w = max(len(n) for n, _, _ in results)
for n, ok, d in results:
    print(f"{'PASS' if ok else 'FAIL'}  {n:<{w}}  {d if not ok else ''}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} checks passed")
sys.exit(1 if fails else 0)
