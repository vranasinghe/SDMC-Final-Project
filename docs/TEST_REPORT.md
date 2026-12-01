# SDMC Test Report

Results are recorded per milestone. Only tests that were actually executed are listed.

## Phase 1: foundation and design system (2026-11-28)

**Environment:** Windows 11, Node.js v24.16.0, Python 3.14.3 + Playwright (Python), **Microsoft Edge 158 (Chromium)**. Pages were served by `build/serve.mjs` on `http://localhost:8080`. Page under test: the temporary design-system specimen (`index.html`).

### Build and safety checks

| Test | Result |
|---|---|
| Staging build | ✅ passes. 2 expected warnings: 6 planned pages not built yet; 45 CSS `url()` references to template decorations not yet migrated (list in `sdmc/build/missing-css-assets.txt`) |
| Production build | ❌ **fails as intended**. Production mode treats the two warnings above as errors until Phases 2–5 are complete |
| Negative tests (each must fail the build) | ✅ 10/10 failed correctly: Formspree form; two `<h1>`; undefined template variable; visible "Consen" text; broken link; `<img>` without alt; unknown front-matter key; 10 instead of 11 services; external form endpoint in `forms.json`; production build with unbuilt pages |
| Template engine unit checks | ✅ escaping, raw output, partials, `each` metadata, `if/else`, `unless`, strict undefined-variable errors, unclosed/unexpected block errors, front-matter parsing |
| CSS refactor | ✅ 0 orange values remain in `consen-base.css` / `consen-responsive.css` (237 colour replacements — 194 orange-family, 43 near-black navy — all listed in `docs/CSS_REFACTOR_MAP.md`). Original template files unchanged (`git diff` empty) |
| Preview server hardening | ✅ `../` path traversal → 404; encoded traversal → 403; POST → 405; unknown page → 404 |
| `dist/` contents | ✅ only whitelisted files (22 files, 1.3 MB); no demo pages, docs, `ajax-mail.js`, VenoBox or jQuery |
| Staging metadata | ✅ `noindex,nofollow` meta; `robots.txt` `Disallow: /`; canonical `https://sdmc.lk/` |

### Visual and runtime checks (`tests/visual_capture.py`)

| Width | Console errors | Failed requests (incl. 4xx) | Non-allow-listed hosts | Non-GET requests | Horizontal overflow | Broken images |
|---|---|---|---|---|---|---|
| 1440 | 0 | 0 | 0 | 0 | 0px | 0 |
| 1024 | 0 | 0 | 0 | 0 | 0px | 0 |
| 768 | 0 | 0 | 0 | 0 | 0px | 0 |
| 375 | 0 | 0 | 0 | 0 | 0px | 0 |
| 320 | 0 | 0 | 0 | 0 | 0px | 0 |

Screenshots: `docs/phase-screenshots/phase-1/`. One defect was found and fixed during this run: a 404 for `footer-bg.jpg`, which was missing from the asset manifest.

### Interaction and accessibility checks (`tests/interaction_checks.py`): 56/56 pass

- **Skip link:** it is the first Tab stop, it becomes visible, and it moves focus to `<main>`.
- **Focus ring:** keyboard focus ring is visible (3px solid). **Defect found and fixed:** the template's `a:focus { outline: none }` hid focus on every link.
- **Desktop Services dropdown:** opens on keyboard focus, Tab moves into its items, Escape closes it and returns focus to the parent link, and it lists the 6 categories.
- **Header and back-to-top:** the header becomes sticky after scrolling, and the back-to-top button appears and works.
- **Active page:** exactly one nav item has `aria-current="page"`.
- **Mobile (375px):**
  - The desktop nav is hidden and the mobile header shows.
  - The toggle is 48×48px.
  - The menu panel opens, and the submenu expands with 6 categories.
  - Escape closes the panel and focus returns to the toggle.
  - All menu targets are at least 44px tall, and there is no overflow.
