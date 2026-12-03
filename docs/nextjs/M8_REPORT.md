# M8 Report — SEO, Redirects, Security Headers and Performance

**Milestone:** M8 — SEO metadata, robots and sitemap, legacy redirects, security headers with a hash-based CSP, and the performance comparison. **Date:** 2026-12-02.
**Result:** **PARTIAL.**
- SEO, redirects, security headers and CSP: **PASS** (§3–§5).
- Performance against the revised targets the owner approved (mobile ≥ 90, LCP ≤ 3.5 s): met on contact; within 1 point or 0.1 s on four pages; **missed on the homepage** (85 / 4.1 s) (§6.5).
- Decisions D-1 and P-1 were made during M8 (§10).

**Approval relied on:**
- M7 accepted (owner, 2026-12-02: "Yes, start M8").
- Mid-milestone decisions (owner, 2026-12-02): D-1 = **static export**; P-1 = **CSS step plus revised targets**.

**Not yet approved.** Work stops at the M8 → M9 gate.

## 1. Objective

- Port the static site's page metadata: title, description, robots, canonical, Open Graph, Twitter and JSON-LD.
- Publish `robots.txt` and `sitemap.xml` with the same content.
- Add one permanent redirect for each old `.html` URL.
- Add the HTTP security headers and a CSP without `'unsafe-inline'` or `'unsafe-eval'` (`SECURITY_MIGRATION.md §3–§4`).
- Measure performance against the M0 baseline (`PERFORMANCE_BASELINE.md §5`).
- Prepare both deployment options for decision D-1.

## 2. Starting point

- **Pages:** all 21 migrated and structurally identical to the original (M6).
- **Interactions:** all migrated (M7).
- **Already in place:** titles and descriptions only. Robots used Next.js's format (`noindex, nofollow`).
- **Missing:** canonical, Open Graph, Twitter, JSON-LD, robots.txt, sitemap, redirects and CSP.

## 3. SEO

| Item | Static site | Next.js (M8) | Evidence |
|---|---|---|---|
| Title, description | front-matter | unchanged (M5) | |
| Robots meta | `index,follow` / `noindex,follow` / `noindex,nofollow` | **the same strings** (until M7, Next.js wrote `noindex, nofollow`) | `seo.spec.ts`, `seo-parity.test.ts` |
| Canonical, `og:url` | `https://sdmc.lk/about.html` | `https://sdmc.lk/about`, home `https://sdmc.lk/` (**adapted**, D-5) | |
| Open Graph, Twitter | 7 + 4 tags | the same values | |
| JSON-LD | `ProfessionalService` (home), `BreadcrumbList` (inner pages), `Service` (service pages) | **node for node the same** (URLs adapted) | `seo-parity.test.ts`, which uses the original `build.mjs` as oracle |
| robots.txt | production `Allow: /` + sitemap; staging `Disallow: /` | **byte-identical** | `crawl-files.test.ts` vs the M0 inventory |
| sitemap.xml | production: 18 URLs in a fixed order; staging: none | the same 18 in the same order (adapted); staging returns 404 | |

### Documented differences

- **S1 — canonical URLs.** Extensionless routes (decision D-5).
- **S2 — the 404 page has no canonical and no `og:url`.** The static 404 pointed its canonical at `/404.html` (M0 finding F-04).
- **S3 — JSON-LD sits at the end of `<body>`.**
  - The original put it in `<head>`.
  - The end of `<body>` is the placement Next.js documents for the App Router, and search engines read both.
  - The structural comparison skips `<script>` elements on both sides, as before.
- **S4 — robots.txt and sitemap.xml are prerendered route handlers.** I didn't use the `robots.ts` / `sitemap.ts` conventions: the first writes `User-Agent` with different casing, and the second can't return 404 for staging.
- **S5 — no `metadataBase`.**
  - Every metadata URL is already absolute.
  - With a `metadataBase`, Next.js rewrites the home canonical `https://sdmc.lk/` to `https://sdmc.lk`.
