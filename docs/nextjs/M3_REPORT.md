# M3 Report — Shared Components

**Milestone:** M3 — shared layout and components. **Date:** 2026-12-02.
**Result:** **PASS**, with one documented measurement caveat (§5.3). **Not yet approved.** Work stops at the M3 → M4 gate.
**Approval relied on:** M2 accepted, including deviation B6 (focal-point styles stay inline) (owner, 2026-12-02).

## 1. Objective

Convert the static site's layout and shared partials into React components that reproduce the original markup and classes exactly, with **no change in appearance**. Port the layout behaviours of `sdmc.js` (sticky header, mobile navigation, desktop dropdown Escape, back-to-top) to small client islands with no hydration errors and no leaked listeners.

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `691e668` ("docs(migration): add M2 visual parity logs") |
| Original site source | `sdmc/` unchanged since `15e723c` |

## 3. Decisions

| ID | Decision | Reason |
|---|---|---|
| C1 | Page metadata (title, heading, description, breadcrumb, active nav item, page class, robots, sitemap, draftOnly) is **read from the static site's front-matter** (`<!--@page {…}-->` in `sdmc/src/pages/*.html`), validated with a strict Zod schema | Single source, like the content (M1 A1). Verified against the M0 inventory: all 21 titles, descriptions and inner-page H1s are identical |
| C2 | **Deviation:** the page's `bodyClass` is set on `<main id="main">` instead of `<body>` | One root layout renders `<body>` for every route; per-page body classes would need one root layout per page class, which forces full reloads between them. The CSS uses these classes only as **ancestor** selectors (3 rules: `.sdmc-home .feature-area` ×2, `.sdmc-about-page .about-area.style-three`), and `<main>` is an ancestor of every matched element. No new elements, no CSS change. Proven by the pixel comparison (§5) |
| C3 | `SiteShell` is rendered by each page (not by the root layout) and keyed by page, so every island remounts on navigation | Matches the static site's full page load: the mobile menu closes, listeners are cleaned up and attached once. Tested after a client-side navigation (§6) |
| C4 | Plain `<img>`/`<picture>` (ESLint `no-img-element` off, with the reason recorded) | Markup parity; images are already optimised (ARCHITECTURE.md §6) |
| C5 | `next/link` for internal links via `SiteLink`, with **`prefetch={false}`** | Client-side navigation as the brief asks, but no automatic background requests (the static site makes none). Prefetching is re-evaluated with measurements in M8 |
| C6 | Whitespace text node between desktop menu items | The items are `display: inline-block`, so the original's newlines between `<li>` tags render as gaps. JSX drops them. Measured without it: every menu item shifted by a few pixels (about 3,600 pixels per page). Restored with one `{'\n'}` text node per item |
| C7 | Footer copyright rendered as **one text node** | React wrote it as several text nodes, which rendered measurably differently in the original font (pixel diff in that line). One template string makes it identical |
| C8 | FAQ list, consultation form, service and industry cards: **markup only or deferred** | The FAQ list is ported as server markup with the original no-JS state (first item expanded, others `data-collapsed`). The accordion behaviour is M7 (FaqAccordion). The consultation form (privacy-critical) is M7. Service and industry cards are extracted in M4/M5 from their real pages, so they are not guessed here |
| C9 | **Temporary** staging-only route `/shell-preview/<page>` | Renders the shell for each of the 21 pages (active item, breadcrumb, banner, page class) before the real pages exist (M4–M6), so the shell can be compared now. Production generates **0** pages and returns 404 (verified). Removed in M6 |

## 4. Components

| Original | Component | Kind |
|---|---|---|
| `layouts/base.html` | `components/layout/SiteShell.tsx` (skip link → top bar → header → `<main id="main" tabindex="-1">` → footer → back-to-top) | Server |
| skip link | `components/layout/SkipToContent.tsx` | Server |
| `partials/topbar.html` | `components/layout/TopBar.tsx` | Server |
| `partials/header.html` | `components/layout/Header.tsx` composing `navigation/StickyHeaderBar` (client), `navigation/DropdownItem` (client), `navigation/MobileNav` (client) | Server + 3 islands |
| `partials/logo.html` | `components/layout/Logo.tsx` | Server |
| `partials/breadcrumb.html` | `components/layout/PageBanner.tsx` + `navigation/Breadcrumb.tsx` | Server |
| `partials/footer.html` | `components/layout/Footer.tsx` | Server |
| back-to-top button | `components/layout/BackToTop.tsx` | Client |
| `partials/photograph.html` | `components/media/Photograph.tsx` | Server |
| `partials/cta.html` | `components/sections/CtaBand.tsx` | Server |
| `partials/faq-list.html` | `components/sections/FaqList.tsx` (markup; behaviour M7) | Server |
| JSON-LD | `components/seo/JsonLd.tsx` (the only `dangerouslySetInnerHTML`, `<` escaped like `build.mjs`) | Server |
| internal links | `components/navigation/SiteLink.tsx` | Server |
| scroll thresholds | `hooks/useScrollThreshold.ts` (passive listener, rAF option, cleanup) | Client hook |
| front-matter | `config/pages.ts` (`allPages`, `getPage`, `resolveServicePage`) | Server |

