# SDMC Next.js Migration — Component Mapping

**Milestone:** M0 (audit). **Date:** 2026-12-01. **Status:** proposed, awaiting approval.
Source inventory: `sdmc/src/layouts/`, `sdmc/src/partials/`, `sdmc/src/pages/`, `sdmc/src/assets/js/sdmc.js` and `sdmc/build/build.mjs` at `origin/main` @ `15e723c`.

**Legend:** **S** = Server Component (default, zero client JS). **C** = Client Component (`'use client'`), used only where interaction requires it. **Module** = the feature module that owns it (see `ARCHITECTURE.md §3`).

## 1. Principles for the port

1. **Markup parity first.** Each component reproduces the current HTML: element types, class names (`consen-*`, `sdmc-*`, Bootstrap 4.6 grid), ARIA attributes and DOM order. The existing CSS and Python tests select on these. Class names are not renamed during M3–M7.
2. **Server by default.** Only the eight behaviours that `sdmc.js` implements become Client Components, and each is a small leaf ("island") wrapping server-rendered markup where possible.
3. **No-JS equivalence.** The server-rendered HTML must match today's no-JS state: FAQ answers all visible, filter buttons `hidden`, every service category visible, submit button `disabled`, mobile panel `hidden`. Client Components change this only in `useEffect`, after hydration, which is how `sdmc.js` behaves on `DOMContentLoaded`.
4. **No `dangerouslySetInnerHTML`** except the JSON-LD `<script>` (escaped, see `SECURITY_MIGRATION.md §5`). The template engine's raw `{{{ … }}}` is used today only for `content` and `jsonLd`, and no config field is rendered raw.

## 2. Layout and shared partials

| Current file | Purpose | Target component | Kind | Location |
|---|---|---|---|---|
| `layouts/base.html` | `<html lang>`, skip link, topbar, header, `<main id="main" tabindex="-1">`, breadcrumb (conditional), footer, scripts | `src/app/layout.tsx` (root layout) + `components/layout/SiteShell.tsx` | S | `src/app`, `src/components/layout` |
| `partials/head.html` | title, description, robots, canonical, JSON-LD, theme colour, OG/Twitter, icons, font preloads, image preload, 10 stylesheets in fixed order | Metadata API (`generateMetadata` per route + `lib/seo/buildMetadata.ts`), `viewport` export for `themeColor`, `<link rel="preload">` for 2 fonts + optional hero image, global CSS imports in **the same order** in `layout.tsx`, `components/seo/JsonLd.tsx` | S | `src/lib/seo`, `src/components/seo` |
| `partials/topbar.html` | address, phone, mobile, email from `contact.json` | `components/layout/TopBar.tsx` | S | shared |
| `partials/header.html` | desktop floating header (`#sticky-header`, `.consen_nav_manu.style-two.landing`), nav with Services dropdown (6 categories), CTA; mobile bar + disclosure panel | `components/layout/Header.tsx` (S) composing `DesktopNav.tsx` (S markup) + `StickyHeader` (C wrapper adding `.sticky`) + `DesktopDropdownEscape` (C, keydown only) + `MobileNav.tsx` (C) | S + C | shared |
| `partials/logo.html` | logo link, `brand.json → logo` (200×50, placeholder) | `components/brand/Logo.tsx` | S | shared |
| `partials/breadcrumb.html` | inner-page banner (`breadcumb-area`, optional photo banner, gold `britcam-shape` strip `aria-hidden`), `<nav><ol>` with `aria-current` | `components/layout/PageBanner.tsx` + `Breadcrumb.tsx` | S | shared |
| `partials/footer.html` | 4 columns, quick links, services, contact, legal links (when built), copyright year, photography disclosure | `components/layout/Footer.tsx` | S | shared |
| `partials/scripts.html` | `<script src="assets/js/sdmc.js" defer>` | removed. Behaviour moves into Client Components | — | — |
| `partials/photograph.html` | `<picture>` + `<img srcset sizes loading="lazy" decoding="async" style="object-position:…">` | `components/media/Photograph.tsx`. Plain `<img>`/`<picture>`, **not** `next/image` (see `ARCHITECTURE.md §6`). The focal point moves from an inline `style` attribute to a generated class or CSS custom property so the CSP needs no `'unsafe-inline'` for styles | S | shared |
| `partials/cta.html` | final CTA band (template subscribe band) | `components/sections/CtaBand.tsx` | S | shared (used by several modules) |
| `partials/faq-list.html` | `[data-sdmc-accordion]` list, `<button aria-expanded aria-controls>`, panels visible in HTML | `components/faq/FaqList.tsx` (S markup) + `FaqAccordion` (C, enhances on mount) | S + C | shared |
| `partials/consultation-form.html` | the consultation form (see §5) | `modules/consultation/components/ConsultationForm.tsx` | C | consultation |
| `layouts/` back-to-top button (in footer markup) | `.sdmc-back-to-top` | `components/layout/BackToTop.tsx` | C | shared |

