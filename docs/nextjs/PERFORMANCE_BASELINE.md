# SDMC Next.js Migration — Performance Baseline

**Milestone:** M0 (audit). **Date:** 2026-12-01. **Status:** measured; targets proposed for approval.

This document separates **historical** numbers (recorded in Phase 8, `docs/TEST_REPORT.md`, `docs/perf/`) from **M0 measurements** (re-run today on the current code). The Phase 8 numbers predate commit `d837958` (photography, 2026-11-30), which added photographs to most pages. So the M0 numbers, not the Phase 8 ones, are the migration's comparison baseline.

## 1. Measurement environment (M0)

| Item | Value |
|---|---|
| Code | `origin/main` @ `15e723c` (= Phase 8 + photography + README) |
| Build | `npm run build:prod` (19 pages, 0 warnings) → `tools/optimise-css.py` (purge + single `site.min.css`, 115 KB) |
| Server | `sdmc/build/serve.mjs` on `127.0.0.1:8080`, Brotli q9 / gzip 9 by `Accept-Encoding`, `Cache-Control: no-store` |
| Machine | Windows 11 Home 10.0.26300, local loopback (no real network) |
| Lighthouse | 12.6.0 via npx (cached), headless Microsoft Edge, `tests/lighthouse_run.py`. Mobile = Lighthouse default simulated throttling (slow 4G, 4× CPU); desktop preset |
| Page weight | `tests/perf_measure.py` (Playwright + Edge, decoded bytes, unthrottled LCP/CLS), all 19 production pages × mobile and desktop |
| Runs | **one** Lighthouse run per page and preset (lab data; scores vary by a few points between runs). M8/M9 comparisons use the median of ≥ 3 runs |
| Evidence | `docs/nextjs/evidence/lighthouse-summary-m0.json`, `docs/nextjs/evidence/perf-m0.json`. Full Lighthouse reports kept locally only (≈ 0.6–1.3 MB each) |

**Measurement incident (handled):** the first M0 Lighthouse batch was cut off by a tool timeout after 6 reports. The consultation-page run that was in progress overlapped a staging rebuild, so it was discarded. Consultation and services were re-measured on a fresh production build (label `m0b`). Every number below comes from a production build.

## 2. Lighthouse: historical vs M0

| Page | Preset | Phase 8 (historical) perf · a11y · bp · seo | **M0 measured** perf · a11y · bp · seo | M0 FCP / LCP / TBT / CLS |
|---|---|---|---|---|
| Home | mobile | 97 · 100 · 100 · 100 | **97 · 100 · 100 · 100** | 1.5 s / 2.4 s / 50 ms / 0 |
| Home | desktop | 100 · 100 · 100 · 100 | **100 · 100 · 100 · 100** | 0.4 s / 0.7 s / 0 ms / 0 |
| Tax Advisory | mobile | 98 · 100 · 100 · 100 | **98 · 100 · 100 · 100** | 1.7 s / 2.3 s / 0 ms / 0 |
| Tax Advisory | desktop | 100 · 100 · 100 · 100 | **100 · 100 · 100 · 100** | 0.4 s / 0.6 s / 0 ms / 0 |
| Contact | mobile | 96 · 100 · 100 · 100 | **96 · 100 · 100 · 100** | 2.0 s / 2.5 s / 0 ms / 0 |
| Contact | desktop | 100 · 100 · 100 · 100 | **100 · 100 · 100 · 100** | 0.4 s / 0.6 s / 0 ms / 0 |
| Consultation | mobile | not measured | **96 · 100 · 100 · 100** | 2.0 s / 2.5 s / 0 ms / 0 |
| Consultation | desktop | not measured | **100 · 100 · 100 · 100** | 0.4 s / 0.5 s / 0 ms / 0 |
| Services | mobile | not measured | **97 · 96 · 100 · 100** | 1.7 s / 2.5 s / 0 ms / 0 |
| Services | desktop | not measured | **100 · 96 · 100 · 100** | 0.4 s / 0.6 s / 0 ms / 0 |

Historical timings (Phase 8 mobile): home 1.7 / 2.3 s / 100 ms; Tax Advisory 1.7 / 2.1 s / 0 ms; contact 2.0 / 2.4 s / 0 ms; CLS 0 everywhere.

**Findings**
1. The three historically measured pages reproduce the recorded scores exactly. The photography commit did not move the scores. Home LCP is 2.4 s (was 2.3 s); Tax Advisory 2.3 s (was 2.1 s).
2. **Mobile LCP sits at 2.3–2.5 s on all five pages**, right at the 2.5 s target. The migration has **almost no LCP headroom**: any framework JS that delays first render or the hero image fails the LCP target.
3. **Pre-existing accessibility finding (new to the record):** `services.html` scores 96 for accessibility. The `color-contrast` audit fails on the decorative service numbers (`.sdmc-service-tile__number`, `aria-hidden="true"`, `#cbd5e1` on white = 1.48:1, 40 px bold). Decorative text is exempt under WCAG 1.4.3, but Lighthouse/axe still counts it. **Not fixed in M0** (design change, needs approval). See `RISK_REGISTER.md` R-21.
4. **Pre-existing advisory:** on the homepage the three expertise cards carry an `aria-label` ("Explore Tax & Compliance services") that does not contain the visible card text. That is a weight-0 `label-content-name-mismatch` audit (WCAG 2.5.3 Label in Name), so it doesn't affect the score. R-22.

