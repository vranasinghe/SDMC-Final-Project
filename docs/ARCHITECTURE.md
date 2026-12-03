# SDMC Frontend Architecture

**Status:** approved 2026-11-28. **Foundation implemented in Phase 1** (build, engine, config, CSS architecture, shared layout).

## Phase 1 implementation notes (changes to the original definition)

| Planned | Implemented | Why |
|---|---|---|
| Tokens written into `sdmc-theme.css` | Separate generated `assets/css/sdmc-tokens.css` from `brand.json` | Keeps generated and hand-written CSS apart. The theme never needs regenerating |
| Two layouts (`base`, `inner`) | One `base` layout. The breadcrumb banner renders when a page defines `breadcrumb` | Less duplication |
| `sdmc-responsive.css` = refactored template responsive.css + SDMC fixes | `consen-responsive.css` (refactored template) + `sdmc-responsive.css` (SDMC additions only) | Keeps template-derived and SDMC rules separate |
| MeanMenu with ARIA patches | MeanMenu **removed**. Own accessible disclosure menu (`sdmc.js`) | MeanMenu clones the menu and lacks `aria-expanded`/Escape handling |
| jQuery kept | **jQuery not shipped**. `sdmc.js` is plain JavaScript | No retained plugin needs it yet (WOW.js is standalone) |
| Role tokens | Semantic roles (`--sdmc-btn`, `--sdmc-active`, `--sdmc-accent`, `--sdmc-accent-on-dark`, `--sdmc-decor`, `--sdmc-band`, `--sdmc-surface-dark`, `--sdmc-heading`, `--sdmc-body`, `--sdmc-focus`) mapped to brand colours in `brand.json → roles` | Changing what a role looks like is a one-line config edit |
| — | `tools/refactor-template-css.mjs` regenerates `consen-base.css` / `consen-responsive.css` from the untouched template and writes `docs/CSS_REFACTOR_MAP.md` | The orange-to-token mapping is reviewable and reproducible |
| Global `a.active` template rule | Scoped to `.accordion a.active` | The template rule applied `!important` orange box styles to *any* link with class `active` |
| Template `a:focus { outline:none }` | Overridden by equal-specificity `:focus-visible` rules in `sdmc-theme.css` | Restores visible keyboard focus |

### Phase 3 additions

- `src/config/home.json` holds all homepage copy. Sections render from config, so the brief's wording stays traceable and other pages can reuse it.
- `src/assets/css/sdmc-sections.css` adapts each Landing 2 section to SDMC content. It loads after the theme, and each block names the template section it adapts.
- New partials: `consultation-form.html`, `faq-list.html` and `cta.html`, shared with later pages.
- Eyebrows render as `<p class="sdmc-kicker">`, not `<h5>`. `refactor-template-css.mjs` mirrors every `.consen-section-title h5` rule onto `.sdmc-kicker`, so the look is unchanged and the heading outline stays valid.
- **Template engine fix:** `{{ this }}` in loops over strings returned the scope object.
- **New build check:** every `bi-*` icon class used must exist in the bundled Bootstrap Icons. `rocket-takeoff` and `buildings` were missing.

### Phase 4 additions

- `src/config/service-details.json` holds the expanded content for each service, keyed by slug. The build merges it into `services.json` and **fails** if any service lacks content, doesn't have exactly 4 scope items, or shares an SEO description with another service.
- **Service pages:** `pages/_service.html` renders all 11. The build supplies per-page front-matter overrides (title, description, H1, breadcrumb), per-page sidebar data (`isCurrent`), the service FAQs and up to 3 related services.
- **Breadcrumb banner:** inner pages now use the template's `breadcumb-area`, with the gold `britcam-shape` strip showing the tagline (decorative, `aria-hidden`). The trail is a real `<nav><ol>` with `aria-current`.
- **Structured data:** JSON-LD is generated from config only.
  - `ProfessionalService` on the homepage
  - `BreadcrumbList` on every inner page
  - `Service` on each service page
