"""SDMC motion checks (WCAG 2.2.2 Pause, Stop, Hide + prefers-reduced-motion).

Usage (from sdmc/, with `npm run serve` running):
    python -I tests/motion_checks.py [--base http://localhost:8080]

For every built page (scrolled top to bottom so scroll-reveal animations start), inspects all
running CSS animations/transitions via the Web Animations API:
  * default motion: no animation may loop infinitely, and none may stay active longer than 5 s;
  * prefers-reduced-motion: reduce: no animation may last longer than 50 ms (effectively none),
    and WOW.js must not hide content.
"""
import argparse, glob, os, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"
pages = sorted(os.path.relpath(p, "dist").replace(os.sep, "/") for p in glob.glob("dist/**/*.html", recursive=True))
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))

PROBE = """() => document.getAnimations().map(a => {
  const t = a.effect.getComputedTiming();
  const target = a.effect.target;
  return { name: a.animationName || a.transitionProperty || 'anim', iterations: t.iterations,
           active: t.activeDuration, end: t.endTime,
           el: target ? (target.className && target.className.baseVal === undefined ? String(target.className).slice(0, 60) : target.tagName) : '?' };
})"""

def scroll_through(page):
    h = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < h:
        page.evaluate(f"window.scrollTo(0,{y})"); page.wait_for_timeout(60); y += 500
        h = page.evaluate("document.documentElement.scrollHeight")

with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()
    for mode in ("default", "reduce"):
        ctx = browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce" if mode == "reduce" else "no-preference")
        page = ctx.new_page()
        offenders, total = [], 0
        for rel in pages:
            page.goto(BASE + rel, wait_until="networkidle")
            scroll_through(page)
            anims = page.evaluate(PROBE)
            total += len(anims)
            for a in anims:
                inf = a["iterations"] is None or a["iterations"] == float("inf") or str(a["iterations"]) in ("Infinity", "inf")
                limit = 5000 if mode == "default" else 50
                if inf or (a["active"] or 0) > limit:
                    offenders.append(f"{rel}: {a['name']} on '{a['el']}' iterations={a['iterations']} active={a['active']}ms")
            if mode == "reduce":
                hidden = page.evaluate("[...document.querySelectorAll('.wow')].filter(e => getComputedStyle(e).visibility === 'hidden' || e.classList.contains('sdmc-reveal-pending') || +getComputedStyle(e).opacity === 0).length")
                if hidden:
                    offenders.append(f"{rel}: {hidden} .wow element(s) hidden under reduced motion")
        label = "Default motion: no infinite loops, nothing active > 5 s" if mode == "default" else "Reduced motion: no animation > 50 ms, no hidden scroll-reveal content"
        check(f"{label} ({len(pages)} pages, {total} animations inspected)", not offenders, "; ".join(offenders[:6]))
        ctx.close()
    # Scroll reveal behaviour (default motion)
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    page.goto(BASE + "index.html", wait_until="networkidle")
    above = page.evaluate("[...document.querySelectorAll('.wow')].filter(e => e.getBoundingClientRect().top < innerHeight && e.classList.contains('sdmc-reveal-pending')).length")
    pending = page.evaluate("document.querySelectorAll('.sdmc-reveal-pending').length")
    vis_hidden = page.evaluate("[...document.querySelectorAll('.wow')].filter(e => getComputedStyle(e).visibility === 'hidden').length")
    check("Reveal: nothing on screen at load is hidden; below-fold blocks pending; never visibility:hidden", above == 0 and pending > 0 and vis_hidden == 0,
          f"above-fold pending={above} pending={pending} visibility-hidden={vis_hidden}")
    page.evaluate("document.querySelector('.why-choose-us-area .sdmc-section-actions a').focus()")
    page.wait_for_timeout(100)
    revealed = page.evaluate("!document.activeElement.closest('.sdmc-reveal-pending') && +getComputedStyle(document.activeElement).opacity === 1")
    check("Reveal: keyboard focus inside a pending block reveals it instantly", revealed)
    scroll_through(page); page.wait_for_timeout(1500)
    left = page.evaluate("document.querySelectorAll('.sdmc-reveal-pending').length")
    check("Reveal: scrolling the page reveals every block", left == 0, f"still pending={left}")
    ctx.close()
    browser.close()

for n, ok, d in results:
    print(f"{'PASS' if ok else 'FAIL'}  {n}  {d if not ok else ''}")
fails = sum(1 for _, ok, _ in results if not ok)
print(f"\n{len(results) - fails}/{len(results)} checks passed")
sys.exit(1 if fails else 0)
