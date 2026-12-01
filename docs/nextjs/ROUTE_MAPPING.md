# SDMC Next.js Migration — Route Mapping

**Milestone:** M0 (audit). **Date:** 2026-12-01. **Status:** proposed, awaiting approval.
**Source of truth for current URLs:** `sdmc/build/build.mjs` (page loop, `_service.html` loop, `_article.html` loop, sitemap writer) and a fresh staging build of `origin/main` @ `15e723c`.

## 1. How URLs work today

- Every page is a physical `.html` file in `sdmc/dist/`. Links are **relative** (`about.html`, `../services.html`), computed per page depth by the build (`{{ root }}`).
- Canonical, Open Graph and sitemap URLs are absolute on `https://sdmc.lk` and **include `.html`**, for example `https://sdmc.lk/about.html`. The homepage is `https://sdmc.lk/`.
- `404.html` uses root-absolute paths (`absoluteRoot`) so it can be served at any missing URL. The preview server (`build/serve.mjs`) returns it with status 404.
- Extensionless URLs such as `/about` **do not resolve today**. The preview server returns 404 for them.
- Category deep links use fragments: `services.html#tax`, `services.html#accounting` and so on. `sdmc.js → categoryFilters()` pre-selects the matching filter on load and on `hashchange`. Industry cards use `industries.html#<industry-id>` anchors.

## 2. Publication status of the current URLs (decision needed)

The staging build carries `noindex,nofollow` and `robots.txt: Disallow: /`. The repository records **no production deployment** (Phase 8 is awaiting client approval, and every report says "no production deployment performed"). So, as far as the repository shows, **the `.html` URLs have never been published or indexed.**

The client must confirm this (approval item **A-ROUTE-1**). It decides whether redirects are *required* (published URLs) or merely a *safety net* (unpublished).

**Recommendation:** add the one-to-one permanent redirects below in either case. They cost nothing, prevent broken links from any staging review links, bookmarks or printed material shared with the client, and contain no chains.

## 3. Page routes

| # | Current URL (static build) | Current source | Target Next.js route | Target route file | Rendering | Production? | Sitemap? | Redirect (old → new) |
|---|---|---|---|---|---|---|---|---|
| 1 | `/` and `/index.html` | `src/pages/index.html` | `/` | `src/app/page.tsx` | Static | Yes | Yes (first) | `/index.html` → `/` (308) |
| 2 | `/about.html` | `src/pages/about.html` | `/about` | `src/app/about/page.tsx` | Static | Yes | Yes | `/about.html` → `/about` |
| 3 | `/services.html` | `src/pages/services.html` | `/services` | `src/app/services/page.tsx` | Static | Yes | Yes | `/services.html` → `/services` |
| 4–14 | `/services/<slug>.html` (11) | `src/pages/_service.html` × `services.json` + `service-details.json` | `/services/[slug]` | `src/app/services/[slug]/page.tsx` with `generateStaticParams()` and `dynamicParams = false` | Static (SSG) | Yes | Yes | `/services/<slug>.html` → `/services/<slug>` (11 explicit rules, see §4) |
| 15 | `/industries.html` | `src/pages/industries.html` | `/industries` | `src/app/industries/page.tsx` | Static | Yes | Yes | `/industries.html` → `/industries` |
| 16 | `/knowledge-centre.html` | `src/pages/knowledge-centre.html` | `/knowledge-centre` | `src/app/knowledge-centre/page.tsx` | Static | Yes | Yes | `/knowledge-centre.html` → `/knowledge-centre` |
| 17 | `/articles/<slug>.html` (**0 today**, `articles.json → articles: []`) | `src/pages/_article.html` | `/articles/[slug]` | `src/app/articles/[slug]/page.tsx`, `generateStaticParams()` over **approved** articles only, `dynamicParams = false` | Static (SSG) | Only approved articles | Approved, non-fixture only | `/articles/<slug>.html` → `/articles/<slug>` (pattern rule; currently matches nothing) |
| 18 | `/consultation.html` | `src/pages/consultation.html` | `/consultation` | `src/app/consultation/page.tsx` | Static | Yes | Yes | `/consultation.html` → `/consultation` |
| 19 | `/contact.html` | `src/pages/contact.html` | `/contact` | `src/app/contact/page.tsx` | Static | Yes | Yes | `/contact.html` → `/contact` |
| 20 | `/privacy-policy.html` (**staging only**, `draftOnly`) | `src/pages/privacy-policy.html` | `/privacy-policy` | `src/app/(legal)/privacy-policy/page.tsx`, gated (see §6) | Static | **No** until `site.json → legalPagesApproved = true` | No | Only after approval |
| 21 | `/terms.html` (**staging only**, `draftOnly`) | `src/pages/terms.html` | `/terms` | `src/app/(legal)/terms/page.tsx`, gated | Static | **No** until approved | No | Only after approval |
| 22 | `/404.html` + any unknown URL | `src/pages/404.html` | any unmatched route | `src/app/not-found.tsx` | Static | Yes | **Never** | none (must return HTTP 404, not 200 or a redirect) |