- **Reduced motion:** smooth scrolling is disabled and WOW.js is not initialised.
- **Measured contrast (WCAG 2.x), 31 text elements, all pass.** The lowest results are secondary text on white at 4.76:1, section paragraphs at 4.76:1 and grey-surface text at 5.14:1. Gold on navy measures 6.65:1. The footer elements sit over a background image; they were measured against the navy wash and checked visually.

### Not tested yet (later phases)

- Firefox and WebKit (Playwright browser download needs approval).
- Real iOS/Android devices.
- Screen readers.
- Lighthouse.
- axe-core.
- Widths 390, 414, 1280 and 1920 (planned for the responsive milestone).

## Phase 2: logo, images and typography (2026-11-28)

**Environment:** same as Phase 1 (Edge 158, Node 24, Python 3.14 + Playwright, Pillow 12.3, numpy 2.4).

| Test | Result |
|---|---|
| Staging build | ✅ passes with 1 expected warning (6 pages planned for later phases). **CSS image warnings went from 45 to 0.** Every `url()` in the stylesheets now resolves |
| Production build | ❌ fails as intended, now **only** on the 6 unbuilt pages |
| Orange scan of every raster in `dist/` (`tests/asset_checks.py`) | ✅ 73 images; highest orange share **0.00%** (limit 0.5%) |
| SVG checks | ✅ all SVGs parse as XML; none contain template orange. **Defect found and fixed:** 3 industry SVGs had an unescaped `&` in `<title>`, so the browser refused to render them. Visual capture caught it as broken images, and the generator now escapes XML |
| Fonts | ✅ exactly 7 faces load: Fira Sans 400/500/600/700, Rubik 400/500/600 (plus Bootstrap Icons). Computed fonts: h1 is Fira Sans, body text is Rubik |
| Image weight | ⚠ 3 inherited template files are over 150 KB (`footer-bg.jpg` 304 KB, `testi-bg.jpg` 201 KB, `about-bg2.jpg` 187 KB). These are scheduled for WebP/compression in Phase 11. Recoloured PNGs are palette-quantised where that is ≥10% smaller (1,372 KB → 607 KB total) |
| Visual capture at 1440 / 1024 / 768 / 375 / 320 | ✅ 0 console errors, 0 failed requests, 0 non-allow-listed hosts, 0 overflow, 0 broken images |
| Interaction checks | ✅ 56/56 (no regressions) |
| Manual visual review | ✅ before/after sheet for all 48 recoloured images shows identical shapes. **Two template issues found and fixed:** demo wording baked into `about-shpe.png` (redrawn as SVG), and blurred demo photo fragments inside the chevron decorations `all-shape4/6` (flattened to navy) |

Screenshots: `docs/phase-screenshots/phase-2/`.

**Not tested yet:** Firefox, WebKit, real devices, screen readers, Lighthouse.

## Phase 3: homepage (2026-11-28)

**Environment:** Edge 158 via Playwright (Python), Node 24, served by `build/serve.mjs`.

| Test | Result |
|---|---|
| Staging build | ✅ passes; 1 expected warning (6 pages planned for Phases 4–5) |
| Production build | ❌ fails as intended, only on the 6 unbuilt pages |
| Build checks | ✅ one `<h1>`, no image without alt, no banned/demo strings, **new: every icon class exists in the bundled set** |
| Visual capture at 1440 / 1024 / 768 / 375 / 320 | ✅ 0 console errors, 0 failed requests, 0 non-allow-listed hosts, **0 non-GET requests**, 0 overflow, 0 broken images |
| Interaction checks (`tests/interaction_checks.py`) | ✅ **106/106**. See the breakdown below |
| Asset checks (`tests/asset_checks.py`) | ✅ 71 rasters, 0.00% orange; all SVGs valid; **new CSS hue scan: 0 orange-family colours**; all 7 font faces load; h1 is Fira Sans, body is Rubik |
| Design preservation | ✅ side-by-side with the Landing 2 demo at 1440px (`docs/phase-screenshots/phase-3/compare-landing2-vs-sdmc-1440.jpg`): same section order, the header overlaps the hero, the cards overlap the hero edge, and the dark/light rhythm, process band, form card overlap and CTA band over the footer are all kept |