- **JSON-LD safety:** `<` is escaped as `\u003c` so the data can never close the script tag. The build validates that the JSON parses and rejects any rating or review markup.
- **Services page filter:** buttons are hidden in the HTML and revealed by JS, so without JS every category shows. `#category` links pre-select a category, both on a fresh load and on an in-page hash change.

### Phase 5 additions

- **Front-matter flags:**
  - `draftOnly` pages (the legal drafts) are built in staging but skipped in production, always `noindex`, and never in the sitemap.
  - `absoluteRoot` (the 404 page) switches asset and link paths to root-absolute, so the page renders at any missing URL. The link checker resolves `/…` paths against `dist/`.
- **Front-matter templating:** values may use `{{ … }}` config references, for example the contact page's meta description pulls phone numbers from `contact.json`. The output is plain text, escaped once where printed.
- **Articles:** `articles.json → articles[]`, rendered by `pages/_article.html` to `articles/<slug>.html`.
  - Required fields: `slug`, `title`, `category`, `excerpt`, `date`, `reviewedDate`, `body[]` (`{heading?, text?}`) and `approved: true`.
  - Optional fields: `taxYear`, `reviewer`, `references[]` (https only).
  - The build **refuses** unapproved articles, unknown categories and non-https references.
- **Test fixtures:** `--fixtures` (staging only; production refuses) adds `tests/fixtures/articles.json` to exercise the Knowledge Centre search and filter and the article template. Fixture pages are `noindex`, labelled, and removed when `tests/fixture_checks.py` finishes.
- **Industries** link each segment to 3 services (`serviceSlugs`); the build fails on an unknown slug.
- **Production build:** passes with 18 sitemap URLs (homepage first), and `robots.txt` points to the sitemap. A staging build emits `Disallow: /` and `noindex`.

### Phase 6 additions

- **Motion:** every template animation that looped forever (float-bob bounces, dance, a 20-second rotation, moveLeftBounce, the MOVIE-BG card dot, and others) is now finite.
  - Decorations play for 5 seconds or less on load and then rest (`sdmc-theme.css` §15).
  - Reduced-motion users get no decorative motion at all.
  - `@media print` forces scroll-reveal content visible.
- **animate.css:** replaced by `assets/css/animate-subset.css`, which holds the 4 effects in use (2.3 KB instead of 59.7 KB) and is generated by `tools/subset-animate.mjs`. The build fails if a page uses a `wow` effect missing from the subset.
- **Mobile menu:** closes when keyboard focus leaves the mobile header, so focus can never land behind the open panel.
- **Date inputs:** keep their focus ring across day/month/year segments with `:focus-within`, working around a Chromium quirk.
- **Build guard:** fails if any removed template script or plugin (VenoBox, ajax-mail, Owl, MeanMenu, Modernizr, Magnific, Isotope, jQuery, theme.js, …) appears in `dist/` or is referenced by a page.
- **Shipped JavaScript:** `wow.js` (7 KB, MIT) and `sdmc.js` only. There is no preloader: the template's preloader hid all content until JS ran and delayed first paint, so it was intentionally not carried over.
- **Specimen page CSS** removed from `sdmc-theme.css`.

### Phase 7 additions

