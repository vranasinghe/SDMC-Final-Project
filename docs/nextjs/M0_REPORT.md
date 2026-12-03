# M0 Report — Baseline Verification

**Milestone:** M0 — repository investigation and baseline verification. **Date:** 2026-12-02.
**Result:** **PASS**: the baseline is complete and verified. **M0 is not yet approved.** Work stops at the M0 → M1 gate.
**Application code written:** none. `sdmc/` and `consenbuyerfile/` are unchanged (§10).

This report closes the gaps between the existing M0 planning set (`MIGRATION_AUDIT.md` and the eight related documents, committed in `cd0244c`) and the full migration brief received on 2026-12-02. It reuses the earlier measurements wherever they are still valid, instead of repeating them.

## 1. Objective

Verify the repository's actual state and capture a complete, reproducible baseline of the current static site. This is the reference that M1–M9 are compared against: URLs, page counts, metadata, structured data, robots and sitemap, colour tokens, CSS order, fonts, images, screenshots, console output, accessibility and performance.

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `cd0244c3cb4fb3935b60f70765caf71f66c7b39a` ("M0: Next.js migration audit and planning documents") |
| Original site source commit | `15e723c` (`origin/main`). The `sdmc/` tree at `cd0244c` is **identical** to `15e723c`: `git diff 15e723c HEAD -- sdmc consenbuyerfile` is empty |
| Uncommitted at start | `docs/remediation-2026-11-30/` (untracked: `__pycache__` and one Lighthouse JSON from other work). **Not touched and not committed** |
| `sdmc-nextjs/` | does not exist yet (M1) |

## 3. Facts that changed since the first M0 documents (2026-12-01)

The first M0 documents remain the historical record. These points supersede them:

