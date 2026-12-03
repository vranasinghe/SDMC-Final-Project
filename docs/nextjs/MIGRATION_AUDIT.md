# SDMC Next.js Migration — M0 Audit

**Milestone:** M0 — audit, preservation and migration planning. **Date:** 2026-12-01.
**Status:** complete, awaiting approval. **No application code was changed.** `sdmc/` is untouched.

## 1. Scope of M0

Inspect the repository, verify what is actually implemented (code and re-run tests, not just documentation), reproduce the recorded quality baselines where possible, and produce the planning set:

| Document | Purpose |
|---|---|
| `MIGRATION_AUDIT.md` | this report: repository status, verified features, evidence |
| `ARCHITECTURE.md` | target Next.js architecture |
| `MIGRATION_PLAN.md` | M0–M10, decisions, deployment comparison, rollback |
| `ROUTE_MAPPING.md` | every current URL → target route + redirects |
| `COMPONENT_MAPPING.md` | partials, sections, `sdmc.js` and build logic → components and modules |
| `TEST_MATRIX.md` | existing suites + new checks with pass criteria |
| `PERFORMANCE_BASELINE.md` | measured vs historical performance, targets |
| `SECURITY_MIGRATION.md` | controls, CSP, headers, supply chain |
| `RISK_REGISTER.md` | scored risks with owners and gates |

## 2. Repository status (measured 2026-12-01)