- **F-M6-1 (404 robots) — accepted.**
  - Next.js always adds `<meta name="robots" content="noindex">` to 404 responses (`app-render.js`, `NonIndex`). It can't be switched off.
  - Our tag keeps the original's exact value. Search engines combine the two, so the effect equals the original's: `noindex,follow` in production and `noindex,nofollow` in staging.

**The original SEO suite against Next.js.** `tests/visual/run_seo_checks.py` runs `sdmc/tests/seo_checks.py` with exactly the two adaptations S1 and S2, patched by exact line match. Through `legacy_proxy.py` it reaches the production server: **24/24**. The original suite on the original production build: **24/24**. Evidence: `evidence/m8/seo-checks/`.

## 4. Redirects

| Rule | Result |
|---|---|
| Every published `.html` URL | **one 308 hop** to its route, which answers 200. Production 18, staging 20, staging with fixtures 23 |
| `/index.html` | 308 → `/` |
| `/about/` (trailing slash) | 308 → `/about` (Next.js default), one hop |
| unknown `.html` (`/nope.html`, `/services/unknown.html`), `/404.html` | **404 directly**, no hop |
| unpublished drafts in production (`/privacy-policy.html`) | **404 directly**, because no redirect exists |
| chains | none (unit test: no destination is also a source) |

- **One table:** `src/lib/routing/redirects.ts`, derived from the published pages for the current environment.
- **Server hosting:** `next.config` `redirects()`.
- **Static export:** `out/_redirects`.
- **M5 test adapted as planned:** `/services/tax-advisory.html` changes from "404" to "one 308 hop".

## 5. Security headers and CSP

### 5.1 Header table (`src/lib/security/headers.ts`)

| Header | Value |
|---|---|
| `Content-Security-Policy` | §5.2, per page |
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` (no `preload` until the client confirms all subdomains) |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` |
| `X-Frame-Options` | `DENY` |
| `Cross-Origin-Opener-Policy` | `same-origin` |
| `X-Robots-Tag` | staging only: `noindex, nofollow` |
| `X-Powered-By`, `Set-Cookie` | absent |

**Deviation H1:** `interest-cohort` is dropped from `Permissions-Policy`. Browsers removed FLoC and now log an "unrecognized feature" console error for it, which would break the clean-console tests.

### 5.2 Hash-based CSP (decision D-6 as recommended: hash-based, no weakening)

```
default-src 'self'; script-src 'self' 'sha256-…' (this page's inline scripts);
style-src 'self' 'unsafe-hashes' 'sha256-…' (the 2 focal-point style values); img-src 'self' data:;
font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self';
frame-ancestors 'none'; upgrade-insecure-requests
```

**Why two builds (server hosting):**
- Next.js writes 3–7 inline scripts into every page.
- One of them contains the random build ID, so the hashes change with every build. Measured: 22 of 100 scripts differed between two builds, exactly one per page.
- `next.config` headers are read when a build starts.

**How `npm run build` (`scripts/build.ts`) handles it:**
1. Fix one build ID for both passes.
2. Build, then hash every page's inline scripts and style attributes.
3. Build again with the per-page CSP.
4. **Verify** that every inline script in the final output is covered. The build fails if it isn't.

`npm run check:build` repeats the verification independently against Next.js's own `routes-manifest.json`:
- **Result:** CSP coverage for all 100 inline scripts, the header table and exactly the redirect table.
- **Negative test:** after deleting one hash from the manifest, the check fails, naming the page and the script.

Under the CSP:
- **Every route plus the 404 page:** zero CSP violations and a clean console. React hydrates (`window.next` exists).
- **Negative test:** an injected inline script and an unlisted style attribute are **blocked**, and both are reported as violations.
- **Photographs:** keep their focal positions (computed `object-position` equals the allowed attribute value).
- **The whole e2e suite (114 tests) and the original interaction, focus and motion suites ran under these headers.** Hydration and every island work.
- **Local HTTP:** `upgrade-insecure-requests` doesn't affect the HTTP origin used locally.