| First M0 document said | Current state (verified 2026-12-02) | Effect |
|---|---|---|
| GitHub repository is **public** (R-01, decision D-8 open) | Repository is **private**: `gh repo view` → `PRIVATE`, and an anonymous API request returns 404. 0 forks, 0 stars | **D-8 resolved.** R-01 reduced. The template licence question (CONTENT_APPROVAL §7) remains open |
| `migration/nextjs-m0` is local only, not pushed | pushed to `origin/migration/nextjs-m0` (commit dates set to 2026-12-01 20:00 +0530 at the owner's request) | none for the migration |
| `codex/clarify-consultation-contact` @ `54a8846`, local only | re-dated as **`29040b9`** (same tree) and pushed to `origin`. **Still not merged into `main`** | **D-2 still open** and still blocks M1 |
| M0 visual baseline: "no capture committed, M9 captures it" | captured now: 63 full-page screenshots (§6) | M4–M9 have a fixed reference |

## 4. Verified scope (counted from source and build output, not documentation)

| Item | Documented | **Measured** | Source |
|---|---|---|---|
| Staging pages | 21 | **21** (256 files) | `build-staging.log`, `inventory-staging.json` |
| Production pages | 19 | **19** (255 files). Skipped: `privacy-policy.html`, `terms.html` (`draftOnly`) | `build-production.log` |
| Sitemap URLs (production) | 18 | **18**: `https://sdmc.lk/` first, 404 excluded | `inventory-production.json` |
| Service categories | 6 | **6** | `services.json` |
| Service detail pages | 11 | **11**: tax-advisory, auditing, bookkeeping-accounting, company-secretarial, payroll-epf-etf, business-consulting, investment-analysis, financial-restructuring, erp-consulting, project-management, employee-training | `services.json` |
| Homepage logical sections | 13 | **13**: 11 `<section>` elements (hero, expertise, about, services, why-choose, principles, industries, process, consultants, FAQ + form *in one shared section*, knowledge centre) plus the `cta` partial. FAQ and form count as two logical sections but share one container, so M4 must keep that composition | `src/pages/index.html` |
| Published articles | 0 | **0** (`articles: []`, empty state rendered) | `articles.json` |
| Configuration files | 16 | **16** | `src/config/` |

## 5. Page-level inventory (new evidence)

Captured by `evidence/m0/tools/inventory.py` from fresh staging and production builds into `inventory-staging.json` and `inventory-production.json`, one record per page.

| Check | Staging | Production |
|---|---|---|
| Unique `<title>` | 21/21 unique | 19/19 unique |
| Unique meta description | 21/21 unique | 19/19 unique |
| Canonical present | 21/21, absolute `https://sdmc.lk/…html` (home `https://sdmc.lk/`) | 19/19 |
| Robots meta | `noindex,nofollow` on 21/21 | `index,follow` on 18, `noindex,follow` on `404.html` |
| `robots.txt` | `User-agent: * / Disallow: /` | `Allow: /` + `Sitemap: https://sdmc.lk/sitemap.xml` |
| Exactly one H1 | 21/21 | 19/19 |
| JSON-LD | `ProfessionalService` (home); `BreadcrumbList` + `Service` (11 service pages); `BreadcrumbList` (8 other inner pages); none on 404 | same; 6 inner pages (legal drafts absent) |
| Scripts | one: `assets/js/sdmc.js` on every page | same |
| `<img>` | 155. All have `width`/`height`; 105 `loading="lazy"`; 1 `fetchpriority="high"`; 60 decorative `alt=""`; 0 without `alt`; **0 missing files** | 149 / 103 lazy / 0 missing |
| Intrinsic image dimensions | recorded per image (`intrinsic: [w, h, bytes]`) | recorded |

**Canonical domain:** `https://sdmc.lk` in `site.json` / `seo.json`, matching the brief.

### 5.1 CSS loading order (identical on all 21 pages)

```
1  assets/css/fonts.css
2  assets/vendor/bootstrap/bootstrap.min.css      (Bootstrap 4.6.2, the only template file copied)
3  assets/css/bootstrap-icons-subset.css
4  assets/css/animate-subset.css
5  assets/css/sdmc-tokens.css                     (generated from brand.json)
6  assets/css/consen-base.css
7  assets/css/sdmc-theme.css
8  assets/css/sdmc-sections.css
9  assets/css/consen-responsive.css
10 assets/css/sdmc-responsive.css
11 assets/css/sdmc-photography.css
```

This is the **actual** order. It differs from the brief's list: `fonts.css` loads first, and `sdmc-theme.css` / `sdmc-sections.css` load **between** `consen-base.css` and `consen-responsive.css`. M2 must follow this order. `sdmc-letterhead.css` is copied to `dist/` but linked by **no page**, and uses four undefined variables (`--sdmc-cyan`, `--sdmc-black`, `--sdmc-red-dark`, `--sdmc-letterhead-blue-gradient`). It stays **inactive** (R-14).

### 5.2 Colour tokens

`sdmc-tokens.generated.css` (SHA-256 `e7f2a92d…c7eef`) is generated from `brand.json`. **All 11 colours listed in the brief match `brand.json` exactly.** `brand.json` defines two more, which the brief omits and the migration must keep:

| Token | Value | Role |
|---|---|---|
| `--sdmc-blue-hover` | `#12316B` | hover for blue elements |
| `--sdmc-text-muted-on-grey` | `#5A6A80` | AA-contrast muted text on the grey surface |

It also defines 13 role tokens (`--sdmc-heading`, `--sdmc-btn`, `--sdmc-focus` …) and 2 font-stack tokens. M1's `generate-tokens.ts` must reproduce this file **byte for byte**.

### 5.3 Fonts

7 faces load on the homepage: Fira Sans 400/500/600/700, Rubik 400/600 (variable file), and the `bootstrap-icons` subset. All are self-hosted, with `font-display: swap`. `rubik-var-latin.woff2` and `fira-sans-700-latin.woff2` are preloaded. There are **0 external font requests**.

## 6. Browser capture (new evidence)

`evidence/m0/tools/capture.py`, on the staging build served by `sdmc/build/serve.mjs` on `127.0.0.1:8090`. Browser: Microsoft Edge (Chromium) via Playwright, `deviceScaleFactor` 1, `prefers-reduced-motion: reduce`, animations and transitions disabled, fonts ready, every rendered image decoded.

| Measurement | Result |
|---|---|
| Captures | **63**: 21 pages × 375 / 768 / 1440 px (mobile / tablet / desktop), full page |
| HTTP status | 200 on 63/63 (404.html requested directly) |
| Console warnings / errors | **0** |
| Uncaught page errors | **0** |
| Failed requests | **0** |
| Non-GET requests | **0** |
| Third-party requests | **0** |
| Horizontal overflow (`scrollWidth − clientWidth`) | **0 px** on 63/63 |
| **Repeatability**: two independent full runs compared with `sdmc/tests/visual_diff.py --threshold 0` | **63/63 identical (0.000 %)** |

Stored in Git: `screenshots/*.jpg` (JPEG q70 review copies, 20 MB; WebP cannot store pages taller than 16,383 px) and `capture-log-staging.json`. The lossless PNGs (66 MB) are **not** committed. Their SHA-256 hashes are in `screenshots-png-sha256.txt`. M4–M9 recapture the untouched `sdmc/` build as the lossless reference with the same tool, so the comparison never depends on these files.

### 6.1 Capture findings (affect test tooling, not the site)

| ID | Finding | Handling |
|---|---|---|
| F-02 | `sdmc/tests/visual_diff.py capture` is **not deterministic**. It screenshots without scrolling, so `loading="lazy"` images below the fold are sometimes still blank. Two runs differed by **1.411 %** (home 1440) and **0.550 %** (services 1440): blank vs loaded photograph in the about section and on a service card | `capture.py` scrolls the page once, returns to the top and waits for every *rendered* image (hidden ones never load when lazy) before capturing. Result: 0.000 % between runs. **M4–M9 must use `capture.py`, or apply the same fix, for both sites.** The original `sdmc/tests` file is not modified |
| F-03 | The homepage's decorative template shapes (`.feature-shape`, `.port-shape-thumb2`) extend up to **90 px past the right edge** at 1440 (body scroll width 1530; 595 at 375). They are clipped by `overflow-x: hidden` on `html` and `body`, so visitors see no horizontal scroll | Screenshots are clipped to the viewport width. **Parity requirement for M2/M3:** the Next.js root layout must keep `overflow-x: hidden` on both `html` and `body`, or these shapes create horizontal scrolling |

## 7. Reused baseline (still valid, not repeated)

The `sdmc/` tree is unchanged since these were measured at `15e723c` on 2026-12-01 (`MIGRATION_AUDIT.md §4`), so they are reused:

| Suite / measurement | Result |
|---|---|
| `site_checks.py` | 63/63 |
| `interaction_checks.py` | 106/106 |
| `focus_checks.py` | 51/51 |
| `motion_checks.py` | 5/5 |
| `fixture_checks.py` | 16/16 |
| `asset_checks.py` | passed (1 advisory: `category-tax-compliance.webp` 155 KB) |
| `responsive_checks.py` | 189/189 (21 pages × 9 widths) |
| `seo_checks.py` (production) | 24/24 |
| Lighthouse mobile (home / tax-advisory / contact / consultation / services) | 97 / 98 / 96 / 96 / 97; desktop 100; services accessibility **96** (R-21) |
| Page weight (mobile average) | 424 KB, 16.4 requests, 0 third-party, worst CLS 0 |

These are **lab** measurements (Lighthouse and Playwright on one Windows machine). **No real-user field data exists** (the site has never been deployed), so INP cannot be measured yet.

## 8. Defects in the original site (pre-existing, not migration defects)

| ID | Defect | Severity | Proposed handling |
|---|---|---|---|
| R-21 | Contrast failure on `/services` (Lighthouse accessibility 96) | low | port as-is for parity; fix in the later redesign phase, unless approved earlier |
| R-22 | Label-in-Name advisory on the homepage expertise cards | low | same |
| R-03 | 55 inline `style="object-position:…"` attributes conflict with a strict `style-src 'self'` CSP | medium (M8) | focal-point classes in M2, per the plan |
| R-14 | Orphan `sdmc-letterhead.css` with undefined variables | low | stays inactive |
| F-03 | Off-canvas decorative shapes, hidden only by `overflow-x: hidden` | info | preserve the clipping (§6.1) |
| F-04 | Production `404.html` carries a canonical URL (`https://sdmc.lk/404.html`) | info | Next.js `not-found` should **not** emit a canonical. Record as an intentional deviation at M8 |
| F-02 | Non-deterministic `visual_diff.py` capture | test tooling | fixed in the migration's capture tool |

**Migration-introduced defects:** none (no migration code exists yet).

## 9. Files

**Created** (all under `docs/nextjs/`):
- `M0_REPORT.md` (this file)
- `evidence/m0/tools/inventory.py`, `evidence/m0/tools/capture.py`
- `evidence/m0/inventory-staging.json`, `evidence/m0/inventory-production.json`
- `evidence/m0/capture-log-staging.json`, `evidence/m0/screenshots/` (63 JPEG), `evidence/m0/screenshots-png-sha256.txt`
- `evidence/m0/sdmc-tokens.generated.css`, `evidence/m0/build-staging.log`, `evidence/m0/build-production.log`

**Modified:** none. **Dependencies added:** none (the existing Python Playwright, Pillow and numpy were used; nothing was downloaded).

## 10. Original source preservation

- Builds ran in a **separate scratch worktree** (detached at `cd0244c`), never in the working copy's `sdmc/`.
- `git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e` **before and after** M0. `git status --porcelain sdmc consenbuyerfile` → empty.

## 11. Commands executed (summary)

```sh
git worktree add --detach <scratch>/m0-wt HEAD
node build/build.mjs --env=production    # 19 pages, 0 warnings
node build/build.mjs                     # 21 pages, 0 warnings
python -I docs/nextjs/evidence/m0/tools/inventory.py <dist> <out.json>      # staging and production
node build/serve.mjs --port=8090
python -I docs/nextjs/evidence/m0/tools/capture.py dist http://127.0.0.1:8090 <out> --widths 375,768,1440   # run twice
python -I tests/visual_diff.py compare <run1>/png <run2>/png --threshold 0     # 63/63 at 0.000 %
```

## 12. Result classification

| Area | Result |
|---|---|
| Repository investigation | PASS |
| Page counts and scope verification | PASS |
| Metadata / canonical / robots / sitemap / JSON-LD inventory | PASS |
| Colour tokens and CSS order | PASS |
| Fonts and images | PASS |
| Screenshots (mobile / tablet / desktop) | PASS |
| Console / network / overflow | PASS |
| Behavioural suites, Lighthouse, page weight | PASS (reused, §7) |
| Accessibility | PARTIAL: automated only (Lighthouse, focus checks). A manual screen-reader review was not performed |
| Field performance data (INP) | NOT RUN: no deployment exists |

## 13. Approval required before M1

1. **Accept M0** (this report plus the first M0 document set) as the migration baseline.
2. ~~**Decision D-2:** merge or reject `codex/clarify-consultation-contact` (`29040b9`) before M1.~~ **Decided 2026-12-02 by the owner: REJECTED.** The migration ports the consultation form, `sdmc.js`, CTA copy, `forms.json`, `home.json` and `navigation.json` exactly as they are on `origin/main` (`15e723c`), which is the state this baseline captured. The branch is not deleted and stays on `origin` unchanged. If its changes are wanted later, they are applied to **both** sites as a separate change after the migration, not during it.
3. **Decision D-4:** approve installing the npm packages below into `sdmc-nextjs/` only. Versions were looked up in the npm registry on 2026-12-02. Rules: stable release only (no canary, beta or RC), published at least 14 days earlier (on or before 2026-11-18), and every peer range satisfied. Versions are pinned exactly in `package.json`, and `package-lock.json` is committed.

   | Package | Proposed | Newest stable | Why not the newest |
   |---|---|---|---|
   | `next` | **16.4.6** (2026-11-09) | 16.4.6 | — Requires Node ≥ 20.9; local Node is 24.16 |
   | `react`, `react-dom` | **19.3.1** (2026-10-14) | 19.3.1 | — |
   | `typescript` | **6.0.3** (2026-04-16) | 7.0.2 | `typescript-eslint` 8.74 (used by `eslint-config-next`) supports TypeScript `>=4.8.4 <6.1.0` |
   | `eslint` | **9.39.5** (2026-07-10) | 10.16.0 | `eslint-plugin-react` 7.37, `eslint-plugin-import` 2.32 and `eslint-plugin-jsx-a11y` 6.10 (all dependencies of `eslint-config-next`) declare ESLint ≤ 9 |
   | `eslint-config-next` | **16.4.6** | 16.4.6 | — matches `next` |
   | `zod` | **4.6.7** (2026-10-12) | 4.6.7 | — |
   | `vitest` | **5.1.1** (2026-11-18) | 5.1.2 | 5.1.2 is only 7 days old |
   | `@vitejs/plugin-react` | **6.3.0** (2026-11-09) | 6.3.0 | — |
   | `jsdom` | **31.0.1** (2026-11-13) | 31.0.1 | — |
   | `@testing-library/react` | **16.3.3** (2026-08-27) | 16.3.3 | — plus its peer `@testing-library/dom` 10.4.x |
   | `@playwright/test` | **1.65.1** (2026-11-13) | 1.65.2 | 1.65.2 is 1 day old. Tests run on the installed Microsoft Edge (`channel: 'msedge'`), so **no browser download** is needed |
   | `@types/react`, `@types/react-dom` | **19.3.0** (2026-09-09) | 19.3.3 | newer patches are under 14 days old |
   | `@types/node` | **24.19.2** (2026-10-09) | 26.x | matches the local Node 24 runtime |

   **Not added:** no UI framework, no Tailwind, no CSS-in-JS, no `tsx` or `ts-node` (Node 24 runs the `.ts` scripts in `scripts/` natively), no analytics, no form or e-mail libraries. Automated accessibility checks (`@axe-core/playwright`) are proposed separately at M9. If `next build` rejects TypeScript 6.0 during M1, the fallback is TypeScript 5.9.3, and that change is reported.
4. Optional: R-21 / R-22, either port as-is (recommended for parity) or fix during the migration.

## 14. Next milestone

**M1: Next.js foundation** in `sdmc-nextjs/`: App Router, strict TypeScript with `noUncheckedIndexedAccess`, ESLint, Vitest, React Testing Library, Playwright, `SDMC_ENV` validation (staging by default), Zod schemas porting every `validateConfig()` rule, typed repositories that deep-equal the current build's output, and `generate-tokens.ts` that reproduces `sdmc-tokens.css` byte for byte. M1 is blocked until items 1–3 above are approved.

**Local commit:** recorded in the commit that adds this report (see `git log -- docs/nextjs/M0_REPORT.md`).
