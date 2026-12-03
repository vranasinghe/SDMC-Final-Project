# M5 Report — Service Module

**Milestone:** M5 — service catalogue and the 11 service detail pages. **Date:** 2026-12-02.
**Result:** **PASS** (§4, §5). **Not yet approved.** Work stops at the M5 → M6 gate.
**Approval relied on:** M4 accepted (owner, 2026-12-02).

## 1. Objective

Migrate `/services` (6 categories) and all 11 service detail pages with **one reusable route** backed by typed content. Use static generation, route-specific metadata, and HTTP 404 for unknown slugs. Preserve every element of the static pages: category filter and hash anchors, overview, photographs, scope, audiences, benefits, related services, service FAQs, sidebar, consultation links and disclaimers.

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `990858a` ("feat(home): migrate homepage with visual parity") |
| Original site source | `sdmc/` unchanged since `15e723c` |

## 3. Implementation

**Module:** `src/modules/services/` (public interface `index.ts`):

| Component | Original | Notes |
|---|---|---|
| `ServicesCatalogue` | `pages/services.html` | intro (counts computed: "11 services across 6 areas"); category filter rendered `hidden` with "All services" pressed (the no-JS state; behaviour is the M7 CategoryFilter island); one `<section id="{category}">` per category with photo, count label and service tiles. The `id` keeps hash navigation (`/services#erp`) working |
| `ServiceDetail` | `pages/_service.html` | **one component for all 11 pages**: overview photo (or category image fallback), category link, intro, **scope disclaimer** (`scopeNote`: auditing, investment analysis), 2×2 scope, audience, benefits, consultation steps, service FAQs (`FaqList` with ids `{slug}-{n}`), sidebar menu (current service `li.active` and `aria-current`), contact box, related services (repository rule, max 3) |
| `ViewServiceLink` | the "View service — {title} →" link | shared by tiles and related cards |

**Routes (thin):**
- **`src/app/services/page.tsx`:** static.
- **`src/app/services/[slug]/page.tsx`:**
  - `generateStaticParams()` from the services repository, which produces the 11 pages
  - **`dynamicParams = false`**: unknown slugs are never rendered and return 404
  - `notFound()` as a second guard
  - `generateMetadata()` per service

**Route-specific metadata:** `src/lib/seo/pageMetadata.ts` sets `title` and `description` from the page front-matter. They are resolved exactly as the static build does, so all 12 titles and descriptions equal the static site's (M3 unit test against the M0 inventory). Canonical URLs, Open Graph and JSON-LD remain in M8. Robots stay `noindex, nofollow` in staging.

**Decisions:** none new. The M3/M4 rules (single strings for mixed text, plain `<img>`, `SiteLink` without prefetch) applied without change, and the first comparison run was already identical.

## 4. Parity evidence (`evidence/m5/`)

`tests/visual/page_parity.py` (M4 tool, unchanged): the static pages from `sdmc/build/serve.mjs` (fresh staging build in a scratch worktree) vs the Next.js routes on `next start`, JavaScript blocked on both sides, Microsoft Edge, threshold **0**, no masks, nothing injected.

### 4.1 Structure: the whole `<body>` of all 12 pages is identical