**`sdmc.js` → React (behaviour preserved exactly):**

| `sdmc.js` | Island | Preserved |
|---|---|---|
| `stickyHeader()` | `StickyHeaderBar` | `.sticky` at `scrollY >= 100`, rAF-throttled, passive, evaluated on load; listener and pending frame removed on unmount |
| `mobileNav()` | `MobileNav` | `aria-expanded` disclosure, panel `hidden`, `body.sdmc-menu-open`, Escape closes and refocuses the toggle, focus leaving the header closes, the `(min-width: 992px)` change closes, nested sub-menu disclosures; all listeners removed and the body class cleared on unmount |
| `desktopDropdowns()` | `DropdownItem` | opening stays CSS (`:hover`, `:focus-within`); Escape focuses the parent link and hides the sub-menu until focus or pointer leaves (one-shot listeners, removed on unmount) |
| `backToTop()` | `BackToTop` | `.is-visible` above 300 px (on scroll only, as before); click scrolls up (instant under reduced motion) and focuses `#main` without scrolling |

## 5. Parity evidence (`evidence/m3/`)

`tests/visual/shell_parity.py` runs the original static build (fresh staging build in a scratch worktree) against `next start`, with JavaScript blocked on both sides (server-rendered, no-JS state), in Microsoft Edge.

### 5.1 Structure: 21/21 identical

For every page, the skip link, top bar, header (desktop and mobile), inner-page banner, footer and back-to-top button are serialised (tag, every attribute, text) and compared.
- **Normalisation:** links and sources use the documented route mapping (`about.html` → `/about`); whitespace inside text and `style` is collapsed; adjacent text nodes are merged (React separates them with invisible `<!-- -->` markers).
- **Also compared:** the original `<body class>` against the Next `<main class>` (C2), and `main`'s `id` and `tabindex`.

**Result: 21/21 pages identical** in every compared part.

Whitespace-only text between elements is not part of the structural comparison. It is the pixel comparison that caught the menu gap (C6).

### 5.2 Visual: header, banner and footer from React

The original page's content (its `<main>` without the banner) is placed after the React banner, and screenshots are compared with the deterministic M0 procedure at **threshold 0** (no masks).

**Final run** (`evidence/m3/shell-parity.json`, `shell-parity.txt`): all 21 pages × 375 / 768 / 1440 px.

| Captures | Pixel-identical | Height changes | Other |
|---|---|---|---|
| **63** | **62** | **0** | `services` 768: 37 pixels (0.0008%) inside the first service-category **photograph** in the page content; see §5.3 |

The header, top bar, banner, footer and back-to-top button are pixel-identical to the static site on all 63 captures.

### 5.3 Caveat: intermittent few-pixel image noise

Three captures showed a difference of a few pixels **in some runs and not in others**:

| Capture | Observed | Repeat runs |
|---|---|---|
| `industries` 1440 | 6 pixels, max 23/255, inside a photograph in the page content | 4 runs: identical 2×, 6 px 2× |
| `index` 768 | a few pixels (shown as 0.0000%) | 3 runs: identical 2×, a few px 1× |
| `services` 768 | 24 px (one run, y ≈ 2,000), 37 px (final run, y 682–818, inside the first category photograph) | 3 further runs: identical 3×; the location moves between runs |

All of them are inside **photographs that belong to the copied page content**, not to any component built in M3. The same capture gives different results from run to run, which rules out a layout difference. The cause is image rasterisation timing: the test inserts that content after page load. The threshold stays at 0 instead of being raised. These pages are compared again natively in M4–M6, when React renders the content itself.

### 5.4 Defects the comparison found and fixed

1. **Menu spacing** (C6): every page, about 3,600 pixels, fixed.
2. **Copyright text rendering** (C7): fixed.
3. **Test-script bugs (not app bugs), fixed:**
   - the banner was duplicated, because `:scope` doesn't match inside a template fragment
   - adjacent text nodes needed merging
   - srcset rewriting turned a descriptor-less candidate into `"… undefined"`, which invalidated the hero `<source>` and showed the wrong image at ≤ 991 px
   - the shell-preview pages are too short to scroll, so two e2e tests now add a spacer

