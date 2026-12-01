# M6 Report — Remaining Pages

**Milestone:** M6 — every remaining page, content gates and the custom 404. **Date:** 2026-12-02.
**Result:** **PASS** (§4–§6). **Not yet approved.** Work stops at the M6 → M7 gate.
**Approval relied on:** M5 accepted (owner, 2026-12-02).

## 1. Objective

Migrate About, Industries, Knowledge Centre (+ article template), Consultation, Contact, Privacy Policy, Terms and the custom 404 with the original layouts and content. Preserve the publication rules (no unapproved or demo articles, fixtures isolated, legal drafts never published in production) and **validate them on actual production builds**. Remove the temporary M3 test route.

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `9ff2941` ("feat(services): migrate complete service module") |
| Original site source | `sdmc/` unchanged since `15e723c` |

## 3. Implementation

| Page | Module / route | Notes |
|---|---|---|
| About | `modules/about` → `/about` | intro, mission and vision (marked "proposed" in content approval), 4-step approach, commitments, expertise list (6 categories with counts), consultant placeholder; no invented statistics, qualifications or testimonials |
| Industries | `modules/industries` → `/industries` | 6 segments, each `<article id>` (anchors from the homepage cards) with 3 related services |
| Knowledge Centre | `modules/knowledge-centre` → `/knowledge-centre` | today: the empty state with planned topics and "Ask a question". With articles: list plus search and filter tools rendered `hidden` (the no-JS state; behaviour is M7) |
| Article | `modules/knowledge-centre` → `/articles/[slug]` | `generateStaticParams()` over **published** articles only, `dynamicParams = false`. Today **0 pages**. Fixture articles carry a visible "Test fixture" notice and are `noindex` |
| Consultation | `modules/consultation` → `/consultation` | form + "what happens next" + direct contact + FAQ band (no CTA band, as in the static page) |
| Contact | `modules/contact` → `/contact` | address, telephone, mobile, e-mail; **"Open in Maps" only when `mapLink` is set** (null until the location is verified); the form |
| Privacy Policy, Terms | `modules/legal` → `/privacy-policy`, `/terms` | **drafts**: rendered in staging; in production the routes call `notFound()`, so they are prerendered as 404 and contain no draft content. Not linked in the footer while `legalPagesApproved` is false |
| 404 | `app/not-found.tsx` | the static 404 inside the shared layout, served with **HTTP 404** for every unmatched URL |

**New shared components:** `ConsultantCard`, `SidebarContact`, `NotFoundContent`.
**Page metadata:** `resolveArticlePage()` (`_article.html` front-matter + per-article overrides, as `build.mjs`). `pageMetadata()` now applies a page's own front-matter robots in production (404 `noindex,follow`; fixtures `noindex,nofollow`), the same rule as `build.mjs pageContext()`.

**Removed:** the temporary `/shell-preview` route (M3 C9) and `tests/visual/shell_parity.py`. Every page is now compared natively with `page_parity.py`. The M3 behaviour tests (`tests/e2e/shell.spec.ts`) now run on the real routes, and their spacer workaround is gone because the real pages are long enough to scroll. The M3 evidence files remain unchanged.

### 3.1 Publishing safeguards on the real build (`scripts/check-build.ts`, new `npm run check:build`)

