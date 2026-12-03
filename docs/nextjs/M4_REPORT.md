# M4 Report — Homepage Migration

**Milestone:** M4 — homepage with visual parity. **Date:** 2026-12-02.
**Result:** **PASS** (§5, §6). **Not yet approved.** Work stops at the M4 → M5 gate.
**Approval relied on:** M3 accepted, including deviation C2 (page class on `<main>`) (owner, 2026-12-02).

## 1. Objective

Migrate the homepage (`sdmc/src/pages/index.html`) into React components in its **original order and composition**, using the existing JSON content, with **no visual change** at any required viewport. Compare it natively with the static page; nothing is injected or masked.

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `1012daf` ("feat(layout): migrate shared website components") |
| Original site source | `sdmc/` unchanged since `15e723c` |

## 3. Implementation and decisions

**Module:** `src/modules/home/` (public interface `index.ts` → `HomePage`). The route `src/app/page.tsx` stays thin: page metadata from front-matter, `<SiteShell>`, `<HomePage/>`.

| # | Logical section (original markup) | Component |
|---|---|---|
| 01 | Hero (`slider-area slider2`): eager image with `fetchpriority="high"` and mobile `<source>` | `HeroSection` |
| 02 | Core expertise cards with CSS hover photographs (`feature-area`) | `ExpertiseSection` |
| 03 | About (`about-area style-three`) | `AboutSection` |
| 04 | Six service categories (`service-area style-three`) | `ServicesSection` + shared `ServiceCategoryCard` |
| 05 | Why choose SDMC (`why-choose-us-area`) | `WhyChooseSection` |
| 06 | Service principles, replacing the template's testimonials (`testimonial-area`) | `ServicePrinciplesSection` |
| 07 | Industries (`case-study-area style-three`) | `IndustriesSection` + shared `IndustryCard` |
| 08 | Consultation process (`process-area` + `process-extra-area`) | `ConsultationProcessSection` |
| 09 | Consultants (`team_area`, placeholder image, no stock photo) | `ConsultantsSection` |
| 10 + 11 | FAQ and consultation request, **one shared container** (`faq-area`) | `FaqConsultationSection` wrapping `FAQSection` and `ConsultationFormSection` |
| 12 | Knowledge Centre teaser, empty state with planned topics (`blog-area style-two`) | `KnowledgeCentreSection` |
| 13 | Final CTA | shared `CtaBand` (M3) |

**New shared components:** `SectionHeading` (template title block), `ServiceCategoryCard`, `IndustryCard`, `DecorImage` (template shapes with empty `alt`).

**New module:** `src/modules/consultation/` → `ConsultationForm`, the server markup of `partials/consultation-form.html`.

| ID | Decision | Reason |
|---|---|---|
| D1 | Consultation form: **markup only** in M4. No `action`, no Server Action, `noValidate`, `data-endpoint=""` (endpoint is `null`), submit button **`disabled` in the HTML** | Identical to the static site's no-JS state. Validation and the "not sent" preview are the M7 client island. Until then nothing can be submitted (verified by e2e: Enter in a field sends no request) |
| D2 | **Every run of text mixed with data is one string** (template literal), in all components | Measured: `Contact {siteName} to explore…` as three React text nodes shifted glyphs by subpixels (194 pixels in the CTA band); one string made it identical. A search confirms no split text-plus-data runs remain in `src/` |
| D3 | Next.js inserts an empty `<div hidden><!--$--><!--/$--></div>` as the first child of `<body>` (its streamed-metadata outlet). The structural comparison excludes exactly this element and nothing else (empty, `hidden` only, no content) | It is part of the framework, not visible, not focusable, and the skip link is still the first focusable element (component test). Recorded as a known framework difference |
| D4 | `<select>` elements without `defaultValue` | With `defaultValue=""`, React writes `selected=""` on the first option, which the static markup does not have. The browser selects the first option either way |
| D5 | Scroll-reveal classes kept in the markup (`wow fadeInUp`, `data-wow-delay="0.N s"`) | The reveal behaviour is the M7 island. With no JS (and under reduced motion) the content is fully visible, as on the static site |

## 4. Findings

| ID | Finding | Kind | Handling |
|---|---|---|---|
| F-M4-1 | **React 19 adds `<link rel="preload" as="image">`** to `<head>` for every non-lazy `<img>`: the logo and the seven decorative hero shapes | migration difference in **resource priority only** (pixels identical) | measured and decided in M8 (performance): these preloads compete with the CSS and the hero (LCP) image |
| J-1 | framework JS 7 files, 459 KiB uncompressed (unchanged from M3) | expected | M8 |
| Newly introduced visual or structural defects | none | | |

## 5. Parity evidence (`evidence/m4/`)

`tests/visual/page_parity.py` (new, reused in M5–M6): the static page from `sdmc/build/serve.mjs` (fresh staging build in a scratch worktree) vs the Next.js route on `next start`, JavaScript blocked on both sides, Microsoft Edge.

### 5.1 Structure: the whole `<body>` is identical

The entire body is serialised on both sides (tag, every attribute, text) and compared.
- **Normalisation:** route mapping for links; whitespace collapsed; adjacent text nodes merged; comments, `<script>`, `<template>` and the D3 outlet excluded.
- **Page class:** the original `<body class>` must equal the Next `<main class>` (C2).

**Result: identical**, including all 13 sections, the form (every field, attribute and option), the FAQ panels, the shared layout and the HTTP status.

### 5.2 Visual: all nine responsive widths