## 3. Page weight: historical vs M0 (`perf_measure.py`, decoded bytes, 19 production pages)

| Metric (mobile) | Phase 8 (`perf-final.json`) | **M0 (`perf-m0.json`)** | Change |
|---|---|---|---|
| Average page weight | 408 KB | **424 KB** | +16 KB (images) |
| Average requests | 17.2 | **16.4** | −0.8 |
| Document (HTML) | 26.9 KB | **28.7 KB** | +1.8 KB |
| CSS (1 file) | 111.7 KB | **115.6 KB** | +3.9 KB |
| JavaScript (`sdmc.js`, unminified) | 18.0 KB | **18.0 KB** | 0 |
| Fonts | 162.5 KB | **160.7 KB** | ≈ 0 |
| Images | 88.2 KB | **100.5 KB** | +12.3 KB |
| Worst unthrottled LCP | 256 ms | **228 ms** (404) | — |
| Worst CLS | 0 | **0** | — |
| Third-party requests | none | **none** | — |

Desktop average: **458 KB / 16.7 requests** (Phase 8: 409 KB), with images 132 KB (was 91 KB) because desktop uses larger photo variants.

| Page (mobile) | Phase 8 requests / KB / images | **M0** requests / KB / images |
|---|---|---|
| Home | 33 / 591 / 235 KB | **31 / 654 / 321 KB** |
| Tax Advisory | 17 / 411 / 81 KB | **16 / 420 / 84 KB** |
| Contact | 15 / 395 / 70 KB | **14 / 399 / 69 KB** |
| Consultation | 16 / 398 / 70 KB | **16 / 403 / 70 KB** |
| Services | 14 / 363 / 70 KB | **15 / 423 / 122 KB** |
| About | 17 / 433 / 143 KB | **15 / 465 / 170 KB** |
| 404 | 13 / 326 / 46 KB | **13 / 330 / 46 KB** |

Over the wire, CSS is about 19 KB with Brotli (Phase 8 figure; same bundle size today).

## 4. What the migration will change

| Resource | Static site (M0) | Expected in Next.js | Risk |
|---|---|---|---|
| JS | 1 file, 18 KB decoded, `defer`, no framework | React + Next.js runtime chunks + per-route chunks + inline RSC payload. Typically an order of magnitude more JS than today, even for a mostly static page | **High.** TBT and LCP on mobile (R-04). Budget per route agreed in M3 |
| HTML | 29 KB average | larger (RSC payload duplicates the content as inline script data) | Medium. Measure in M3 |
| CSS | 1 purged bundle | multiple or hashed CSS chunks, unpurged until M8 | Medium. Purge re-evaluated in M8 |
| Fonts | 2 preloads, self-hosted | identical files and preloads | Low |
| Images | pre-optimised WebP with `srcset`, hero `fetchpriority="high"` + `preload` | identical markup (no `next/image`) | Low, if the hero preload is kept |

## 5. Acceptance targets for the Next.js site (proposed)

Measured with the **same environment** as §1 (same machine, Lighthouse 12.6.0, Edge, production build, Brotli-enabled server), **median of 3 runs**, on at least: home, Tax Advisory, contact, consultation, services, plus one more service page.

| Metric | Target | Baseline it is compared with |
|---|---|---|
| Mobile performance | **≥ 95** on every measured page; any drop from the page's M0 score is investigated and documented | M0: 96–98 |
| Desktop performance | **100** (≥ 98 tolerated only with a documented cause) | M0: 100 |
| Accessibility | **100** on every page. `services.html` is currently 96 because of R-21: either fix with approval, or carry the same documented exception (no new failures allowed) | M0: 100 (96 services) |
| Best practices | 100 | M0: 100 |
| SEO | 100 | M0: 100 |
| LCP (mobile lab) | **≤ 2.5 s**; target ≤ the page's M0 LCP + 0.1 s | M0: 2.3–2.5 s |
| CLS | **0** (≤ 0.1 hard limit) | M0: 0 |
| TBT (mobile lab) | ≤ 150 ms | M0: 0–50 ms |
| Third-party requests | 0 | M0: 0 |
| Client JS per route | budget fixed in M3 after measuring the empty-layout baseline; every addition justified | M0: 18 KB decoded |
| Total transfer | no route above M0 + 25% without justification | §3 |

## 6. Reproducing the baseline

```powershell
cd sdmc
npm.cmd run build:prod
npm.cmd run serve            # separate terminal
python -I tools/optimise-css.py --base http://127.0.0.1:8080
python -I tests/perf_measure.py --base http://127.0.0.1:8080 --label m0 --out ../docs/nextjs/evidence
python -I tests/lighthouse_run.py m0 --base http://127.0.0.1:8080 --pages index.html services/tax-advisory.html contact.html consultation.html services.html
npm.cmd run build            # restore the staging build afterwards
```

Note: `tests/lighthouse_run.py` writes full reports into `docs/perf/lighthouse/` by default (git-ignored except summaries). Pass `--out` to keep them elsewhere.