## 6. Tests (actual results)

| Suite | Result |
|---|---|
| `npm run check` from a clean `.next` and `public/assets` | **PASS**: typecheck, lint (0 warnings), content, 232 assets synced and valid, **121/121** unit and component tests, build (`/`, `/_not-found`, 21 × `/shell-preview/*`, 0 warnings) |
| `npm run test:e2e` | **28/28** |
| Production build | **PASS**: `/shell-preview` generates 0 pages; robots `index, follow` |

**New tests:**
- **`tests/e2e/shell.spec.ts` (20 tests):**
  - 8 pages: no hydration warnings, console errors, failed, non-GET or third-party requests
  - active item and CTA `aria-current`
  - sticky threshold, and sticky on load when the page opens scrolled
  - back-to-top visibility, scroll and focus
  - desktop dropdown open on focus, Escape and restore
  - mobile menu toggle, body class, Escape and focus return; sub-menu disclosure; closes when focus leaves; closes at the desktop breakpoint
  - **client-side navigation closes the menu, and after it exactly one toggle per click and one close per Escape (no duplicate listeners)**
  - no-JS shell complete with the panel hidden
  - JS budget recorded
- **`tests/unit/pages.test.ts` (4):** staging 21 and production 19 pages; titles, descriptions and inner-page H1s **identical to the M0 inventory of the static site**; nav, page class, breadcrumb routes, banners.
- **`tests/component/shared-components.test.tsx` (4):** JSON-LD escaping (a `</script>` payload cannot break out); breadcrumb `aria-current`; Photograph srcset, lazy loading and inline focal point; FaqList no-JS state.

### 6.1 JavaScript budget (N28, recorded)

The shell page loads **7 JavaScript files, 459 KiB uncompressed** (`next start`, staging): React and Next runtime plus the islands. The static site ships one 18 KiB script (`sdmc.js`). This is the expected cost of the framework, and its effect on the measured performance targets (LCP and TBT against the M0 baseline) is evaluated in M8, as planned. Not a pass/fail criterion in M3.

## 7. Findings

| ID | Finding | Kind | Handling |
|---|---|---|---|
| R-24 | Decorative photos have `aria-hidden="true"` on `<picture>`; HTML allows no ARIA attributes on `<picture>` | pre-existing (static site) | kept for parity (targeted ESLint exception with the reason); candidate for the redesign phase |
| C2 | page class on `<main>` instead of `<body>` | deliberate deviation | visually identical; approval requested |
| J-1 | 459 KiB of framework JS vs 18 KiB | expected migration cost | measured in M8 |
| Newly introduced defects | none known | | |

## 8. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M2. `git status --porcelain sdmc consenbuyerfile` → empty. The original was built only in a scratch worktree, and front-matter is only read.

## 9. Files

- **Created:**
  - `src/components/layout/*` (SiteShell, Header, Footer, TopBar, Logo, PageBanner, SkipToContent, BackToTop)
  - `src/components/navigation/*` (SiteLink, Breadcrumb, StickyHeaderBar, DropdownItem, MobileNav)
  - `src/components/media/Photograph.tsx`, `src/components/sections/{CtaBand,FaqList}.tsx`, `src/components/seo/JsonLd.tsx`
  - `src/hooks/useScrollThreshold.ts`, `src/config/pages.ts`, `src/app/shell-preview/[...page]/page.tsx` (temporary)
  - tests: `tests/e2e/shell.spec.ts`, `tests/unit/pages.test.ts`, `tests/component/shared-components.test.tsx`, `tests/visual/shell_parity.py`
  - this report and `docs/nextjs/evidence/m3/`
- **Modified:** `src/app/page.tsx` (placeholder inside the shell), `src/config/index.ts`, `eslint.config.mjs`, `tests/component/setup.ts` (jsdom `matchMedia` stub), `README.md`.
- **Dependencies:** none added.

## 10. Remaining limitations

- No page content is migrated yet (M4–M6). The shell is verified through `/shell-preview` and copied original content.
- FAQ accordion behaviour, consultation form, filters and scroll reveal are M7.
- Page-level metadata (canonical, Open Graph, JSON-LD per page) is M8. The `JsonLd` component exists and is tested.

## 11. Approval required before M4

1. Accept M3.
2. Accept deviation **C2** (page class on `<main>`).
3. Note the measurement caveat §5.3 and the JS budget J-1 (evaluated in M8).
4. M4 scope as planned: the homepage's 13 sections as components in the original order, compared natively (no copied content) at 375 / 768 / 1440 px.

## 12. Next milestone

**M4: homepage migration.** No new dependencies.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M3_REPORT.md`). Not pushed.