- **Responsive checker** (`tests/responsive_checks.py`): measures all 21 pages at 320, 375, 390, 414, 768, 1024, 1280, 1440 and 1920px, with phones and tablets below 768px emulated as touch devices. It checks:
  - **Layout:** overflow (including content hidden by the template's `overflow-x: hidden`), clipped text, sibling overlap and broken or oversized images.
  - **Usability:** touch targets (WCAG 2.5.8), text size and sticky header height.
  - **Header and hero:** the desktop nav stays on one line inside the header box; the "Book a Consultation" CTA (or the mobile menu button) is visible at every width; no decoration covers hero text.
- **Scroll reveal:** WOW.js has been **removed**. `sdmc.js → reveal()` uses IntersectionObserver.
  - Only blocks below the fold are deferred, and they are hidden with **opacity only**, so they stay focusable and in the accessibility tree.
  - Keyboard focus reveals a block instantly; under reduced motion nothing is deferred.
  - WOW.js had used `visibility: hidden`, which made 8–10 homepage links unfocusable until scrolled into view (a WCAG 2.1.1 defect).
- **Shipped JavaScript:** `sdmc.js` only.
- **Bootstrap version:** the template ships **Bootstrap 4.6.2**. Bootstrap 5 utilities used in SDMC markup (`g-4`, `g-5`, `gy-5`, `text-md-end`) are defined in `sdmc-theme.css`. Check the Bootstrap version before using any utility class.
- **Header:** columns are sized to content at 992px and up (the template's 3/9 split made the nav wrap at 1200px and above). The template's rule hiding the header CTA at 992–1199px is overridden.
- **Touch targets** (`sdmc-responsive.css`): at least 24px everywhere (WCAG 2.5.8), and 44px on touch devices for footer links, contact links, breadcrumbs and arrow links.

### Phase 8 additions

- **Production workflow** (order matters):
  1. `npm run build:prod`
  2. `npm run serve` (another terminal)
  3. `npm run optimise` — purge + bundle CSS in `dist/` (needs the server; uses a real browser)
  4. run the test suites (`test:seo`, behaviour suites, `test:visual-compare` against a previous capture)
  5. deploy `dist/` (only after client approval)
- **Self-hosted fonts** (`tools/selfhost-fonts.py`, run once): Fira Sans 400/500/600/700 and Rubik variable, latin + latin-ext WOFF2 in `src/assets/fonts/`, `@font-face` in `src/assets/css/fonts.css`, OFL licence files alongside. `head.html` preloads Rubik latin and Fira Sans 700 latin.
- **Icon subset** (`tools/subset-icons.py`): Bootstrap Icons cut from about 2,000 glyphs to the 76 in use (font 7 KB, CSS 4 KB). The build fails if a page uses an icon missing from the subset; re-run the tool after adding icons.
- **Images** (`tools/compress-images.py --apply`): 8 heavy template images are recompressed into `src/assets/images/` and dropped from the asset manifest (1,460 KB → 742 KB on disk). The homepage hero image is preloaded with `fetchpriority="high"` (page front-matter `preloadImage`).
- **CSS optimiser** (`tools/optimise-css.py`, post-build): tests every selector of Bootstrap 4.6, `consen-base.css` and `consen-responsive.css` in a real browser against all built pages, after stripping pseudo-classes, attribute selectors and JS-added state classes (so interactive states are kept). Unused rules are removed (158→6 KB, 156→28 KB, 72→16 KB). It then concatenates all stylesheets, in their `<head>` order, into one minified `assets/css/site.min.css`, rewrites every page to link only that file and deletes the bundled sources from `dist/`.
- **Self-hosting guard** in `build.mjs`: any third-party `<link>`/`<script>` or CSS `url(http…)` fails the build.
- **Preview server** compresses text responses with Brotli/gzip so local measurements resemble real hosting. Compression on the production host is a **required** deployment setting.
- **Measurement tools:** `tests/seo_checks.py` (metadata, headings, JSON-LD, sitemap, robots; production builds only), `tests/perf_measure.py` (bytes/requests/LCP/CLS), `tests/lighthouse_run.py` (Lighthouse 12.6 via npx with installed Edge; one audit at a time, hard timeout, kills the whole process tree), `tests/visual_diff.py` (full-page pixel comparison between two builds).

Local preview: `.claude/launch.json` defines `sdmc-preview` (`node sdmc/build/serve.mjs --port=8080`).
**Constraints:** static HTML/CSS/jQuery/Bootstrap from the Consen template. No React, Next.js or Tailwind. The build uses only built-in Node.js modules (zero npm dependencies).

## 1. Repository layout

```
<repo root>/                         (private Git repository, no remote yet)
├── consenbuyerfile/                 ← ORIGINAL TEMPLATE. Read-only reference, never deployed, never edited
│   ├── consen/
│   └── consen-documentation/
├── docs/                            ← project documentation + baseline screenshots
│   └── baseline-screenshots/
└── sdmc/                            ← THE SDMC WEBSITE
    ├── package.json                 ← scripts only ("build", "serve", "test"), no dependencies
    ├── build/
    │   ├── build.mjs                ← static site generator (node:fs, node:path only)
    │   ├── template.mjs             ← tiny template engine (§3)
    │   ├── serve.mjs                ← local preview server (node:http), dist/ only
    │   └── asset-manifest.json      ← explicit list of template assets copied into dist/
    ├── src/
    │   ├── config/                  ← single source of truth for all content (§4)
    │   ├── partials/                ← shared HTML fragments (head, header, footer, CTA…)
    │   ├── layouts/                 ← page shells (base, inner page with breadcrumb)
    │   ├── pages/                   ← one file per production page
    │   │   ├── index.html
    │   │   ├── about.html  services.html  industries.html  consultants.html
    │   │   ├── knowledge-centre.html  consultation.html  contact.html
    │   │   ├── privacy-policy.html  terms.html  404.html
    │   │   └── _service.html        ← one template rendered 11× → services/<slug>.html
    │   └── assets/                  ← SDMC-owned assets (not from the template)
    │       ├── css/sdmc-theme.css   ← tokens + SDMC components
    │       ├── css/sdmc-responsive.css
    │       ├── css/consen-base.css  ← copy of template style.css, refactored by component purpose
    │       ├── js/sdmc.js           ← replaces theme.js + inline scripts
    │       └── images/brand/ services/ consultants/ industries/
    ├── tests/                       ← Playwright smoke tests (Python, §7)
    └── dist/                        ← GENERATED. Git-ignored. The ONLY folder ever deployed
```

**Rules**
1. Nothing under `consenbuyerfile/` is modified. The build *reads* vendor files from it through `asset-manifest.json` and copies them into `dist/`.
2. Only files listed in the manifest reach `dist/`, so demo pages, documentation, `ajax-mail.js`, demo images and VenoBox can never be deployed by accident.
3. `dist/` is regenerated from scratch on every build (deleted, then written).

## 2. Build pipeline (`node build/build.mjs`)

```
load src/config/*.json ──► validate (required keys, 11 services, unique slugs, no formspree/example.com)
        │
        ├─► for each src/pages/*.html: read front-matter → pick layout → render with partials + config
        ├─► for each service in services.json: render _service.html → dist/services/<slug>.html
        ├─► copy src/assets/** and manifest-listed template assets → dist/assets/**
        ├─► generate dist/sitemap.xml (production pages only), dist/robots.txt
        └─► post-build checks: every internal href/src resolves; no "Consen", "formspree",
            "example@", "123-456", "lorem" strings in dist/; exactly one <h1> per page
```

The build fails with a non-zero exit code if any check fails, so a broken or unsafe build cannot be produced silently.

**Environment flag:** `SDMC_ENV=production|staging` (default `staging`). Staging builds add `<meta name="robots" content="noindex,nofollow">` and a `Disallow: /` robots.txt. Production builds emit canonical URLs on `https://sdmc.lk` and a sitemap.

**Paths:** generated pages use *relative* asset paths computed per page depth (`{{root}}` = `""` or `"../"`), so `dist/` works from `file://`, the local server and any host. Canonical, Open Graph and sitemap URLs are absolute (`https://sdmc.lk/...`).

## 3. Template engine (`template.mjs`, approx. 150 lines)

Mustache-style and logic-light, so content stays in config, not code:

| Syntax | Meaning |
|---|---|
| `{{ key.path }}` | HTML-escaped value |
| `{{{ key.path }}}` | Raw HTML (only for trusted config fields marked `*Html`) |
| `{{> partial-name }}` | Include `src/partials/partial-name.html` |
| `{{#each list}} … {{/each}}` | Loop (`this`, `@index`, `@first`, `@last`) |
| `{{#if key}} … {{else}} … {{/if}}` | Conditional |
| `{{ root }}` | Relative prefix to site root for the current page |

Each page starts with a JSON front-matter block:

```html
<!--@page {
  "title": "About Us",
  "description": "…",
  "layout": "inner",
  "nav": "about",
  "breadcrumb": [["Home","index.html"],["About Us",null]]
} -->
```

Unknown keys and missing variables are build errors (no silent blanks).

## 4. Centralised configuration (`src/config/`)

| File | Contents | Consumed by |
|---|---|---|
| `site.json` | Company name, short name, tagline, domain, positioning statement, copyright holder, `approvalStatus` flags | head, header, footer, schema |
| `contact.json` | Address lines, telephone, mobile (display + `tel:` E.164), email (current), `futureEmail` (**disabled** flag), map link (null until verified), `openingHours: null` | top bar, footer, contact page, CTA, schema |
| `brand.json` | Colour tokens (navy, blue, red, gold, grey, white, text, secondary, border, hovers), font stacks, logo asset paths (`logo`, `logoLight`, `icon`, `favicon`), `logoIsPlaceholder: true` | `sdmc-theme.css` token block (generated), header/footer logo partials |
| `navigation.json` | Main menu (Home, About Us, Our Services ▸ 6 categories, Industries, Knowledge Centre, Contact Us), CTA button, footer quick links | header, mobile menu, footer |
| `services.json` | 6 categories (id, title, short/long description, icon, order) and 11 services (slug, categoryId, title, summary, overview, audience[], scope[], benefits[], process[], faqIds[], relatedSlugs[], seo{title,description}, `approval: "draft"`) | homepage cards, services page, 11 detail pages, nav dropdown, footer, form `<select>` |
| `consultants.json` | `[{ name: "Sachith Sandamanna", designation: "Tax Consultant & Company Secretary", initials: "SS", photo: null, bio: null, qualifications: [] }]` | homepage team, about, consultants page |
| `faqs.json` | FAQ entries (id, question, answer, tags/serviceSlugs) | homepage FAQ, service pages, FAQPage schema (only once approved) |
| `industries.json` | 6 audience segments (title, description, icon, `approval: "draft"`) | homepage, industries page |
| `articles.json` | Knowledge Centre articles. **Empty array** until approved; draft topics live in `docs/CONTENT_APPROVAL.md` | knowledge centre, homepage blog section (empty state) |
| `seo.json` | Title pattern (`%s | S&D Management Consultants`), default description, default OG image, Twitter card type, `ProfessionalService` schema fields | head partial, sitemap |
| `forms.json` | Consultation field definitions, `endpoint: null`, preview-mode copy, privacy acknowledgement text | form partial, `sdmc.js` |

**Replaceable placeholders:** the logo and consultant photo are referenced *only* through `brand.json` and `consultants.json`. The layout reserves fixed boxes (logo box 200×50 desktop / 160×40 mobile; profile 370×400 ratio), so a real SVG logo or photo can be dropped in by changing one path, with no layout change. Placeholders live at `assets/images/brand/sdmc-logo.svg`, `sdmc-logo-light.svg`, `sdmc-icon.svg`, `favicon.png` and `assets/images/consultants/sachith-sandamanna.svg` (initials "SS").

## 5. CSS architecture

Load order in `<head>`:

1. `bootstrap.min.css` (vendor, unchanged)
2. Vendor CSS still needed (e.g. `meanmenu.min.css`, `animate.css` subset, `bootstrap-icons.css`)
3. `consen-base.css`: a **copy** of the template `style.css` + `theme-default.css` with every orange value replaced by a purpose-specific `var(--sdmc-*)` token (§4.1 of TEMPLATE_AUDIT.md), dead selectors for unused demo sections removed, and the font `@import`s removed
4. `sdmc-theme.css`: `:root` tokens (generated from `brand.json`), typography scale with `clamp()`, buttons, links, cards, forms, focus rings, accordion, empty states, skip link, `prefers-reduced-motion`
5. `sdmc-responsive.css`: template `responsive.css` (refactored the same way) + SDMC breakpoint fixes

Fonts: originally one Google Fonts `<link>`. **Since Phase 8 they are self-hosted** (see Phase 8 additions), and in production the stylesheets above are purged and bundled into one `site.min.css`.

Why refactor a copy rather than layer overrides: about 175 orange declarations would otherwise need about 175 overriding selectors with matching specificity, and many would need `!important`. Editing a copy keeps one declaration per property and leaves the original template intact for reference.

## 6. JavaScript architecture

`sdmc.js` (plain JS where practical, jQuery only where a retained plugin needs it):

| Module | Behaviour |
|---|---|
| `stickyHeader` | Adds `.sticky` after scroll; sets `scroll-padding-top` so anchors aren't hidden |
| `mobileNav` | Accessible toggle (`aria-expanded`, Escape closes, focus returns), or MeanMenu with ARIA patches |
| `accordion` | `<button aria-expanded aria-controls>` FAQ panels; works with keyboard; content visible without JS |
| `reveal` | WOW.js init only when `prefers-reduced-motion: no-preference`; `.no-js` fallback keeps content visible |
| `preloader` | Removed after `DOMContentLoaded` with a hard timeout; skipped entirely under reduced motion |
| `backToTop` | Single implementation (drops the duplicate scrollUp + `.go-top` handlers) |
| `filters` | Plain-JS category filter for Services / Knowledge Centre (replaces Isotope) |
| `consultationForm` | Validation + preview-mode messaging (see SECURITY_BASELINE.md §3) |

Scripts load at the end of `<body>` with `defer` where order allows. Removed from production: Modernizr, counterUp, Waypoints, barfiller, animated-text, jquery.nav, particles, VenoBox (both copies), Magnific Popup call, ajax-mail.js, Isotope (pending confirmation that no page needs it).

## 7. Testing architecture

- **Tooling:** Python Playwright (already installed on the dev machine) driving installed **Microsoft Edge (Chromium)**. Chrome is added where available, and Firefox/WebKit when Playwright browsers are installed. This keeps the Node build dependency-free.
- **Location:** `sdmc/tests/` (`smoke_test.py`, `visual_capture.py`), run against `node build/serve.mjs` serving `dist/`.
- **Coverage:** the 13 smoke checks from the brief (§18), plus a network guard that fails the run if any request goes to a host other than the local preview server (since Phase 8 there are no third-party hosts at all).
- **Visual regression:** compare against `docs/baseline-screenshots/` at 1440/768/375 to check that section composition is preserved. Comparison is by section layout, not pixels, since colours and content intentionally change.
- **Build checks:** the post-build checks in §2 run on every build.

## 8. Future backend seam

The frontend posts nothing until `forms.json.endpoint` is set. The planned contract (documented in `docs/BACKEND_INTEGRATION_PLAN.md` in a later phase):

```
POST /api/consultations   Content-Type: application/json
{ fullName, email, phone, company?, serviceSlug, preferredDate?, preferredTime?,
  mode?, message?, privacyAcknowledged: true, submittedAt, source: "web" }
→ 202 { reference }  (an enquiry reference, never "appointment confirmed")
→ 400 { errors: { field: message } }
```

The future Next.js + TypeScript + PostgreSQL migration can reuse `src/config/*.json` as seed data for the CMS tables.

## 9. Deployment boundary

- Deployable artefact: `sdmc/dist/` only.
- Never deployed: `consenbuyerfile/`, `docs/`, `sdmc/src/`, `sdmc/build/`, `sdmc/tests/`.
- No hosting, DNS or deployment happens without explicit client approval (see `docs/DEPLOYMENT_GUIDE.md`, to be written).