**Interaction checks (106/106):**
- **Header and navigation (unchanged from Phase 1):** skip link, focus ring, keyboard dropdown and Escape, sticky header, back-to-top, `aria-current`, the mobile menu, and reduced motion.
- **FAQ (5):** 7 questions; the first is open; Enter opens a question and closes the previous one; Space toggles; answers pull contact details from config.
- **Consultation form (11):**
  - The submit button is enabled by JS.
  - An empty submit gives 5 errors in a focused summary, with `aria-invalid` set.
  - Invalid email and phone are reported.
  - A valid submit shows "not been sent" and focuses the call/e-mail notice.
  - **No non-GET request and nothing in local/session storage.**
  - No "thank you", "confirmed" or "success" wording appears.
- **No-JS (3):** the submit button stays disabled, all FAQ answers are readable, and the form has no `action`.
- **Measured contrast (63 elements):** all pass. The lowest is 4.76:1 for secondary text on white.

**Defects found and fixed during Phase 3:**
1. **Invisible step labels:** the template's `.process-title span` rule coloured "Step 1/2/3" navy on the navy band. The contrast check caught it.
2. **Missed orange variants:** 10 values the Phase 0 regex didn't cover (`#FF3D00` feature card border, `#fe6637` process circle, and others). Found by hue scan, mapped by purpose, and now permanently checked.
3. **Engine bug:** `{{ this }}` in a string loop printed the scope object.
4. **Missing icons:** 2 icon names don't exist in the bundled icon set, so their circles rendered empty. Replaced, and a build check was added.
5. **Hidden FAQ answer:** the first answer was hidden by a more specific template rule (`.accordion li p`).
6. **Hero colours:** the hero H1 inherited blue from the template's `.slider-content span` rule, and the eyebrow inherited the hero paragraph's left border.
7. **Placeholder used as decoration:** `case-shape.png`, a grey "250 X 251" placeholder, appeared as a why-choose decoration. Removed.
8. **Testimonial watermarks:** quote-mark watermarks behind the principles section implied testimonials. Removed.
9. **Form layout shift:** after a failed submit, blur-time validation shifted the layout mid-click, so clicking the checkbox could miss. The form now re-validates on input/change.

**Not tested yet:**
- Firefox, WebKit, real devices and screen readers
- Lighthouse
- the future endpoint code path, which can't run until a backend exists

## Phase 4: service catalogue (2026-11-28)

**Environment:** Edge 158 via Playwright (Python), Node 24.

| Test | Result |
|---|---|
| Staging build | ✅ 13 pages; 1 expected warning (5 pages planned for Phase 5) |
| New build checks | ✅ all 11 services have complete content, exactly 4 scope items, and unique SEO descriptions; JSON-LD parses on every page; no rating/review schema |
| Site checks (`tests/site_checks.py`, new) | ✅ **39/39**. See the breakdown below |
| Interaction checks | ✅ 106/106 (homepage, unchanged) |
| Asset checks | ✅ 0 orange in images or CSS; fonts load |
| Visual capture: 13 pages × 1440 / 768 / 375 | ✅ 39/39 captures; 0 console errors, 0 failed requests, 0 non-allow-listed hosts, 0 non-GET requests, 0 overflow, 0 broken images |

**Site checks (39/39):**
- **Each of the 11 service pages:**
  - returns 200, has one H1 equal to the service title, and a breadcrumb trail of Home › Our Services › category › service
  - the sidebar marks the current service with `aria-current`
  - shows 3 related services, and its FAQ toggles
  - its JSON-LD contains `Service` and `BreadcrumbList`