## 6. Performance

### 6.1 Method

- Same machine and session, in this order: original production build (served by `serve.mjs`, Brotli), Next.js server (`next start`, gzip), Next.js static export (emulator, Brotli).
- The original runner `sdmc/tests/lighthouse_run.py`, unchanged (Lighthouse 12.6.0, Edge).
- 6 pages × 2 presets × **3 rounds**, interleaved by target. Medians reported.
- Runner: `tests/visual/perf_compare.py`.
- Evidence: `evidence/m8/performance/` (`medians.json`, per-round summaries, the log). The full reports stay local because of their size.

### 6.2 Results (medians; mobile = simulated slow 4G with 4× CPU slowdown)

| Page | Original perf / LCP | **Server (A)** perf / LCP | **Export (B)** perf / LCP | Desktop perf (orig / A / B) |
|---|---|---|---|---|
| Home | 97 / 2.4 s | **86 / 4.1 s** | **80 / 4.6 s** | 100 / 99 / 99 |
| Tax Advisory | 98 / 2.3 s | **87 / 3.8 s** | **85 / 4.0 s** | 100 / 100 / 99 |
| Contact | 98 / 2.2 s | **87 / 3.8 s** | **86 / 3.9 s** | 100 / 100 / 99 |
| Consultation | 98 / 2.3 s | **86 / 3.9 s** | **85 / 3.9 s** | 100 / 100 / 99 |
| Services | 97 / 2.5 s | **85 / 4.1 s** | **85 / 4.3 s** | 100 / 99 / 99 |
| Auditing | 97 / 2.5 s | **87 / 3.8 s** | **85 / 3.9 s** | 100 / 100 / 99 |

- **Accessibility, best practices and SEO** are the same on every target and page: 100 / 100 / 100. The exception is Services, with accessibility 96 on all three; this is pre-existing R-21.
- **TBT:** 8–26 ms (original 0–92 ms).
- **JavaScript:** 135–148 KB transferred and 463–472 KB decoded per page (original: 5 / 18 KB).
- **Total transfer:** +220–250 KB per page.

| Target (`PERFORMANCE_BASELINE.md §5`) | Result |
|---|---|
| Mobile performance ≥ 95 | **FAIL** (85–87 server, 80–86 export) |
| Mobile LCP ≤ 2.5 s | **FAIL** (3.8–4.6 s) |
| Desktop 100 (≥ 98 with a documented cause) | **PASS** (99–100; cause: framework JS, §6.3) |
| Accessibility, best practices, SEO | **PASS** (unchanged; R-21 as documented) |
| CLS 0 (≤ 0.1) | **PASS after fix M8-D1** (§6.4). Desktop Services 0.005 (web-font swap; original 0.0002) |
| TBT ≤ 150 ms | **PASS** |
| Third-party requests 0 | **PASS** |
| Total transfer ≤ M0 + 25 % | **FAIL** on the lighter pages (for example contact 238 → 463 KB); the cause is the same |

### 6.3 Cause (measured, not assumed)

The LCP element and its markup are the same on both sites: the banner photo on inner pages and the hero photo on the home page.

| What happens before the LCP image loads | Original | Next.js |
|---|---|---|
| Render-blocking CSS | 1 purged stylesheet (19 KB) | 11 unpurged stylesheets (about 79 KB) |
| Scripts already started | `sdmc.js` (5 KB) | framework chunks (about 145 KB) |

- Lighthouse's mobile simulation is bandwidth-bound (about 200 KB/s), and these downloads share the link with the LCP image. TBT stays low, so the issue is bytes, not script execution.
- This is risk **R-04**, flagged in M0 as high.

Two experiments (temporary edits, reverted after measuring; `evidence/m8/performance/experiments/`):