`services.html` → `/services` and `services/{slug}.html` → `/services/{slug}` for all 11 slugs. **12/12 identical** (every element, attribute and text, including the sidebar's current item, the disclaimers, FAQ ids and related cards) with the same HTTP status (200).

### 4.2 Visual: 12 pages × 9 responsive widths

Full-page screenshots of all 12 pages at **320, 375, 390, 576, 768, 992, 1024, 1440 and 1920 px**:

| Pages | Widths | Captures | Pixel-identical | Differing pixels | Height changes |
|---|---|---|---|---|---|
| 12 | 9 | **108** | **108** | **0** in every capture | **0** |

Evidence: `evidence/m5/page-parity.json`, `page-parity.txt`. No intermittent noise appeared in this run.

### 4.3 Sensitivity check (dynamic route)

Changing the sidebar so it marks the first related service as current (instead of the page's own service), then rebuilding:
- **Structure check:** failed and named the exact element: `aside > nav.widget-categories-box > div.widget-categories-menu > ul > li attributes differ: class: 'active' ≠ None`.
- **Pixels:** 28,342 differed (0.41%).

The change was reverted and rebuilt. Log: `evidence/m5/page-parity-mutation-check.txt`.

## 5. Tests (actual results)

| Suite | Result |
|---|---|
| `npm run check` from a clean `.next` and `public/assets` | **PASS**: typecheck, lint (0 warnings), content, assets (232 files byte-identical), **134/134** unit and component tests, build (`/services` static, 11 × `/services/[slug]` SSG, 0 warnings) |
| `npm run test:e2e` | **37/37** |
| Production build | **PASS**: 11 service pages and `/services` generated; robots `index, follow` |

**New tests:**
- **`tests/component/services.test.tsx` (7):**
  - category sections in order with `id` = `data-category` (hash anchors)
  - 11 tiles linking to `/services/{slug}`
  - filter hidden with "All services" pressed
  - intro counts
  - **only the current service marked in the sidebar**
  - **scope disclaimer on auditing and investment analysis only**
  - 2×2 scope, service-scoped FAQ ids, 3 related services that never include the page itself
- **`tests/e2e/services.spec.ts` (5):**
  - all 11 routes return 200 with **unique titles**, one H1 and their own active sidebar item
  - **unknown slugs return 404** (`/services/does-not-exist`, wrong case `/services/Tax-Advisory`, `/services/tax-advisory.html`, `/services/tax-advisory/extra`), with no redirect
  - `/services` title, H1, 6 sections and 11 links, with a clean console
  - the `/services#erp` deep link lands on the section
  - client-side navigation: sidebar to another service (heading and active item update), breadcrumb to the category anchor

**Test fixes during M5 (test bugs, not app bugs):**
- the component tests rendered the catalogue once per `describe`, but the shared cleanup unmounts after each test, so each test now renders
- one e2e test assumed a service title ("ERP Consulting"); the content says "Consulting on ERP Systems", so the test now compares with the clicked link's text

`/services/tax-advisory.html` returns 404 today. The permanent redirect from the old `.html` URLs is M8 (route table, decision D-1). That test then changes from 404 to "one 308 hop to `/services/tax-advisory`".

## 6. Defects

| Kind | Item |
|---|---|
| Existing (original site) | unchanged from M0 §8 |
| Newly introduced | none found |

## 7. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M4. `git status --porcelain sdmc consenbuyerfile` → empty. The original was built only in a scratch worktree.

## 8. Files

- **Created:** `src/modules/services/{index.ts,ServicesCatalogue.tsx,ServiceDetail.tsx}`, `src/app/services/page.tsx`, `src/app/services/[slug]/page.tsx`, `src/lib/seo/pageMetadata.ts`, `tests/component/services.test.tsx`, `tests/e2e/services.spec.ts`, this report, `docs/nextjs/evidence/m5/`.
- **Modified:** `README.md`.
- **Dependencies:** none added.

## 9. Remaining limitations

- The category filter and the service FAQ accordion behaviour are M7. Today these pages behave exactly like the static site without JavaScript.
- Legacy `.html` redirects, canonical, Open Graph and the `Service` and `BreadcrumbList` JSON-LD are M8.

## 10. Approval required before M6

1. Accept M5.
2. M6 scope as planned:
   - About, Industries, Knowledge Centre (+ article template), Consultation, Contact
   - Privacy Policy and Terms (draft-gated: staging only, never in production)
   - the custom 404 (`not-found.tsx`)
   - removal of the temporary `/shell-preview` route
   - native parity on all remaining pages
   - a production build check that the drafts and fixtures are absent

## 11. Next milestone

**M6: remaining pages.** No new dependencies.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M5_REPORT.md`). Not pushed.