- **Regulated services:** the scope notes show on Auditing and Investment Analysis.
- **Unique metadata:** all 11 titles and meta descriptions are unique.
- **Services page:**
  - lists 6 categories and 11 services
  - the filter shows one category, announces the count and sets `aria-pressed`; "All services" restores everything
  - an in-page hash change and a fresh load of `#erp` both pre-select the category
  - every nav dropdown anchor exists
- **Contrast:** 28 elements on a service page and 9 on the services page, all AA.
- **Crawl:** 13 pages, 65 unique internal URLs, no broken links or assets.
- **JavaScript:** no errors across the pages.

**Defects found and fixed during Phase 4:**
1. **Class-name collision:** `.sdmc-service-category` was used both for the service-page label and the catalogue section, so the label picked up 56px of padding.
2. **Invisible expanded FAQ:** on light backgrounds the expanded FAQ button was white text on white (a rule-order clash).
3. **Grey-section contrast:** category summaries on grey sections measured 4.43:1 (below AA). Now 5.1:1.
4. **Hash change ignored:** the filter ignored in-page hash changes (dropdown used while already on the services page). A `hashchange` handler was added.
5. **JSON-LD escaping:** `\u003c` was lost to shell escaping in a first attempt, which left the `</script>` protection ineffective. Fixed and verified.
6. **Label mismatch:** the "Accounting & Finance" filter label didn't match the "Accounting & Auditing" category.

**Not tested yet:** Firefox, WebKit, real devices, screen readers, Lighthouse. JSON-LD has not been run through Google's Rich Results Test, because that is an external service.

## Phase 5: remaining pages (2026-11-28)

**Environment:** Edge 158 via Playwright (Python), Node 24.

| Test | Result |
|---|---|
| Staging build | ✅ 21 pages, **0 warnings** |
| **Production build** | ✅ **passes for the first time**: 19 pages (legal drafts excluded), `sitemap.xml` with 18 URLs (homepage first), `robots.txt` with the sitemap, `index,follow` on public pages |
| Site checks (`tests/site_checks.py`) | ✅ **63/63**: all Phase 4 checks plus the Phase 5 page checks below; contrast on 9 page types (77 elements); crawl of 21 pages with no broken links or assets |
| Fixture checks (`tests/fixture_checks.py`, new) | ✅ **16/16**. See below |
| Interaction checks (homepage) | ✅ 106/106 |
| Asset checks | ✅ 0 orange in images and CSS; fonts load |
| Visual capture: 8 new pages × 1440 / 768 / 375 | ✅ 0 console errors, 0 failed requests, 0 non-allow-listed hosts, 0 non-GET requests, 0 overflow, 0 broken images |

**Phase 5 page checks:**
- **About:** one H1, mission and vision, 4 approach steps, 6 expertise links, and the consultant profile using the placeholder (not a stock photo). No year, client-count, "certified" or "award" claims.
- **Industries:** 6 segments, each with 3 working service links. No case-study, client or project claims.
- **Knowledge Centre:** shows the empty state with no invented posts.
- **Consultation:** the form, 3 next steps, contact alternatives and the FAQ are present. A valid submit sends nothing and says the request was not sent.
- **Contact:**
  - the address, telephone, mobile and email match config, and the `tel:`/`mailto:` links use config values
  - no map iframe and no opening hours
  - `info@sdmc.lk` is not shown
- **Legal pages:** both show the draft notice and are `noindex`; the footer doesn't link them while unapproved.
- **404:** at a nested URL it returns status 404, is fully styled, and has 3 working links.

**Fixture checks (16/16):**
- **Production guard:** a production build with fixtures is refused.
- **Knowledge Centre:**
  - the tools appear when articles exist, and articles show newest first
  - keyword search filters and announces the count
  - no match shows the empty state, and the category filter sets `aria-pressed`
- **Article page:**
  - one H1 and a breadcrumb
  - published date, last-reviewed date, tax year and reviewer
  - related articles and the disclaimer
  - official references open in a new tab with `rel="noopener"`
