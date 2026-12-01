"""SDMC CSS optimiser — post-build step (Python Playwright + installed Edge).

    npm run build:prod && npm run serve      # in another terminal
    python -I tools/optimise-css.py [--base http://localhost:8080] [--dry-run]

Purges the three large INHERITED stylesheets in dist/ (Bootstrap 4.6, the refactored template
base and responsive CSS) down to the rules any built page can use, then minifies them. SDMC's own
stylesheets are left untouched.

Safety (it over-keeps on purpose):
  * every selector is tested in a real browser against all 21 built pages;
  * before testing, pseudo-classes/elements (:hover, ::before, :not(...)), attribute selectors
    ([aria-expanded=true]) and classes added by JavaScript (SAFELIST) are stripped, so interactive
    and scripted states are kept whenever their base element exists;
  * selectors the browser cannot parse are kept; @font-face is kept; @keyframes are kept when a
    kept rule references them; licence comments (/*! ... */) are kept.
Run the full test suite + tests/visual_diff.py afterwards.
"""
import argparse, glob, json, os, pathlib, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
TARGETS = ["assets/vendor/bootstrap/bootstrap.min.css", "assets/css/consen-base.css", "assets/css/consen-responsive.css"]
SAFELIST = ["sticky", "is-visible", "animated", "sdmc-reveal-pending", "sdmc-menu-open", "is-highlighted",
            "sdmc-field--invalid", "active", "show", "current", "current_menu_item", "is-current", "loaded"]

ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://localhost:8080")
ap.add_argument("--dry-run", action="store_true")
args = ap.parse_args()
BASE = args.base.rstrip("/") + "/"

# ---------------------------------------------------------------- tiny CSS parser
def strip_comments(css):
    keep = []
    def repl(m):
        if m.group(0).startswith("/*!"):
            keep.append(m.group(0)); return ""
        return ""
    return re.sub(r"/\*[\s\S]*?\*/", repl, css), keep

def parse_blocks(css):
    """Yield (prelude, body) for each top-level block, bodies kept raw (may contain nested blocks)."""
    i, n, out = 0, len(css), []
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        prelude = css[i:j].strip()
        depth, k, q = 1, j + 1, None
        while k < n and depth:
            c = css[k]
            if q:
                if c == q and css[k - 1] != "\\": q = None
            elif c in "\"'": q = c
            elif c == "{": depth += 1
            elif c == "}": depth -= 1
            k += 1
        out.append((prelude, css[j + 1:k - 1]))
        i = k
        # skip stray `;` (e.g. @charset/@import statements are not blocks)
    return out

def split_selectors(prelude):
    parts, depth, cur = [], 0, ""
    for c in prelude:
        if c in "([": depth += 1
        elif c in ")]": depth -= 1
        if c == "," and depth == 0:
            parts.append(cur.strip()); cur = ""
        else:
            cur += c
    if cur.strip(): parts.append(cur.strip())
    return parts

SAFE_RE = re.compile(r"\.(?:" + "|".join(re.escape(s) for s in SAFELIST) + r")(?![\w-])")
def normalise(sel):
    s = re.sub(r"::?[\w-]+(\((?:[^()]|\([^()]*\))*\))?", "", sel)   # pseudo-classes / elements incl. :not(...)
    s = re.sub(r"\[[^\]]*\]", "", s)                                 # attribute selectors
    s = SAFE_RE.sub("", s)                                           # JS-added state classes
    s = re.sub(r"\s*([>+~])\s*(?=[>+~]|$)", " ", s)                  # dangling combinators
    s = re.sub(r"^\s*[>+~]\s*", "", s).strip()
    s = re.sub(r"\s+", " ", s)
    return s if s and not re.fullmatch(r"[>+~\s*]*", s) else ""

# ---------------------------------------------------------------- collect selectors
sheets = {}
all_norm = set()
def walk(css, acc):
    for prelude, body in parse_blocks(css):
        if prelude.startswith("@media") or prelude.startswith("@supports"):
            walk(body, acc)
        elif prelude.startswith("@"):
            continue
        else:
            for sel in split_selectors(prelude):
                ns = normalise(sel)
                if ns: acc.add(ns)
for rel in TARGETS:
    raw = (DIST / rel).read_text(encoding="utf-8")
    css, lic = strip_comments(raw)
    sheets[rel] = (css, lic, len(raw))
    walk(css, all_norm)
print(f"{len(all_norm)} distinct normalised selectors to test")

pages = sorted(os.path.relpath(p, DIST).replace(os.sep, "/") for p in glob.glob(str(DIST / "**/*.html"), recursive=True))
matched, invalid = set(), set()
sel_list = sorted(all_norm)
with sync_playwright() as p:
    try:
        browser = p.chromium.launch(channel="msedge")
    except Exception:
        browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    for rel in pages:
        page.goto(BASE + rel, wait_until="networkidle")
        res = page.evaluate("""(sels) => sels.map(s => { try { return document.querySelector(s) ? 1 : 0; } catch (e) { return 2; } })""", sel_list)
        for s, r in zip(sel_list, res):
            if r == 1: matched.add(s)
            elif r == 2: invalid.add(s)
    browser.close()