## 3. Pages and sections

### 3.1 Home (`pages/index.html` → `src/app/page.tsx` → `modules/home`)

| # | Section (template origin) | Data | Target component | Kind |
|---|---|---|---|---|
| 01 | Hero (`slider-area slider2`): `<picture>` with mobile source, `fetchpriority="high"`, eyebrow, 2-line H1 with highlight, CTA | `home.hero`, `photoSlots.hero` | `HomeHero.tsx` | S |
| 02 | Three expertise cards with hover photographs (`feature-area`) | `home.expertise` + `photography` | `ExpertiseCards.tsx` | S (hover is CSS-only; verify in M4) |
| 03 | About collage (`about-area style-three`) | `home.about`, `photoSlots.about` | `HomeAbout.tsx` | S |
| 04 | Six service categories (`service-area style-three`, dark) | `serviceCategories` | `ServiceCategoryGrid.tsx` (from `modules/services`) | S |
| 05 | Why choose SDMC (`why-choose-us-area`) | `home.whyChoose` | `WhyChoose.tsx` | S |
| 06 | Service principles, replacing fabricated testimonials (`testimonial-area`) | `home.principles` | `ServicePrinciples.tsx` | S |
| 07 | Industries (`case-study-area style-three`) | `industryList` | `IndustryCards.tsx` (from `modules/industries`) | S |
| 08 | Consultation process (`process-area style-two` + `process-extra-area`) | `home.process` | `ProcessBand.tsx` | S |
| 09 | Consultants (`team_area`) | `consultants.json` (initials placeholder, no stock photo) | `ConsultantCard.tsx` (from `modules/about`) | S |
| 10–11 | FAQ + consultation form, side by side (`faq-area`) | `faqList`, `forms.json` | `FaqList` + `ConsultationForm` | S + C |
| 12 | Knowledge Centre teaser / empty state (`blog-area style-two`) | `articleList`, `articles.emptyState`, `home.knowledge` | `KnowledgeTeaser.tsx` (from `modules/knowledge-centre`) | S |
| 13 | Final CTA | — | `CtaBand` | S |

### 3.2 Services (`modules/services`)

| Current | Target | Kind |
|---|---|---|
| `pages/services.html`: intro, filter group (`[data-sdmc-filter]`, `hidden` in HTML), `[data-sdmc-filter-status]` live region, category sections `[data-category]` with `id="{{ id }}"` | `app/services/page.tsx` → `ServicesCatalogue.tsx` (S) + `CategoryFilter.tsx` (C) | S + C |
| `pages/_service.html` × 11: overview, 2×2 scope (exactly 4 items), audience + benefits, process (`service-work-process-box`), FAQs, sidebar (`widget-categories-box`, `isCurrent`), related services (max 3) | `app/services/[slug]/page.tsx` → `ServiceDetail.tsx`, `ServiceScope.tsx`, `ServiceSidebar.tsx`, `RelatedServices.tsx`, `FaqList` | S (+ FAQ C) |
| `build.mjs → derive()` merge of `services.json` + `service-details.json`, category sort by `order`, `href`, photo lookup, `faqItems`, related algorithm | `modules/services/repository.ts` (pure, unit-tested; see §6) | server-only |

### 3.3 Other modules

