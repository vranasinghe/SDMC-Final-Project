# SDMC Next.js Migration — Test Matrix

**Milestone:** M0 (audit). **Date:** 2026-12-01. **Status:** proposed, awaiting approval.
Rule: **no existing assertion is weakened.** Where framework markup forces a selector or URL change, the adapted test must assert the same behaviour, and the change is listed in the milestone report.

## 1. Existing suites (static site) and their migration path

M0 counts are from a fresh run on 2026-12-01 against `origin/main` @ `15e723c` (see `MIGRATION_AUDIT.md §4` for the logs). "Historical" means the number recorded in `docs/TEST_REPORT.md`.

| Suite (`sdmc/tests/`) | What it asserts | Historical | M0 re-run | Runs against Next.js how | First milestone it must pass |
|---|---|---|---|---|---|
| Build checks (`build.mjs`) | config rules, one H1, lang, title, description, alt, internal links, self-hosting, forbidden scripts, banned strings, icon subset, JSON-LD validity and no ratings | pass | pass (staging 21 pages, production 19, 0 warnings) | ported to Zod schemas (Vitest) + `scripts/check-build.ts` | M1 (config), M3 onwards (output) |
| `site_checks.py` | page-level smoke: pages load, nav, links, metadata, network allow-list | 63/63 | **63/63** | `--base` + route adapter (`.html` → extensionless) | M6 |
| `interaction_checks.py` | skip link, focus ring, dropdown keyboard, sticky header, back-to-top, `aria-current`, mobile menu, reduced motion, contrast, form validation, **0 non-GET, 0 storage writes** | 106/106 | **106/106** | as above | M7 |
| `focus_checks.py` | full Tab traversal on 5 pages × 2 widths; focus not obscured (2.4.11), visible (2.4.7), no traps, mobile menu closes on focus-out, everything focusable at load | 51/51 | **51/51** | as above | M7 |
| `motion_checks.py` | no infinite animations; ≤ 5 s; reduced motion → 0 animations and nothing hidden; reveal is opacity-only, focus reveals, scroll reveals all | 5/5 | **5/5** | as above | M7 |
| `responsive_checks.py` | 21 pages × 9 widths: overflow, clipping, overlap, images, touch targets, text size, header fit, CTA visible, hero decorations | 189/189 | **189/189** | as above, with the same widths and page list | M9 (per-page subsets from M4) |
| `fixture_checks.py` | rebuild with fixtures; Knowledge Centre search and filter; article template; fixtures `noindex`; cleanup | 16/16 | **16/16** | needs a Next.js fixture build (`SDMC_FIXTURES=1`); the script's rebuild command becomes configurable | M6 / M7 |
| `asset_checks.py` | no template orange in rasters/SVG/CSS; SVGs parse; fonts load (7 faces) | pass | **passed** (1 size advisory) | point at `public/assets` + built CSS | M2 |
| `seo_checks.py` | production only: title/description length, canonical, robots, OG/Twitter, lang/viewport/favicon, one H1 and heading order, alts, link names, JSON-LD, sitemap = indexable pages, robots.txt | 24/24 | **24/24** | canonical expectations change from `.html` to extensionless; the same checks otherwise | M8 |
| `perf_measure.py` | bytes, requests, LCP, CLS per page, third-party hosts | `docs/perf/perf-final.json` | re-measured, see `PERFORMANCE_BASELINE.md` | as is, plus JS bytes broken out | M8 |
| `lighthouse_run.py` | Lighthouse 12.6.0, Edge, mobile + desktop, 3 pages | `summary-final.json` | re-measured, see `PERFORMANCE_BASELINE.md` | as is; add consultation and services pages | M8 |
| `visual_diff.py` | full-page pixel diff between two captures (375/1024/1440) | 0.000% purged → bundled | baseline capture to take at M9 start | capture `sdmc/` (rollback build) vs `sdmc-nextjs` | M4 (home) … M9 (all) |
| `photography_checks.py`, `photography_browser_checks.py`, `expertise_hover_checks.py` | photography manifest integrity, rendering, hover cards | pass (image-audit reports) | not re-run in M0 (outside the recorded baseline set) | port | M4 |
| `visual_capture.py` | screenshots + console/network/overflow per width | used per phase | — | as is | each milestone |

## 2. New verification required by the migration brief