It runs after `next build`, reads `SDMC_ENV`/`SDMC_FIXTURES` like the build, and is part of `npm run check`:
1. Every page published for the environment exists, prerendered with status 200.
2. Production: `/privacy-policy` and `/terms` are 404, and **no draft content** (legal notice, every section's guidance text, "(Draft)" titles) appears in any served file (prerendered HTML/RSC and browser bundles).
3. Fixture articles appear only in staging fixture builds.
4. Browser bundles contain no draft or fixture content.

| Run | Result |
|---|---|
| staging | **PASS**: 21 pages; drafts published; fixtures absent |
| production | **PASS**: 19 pages; drafts 404 with no draft content in served files |
| staging + fixtures | **PASS**: 24 pages; 3 fixture articles |
| **negative:** fixture build checked as normal staging | **FAIL as intended**: reports the fixture routes and every file containing a fixture slug |
| **negative:** staging build checked as production | **FAIL as intended**: reports both drafts as published (200) and the draft text in their HTML and RSC files |

The page counts equal the static build's: 21 / 19 / 24.

**Live production server** (`next start`, `SDMC_ENV=production`):
- `/` and `/about` → 200 with `index, follow`
- `/privacy-policy`, `/terms`, `/articles/fixture-payroll-records`, `/does-not-exist` → **404**
- no draft text in any response

**Server-side code** contains the fixed labels "To be completed after review" and "Test fixture" (component code). These files are never sent to browsers and contain no draft content; browser bundles: 0 matches.

## 4. Parity evidence (`evidence/m6/`)

`tests/visual/page_parity.py`: static pages (fresh staging build in a scratch worktree) vs Next.js routes on `next start`, JavaScript blocked on both sides, threshold **0**, no masks.
- **404 page:** compared as the response to the **same unknown URL** on both sides. The static preview server answers it with `404.html` and HTTP 404, and so does Next.js. Requested directly, `404.html` would be a 200, so it is not compared that way.

### 4.1 Structure

- **The 8 new pages:** about, industries, contact, consultation, knowledge-centre, privacy-policy, terms and the 404. The whole `<body>` and the HTTP status are **identical**.
- **Fixture mode** (both sites built with test fixtures): the homepage (Knowledge Centre teaser with articles), `/knowledge-centre` (hidden tools, cards, `data-text`) and the **3 fixture articles** are **5/5 identical**, so the article template and the non-empty states are verified even though no real article exists.

### 4.2 Visual

**Whole site** (all 21 staging pages × **320, 375, 390, 576, 768, 992, 1024, 1440, 1920 px**) and **fixture mode** (5 pages × 375 / 768 / 1440):

| Run | Pages | Captures | Structure identical | Pixel-identical (final run) | Height changes |
|---|---|---|---|---|---|
| All pages | 21 | **189** | **21/21** | **186/189** | **0** |
| Fixture mode | 5 | **15** | **5/5** | **14/15** | **0** |

The four non-zero captures were tiny, and **all four were 0 pixels when repeated**:

| Capture | Final run | Repeats |
|---|---|---|
| `/services` 768 | 19 px (y 4086–4170) | 0 px, 0 px |
| `/services` 992 | 37 px (y 838–974) | 0 px, 0 px |
| `/services` 1024 | 32 px (y 2204–3493) | 0 px, 0 px |
| fixture `/` 375 | 4 px | 0 px, 0 px |

All four sit in photograph columns, at different heights in each capture. The services page code did not change in M6, and it was 0 pixels at all nine widths in M5. This is the intermittent image-rasterisation noise already documented in M3 §5.3 and M4 §5.2; there is **no stable layout difference anywhere on the site**. The threshold stays at 0.

Evidence: `evidence/m6/page-parity-all-pages.{json,txt}`, `page-parity-fixtures.{json,txt}`.

### 4.3 Sensitivity

The comparison tool is unchanged since M4/M5, where removing or misplacing an element made it fail (M4 §5.3: section swap; M5 §4.3: sidebar current item). The new safeguard script was proven with two negative runs (§3.1).

## 5. Tests (actual results)

| Suite | Result |
|---|---|
| `npm run check` from a clean `.next` and `public/assets` | **PASS**: typecheck, lint (0 warnings), content, assets (232 files byte-identical), **146/146** unit and component tests, build (all routes static or SSG, 0 warnings), **build safeguards PASS** (21 pages) |
| `npm run test:e2e` | **48/48** |

**New tests:**
- **`tests/component/remaining-pages.test.tsx` (9):**
  - About: no invented facts, consultant placeholder
  - Industries: anchors and related services
  - Contact: address markup, **no map link while unverified**, form disabled
  - Consultation: next steps, address as plain text, FAQ band
  - Knowledge Centre: empty state; with articles, hidden tools and `data-text`
  - Article: fixture notice only for fixtures, references with `target`, `rel` and an accessible hint, disclaimer always present
  - Legal: "Draft." notice and every section tagged
  - 404: links home, to services and to contact
- **`tests/unit/page-metadata.test.ts` (3):** the robots rule in staging vs production; article page metadata (front-matter, breadcrumb, fixtures `noindex` and off the sitemap).
- **`tests/e2e/pages.spec.ts` (11):**
  - 7 pages: status, exact title, one H1, staging `noindex, nofollow`, clean console
  - legal drafts not linked in the footer
  - **custom 404 with HTTP 404 inside the shared layout**
  - article URLs 404 with no published articles
  - industry anchor deep link
- **Adapted:** `tests/e2e/shell.spec.ts` now uses the real routes. The 404 page's expected 404 document response is the one allowed 404, and the browser's console log of it is allowed exactly once. No assertion was removed.

## 6. Findings

| ID | Finding | Kind | Handling |
|---|---|---|---|
| F-M6-1 | On 404 responses Next.js adds its own `<meta name="robots" content="noindex">` next to the page's `noindex, follow`. Search engines merge them to `noindex` (`follow` is the default), the same effect as the static page | framework difference, SEO | **M8** (robots and metadata review); harmless meanwhile |
| F-M6-2 | `/privacy-policy` and `/terms` in production are prerendered 404 pages, not missing files | intended | verified by `check:build` and the live server |
| Newly introduced visual or structural defects | none | | |

## 7. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M5. `git status --porcelain sdmc consenbuyerfile` → empty. The original was built (staging and fixtures) only in scratch worktrees.

## 8. Files

- **Created:**
  - `src/modules/{about,industries,contact,knowledge-centre,legal}/*`, `src/modules/consultation/ConsultationPage.tsx`
  - `src/components/sections/{ConsultantCard,SidebarContact,NotFoundContent}.tsx`
  - `src/app/{about,industries,contact,consultation,knowledge-centre,privacy-policy,terms}/page.tsx`, `src/app/articles/[slug]/page.tsx`, `src/app/not-found.tsx`
  - `scripts/check-build.ts`
  - `tests/component/remaining-pages.test.tsx`, `tests/unit/page-metadata.test.ts`, `tests/e2e/pages.spec.ts`
  - this report and `docs/nextjs/evidence/m6/`
- **Modified:**
  - `src/config/pages.ts` + `index.ts` (articles)
  - `src/lib/seo/pageMetadata.ts` (robots rule)
  - `src/app/services/*` (pass the environment)
  - `src/modules/consultation/index.ts`
  - `tests/visual/page_parity.py` (404 via an unknown URL)
  - `tests/e2e/shell.spec.ts` (real routes)
  - `package.json` (`check:build`), `README.md`
- **Removed:** `src/app/shell-preview/` (temporary), `tests/visual/shell_parity.py`.
- **Dependencies:** none added.

## 9. Remaining limitations

- Interactivity is M7: FAQ accordion, services and Knowledge Centre filters, consultation form validation and the "not sent" preview, scroll reveal. Every page currently behaves exactly like the static site **without** JavaScript.
- SEO metadata (canonical, Open Graph, JSON-LD, sitemap, robots.txt), legacy `.html` redirects and security headers are M8.
- Unifying the two legal switches (A-ROUTE-2) is still an open approval item. The current behaviour is preserved.

## 10. Approval required before M7

1. Accept M6.
2. Note F-M6-1 (404 robots tags, M8).
3. M7 scope as planned: client islands for the FAQ accordion, services category filter (incl. hash pre-selection), Knowledge Centre search and filter, consultation form (validation, error summary, focus management, "not sent" preview, **zero transmission**), scroll reveal with reduced-motion support. Verified with the interaction, focus, motion and fixture behaviours against the static site, plus network monitoring proving no visitor data is sent.

## 11. Next milestone

**M7: JavaScript and interactivity.** No new dependencies expected.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M6_REPORT.md`). Not pushed.