| Current page | Sections | Target | Kind |
|---|---|---|---|
| `about.html` | intro (`about-area style-three`), proposed mission and vision, approach (4 steps), commitments (`why-choose-us-area`), consultant profile (`team_area`) | `modules/about/*` | S |
| `industries.html` | intro, 6 segments, each with 3 related services and an `id` anchor | `modules/industries/*` | S |
| `knowledge-centre.html` | tools (`[data-sdmc-kc]`, `hidden` in HTML): search input, category buttons, `role="status"`; grid `[data-kc-grid]`, items `[data-kc-item]` with `data-text`/`data-category`; empty state `[data-kc-empty]` | `modules/knowledge-centre/KnowledgeCentre.tsx` (S list) + `KnowledgeFilter.tsx` (C) | S + C |
| `_article.html` | article body, reviewed date, references (https only), related (max 3), fixture banner | `modules/knowledge-centre/ArticleDetail.tsx` | S |
| `consultation.html` | form page with contact alternatives | `modules/consultation/*` | S + C |
| `contact.html` | contact info boxes, consultation request | `modules/contact/*` (reuses `ConsultationForm`) | S + C |
| `privacy-policy.html`, `terms.html` | draft notice + section outlines from `legal.json` | `modules/legal/*`, gated (see `ROUTE_MAPPING.md §6`) | S |
| `404.html` | dark 404 section, gold code, links home | `app/not-found.tsx` | S |

## 4. `sdmc.js` → React (function by function)

| `sdmc.js` function | Behaviour to preserve exactly | Target | Hook(s) | Cleanup required |
|---|---|---|---|---|
| `stickyHeader()` | toggle `.sticky` on `#sticky-header` at `scrollY >= 100`, rAF-throttled, passive listener, run once on load | `StickyHeader` (C) | `useScrollThreshold(100)` | remove scroll listener, cancel pending rAF |
| `mobileNav()` | `button[aria-expanded][aria-controls]`; panel `hidden`; `body.sdmc-menu-open`; Escape closes and returns focus to the toggle; `focusout` beyond the mobile header closes; closes when `(min-width: 992px)` matches; nested sub-disclosures | `MobileNav` (C) | `useDisclosure`, `useEscapeKey`, `useMediaQuery('(min-width: 992px)')`, `useFocusOutside` | keydown, focusout, media query listeners; remove the body class on unmount |
| `desktopDropdowns()` | Escape inside a dropdown `li` focuses the parent link and hides the submenu until focus or pointer leaves (CSS hover/focus-within does the opening) | `DesktopDropdownEscape` (C) | `useEscapeKey` | one-shot `focusout` / `mouseleave` resets |
| `backToTop()` | `.is-visible` after 300px; click scrolls to top (`auto` under reduced motion, else `smooth`) and focuses `#main` with `preventScroll` | `BackToTop` (C) | `useScrollThreshold(300)`, `usePrefersReducedMotion` | scroll listener |
| `reveal()` | defer only `.wow` blocks **below the fold at load**; `opacity`-only pending class; IntersectionObserver (`rootMargin: 0 0 -8% 0`); focus reveals instantly; nothing under reduced motion or without IO; `data-wow-delay` → `animationDelay`; adds `.animated` | `RevealProvider` (C, one per page) or `useReveal()` on a wrapper | `usePrefersReducedMotion`, `useIntersectionReveal` | `io.disconnect()`, focusin listener |
| `accordions()` | collapse all but initially expanded; one open at a time; `hidden` on panels | `FaqAccordion` (C) | — | click handlers (React-managed) |
| `consultationForms()` | see §5 | `ConsultationForm` (C) | `useConsultationForm` | timers, none persistent |
| `categoryFilters()` | reveal the group; `aria-pressed`; `hidden` on sections; live count "Showing N services."; pre-select from `location.hash` on load (no announcement) and on `hashchange` (announce) | `CategoryFilter` (C) | `useHashSelection` | hashchange listener |
| `knowledgeCentre()` | reveal tools; 150 ms debounced search over `data-text`; category buttons with `aria-pressed`; empty state; "N articles shown." status | `KnowledgeFilter` (C) | `useDebouncedValue(150)` | clear the debounce timeout |

**Hydration rules:**
- `reduceMotion`, `innerHeight`, `location.hash`, today's date and media queries are read **only inside effects**, never during render, so server and client markup match.
- The date input `min` is set in an effect, matching the current runtime behaviour.
- The copyright year is computed at build time (`new Date().getFullYear()` in `derive()`), so it stays a server value.