keep_norm = matched | invalid
print(f"matched {len(matched)}, unparseable (kept) {len(invalid)}, unused {len(all_norm) - len(keep_norm)}")

# ---------------------------------------------------------------- rewrite
def minify_body(body):
    body = re.sub(r"\s+", " ", body).strip()
    body = re.sub(r"\s*([{};:,])\s*", r"\1", body)
    return body.rstrip(";")

def rebuild(css, used_keyframes):
    out = []
    for prelude, body in parse_blocks(css):
        if prelude.startswith("@media") or prelude.startswith("@supports"):
            inner = rebuild(body, used_keyframes)
            if inner: out.append(re.sub(r"\s+", " ", prelude) + "{" + inner + "}")
        elif re.match(r"@(-webkit-)?keyframes", prelude):
            name = prelude.split()[-1]
            if name in used_keyframes: out.append(re.sub(r"\s+", " ", prelude) + "{" + re.sub(r"\s+", " ", body).strip() + "}")
        elif prelude.startswith("@font-face"):
            out.append("@font-face{" + minify_body(body) + "}")
        elif prelude.startswith("@"):
            out.append(re.sub(r"\s+", " ", prelude) + "{" + body.strip() + "}")
        else:
            sels = [s for s in split_selectors(prelude) if (not normalise(s)) or normalise(s) in keep_norm]
            if sels: out.append(",".join(re.sub(r"\s+", " ", s) for s in sels) + "{" + minify_body(body) + "}")
    return "".join(out)

report = {}
for rel, (css, lic, orig) in sheets.items():
    # keyframes referenced anywhere in the kept rules of this sheet or in SDMC's own CSS
    first = rebuild(css, used_keyframes=set())
    own = "".join((DIST / "assets/css" / f).read_text(encoding="utf-8") for f in os.listdir(DIST / "assets/css") if f.startswith("sdmc-") or f.startswith("animate"))
    refs = set(re.findall(r"animation(?:-name)?\s*:\s*([\w-]+)", first + own))
    final = "\n".join(lic) + ("\n" if lic else "") + rebuild(css, refs)
    report[rel] = {"before": orig, "after": len(final.encode("utf-8"))}
    if not args.dry_run:
        (DIST / rel).write_text(final, encoding="utf-8")
for rel, r in report.items():
    print(f"{rel}: {r['before'] // 1024} KB -> {r['after'] // 1024} KB")
(ROOT / "build" / "css-optimise-report.json").write_text(json.dumps({"report": report, "unused_selectors": sorted(all_norm - keep_norm)[:4000]}, indent=1))
print("dry run — dist unchanged" if args.dry_run else "dist/ updated")

# ---------------------------------------------------------------- bundle all stylesheets into one file
# Every page links the same ordered list of stylesheets (src/partials/head.html). On slow mobile
# networks each separate render-blocking request costs a round trip, so after purging we
# concatenate them (in order) into assets/css/site.min.css and point every page at that one file.
def safe_minify(css):
    lic = re.findall(r"/\*![\s\S]*?\*/", css)
    css = re.sub(r"/\*[\s\S]*?\*/", "", css)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,])\s*", r"\1", css)        # NOT ':' — `.x :focus` (descendant) must keep its space
    css = re.sub(r":\s+", ":", css)                     # space AFTER a colon is always safe to drop
    css = css.replace(";}", "}")
    return "\n".join(lic) + ("\n" if lic else "") + css.strip()

if not args.dry_run:
    sample = (DIST / "index.html").read_text(encoding="utf-8")
    order = re.findall(r'<link rel="stylesheet" href="(?:\.\./)*(assets/[^"]+\.css)">', sample)
    if order:
        parts = []
        for rel in order:
            text = (DIST / rel).read_text(encoding="utf-8")
            if rel.startswith("assets/vendor/"):
                # vendor files live elsewhere: none of the kept vendor CSS uses url(), assert it
                if re.search(r"url\(", text):
                    sys.exit(f"cannot bundle {rel}: it contains url() references relative to its own folder")
            parts.append(f"/* ---- {rel} ---- */\n" + (text if rel in TARGETS else safe_minify(text)))
        bundle = "\n".join(parts)
        (DIST / "assets/css/site.min.css").write_text(bundle, encoding="utf-8")
        link_re = re.compile(r'[ \t]*<link rel="stylesheet" href="((?:\.\./)*|/)assets/[^"]+\.css">\n?')
        for html in DIST.rglob("*.html"):
            s = html.read_text(encoding="utf-8")
            seen = []
            def repl(mm, seen=seen):
                seen.append(1)
                return f'\t<link rel="stylesheet" href="{mm.group(1)}assets/css/site.min.css">\n' if len(seen) == 1 else ""
            html.write_text(link_re.sub(repl, s), encoding="utf-8")
        for rel in order:                     # bundled sources are no longer referenced: don't deploy them
            (DIST / rel).unlink()
        for d in ("assets/vendor/bootstrap", "assets/vendor"):   # drop now-empty vendor folders
            if (DIST / d).is_dir() and not any((DIST / d).iterdir()):
                (DIST / d).rmdir()
        print(f"bundled {len(order)} stylesheets -> assets/css/site.min.css ({len(bundle.encode()) // 1024} KB); pages now load 1 stylesheet")