Full-page screenshots at **320, 375, 390, 576, 768, 992, 1024, 1440 and 1920 px**. Threshold **0** (any pixel differing by more than 16/255 fails), no masks, same page height required.

| Widths | Captures | Pixel-identical | Differing pixels | Height changes |
|---|---|---|---|---|
| 9 | 9 | **9** | **0 at every width** | **0** |

Evidence: `evidence/m4/page-parity.json`, `page-parity.txt`.

**Repeatability:** in an earlier full run, 320 px showed 3 differing pixels and 992 px showed 1. Three repeats of those two widths gave 0 pixels every time, and so did the final run. Like M3 §5.3, these were one-off rasterisation noise, not a layout difference. The threshold stays at 0.

### 5.3 Sensitivity check (the comparison can fail)

Swapping sections 05 and 06 and rebuilding made both checks fail:
- **Structure:** named the exact element: `main#main[4] <section> aria-labelledby: 'why-title' ≠ 'principles-title'`.
- **Pixels:** 8.23% of pixels differed.

The original order was restored and rebuilt. Log: `evidence/m4/page-parity-mutation-check.txt`.

### 5.4 Fixed during M4

1. CTA band paragraph split into text nodes (D2): 194 pixels, fixed.
2. Option `selected` attribute (D4): fixed.
3. Test-script bugs:
   - element detection by list shape (now `{t, a, c}` objects)
   - the visual summary counted rounded percentages; it now counts exact pixels when the threshold is 0

## 6. Tests (actual results)

| Suite | Result |
|---|---|
| `npm run check` from a clean `.next` and `public/assets` | **PASS**: typecheck, lint (0 warnings), content, assets (232 files byte-identical), **127/127** unit and component tests, build |
| `npm run test:e2e` | **32/32** |
| Homepage native parity | §5 |
| M3 shell regression (shared components changed) | **PASS**: structure **21/21** identical; screenshots at 375 and 1440 px: **41/42** identical. The only difference is `industries` 1440 (6 px), the intermittent copied-photo noise already documented in M3 §5.3 (same page and width). No regression from the D2 changes (`evidence/m4/shell-regression.*`) |

**New tests:**
- **`tests/component/home.test.tsx` (6):**
  - the 13 sections in order, with FAQ and form sharing one container
  - one H1 and no testimonials or ratings
  - hero eager with `fetchpriority=high` and a mobile `<source>`; all other photographs lazy
  - 6 categories, 6 industries, every FAQ answer present
  - **form: no `action`, disabled submit, empty endpoint, 13 options in 6 groups, no `selected`**
  - Knowledge Centre empty state with planned topics, no demo articles
- **`tests/e2e/home.spec.ts` (4):** clean console, no failed, non-GET or third-party requests after scrolling the whole page; important content present in the pre-rendered HTML; **the form submits nothing**; the 13 sections in order on the real route.

**Test adaptations (documented, no assertion removed without replacement):**
- `tests/component/foundation-page.test.tsx` tested the M1 placeholder (site name as H1, content counts). `/` is now the real homepage, so it tests the route composition instead: skip link first, one H1 (hero), `main#main` with `tabindex="-1"` and class `sdmc-home`, no banner, active nav item.
- `tests/e2e/smoke.spec.ts`: the H1 assertion now expects the hero heading (and exactly one H1), and the pre-rendered check looks for the hero H1 and the 6 service cards. Robots, lang, icons, console, network and 404 assertions are unchanged.

## 7. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M3. `git status --porcelain sdmc consenbuyerfile` → empty. The original was built only in a scratch worktree.

## 8. Files

- **Created:**
  - `src/modules/home/` (`index.ts`, `HomePage.tsx`, `sections/*` — 11 files for the 13 logical sections)
  - `src/modules/consultation/` (`index.ts`, `ConsultationForm.tsx`)
  - `src/components/sections/{SectionHeading,ServiceCategoryCard,IndustryCard}.tsx`, `src/components/media/DecorImage.tsx`
  - `tests/component/home.test.tsx`, `tests/e2e/home.spec.ts`, `tests/visual/page_parity.py`
  - this report and `docs/nextjs/evidence/m4/`
- **Modified:**
  - `src/app/page.tsx` (real homepage)
  - `src/components/sections/CtaBand.tsx`, `src/components/layout/TopBar.tsx`, `src/components/navigation/MobileNav.tsx` (D2 single strings)
  - `tests/component/foundation-page.test.tsx`, `tests/e2e/smoke.spec.ts` (adaptations above)
  - `README.md`
- **Dependencies:** none added.

## 9. Remaining limitations

- Homepage interactivity that depends on JS is M7: FAQ accordion, form validation and preview, scroll reveal. Today the page behaves exactly like the static site **without** JavaScript (and the form button stays disabled).
- Homepage JSON-LD (`ProfessionalService`), canonical and Open Graph tags are M8.
- F-M4-1 (React image preloads) and J-1 (framework JS) are evaluated in M8 against the performance baseline.

## 10. Approval required before M5

1. Accept M4.
2. Note D3 (Next.js hidden metadata outlet) and F-M4-1 (React image preloads, decided in M8).
3. M5 scope as planned: `/services` (catalogue with category sections) and the 11 `/services/[slug]` pages from one reusable route (`generateStaticParams`, `dynamicParams = false`, unknown slugs → 404), compared natively with all 12 static pages.

## 11. Next milestone

**M5: service module.** No new dependencies.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M4_REPORT.md`). Not pushed.