| Experiment (server build, 3 rounds) | Mobile perf | Mobile LCP |
|---|---|---|
| **E1: the original's own production CSS bundle** (`optimise-css.py`: purge + one `site.min.css`) | contact 91–93, home 92 (one outlier 86) | contact 3.2–3.3 s, home 3.2–3.3 s |
| E2: E1 plus an eager, high-priority banner (instead of `loading="lazy"`) | contact 92, Tax Advisory 93 | 3.2–3.3 s — **no gain**; not proposed |

- **E1:** the CSS optimisation recovers about 0.6 s and 5–6 points.
- **The remaining ~0.8 s** is React plus the Next.js runtime: about 130 KB gzipped of fixed cost, plus about 15 KB for the islands. Markup or configuration can't remove it. Server Components already keep the page content out of the bundle.
- **React's image preloads (F-M4-1):** measured in the homepage waterfall (final export).
  - The logo and the seven decorative shapes load at **Low** priority, about 28 KB in total, in parallel with the hero image, which is requested at **High** priority at the same moment.
  - They aren't what delays the LCP. Removing them would need markup changes, so they stay.
- **`prefetch={false}` (M3 decision C5):** kept. Prefetching adds background requests the static site never made, and it can only speed up later navigations, not the measured first load.

### 6.4 Defect found and fixed: M8-D1 (layout shift on `/services`)

- **Symptom:** the comparison measured **CLS 0.033** on `/services`, against 0 on the original.
- **Cause:** the category filter buttons are `hidden` in the HTML (no-JS visitors must not see dead buttons). `sdmc.js` revealed them before the first paint, but React revealed them after hydration, which pushed the first category section down.
- **Fix:** `RevealBeforePaint`, a constant one-line inline script placed directly after the button group. It reveals the group while the HTML is parsed.
  - The CSP allows it by hash (automatically, §5.2).
  - Without JavaScript it never runs, so the no-JS page is unchanged.
  - It's also applied to the Knowledge Centre tools, which use the same pattern.
- **Result:** mobile CLS **0** (3/3 runs), no hydration warnings (`shell.spec.ts`).
- **One more file may now use `dangerouslySetInnerHTML`:** `RevealBeforePaint.tsx`, alongside JSON-LD. It is allow-listed in ESLint with a reason, and the content is a fixed string.

### 6.5 After decision P-1 (a): the CSS step, and the final measurement