**Counts to preserve:** staging = 21 HTML pages (rows 1–16 and 18–22, with 11 service pages and 0 articles). Production = 19 pages (no legal drafts). Sitemap = 18 URLs (production pages minus 404). These counts were reproduced in M0 (see `MIGRATION_AUDIT.md §4`).

## 4. The eleven service routes

The slugs come from `services.json` and are validated as `^[a-z0-9-]+$` and unique. Order follows `services.json`, which drives navigation, sidebar and form `<optgroup>` order.

| # | Category id | Old URL | New URL |
|---|---|---|---|
| 01 | `tax` | `/services/tax-advisory.html` | `/services/tax-advisory` |
| 02 | `accounting` | `/services/auditing.html` | `/services/auditing` |
| 03 | `accounting` | `/services/bookkeeping-accounting.html` | `/services/bookkeeping-accounting` |
| 04 | `corporate` | `/services/company-secretarial.html` | `/services/company-secretarial` |
| 05 | `corporate` | `/services/payroll-epf-etf.html` | `/services/payroll-epf-etf` |
| 06 | `consulting` | `/services/business-consulting.html` | `/services/business-consulting` |
| 07 | `consulting` | `/services/investment-analysis.html` | `/services/investment-analysis` |
| 08 | `consulting` | `/services/financial-restructuring.html` | `/services/financial-restructuring` |
| 09 | `erp` | `/services/erp-consulting.html` | `/services/erp-consulting` |
| 10 | `erp` | `/services/project-management.html` | `/services/project-management` |
| 11 | `training` | `/services/employee-training.html` | `/services/employee-training` |

**Unknown slugs:** `/services/does-not-exist` must return **HTTP 404** with the not-found page. Implementation: `export const dynamicParams = false` plus `notFound()` in the repository lookup as a second guard. The M5 test asserts the status code, not just the rendered text.

**Redirect rule form:** explicit per-slug rules (generated from `services.json` at build time) are preferred to a wildcard `/services/:slug.html`. A wildcard would permanently redirect *unknown* `.html` slugs to a 404 page (two hops). Generated explicit rules give unknown `.html` URLs a direct 404.

## 5. Fragments and category anchors

| Current | Target | Notes |
|---|---|---|
| `services.html#tax`, `#accounting`, `#corporate`, `#consulting`, `#erp`, `#training` (nav dropdown, footer, homepage cards, service breadcrumbs) | `/services#tax` … | Browsers carry the fragment across a 30x redirect, so old links land on the right category. The React filter must read `location.hash` **after hydration** (in an effect) and also listen to `hashchange`. Same-page dropdown use (already on `/services`) must still switch the filter: Next.js `<Link>` to a hash on the current route fires `hashchange`, which M7 must test. |
| `industries.html#<id>` (`individuals`, `sme`, `startups`, `established`, `services`, `trading`) | `/industries#<id>` | Plain anchor. Sticky header offset is handled by CSS `scroll-padding-top` (must be preserved). |
| `#main` (skip link), `#consultation-form`, `#cf-*` (error summary links) | unchanged | In-page fragments. The skip link must stay the first focusable element. |

