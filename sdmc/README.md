# SDMC website (source)

Static website for **S&D Management Consultants**, built from a customised copy of the Consen template.
No frameworks and no npm dependencies; requires Node.js 18+ (tested on Node 24).

```powershell
npm run build          # staging build → dist/ (noindex, robots Disallow)
npm run build:prod     # production build (strict: fails on unbuilt pages / missing assets)
npm run serve          # preview dist/ at http://localhost:8080 (Brotli/gzip like real hosting)
npm run optimise       # after a build, with the server running: purge + bundle CSS into one file
```

**Production workflow:** `npm run build:prod` → `npm run serve` → `npm run optimise` → run the tests
(`npm run test:seo` plus the suites below) → deploy `dist/` (only after client approval).
The host **must** compress text responses (Brotli or gzip).

| Folder | Purpose |
|---|---|
| `src/config/` | **All content and settings** — company, contact, brand colours, navigation, services, consultants, FAQs, industries, articles, SEO, forms. Edit here, not in HTML. |
| `src/pages/` | One file per page. Starts with a `<!--@page {...} -->` JSON block (title, description, nav, breadcrumb…). `_service.html` renders all 11 service pages (from Phase 4). |
| `src/partials/`, `src/layouts/` | Shared head, top bar, header/nav, footer, breadcrumb, scripts. |
| `src/assets/` | SDMC-owned CSS/JS/images. `consen-base.css` / `consen-responsive.css` are the refactored template CSS. |
| `build/` | `build.mjs` (generator + safety checks), `template.mjs` (engine), `serve.mjs`, `asset-manifest.json` (the only template files allowed into `dist/`). |
| `tools/` | Dev-time tools: CSS refactor, image/font/icon/CSS optimisers (see the tables below). |
| `tests/` | Python Playwright checks: `visual_capture.py`, `interaction_checks.py`. |
| `dist/` | Generated, git-ignored. **The only folder ever deployed.** |

**Replacing the temporary logo / consultant photo:** drop the client files at the paths in
`src/config/brand.json` (`logo.src`, `logo.light`, `logo.icon`, favicons) and set `consultants.json → photo`.
The layout reserves fixed boxes, so no HTML changes are needed.

**Safety checks the build enforces:** valid config (6 categories, 11 services, no excluded service),
form endpoint must be `null` or a same-origin `/api/` path, no Formspree/demo strings anywhere in `dist/`,
no visible "Consen" text, exactly one `<h1>` per page, no `<img>` without `alt`, no broken internal links,
no forms posting to external URLs.

See `../docs/` for the audit, architecture, security baseline, content approvals and test reports.

**Image tools (dev-time, Python 3 + Pillow + numpy; not needed to build):**

| Command | Does |
|---|---|
| `python -I tools/recolour-images.py` | Recolours template decorations into the SDMC palette, keeping their shapes, and generates branded placeholder panels. Driven by `tools/image-plan.json` |
| `node tools/subset-animate.mjs [effects…]` | Regenerates `animate-subset.css` with only the scroll-reveal effects in use |
| `python -I tools/make-placeholders.py` | Generates the consultant initials tile(s), industry panels and the social share image from the config files |
| `python -I tests/asset_checks.py` | Scans `dist/` images for leftover template orange, validates SVGs and checks that the web fonts load |

**Test suites** (run `npm run serve` first; Python 3 + Playwright, uses installed Edge/Chrome):

| Command | Covers |
|---|---|
| `python -I tests/visual_capture.py --pages <pages> --widths 1440,768,375` | Screenshots, console errors, network allow-list, overflow, broken images |
| `python -I tests/interaction_checks.py` | Homepage: keyboard, menus, FAQ, form (no transmission/storage), no-JS, contrast |
| `python -I tests/site_checks.py` | All pages: service pages, filter, About/Industries/Contact/legal/404, contrast, link crawl |
| `python -I tests/fixture_checks.py` | Knowledge Centre search/filter + article template using test fixtures (rebuilds dist/ clean afterwards) |
| `python -I tests/asset_checks.py` | No template orange in images/CSS, valid SVGs, fonts |
| `python -I tests/motion_checks.py` | No infinite or >5 s animations; nothing moves under reduced motion |
| `python -I tests/responsive_checks.py [--shots]` | All pages × 9 widths: overflow, clipping, overlap, touch targets, text size, header fit, CTA visibility |
| `python -I tests/focus_checks.py` | Full Tab traversal: focus never hidden by the sticky header, always visible, no traps |

**Performance tools (Phase 8; Python 3 + Playwright / Pillow / fontTools):**

| Command | Does |
|---|---|
| `python -I tools/optimise-css.py` (`npm run optimise`) | Post-build: removes unused Bootstrap/template CSS rules (tested in a real browser on every page), then bundles all stylesheets into `assets/css/site.min.css` |
| `python -I tools/subset-icons.py` | Rebuilds the Bootstrap Icons subset (font + CSS). **Run after using a new `bi-*` icon** — the build fails until you do |
| `python -I tools/compress-images.py --apply` | Recompresses the heavy template images into `src/assets/images/` |
| `python -I tools/selfhost-fonts.py` | One-off: downloads Fira Sans + Rubik WOFF2 (latin, latin-ext) and writes `fonts.css` |
| `python -I tests/seo_checks.py` (`npm run test:seo`) | Titles, descriptions, canonical, OG/Twitter, headings, alts, JSON-LD, sitemap, robots (production build) |
| `python -I tests/perf_measure.py --label <name>` | Bytes by type, requests, LCP, CLS per page (mobile + desktop) → `docs/perf/` |
| `python -I tests/lighthouse_run.py <label>` | Lighthouse 12.6 (npx, installed Edge), mobile + desktop → `docs/perf/lighthouse/` |
| `python -I tests/visual_diff.py capture <dir>` / `compare <a> <b>` | Full-page screenshots of every page, and pixel comparison between two builds |