## 5. Consultation form (privacy-critical)

| Requirement (source) | React implementation |
|---|---|
| No `action`, `novalidate`, `data-endpoint=""` while `forms.json.endpoint` is `null` | `<form noValidate onSubmit={…}>` with **no** `action` prop. **No Server Action and no `formAction`.** A unit test asserts that the rendered HTML has no `action=` attribute |
| Submit `disabled` in HTML, enabled by JS | render `disabled` on the server; `useEffect(() => setHydrated(true))` enables it, so the form cannot submit before hydration or without JS |
| Validation messages (wording, `EMAIL_RE`, `PHONE_RE`, digit count ≥ 9, date ≥ today, name ≥ 2, checkbox) | copied verbatim into `modules/consultation/validation.ts` (pure, unit-tested with the same cases as `interaction_checks.py`) |
| Error summary `role="alert"` `tabindex="-1"` focused on failure; links focus fields; `aria-invalid`; `aria-describedby` errors; re-check on input/change only after the first attempt; only clear errors while typing | same state machine in `useConsultationForm`; focus via refs after commit |
| Valid + `endpoint === null` → status "Your request has not been sent…", highlight and focus the preview notice; **no network, no storage** | the same branch. `sendToEndpoint` is **not ported** in M7: the endpoint path stays unreachable and is documented for a future backend milestone |
| Denied field names (`forms.json → deniedFieldNames`) | Zod refinement at build time: no field `name` may contain a denied token |
| Service `<select>` with `<optgroup>` per category + "Not sure yet" | from the services repository |
| Modes from `forms.json` (draft approval) | as today |

## 6. Build engine logic → typed library

| `build.mjs` logic | Target | Test |
|---|---|---|
| `loadConfig` + `validateConfig` (6 categories, 11 services, unique and valid slugs, known category, every category non-empty, excluded service absent, details for every slug, required detail keys, **exactly 4 scope items**, unique SEO descriptions, SEO description length warning 70–170, article required fields, known article category, `approved: true`, https references, endpoint `null` or `/api/…`, non-empty denied list, banned demo strings) | `src/config/schema/*.ts` (Zod) + `src/lib/config/load.ts` (server-only, imports the **unchanged** JSON from `sdmc-nextjs/src/config/` or reads `sdmc/src/config` directly; decision D-3 in `MIGRATION_PLAN.md`) | Vitest: one passing fixture plus one failing case per rule (ports the Phase 1 negative tests) |
| `derive()` service merge, category order, `countLabel`, photos, `faqItems`, **related algorithm** (same category first, then the first service of the other categories rotated from the current category index, max 3) | `modules/services/repository.ts` | Vitest snapshot of related slugs for all 11 services, computed from the current build output as the oracle |
| industries → services resolution (fails on unknown slug) | `modules/industries/repository.ts` | Vitest |
| `deriveArticles()` (date formatting `en-GB` UTC, `categorySlug`, sort newest first, related max 3) | `modules/knowledge-centre/repository.ts` | Vitest with fixture articles |
| `tokensCss(brand)` → `sdmc-tokens.css` | `scripts/generate-tokens.ts` (pre-build) **or** a Server Component emitting the `:root` block. Preferred: a generated file, so CSS stays cacheable | Vitest: output equals the current `dist/assets/css/sdmc-tokens.css` byte for byte |
| `jsonLd()` | `lib/seo/jsonLd.ts` | Vitest: deep-equals the current JSON-LD for home, a service page and an inner page; escapes `<` |
| `checkDist()` post-build guards (one H1, lang, title, description, no external form action, JSON-LD parses with no ratings, img alt, internal links resolve, self-hosting, forbidden scripts, banned strings, "Consen" not visible, icon subset) | `scripts/check-build.ts`, run after `next build` over the output HTML | negative tests as today |
| front-matter `title` / `description` / `heading` / `breadcrumb` / `robots` / `sitemap` / `draftOnly` / `absoluteRoot` / `preloadImage` | per-route `metadata` objects + a typed `PageMeta` | SEO checks |