- **Clean-up:** fixture pages are `noindex` and labelled, `dist/` is rebuilt clean afterwards, and no fixture page is left behind.

**Defects found and fixed during Phase 5:**
1. **Unverified claim in my own draft:** the About team line said "experienced professionals". Replaced with a factual line.
2. **Contact initials:** the person card printed the full name in the initials circle.
3. **Double escaping:** front-matter templating double-escaped "S&D" (`S&amp;amp;D`). Output is now decoded and escaped once.
4. **404 code colour:** the "404" was grey instead of gold (a specificity clash).
5. **Sitemap order:** the sitemap now lists the homepage first.

**Not tested yet:** Firefox, WebKit, real devices, screen readers, Lighthouse.

## Phase 6: forms and interactions (2026-11-28)

**Environment:** Edge 158 via Playwright (Python), Node 24.

| Test | Result |
|---|---|
| Production build | ✅ 19 pages, 0 warnings |
| **Motion checks (`tests/motion_checks.py`, new)** | ✅ 2/2. All 21 pages scrolled top to bottom. **Default motion:** 24 running animations inspected, none infinite, none active longer than 5 s. **Reduced motion:** 0 animations and no hidden scroll-reveal content |
| **Focus checks (`tests/focus_checks.py`, new)** | ✅ **41/41**. Full Tab traversal of 5 pages at 1440px and 375px. No focused element hidden behind the sticky header (WCAG 2.4.11), a visible indicator on every stop (2.4.7), focus scrolled into view, no keyboard traps (2.1.2), and the mobile menu closes when focus tabs out |
| Interaction checks | ✅ 106/106 |
| Site checks | ✅ 63/63 |
| Fixture checks | ✅ 16/16 |
| Asset checks | ✅ passed on 4 of 5 runs. **One run failed and the next 3 consecutive runs passed.** Confirmed cause: intermittent DNS failures for `fonts.googleapis.com` on this machine (see the visual capture row). Self-hosting fonts in Phase 11 removes the dependency |
| New build guards (negative-tested) | ✅ a planted `venobox.min.js` and a page referencing `jquery.meanmenu.js` both failed the build; a page using an unsubset `wow zoomIn` failed the build |
| Visual capture: all 21 pages × 1440 / 375 (42 captures, run twice) | ⚠ **Environment issue, not a site defect.** In both runs, this machine's DNS intermittently failed to resolve `fonts.googleapis.com` (`net::ERR_NAME_NOT_RESOLVED`). Run 1 failed 16 captures and run 2 failed 8, on *different* pages, so every page has at least one fully clean capture. Across all captures: **0 non-font failures**, 0 overflow, 0 broken images, 0 non-GET requests, 0 non-allow-listed hosts. With the font CSS unavailable, pages fall back to Segoe UI/Arial and stay readable. **Action: self-host Fira Sans and Rubik in Phase 11**, which removes the last third-party runtime request (and this flakiness) |

**Defects found and fixed during Phase 6:**
1. **Infinite motion:** 33 template selectors animate forever (WCAG 2.2.2 risk), and the new motion check found one I had missed, `MOVIE-BG` on the feature-card bars. All are now finite.
2. **Date field focus ring:** in Chromium the ring disappeared when moving between the day, month and year segments.
3. **Focus behind the mobile menu:** with the menu open, Tab could move focus onto page content hidden behind the panel.
4. **Test-tool false positives corrected:** the skip link was flagged as "covered" because the probe compared rectangles only (it now checks what is painted on top); smooth scrolling made elements look off-screen (the probe now waits for it to settle).
5. **Escaping slips:** backspace characters inserted by shell escaping in two new build-check regexes were caught and fixed. Every text source was scanned for stray control characters afterwards: none remain.

**Not tested yet:** Firefox, WebKit, real devices, screen readers (NVDA/VoiceOver), Lighthouse.