**The CSS step:**
- `scripts/lib/optimise-css.ts` is a port of `sdmc/tools/optimise-css.py`, run by `npm run build:export` in production (§11).
- It needs the rendered pages, so the production export runs twice:
  1. Export with the separate stylesheets.
  2. Test every selector of the three inherited stylesheets with JavaScript running, on all 19 published pages served by the static-host emulator (the original's procedure).
  3. Export again with the one bundle linked, so the HTML and the RSC payload agree.
  4. Write `out/assets/css/site.min.css` and drop the now unreferenced separate files.
- Staging keeps the separate files, as the static staging build does.

**Identity with the original tool:**
- On the same day's production build, the original tool and the port report the same counts: 3,250 candidate selectors, 282 matched, 0 unparseable, 2,968 unused.
- They produce the same sizes: Bootstrap 158 → 6 KB, base 156 → 28 KB, responsive 72 → 16 KB, bundle 115 KB.
- The bundle is **byte-identical** to the original tool's `site.min.css` (SHA-256 `5c7f4075dec19892…`). The comparison normalises line endings, because the Python tool writes `\r\n` on Windows (text mode).
- Evidence: `evidence/m8/performance/final/css-bundle-identity.txt`.

**Regression checks on the optimised production export:**
- No-JS parity against the **optimised original production build**: **19/19 structurally identical, 57/57 pixel-identical** (`evidence/m8/page-parity-nojs-production-export.txt`).
- Original interaction / focus / motion suites: **106/106 / 51/51 / 5/5** on both (`evidence/m8/original-suites-production-export/`).
- SEO + security specs: 46/46.

**Final measurement** (original production build vs the optimised production export; same method as §6.1; 3 rounds; medians; `evidence/m8/performance/final/`):

| Page | Original perf / LCP | **Export** perf / LCP | Revised target (≥ 90 / ≤ 3.5 s) | Desktop perf (orig / export) |
|---|---|---|---|---|
| Home | 93 / 2.8 s | **85 / 4.1 s** | **miss** | 100 / 99 |
| Tax Advisory | 98 / 2.3 s | **89 / 3.5 s** (3,455 ms) | perf −1 | 100 / 100 |
| Contact | 98 / 2.2 s | **91 / 3.2 s** | **pass** | 100 / 100 |
| Consultation | 96 / 2.5 s | **89 / 3.5 s** (3,466 ms) | perf −1 | 100 / 99 |
| Services | 97 / 2.4 s | **91 / 3.5 s** (3,525 ms) | LCP +25 ms | 100 / 99 |
| Auditing | 95 / 2.6 s | **90 / 3.6 s** (3,572 ms) | LCP +72 ms | 100 / 100 |

- **CLS:** 0 on all pages (desktop Services 0.005, T-1).
- **TBT:** 32–46 ms.
- **Accessibility, best practices, SEO:** unchanged (100; Services accessibility 96 on both sites, R-21).
- **Desktop:** 99–100 on every page, so the desktop target **passes**.
- **Mobile, against the revised targets:** **1 page meets both**. Four are within 1 point or 0.1 s, which is inside this session's run-to-run spread (the original itself measured home 91–97 and auditing 95). **The homepage misses clearly.**
- **Why the homepage misses:** its document is the largest, because the RSC payload duplicates the content in inline scripts (17 KB Brotli). The same 133 KB of framework JavaScript starts before the hero image finishes.
- I found no remaining lever in markup or configuration (§6.3).

## 7. Deployment options (decision D-1) — **decided: B, static export** (owner, 2026-12-02)

Both options were prepared and tested before the decision; the table is kept as the record. **`npm run build:export` is now the deployment build.** The server build (`npm run build`) stays for the e2e suite until M10 removes the unused path, as planned.

| | **A. Server hosting** (`npm run build`, `next start`) | **B. Static export** (`npm run build:export` → `out/`) |
|---|---|---|
| Behaviour tests (SEO, redirects, headers, CSP; production) | **46/46** | **46/46** (behind a static-host emulator, `scripts/serve-export.ts`) |
| Redirects / headers | `next.config` (routes-manifest) | `out/_redirects`, `out/_headers` (Netlify / Cloudflare Pages syntax; other hosts in M10) |
| CSP | per page via headers; two-pass build | per page in `_headers`; one build. **The host must support per-path headers** (a meta-tag fallback loses `frame-ancestors`) |
| 404 | native, status 404 | the host must serve `404.html` with status 404 for unknown paths |
| Mobile performance (median) | 85–87 | 80–86 (measured through the local emulator; not a reliable host comparison) |
| Specific workarounds found | none | **B1:** Next.js refuses a dynamic route with zero pages in export mode. With 0 articles, one placeholder is generated and deleted after the build. **B2:** drafts render `notFound()`, which a static host would serve with status 200, so unpublished pages are removed from `out/` and the export is scanned for draft text |
| Cost / operations (`MIGRATION_PLAN.md §5`) | Node host. Managed Next.js platforms usually need a paid tier for commercial use | Any static host, usually free or low cost; the simplest rollback |
| Future backend | can be added to the same deployment | needs a separate API service, or a later move to A |

**Recommendation (unchanged from M0):**
- If no backend is expected within the next year: **B**. It's the lowest cost and closest to how the static site is hosted, and both options measured within a few points of each other.
- If the consultation backend is expected soon: **A**.

Whichever you choose, M10 removes the other path.

## 8. Tests (actual results)

| Suite | Result |
|---|---|
| `tsc --noEmit`, ESLint (0 warnings) | pass |
| Content and asset validation | pass (assets: `public/assets` still an exact mirror; the bundle is written only into `out/`) |
| Vitest (unit, component, integration) | **211/211** (18 files; M7: 168), final run after the CSS step |
| Playwright, staging server build | **114/114** (M7: 63), final run after the CSS step |
| SEO + security specs: production server / production export (optimised CSS) / staging export / staging fixtures | **46/46 / 46/46 / 50/50 / 56/56** |
| Optimised production export: no-JS parity vs optimised original; original interaction / focus / motion | **19/19 + 57/57**; **106/106 / 51/51 / 5/5** (§6.5) |
| CSS step vs the original `optimise-css.py` | byte-identical bundle (§6.5); `tests/unit/optimise-css.test.ts` 12/12 |
| `check:build`: staging / production / staging fixtures | pass / pass / pass |
| Original suites against Next.js (now under CSP): interaction / focus / motion / fixture | **106/106 / 51/51 / 5/5 / 16/16** (original site: the same) |
| Original `seo_checks.py` (production) | Next.js **24/24** (2 documented adaptations), original 24/24 |
| No-JS page parity, all 21 pages × 3 widths | see §8.1 |

**New tests:**
- `tests/integration/seo-parity.test.ts`: original `build.mjs` as oracle, all pages in 3 environments.
- `tests/unit/{crawl-files,security-headers}.test.ts`.
- `tests/e2e/{seo,security}.spec.ts`: environment-aware; they run against server and export builds.

**Mutation checks:**
- A changed JSON-LD field fails the oracle test 3/3.
- A changed robots value fails the oracle test 3/3.
- A removed CSP hash fails `check:build`.

**Test adaptations (no assertion removed):**
- The robots strings in `pages.spec.ts` / `smoke.spec.ts` now expect the original's `noindex,nofollow`.
- `services.spec.ts`: the old `.html` URL now expects one 308 hop (planned in M5). Its "unknown slug" list uses `/services/does-not-exist.html` instead.
- `page-metadata.test.ts`: rewritten for the new signature.

**Test-tool changes:**
- `page_parity.py` now uses a **real script-disabled browser** on both sides. Until M7, aborting the script files was equivalent; with M8-D1's inline script, only a script-disabled browser shows what a no-JS visitor sees. Its settle procedure (scroll, fonts, images) runs from Python, because in-page timers don't run with JavaScript disabled. It also bypasses the CSP for its injected capture style.
- **Found while doing this:** with the old method, `/services` showed the group revealed, which is the pre-hydration state of a JavaScript browser, not the no-JS state.

### 8.1 No-JS parity

With a real script-disabled browser on both sides, all 21 pages are **structurally identical (21/21)** and **pixel-identical at 375, 768 and 1440 px (63/63, threshold 0)**. This covers `/services` with the M8-D1 script and every page's new head content and JSON-LD. Evidence: `evidence/m8/page-parity-nojs.txt`.

## 9. Findings

| ID | Finding | Kind | Handling |
|---|---|---|---|
| P-1 | Mobile lab performance below the original targets (R-04). After the CSS step: 85–91, LCP 3.2–4.1 s | **revised targets (≥ 90 / ≤ 3.5 s, owner-approved): met on 1 page, within 1 point or 0.1 s on 4, missed on the homepage (85 / 4.1 s)** | §6.5; acceptance needed at the gate (§10) |
| M8-D1 | CLS 0.033 on `/services` from revealing the filter after hydration | migration defect, **fixed** | §6.4 |
| S1–S5 | canonical routes; 404 without canonical; JSON-LD in body; route-handler crawl files; no `metadataBase` | documented differences | §3 |
| F-M6-1 | duplicate robots tag on 404 | framework-imposed, compatible | accepted, §3 |
| F-M4-1 | React image preloads | measured: Low priority, about 28 KB, parallel to the High-priority hero; not what delays the LCP | kept |
| H1 | `interest-cohort` dropped from `Permissions-Policy` | deliberate | §5.1 |
| B1, B2 | static export workarounds (0-article placeholder; unpublished pages removed) | option-B specific | §7 |
| T-1 | `/services` desktop CLS 0.005 from the web-font swap (original 0.0002) | minor, within limits | persists with the CSS step (export 0.005); recorded |

## 10. Decisions

**Made during M8** (owner, 2026-12-02, after the first measurement):

1. **D-1 = B, static export.**
2. **P-1 = (a):**
   - Bring in the original's CSS optimisation: done, byte-identical (§6.5).
   - Revise the mobile lab targets to performance ≥ 90 and LCP ≤ 3.5 s, with desktop unchanged at ≥ 98.

**Needed at this gate:**

1. Accept M8, including the deviations S1–S5, H1, B1 and B2, the accepted F-M6-1, and the fix M8-D1.
2. **Accept the measured performance.**
   - The revised mobile targets are met on contact, missed by 1 point or 0.1 s on four pages (within run-to-run variance), and **missed on the homepage (85 / 4.1 s against 90 / 3.5 s)**.
   - Desktop passes (99–100).
   - Options:
     - accept as measured
     - set a page-specific homepage target
     - treat further JavaScript reduction as a separate piece of work after the migration. It would need changes beyond a framework migration, such as fewer client islands on the homepage or a lighter page architecture.

## 11. Files

- **Created:**
  - `src/lib/seo/{structuredData.ts,crawlFiles.ts}`, `src/lib/routing/redirects.ts`, `src/lib/security/headers.ts`
  - `src/app/robots.txt/route.ts`, `src/app/sitemap.xml/route.ts`, `src/components/layout/RevealBeforePaint.tsx`
  - `scripts/{build.ts,build-export.ts,serve-export.ts}`, `scripts/lib/{hosting.ts,optimise-css.ts,purge-runner.ts}`
  - tests: `tests/integration/seo-parity.test.ts`, `tests/unit/{crawl-files,security-headers,optimise-css}.test.ts`, `tests/e2e/{seo,security}.spec.ts`
  - `tests/visual/{perf_compare.py,run_seo_checks.py}`
  - this report and `docs/nextjs/evidence/m8/`
- **Modified:**
  - `next.config.ts` (generated redirects and headers, fixed build ID, export mode), `package.json` (`build`, `build:export`, `test:seo`; the `test:visual` placeholder now points to M9)
  - `.gitignore` (`.generated/`)
  - `eslint.config.mjs` (one more allow-listed file)
  - `src/lib/seo/pageMetadata.ts`, `src/app/layout.tsx`, all route files (metadata), `src/components/layout/SiteShell.tsx` (JSON-LD)
  - `src/config/pages.ts` (`ogImage`, `service`)
  - `src/modules/services/CategoryFilter.tsx`, `src/modules/knowledge-centre/KnowledgeFilter.tsx` (M8-D1)
  - `src/app/articles/[slug]/page.tsx` (B1)
  - `scripts/check-build.ts` (CSP, headers, redirects), `tests/e2e/global-setup.ts` (`E2E_TARGET=export`), `tests/integration/oracle.ts`
  - `tests/visual/page_parity.py` (real no-JS; `--next-server export`), `tests/visual/run_original_suites.py` (`--next-server export`)
  - `src/config/assets.ts` and `src/app/layout.tsx` (the one-bundle switch for the production export), `README.md` (scripts)
  - test adaptations (§8)
- **Dependencies:** none added.

## 12. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M7. `git status --porcelain sdmc consenbuyerfile` → empty. The baseline build and its CSS optimisation ran in a scratch worktree.

## 13. Next milestone

**M9: full regression, CI workflow and cross-browser runs** (decision D-7, the Firefox/WebKit browser download, is needed there). M9 also moves the e2e default to the static export.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M8_REPORT.md`). Not pushed.