## 6. Draft-content gates (must not leak)

| Content | Gate today | Gate in Next.js | Leak surfaces to test |
|---|---|---|---|
| Privacy Policy and Terms drafts | **Two independent switches today:** (1) the page front-matter `draftOnly: true` decides whether the page is built (staging yes, production no; always `noindex`, never in the sitemap); (2) `site.json → legalPagesApproved` decides whether the footer shows the legal links (currently `false`, so the drafts are reachable in staging only by direct URL). `legal.json`'s comment says publication depends on `legalPagesApproved`, but the build actually checks `draftOnly`, so flipping one without the other publishes orphan pages or dead links | A single typed `isLegalPublishable(env)` check derived from **one** switch (`legalPagesApproved`), used both for route generation and for footer links. In production the route is **not generated** (`notFound()` at build time / route excluded) until approved. Behaviour change for approval: A-ROUTE-2 | Pre-rendered HTML in the build output, RSC payload (`.txt`) files, client JS chunks (`legal.json` must never be imported by a Client Component), the sitemap, internal links |
| Unapproved articles | Build **fails** if any article lacks `approved: true` | Zod schema: `approved: z.literal(true)`. Validation fails the build, matching current behaviour | Same as above |
| Test fixture articles | `--fixtures` flag, staging only (production refuses). Pages are `noindex` and excluded from the sitemap | `SDMC_FIXTURES=1`, refused when `SDMC_ENV=production`. The fixture JSON lives outside `src/config/` and is loaded only by a server-side loader | Production build output scan for the fixture slugs |

## 7. Non-page URLs

| Current | Target | Notes |
|---|---|---|
| `/robots.txt` (staging `Disallow: /`; production `Allow: /` + sitemap) | `src/app/robots.ts` | Environment-dependent output, same strings |
| `/sitemap.xml` (production only; homepage first, then top-level, then nested) | `src/app/sitemap.ts` | Same ordering rule. Excludes drafts, fixtures, unapproved articles and 404. **Staging:** no sitemap (current behaviour). |
| `/assets/...` (CSS, fonts, images, `sdmc.js`) | `public/assets/...` for fonts and images (same relative paths, so `photography.json` and `brand.json` paths stay valid). CSS is imported through the App Router and emitted as hashed `/_next/static/css/*` | The asset allow-list (`asset-manifest.json`: currently just Bootstrap 4.6.2 CSS from the template) becomes an explicit copy step or a vendored file in `src/styles/vendor/` with its MIT header intact |
| `/assets/js/sdmc.js` | removed (replaced by React components) | No redirect needed (not a user-facing URL) |

## 8. Redirect implementation and verification

- **Status code:** 308 (permanent, method-preserving) from Next.js `redirects()` with `permanent: true`, or 301 at the host. Both are permanent and treated alike by search engines.
- **Where:** depends on the deployment choice in `MIGRATION_PLAN.md §5`. `next.config` `redirects()` works on server-capable hosting. **It is ignored by `output: 'export'`**, so a static export needs host-level rules (for example a `_redirects` / `vercel.json` / Nginx map) generated from the same route table.
- **Single source:** the redirect list is generated from `services.json` and the page list. It is not hand-maintained.
- **No chains:** every old URL maps directly to its final URL. A test requests each old URL with redirects disabled and asserts exactly one hop to a 200 page.
- **Trailing slash:** `trailingSlash: false` (default). Canonicals are `https://sdmc.lk/about`, without a slash. `/about/` must redirect once to `/about`, never chain with the `.html` rule.
- **Canonical change:** canonical URLs change from `…/about.html` to `…/about`. That is intentional and safe while nothing is indexed (see §2).