## Phase 7: responsive pass (2026-11-28)

**Environment:** Edge 158 via Playwright (Python), Node 24. Widths 320, 375, 390, 414, 768, 1024, 1280, 1440 and 1920px; below 768px pages run as a touch device (mobile user agent, coarse pointer).

| Test | Result |
|---|---|
| **Responsive checks (`tests/responsive_checks.py`, new)** | ✅ **21 pages × 9 widths = 189 checks, 0 failures** after fixes (baseline: 2,787 touch-target failures plus the header, CTA, hero and 404 issues below). The Google Fonts CSS loaded on every request in the final runs |
| Focus checks | ✅ **51/51, two consecutive runs**. New: every link and control outside intentionally closed menus accepts focus at load (5 pages × 2 widths). The settle-wait now polls until scrolling stops, replacing a fixed 700 ms wait that caused intermittent failures |
| Motion checks | ✅ **5/5**. New reveal checks: nothing on screen at load is hidden; below-fold blocks are pending with opacity only and never `visibility: hidden`; keyboard focus reveals a block instantly; scrolling reveals every block |
| Interaction / site / fixture / asset checks | ✅ 106/106 · 63/63 · 16/16 · passed |
| Production build | ✅ 19 pages, 0 warnings |
| Screenshots | 189 above-the-fold JPEGs in `docs/phase-screenshots/phase-7/` (`<page>_<width>.jpg`) |

**Advisories (not failures):**
- **Text:** small uppercase labels set at 13px (category labels, step numbers, the draft tag) are above the 12px floor and kept by design.
- **Touch targets:** on touch devices, footer links and arrow links now measure 44px or more. The mobile logo link is 35–40px tall, which meets the 24px minimum.