| Item | Finding |
|---|---|
| Working directory | `C:\Users\LENOVO\Downloads\consen-finance-and-consulting-template-2026-09-06-08-56-04-utc` |
| Branch at session start | `codex/professional-project-readme` @ `63638fa` |
| Local `main` | `d837958`, **behind** `origin/main` |
| `origin/main` | `15e723c`, the merge of PR #1 (README) into `d837958`. **The newest integrated state** |
| Migration branch | `migration/nextjs-m0`, created from `origin/main` @ `15e723c`. Upstream removed, so it cannot be pushed to `main` by accident. **Not pushed** |
| Other local branch | `codex/clarify-consultation-contact` @ `54a8846`: **unmerged and not on any remote.** It changes the consultation form, `sdmc.js`, CTA copy, `forms.json`, `home.json`, `navigation.json`, CSS and tests (see R-02, decision D-2) |
| Untracked | `docs/remediation-2026-11-30/` (Lighthouse JSON/logs and `__pycache__` from the unmerged branch's work). Left untouched and **not** included in the M0 commit |
| Remote | `origin` → `https://github.com/vranasinghe/SDMC.git`. **GitHub reports the repository as PUBLIC** (R-01) |
| Tracked files | 1,110, of which **281 are the licensed template** under `consenbuyerfile/` |
| History | 15 commits on `origin/main`: template baseline, Phases 0–8, photography (`d837958`, 2026-11-30, **after** Phase 8) and README. Historical commits unchanged |
| Toolchain | Node.js v24.16.0, Python 3.14.3 (Playwright, Pillow, numpy present), Microsoft Edge, Lighthouse 12.6.0 in the npm cache. **Nothing was downloaded or installed for M0** |

### 2.1 Documentation vs reality (discrepancies found)

| Documentation says | Reality | Impact |
|---|---|---|
| "Private Git repository, no remote yet" (`ARCHITECTURE.md §1`, `SECURITY_BASELINE.md §2.7`) | public GitHub remote | R-01 (highest risk) |
| "Fifteen centralised JSON configuration files" (brief) | **16** files: the 15 required by `validateConfig()` plus `photography.json` (optional, added in `d837958`) | all 16 are carried over |
| Photography is a blocker; placeholders only (`CONTENT_APPROVAL.md §6`) | 31 AI-generated photographs (115 WebP variants) are live, with a footer disclosure; pending client editorial approval (`docs/image-audit/07-final-implementation-report.md`) | the register needs updating in the main workflow; the migration ports the photographs as they are |
| Phase 8 Lighthouse and page-weight numbers describe the current site | they were measured **before** the photography commit, which added photographs to most pages | baselines re-measured in M0 (`PERFORMANCE_BASELINE.md`) |
| Recommended CSP `style-src 'self'` (`SECURITY_BASELINE.md §4`) | 55 inline `style="object-position:…"` attributes on 18 pages would be blocked. The policy was never enforced or tested | R-03 |
| Legal drafts publish when `legalPagesApproved = true` (`legal.json` comment) | page build is gated by front-matter `draftOnly`. `legalPagesApproved` only controls the footer links | `ROUTE_MAPPING.md §6`, A-ROUTE-2 |
| CSS architecture lists the stylesheets in `<head>` | `sdmc-letterhead.css` is also in `src/assets/css/` and copied to `dist/`, but linked by no page, and references an undefined `--sdmc-cyan` | R-14 |
| `ARCHITECTURE.md §6`: `reveal` = WOW.js init, preloader module | superseded: WOW.js and the preloader were removed (Phases 6–7); `reveal()` is a custom IntersectionObserver | `COMPONENT_MAPPING.md §4` follows the code |

## 3. Verified existing features (from source, cross-checked by tests)

| Area | Verified implementation | Evidence |
|---|---|---|
| Build engine | `build/build.mjs` (588 lines) + `template.mjs` (160 lines), only built-in Node modules, zero npm deps; front-matter allow-list; strict template errors | source read; builds pass |
| Config validation | 6 categories, 11 services, unique valid slugs, known/non-empty categories, excluded service absent, details for every slug with required keys, **exactly 4 scope items**, unique SEO descriptions (length warning 70–170), article rules (required fields, known category, `approved: true`, https refs), endpoint `null` or `/api/…`, non-empty denied-field list, banned demo strings | `build.mjs` lines 68–113 |
| Service merge + related logic | `services.json` + `service-details.json` merged per slug; categories sorted by `order`; related = same category first, then the first service of the other categories rotated from the current category index, max 3 | `build.mjs` lines 116–141 |
| Industries | 6 segments × 3 `serviceSlugs`; unknown slug fails the build | `industries.json`, `derive()` |
| Articles | 0 approved articles (`articles: []`); template and fixture path exist; empty state shown | `articles.json`; fixture checks 16/16 |
| Pages | staging 21 (10 top-level + 11 services; includes 2 legal drafts and 404); production 19; sitemap 18 | build logs (§4) |
| Structured data | `ProfessionalService` (home), `BreadcrumbList` (inner), `Service` (service pages); `<` escaped; ratings rejected | `jsonLd()`; SEO checks |
| Post-build guards | one H1, lang, title, description, no external form action, JSON-LD valid with no ratings, img alt, internal links resolve, self-hosting, forbidden template scripts, banned strings, no visible "Consen", icon subset, animate subset | `checkDist()` |
| Asset allow-list | `asset-manifest.json` copies **one** template file (Bootstrap 4.6.2 CSS). Every other asset is SDMC-owned under `src/assets/` (115 WebP, 58 PNG, 18 SVG, 17 JPG, 13 font files, 10 CSS, 1 JS) | manifest; file inventory |
| JavaScript | `sdmc.js` (373 lines, no dependencies): sticky header, mobile disclosure nav, desktop dropdown Escape, back-to-top, accessible scroll reveal, FAQ accordion, consultation form (validation, no transmission while the endpoint is `null`), services category filter with hash pre-select, Knowledge Centre search and filter | source read; interaction/focus/motion/fixture suites pass |
| Consultation form privacy | no `action`; submit `disabled` in HTML; `endpoint: null` → status "has not been sent", focus to the preview notice; no fetch/XHR; no storage; denied-field hint | interaction checks (incl. "No-JS: form has no action attribute") |
| Styling | Bootstrap 4.6.2 + 9 SDMC/derived stylesheets + generated tokens; self-hosted fonts; 76-glyph icon subset; 4-effect animate subset; production CSS purge + single bundle via `tools/optimise-css.py` | source + Phase 8 report + M0 production run |
| Preview server | `serve.mjs`: GET/HEAD only, traversal protection, Brotli/gzip, `nosniff`, `Referrer-Policy`, 404 page with status 404, `no-store` | source read |

## 4. Reproduced baselines (M0 run, 2026-12-01)

**Environment:** Windows 11 Home 10.0.26300, Node v24.16.0, Python 3.14.3 + Playwright, Microsoft Edge (Chromium), `serve.mjs` on `127.0.0.1:8080` with Brotli. Build: `origin/main` @ `15e723c`. Logs kept locally in the session scratchpad; key outputs are quoted below.

### 4.1 Builds

| Build | Result (measured) |
|---|---|
| Staging `npm run build` | ✔ 21 pages, 256 files in `dist/`, 0 warnings |
| Production `npm run build:prod` | ✔ 19 pages, 0 warnings (legal drafts skipped) — see §4.3 |

### 4.2 Behavioural suites (staging build)

| Suite | Historical (TEST_REPORT) | **M0 measured** | Duration |
|---|---|---|---|
| `site_checks.py` | 63/63 | **63/63** ("Crawl: 21 pages, 91 unique internal URLs — no broken links/assets") | 25 s |
| `interaction_checks.py` | 106/106 | **106/106** | 14 s |
| `focus_checks.py` | 51/51 | **51/51** | 94 s |
| `motion_checks.py` | 5/5 | **5/5** | 128 s |
| `fixture_checks.py` | 16/16 | **16/16** (dist rebuilt without fixtures afterwards) | 5 s |
| `asset_checks.py` | passed | **passed**, 1 advisory: `category-tax-compliance.webp` 155 KB (above the 150 KB advisory line) | 6 s |
| `responsive_checks.py` | 189/189 | **189/189** ("21 pages × 9 widths = 189 checks; 0 failure(s)"; font CSS failed to load on 0 requests). Advisories, not failures: 308 unique touch-target advisories, 350 unique text-size advisories (same advisory classes as Phase 7) | 260 s |

### 4.3 Production build, SEO and performance

| Check | Historical | **M0 measured** |
|---|---|---|
| Production build | 19 pages, 0 warnings | **19 pages, 255 files, 0 warnings**; "skipped in production (draftOnly): privacy-policy.html, terms.html" |
| `seo_checks.py` (before and after CSS optimisation) | 24/24 | **24/24** both times ("All 19 meta descriptions unique", "sitemap.xml lists exactly the 18 indexable pages") |
| CSS optimiser | 158→6, 156→28, 72→16 KB; 1 bundle | **identical reductions**; 3,250 selectors tested, 282 kept; "bundled 11 stylesheets -> site.min.css (115 KB)" |
| Lighthouse (home / Tax Advisory / contact, mobile) | 97 / 98 / 96 | **97 / 98 / 96**; desktop 100 on all; a11y, BP and SEO 100 |
| Lighthouse (consultation / services, new in M0) | — | mobile **96 / 97**, desktop 100 / 100; **services accessibility 96** (pre-existing contrast failure, R-21) |
| Page weight, mobile average | 408 KB, 17.2 requests | **424 KB, 16.4 requests**; 0 third-party requests; worst CLS 0 |

Full comparison: `PERFORMANCE_BASELINE.md`. Evidence: `evidence/lighthouse-summary-m0.json`, `evidence/perf-m0.json`.

### 4.4 Summary: measured vs historical

Every historical quality figure in the brief was **reproduced** on the current code: site 63/63, interaction 106/106, focus 51/51, motion 5/5, fixture 16/16, responsive 189/189, SEO 24/24, page counts 21 / 19 / 18, and Lighthouse 97/98/96 mobile with 100 desktop. **Not reproduced in M0:** none of the listed figures. **Not re-run:** photography/expertise-hover checks (outside the brief's baseline list) and the visual diff (no Phase 8 capture is committed; M9 captures the untouched `sdmc/` build as the reference).

### 4.5 Side effects of the M0 run (and how they were handled)

- `responsive_checks.py` overwrote the tracked `docs/phase-screenshots/phase-7/responsive-report.json`. Restored with `git restore`; the M0 version was kept in the session scratchpad (R-23).
- The production measurement temporarily replaced `sdmc/dist/` (git-ignored). The staging build was restored afterwards (21 pages, 0 warnings).
- The first Lighthouse batch was cut off by a tool timeout. The overlapping consultation run was discarded and re-measured (see `PERFORMANCE_BASELINE.md §1`). The orphaned Lighthouse process tree was terminated; the user's own browser was not touched.

## 5. Migration dependencies

| Dependency | Status | Blocks |
|---|---|---|
| Decision D-2: merge or reject `codex/clarify-consultation-contact` | open | M1 (otherwise the consultation behaviour would have to be ported twice) |
| Decision D-4: approval to install npm packages (Next.js, React, TypeScript, ESLint, Vitest, Zod; Playwright TS later) | open | M1 |
| Decision D-8: repository visibility / template in Git | open | M10 (recommended now) |
| Template licence confirmation (CONTENT_APPROVAL §7) | open | M10 / production |
| Phase 8 client approval (original workflow) | open | not blocking M1, but M9 re-baselines against whatever `sdmc/` is then |
| Firefox/WebKit Playwright browsers (download) | not installed | cross-browser part of M9 |
| Hosting choice (D-1) | open | M8 headers/redirect format, M10 |

## 6. Conclusion

- The current static site is in the state its reports describe. Every recorded baseline was reproduced on today's code. Three things are new: a pre-existing contrast failure on `/services` (a11y 96), a Label-in-Name advisory on the home cards, and a CSP inconsistency (inline focal-point styles).
- The largest risks are **outside the code**: a public repository that contains the licensed template (R-01) and an unmerged consultation-form change (R-02).
- The largest technical risks for the migration are the **CSP model** (R-03) and **mobile LCP headroom**: 2.3–2.5 s today against a 2.5 s target, with React's runtime still to be added (R-04).
- Feasibility: the site is static, configuration-driven, and its interactivity is limited to eight small behaviours. That maps cleanly onto Server Components plus a few client islands. The existing Python suites can be reused against the new app because the markup class names will be preserved.

## 7. Approval requested to close M0

1. Accept the M0 documents (this folder) as the migration baseline.
2. Decide D-2 (consultation branch) before M1.
3. Approve the M1 dependency installation (D-4). The exact package list and versions will be presented at the start of M1.
4. Note R-01 (public repository with the licensed template) and decide D-8.
5. Optionally decide R-21 / R-22 (pre-existing accessibility items): fix in the main workflow, fix during the migration, or keep as documented exceptions.