| # | Check | Tool | Pass criterion | Milestone |
|---|---|---|---|---|
| N1 | TypeScript | `tsc --noEmit` (strict) | 0 errors | M1 onwards |
| N2 | ESLint | `next lint` / `eslint .` with core-web-vitals, typescript, `import/no-cycle`, module boundaries, `dangerouslySetInnerHTML` allow-list | 0 errors, 0 warnings (no blanket disables) | M1 onwards |
| N3 | Production build | `next build` with `SDMC_ENV=production` and `staging` | exit 0. Route table shows all public routes as static (○ / ●), none dynamic (ƒ) | M1 onwards |
| N4 | Config validation | Vitest: one valid fixture + ≥ 1 failing case per rule ported from `validateConfig()` (6 categories, 11 services, unique slugs, bad slug, unknown category, empty category, excluded service, missing details, missing detail key, ≠ 4 scope items, duplicate SEO description, article required fields, unknown article category, unapproved article, non-https reference, external endpoint, empty deny-list, banned strings) | all pass; every negative case fails validation | M1 |
| N5 | Repository parity | Vitest: merged services, category order, related services (all 11) and industry links equal the current build's output | deep-equal | M1 / M5 |
| N6 | Component unit tests | Vitest + Testing Library: FAQ accordion, filters, mobile nav, form validation state machine, hooks clean-up (listeners removed on unmount) | all pass | M3 / M7 |
| N7 | Internal links | `check-build.ts` crawl of the build output + Playwright crawl of the running server | 0 broken internal links or assets | M3 onwards |
| N8 | Eleven service routes | Playwright: each `/services/<slug>` → 200, correct H1, canonical, JSON-LD `Service`, sidebar `isCurrent`, 3 related | 11/11 | M5 |
| N9 | Unknown routes | `GET /services/unknown`, `/articles/unknown`, `/nope` → **status 404** with the not-found page; `/services/unknown.html` → 404 directly (no redirect hop) | status codes asserted | M5 / M8 |
| N10 | Redirects | every old `.html` URL → one 308/301 hop → 200 at the mapped URL; `/about/` → `/about` in one hop; no chains | 100% of the route table | M8 |
| N11 | SEO metadata | port of `seo_checks.py` + uniqueness of titles and descriptions across all pages | all pass | M8 |
| N12 | Sitemap and robots | production: 18 URLs, homepage first, no drafts/fixtures/404; staging: `Disallow: /`, no sitemap | exact match | M8 |
| N13 | JSON-LD | parse every block; required types per page; no ratings or reviews; `Article` only for approved articles; escaping test with a `</script>` payload in a fixture | all pass | M8 |
| N14 | Form privacy | Playwright with request interception: fill and submit valid + invalid forms on every page with the form (home, consultation, contact) → **0 non-GET requests**, 0 new requests after submit, 0 storage writes, no `Set-Cookie`; HTML has no `action` and no `$ACTION_` hidden inputs | zero transmissions | M7 |
| N15 | No-JS / pre-hydration | Playwright with `javaScriptEnabled: false`: all content visible, FAQ answers visible, all categories visible, filter buttons hidden, submit disabled, nav links work | identical to the static site's no-JS behaviour | M7 |
| N16 | Hydration | console has no hydration warnings on any page (production and dev builds) | 0 warnings | M3 onwards |
| N17 | Network allow-list | every page, every width: only same-origin requests | 0 third-party | M3 onwards |
| N18 | Keyboard navigation | ports of `focus_checks.py` + `interaction_checks.py` | as historical | M7 |
| N19 | Focus not obscured | sticky header vs focused element on full Tab traversal | 0 obscured | M7 |
| N20 | Reduced motion | port of `motion_checks.py` | as historical | M7 |
| N21 | Cross-browser | Chromium (Edge installed) + Firefox + WebKit via Playwright | core suites pass in all three | M9 (**needs approval to download Playwright browsers**) |
| N22 | Responsive | 21 pages × 9 widths (320, 375, 390, 414, 768, 1024, 1280, 1440, 1920) | 189/189 | M9 |
| N23 | Visual comparison | `visual_diff.py` vs the `sdmc/` baseline capture, full page, 375/1024/1440 (+ 9-width above-the-fold) | per-page diff ≤ 0.5% of pixels and no height change > 2px. Every non-zero diff is explained (font anti-aliasing allowed) | M4 → M9 |
| N24 | Lighthouse | `lighthouse_run.py`, same environment and compression as the baseline | see `PERFORMANCE_BASELINE.md §5` | M8 / M9 |
| N25 | CSP | production build under the proposed CSP: 0 violations; hydration works; negative inline-script test | `SECURITY_MIGRATION.md §3.4` | M8 |
| N26 | Security headers | fetch each route and assert the header table | all present; no `X-Powered-By` | M8 |
| N27 | Draft leak scan | production build output (HTML, RSC `.txt`, JS chunks): no legal draft text, no fixture slugs, no unapproved article content | 0 matches | M6 / M8 |
| N28 | Bundle budget | client JS per route (first load, compressed) recorded; no route exceeds the budget agreed in M3 | within budget | M3 onwards |
| N29 | Dependency audit | `npm audit --omit=dev`, licence report | no unaddressed high/critical | every milestone |

## 3. Environments

| Item | Baseline (M0) | Migration runs |
|---|---|---|
| OS | Windows 11 Home (10.0.26300) | same machine |
| Node.js | v24.16.0 | same (check the Next.js engine range in M1) |
| Python | 3.14.3 with Playwright, Pillow, numpy | same |
| Browser | installed Microsoft Edge (Chromium) via Playwright `channel="msedge"` | same; + Firefox/WebKit if approved |
| Server | `node sdmc/build/serve.mjs` on `127.0.0.1:8080`, Brotli/gzip, `Cache-Control: no-store` | `next start` (or a static server for export) on another port **with equivalent compression**, so Lighthouse numbers are comparable |
| Lighthouse | 12.6.0 via npx (already in the npm cache) | same version |

## 4. Checks that cannot run locally (to report honestly)

| Check | Why | Plan |
|---|---|---|
| Real iOS Safari / Android devices | no devices available | WebKit via Playwright as a proxy; real-device check during M10 client review |
| Screen readers (NVDA, VoiceOver) | not automated | manual NVDA spot check in M9 if available; otherwise listed as not tested |
| Field performance (CrUX) | site not live | lab data only |
| Production host headers, compression and caching | no host chosen (no deployment authorised) | verified on private staging in M10 |
| Firefox / WebKit | Playwright browsers not installed. Downloading them needs approval | request approval before M9 |