**Defects found and fixed during Phase 7:**
1. **Touch targets:** 2,787 failures under 24px (WCAG 2.5.8) from footer, contact, top-bar, breadcrumb and service-category links plus the privacy checkbox. Now 0.
2. **Desktop header wrap:** at 1280px and above, "Contact Us" fell outside the white header box and the CTA dropped down (the template's 3/9 column split). Columns are now sized to content.
3. **Header CTA hidden:** the template hides "Book a Consultation" between 992 and 1199px. Restored in a compact size, and a new check enforces CTA visibility at every width.
4. **Hero ring:** the decorative ring overlapped the headline or eyebrow between 768 and 1599px. Hidden in that range, and the checker now detects decoration-over-text.
5. **404 page:** the background texture's marks landed on the text below 992px. The texture is removed there.
6. **Bootstrap version mismatch:** the template ships Bootstrap 4.6. The BS5 utilities `g-4`, `g-5`, `gy-5` and `text-md-end` had silently done nothing since Phase 1, so grid rows had no vertical gaps. Equivalents added.
7. **WOW.js accessibility defect:** `visibility: hidden` on unrevealed blocks made 8–10 homepage links unfocusable and hid them from screen readers. WOW.js was replaced by an accessible reveal and the 7 KB script removed.
8. **Design-hook triage:** removed my own side accent bars (service scope boxes, mission and vision cards) and squared the top corners where a top accent bar meets a rounded card. The status left-rule on notice callouts is kept as designed (pending client decision).
9. **Checker errors corrected:** the nav-wrap check first compared top edges (the taller CTA is naturally offset); it now compares vertical centres. Each new check was proven by re-injecting the original defect.

**Not tested yet:** real iOS/Android devices, Firefox, WebKit, screen readers, Lighthouse.

## Phase 8: SEO and performance (2026-11-28)

**Environment:** Edge 158 via Playwright (Python), Node 24, Lighthouse 12.6.0 (npx, headless Edge). All numbers are from the local preview server on this machine (Lighthouse mobile = simulated slow 4G + 4× CPU slowdown). They are lab measurements, not field data from real visitors. Final figures were measured with Brotli enabled on the preview server, which matches the required production hosting setting.

### Lighthouse (production build)

| Page | Before: mobile / desktop perf | After: mobile / desktop perf | Accessibility · Best practices · SEO |
|---|---|---|---|
| Home | 62 / 91 | **97 / 100** | 100 · 100 · 100 |
| Tax Advisory | 67 / 96 | **98 / 100** | 100 · 100 · 100 |
| Contact | 67 / 95 | **96 / 100** | 100 · 100 · 100 |

Final mobile timings: FCP 1.7–2.0 s, LCP 2.1–2.4 s, TBT 0–100 ms, CLS 0. Score summaries are committed as `docs/perf/lighthouse/summary-{baseline,after,final}.json` (`after` = purged but not yet bundled or compressed). The full JSON reports (about 700 KB each) are git-ignored and regenerated with `tests/lighthouse_run.py <label>`.

### Page weight (`tests/perf_measure.py`, all 19 production pages, decoded sizes)

| | Before | After |
|---|---|---|
| Average per page | ~1,201 KB, ~25 requests | **~408 KB, ~17 requests** |
| CSS | 558 KB in 10 files | 112 KB in **1 file** (about 19 KB over the wire with Brotli) |
| Fonts | 248 KB, from Google Fonts | ~160 KB, self-hosted |
| Images | 349 KB | 88 KB |
| Third-party requests | Google Fonts (2 hosts) | **none** |
| Worst LCP / CLS (local, unthrottled) | — | 256 ms / 0.001 |

Data: `docs/perf/perf-baseline.json`, `perf-after.json`, `perf-final.json`.

### Checks

| Test | Result |
|---|---|
| SEO checks (`tests/seo_checks.py`, new) | ✅ **24/24** on the production build. Covers title and description length, canonical, robots, OG and Twitter tags, lang/viewport/favicon, one H1 and no skipped heading levels, image alts, link names, valid JSON-LD with no ratings, and sitemap and robots.txt matching the indexable pages. The homepage title is allowed up to 75 characters (a documented exception: it is the brief's verbatim title) |
| Visual regression (`tests/visual_diff.py`, 19 pages × 375/1024/1440, full page) | ✅ Before → after optimisation: worst page 0.178% of pixels, no height changes. The cause is icon anti-aliasing from the subset font. Purged → bundled: **0.000%** on all 57 captures |
| Interaction / site / motion / focus / responsive / fixture / asset checks (optimised and bundled staging build) | ✅ 106/106 · 63/63 · 5/5 · 51/51 · 189/189 · 16/16 · passed |
| Production build | ✅ 0 warnings; new self-hosting guard passes (no third-party `<link>`/`<script>`/CSS `url()`) |

**Defects found and fixed during Phase 8:**
1. **Lighthouse hung on every run.** Chrome-launcher could not find `taskkill`, so headless Edge never closed. The runner now puts System32 on PATH and kills the whole process tree on timeout. 24 orphaned headless processes were cleaned up; the user's own browser was not touched.
2. **Bundle minifier:** a naive minifier would merge `.x :focus` into `.x:focus`. `safe_minify` keeps the space before `:`, and the 0.000% bundled-vs-purged pixel diff confirms no rule changed meaning.
3. **Asset hue check:** after bundling, Bootstrap's stock palette variables (`--orange`, `--warning`) appeared inside `site.min.css`. No SDMC rule uses them (verified: 0 `var(--orange|yellow|warning)` references). The check now skips the unmodified vendor section of the bundle, as it skipped the separate vendor file before.
4. **One SEO title too long:** "Financial Restructuring" was shortened to "Financial Restructuring Support".

**Remaining Lighthouse suggestions (not needed to reach the targets, left for later):**
- WebP/AVIF versions of the large JPEGs (about 85 KB on the homepage)
- lazy-loading some below-the-fold background images (about 140 KB)

**Not tested yet:** real devices and networks, Firefox and WebKit, field data (needs the live site), and compression and caching headers on the real host.
