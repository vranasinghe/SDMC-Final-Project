# M7 Report — JavaScript and Interactivity

**Milestone:** M7 — the interactive behaviour of `sdmc.js` as React client islands. **Date:** 2026-12-02.
**Result:** **PASS** (§4, §5). **Not yet approved.** Work stops at the M7 → M8 gate.
**Approval relied on:** M6 accepted (owner, 2026-12-02).

## 1. Objective

Replace `sdmc/src/assets/js/sdmc.js` with React-compatible functionality:
- the mobile navigation, dropdowns, sticky header and back-to-top (done in M3)
- the FAQ accordion, the services category filter (with hash pre-selection), the Knowledge Centre search and filter, the consultation form validation, and the scroll reveal (all in M7)

Preserve every behaviour, reduced-motion support, keyboard operation and focus management. **Prove that the consultation form transmits no visitor data.**

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `738c8fe` ("feat(pages): migrate remaining website pages") |
| Original site source | `sdmc/` unchanged since `15e723c` |

## 3. Original → Next.js functionality mapping

| `sdmc.js` | Next.js | Kind | Preserved exactly |
|---|---|---|---|
| `stickyHeader()` | `navigation/StickyHeaderBar` (M3) | island | `.sticky` at `scrollY >= 100`, rAF-throttled, checked on load |
| `mobileNav()` | `navigation/MobileNav` (M3) | island | disclosure, body class, Escape and focus return, focus-out close, close at 992 px, sub-menus |
| `desktopDropdowns()` | `navigation/DropdownItem` (M3) | island | Escape hides until focus or pointer leaves |
| `backToTop()` | `layout/BackToTop` (M3) | island | `.is-visible` > 300 px, scroll to top, focus `#main` |
| `accordions()` | `sections/FaqList` | island | no-JS: every answer visible, first expanded, `data-collapsed` on the others. After hydration: closed panels `hidden`, one open at a time, clicking the open one closes it; `data-collapsed` never changes |
| `categoryFilters()` | `services/CategoryFilter` (`CategoryFilterProvider`, `CategoryFilterButtons`, `CategoryFilterStatus`, `FilterableCategory`) | context + small islands around **server-rendered** sections | group `hidden` until hydration; `aria-pressed`; sections `hidden`; "Showing N service(s)." on user action; `#hash` pre-selects on load **without** announcing and on `hashchange` **with** announcing |
| `knowledgeCentre()` | `knowledge-centre/KnowledgeFilter` (provider, `KnowledgeTools`, `KnowledgeItem`, `KnowledgeEmpty`) | context + small islands around server-rendered cards | tools `hidden` until hydration; 150 ms debounced search over `data-text`; category buttons; "No matching articles"; "N article(s) shown." on every update |
| `consultationForms()` | `consultation/ConsultationForm` + `consultation/validation.ts` | island + pure module | see §3.1 |
| `reveal()` | `layout/RevealController` (one per page, in `SiteShell`) | effect-only island | no-op under reduced motion or without IntersectionObserver; defers only below-the-fold `.wow` blocks (opacity-only `sdmc-reveal-pending`); `.animated` + `data-wow-delay`; instant reveal on keyboard focus |

**Why some islands are thin wrappers or a single effect, not a copy of `sdmc.js`:**
- **Filters:** state lives in React context, and only the elements that change (buttons, status, each section's `hidden`) are client components. The tiles, photos and links inside stay Server Components.
- **Scroll reveal:** observing ~25 server-rendered blocks with one effect, which disconnects its observer on unmount, avoids turning every homepage section into a Client Component.
- **Cleanup on navigation:** every listener, observer and timer is removed on unmount. `SiteShell` remounts per page, so nothing is duplicated across client-side navigations (tested).
- **`useHydrated()` (`useSyncExternalStore`):** islands render the static site's no-JS markup on the server and during hydration, so there is no hydration mismatch, then switch state at the point where `sdmc.js` ran on `DOMContentLoaded`.

### 3.1 Consultation form: privacy

- **No submission path exists.**
  - no `action` and no Server Action
  - no `fetch`/XHR, no storage, no analytics
  - `sendToEndpoint()` is **not ported**
- **Content validation (new rule) rejects any configured endpoint**, even an `/api/…` path the static build allowed, so a future configuration cannot be silently ignored or half-implemented: "forms.json: an endpoint is configured, but the Next.js app has no submission path…".
- **Submit button:** `disabled` in the server HTML (no-JS visitors cannot post) and enabled after hydration.
- **A valid submission** only sets the status "Your request has not been sent. Online consultation requests are not connected yet…", highlights the preview notice (`is-highlighted`) and focuses it. Never success wording.
- **Validation:** `EMAIL_RE`, `PHONE_RE`, the 9-digit minimum, name ≥ 2, the date not before today (local), the privacy checkbox, and every message — **copied verbatim** into `validation.ts` (unit-tested).
- **Error states:**
  - the error summary (`role="alert"`, focused) has links that move focus to the field
  - `aria-invalid` appears only after the first submit, then on every field
  - while typing after a failed submit, errors are only cleared
- **Payload:** the browser receives only service slugs and titles (`toServiceGroups`) plus the contact details already on the page.

## 4. Behaviour evidence (`evidence/m7/`)

### 4.1 The static site's own suites, unchanged, against both implementations

`tests/visual/run_original_suites.py` runs `sdmc/tests/{interaction,focus,motion,fixture}_checks.py` **without modification** against:
- the original site (`serve.mjs`)
- the Next.js production server, behind `tests/visual/legacy_proxy.py`, which applies the documented route mapping (`/about.html` → `/about`) because the suites request `.html` URLs

| Suite (unchanged original) | Original site | **Next.js** | Next.js after the M7-D1 fix |
|---|---|---|---|
| `interaction_checks.py` | 106/106 | **106/106** | **106/106** |
| `focus_checks.py` | 51/51 | **51/51** | **51/51** |
| `motion_checks.py` | 5/5 | **5/5** | **5/5** |
| `fixture_checks.py` (fixture builds) | 16/16 | **16/16** | — (fix does not touch it) |

These are the historical counts from `docs/TEST_REPORT.md` and M0, reproduced on both implementations in the same session. **No check was skipped, edited or adapted.** Logs: `evidence/m7/original-suites/`.

These suites cover, among other things:
- skip link and focus
- keyboard dropdown and Escape
- sticky header and back-to-top
- `aria-current`
- the FAQ via Enter and Space
- the form: 5 required errors, focused summary, `aria-invalid`, invalid email and phone, the valid "not sent" flow, **no non-GET request, nothing in local or session storage**, no success wording
- the mobile menu: 44 px targets, Escape and focus return, no overflow
- the no-JS state (submit disabled, every answer readable, no `action`)
- reduced motion
- focus visibility on 5 pages
- motion on every page
- Knowledge Centre search, filter and the fixture articles

### 4.2 Defect found and fixed: `/services#category` deep link

Measured on both sites (scroll position after loading `/services#erp`):

| | Original | Next.js before fix | Next.js after fix |
|---|---|---|---|
| 1440 px | scrollY 697, section in view | **1516, section 579 px above the viewport** | **699, in view** |
| 375 px | 859, in view | **3150, 2091 px above** | **863, in view** |

**Cause:** `sdmc.js` filtered on `DOMContentLoaded`, before the browser's fragment scroll; React hydrates after it, so hiding the sections above shifted the target out of view.

**Fix:** after a load-time hash pre-selection commits, the target is scrolled into view with the same algorithm as fragment navigation (instant, honouring the sticky-header `scroll-padding`). Covered by `tests/e2e/services.spec.ts` ("category deep link…"), which failed before the fix.

**Pre-existing (R-25):** on a same-page `hashchange` (e.g. a footer category link used on `/services`), the original also filters after the browser has scrolled. Depending on timing (browser scroll anchoring), the target ends up in view or above the viewport. Measured on the original: 375 px in view in one run and 1,757 px above in the next; 1440 px above. The Next.js code path is identical (no extra scroll), so this is preserved as it is and recorded for the redesign phase.

### 4.3 No-JS state unchanged

Converting components to islands must not change what visitors without JavaScript receive. `page_parity.py` (JavaScript blocked on both sides) on **all 21 pages × 375 / 768 / 1440**:

| Captures | Structure (whole `<body>`) | Pixel-identical | Height changes |
|---|---|---|---|
| 63 | **21/21 identical** | **63/63 (0 px)** | **0** |

Evidence: `evidence/m7/page-parity-nojs.{json,txt}`.

## 5. Tests (actual results)

| Suite | Result |
|---|---|
| `npm run check` from a clean `.next` and `public/assets` | **PASS**: typecheck, lint (0 warnings), content, assets (232 files byte-identical), **168/168** unit and component tests, build (0 warnings), build safeguards (21 pages) |
| `npm run test:e2e` | **63/63** |

**New tests:**
- **`tests/e2e/interactions.spec.ts` (15):**
  - services filter: click with live count; hash on load without announcing; same-page `hashchange` with announcing; cross-page category link
  - FAQ accordion on `/`, `/consultation` and `/services/auditing` via keyboard
  - **form privacy on `/`, `/consultation` and `/contact`:** invalid then valid synthetic submissions; summary focus; summary links move focus; `aria-invalid` counts; "not sent" status; preview focused and highlighted; no success wording; **0 non-GET requests, 0 storage writes, no query string**
  - past-date rejection and the clear-only-while-typing rule
  - scroll reveal: below-the-fold blocks pending and revealed; focus reveals; reduced motion defers nothing
  - **islands work exactly once after client-side navigation** (no duplicate listeners)
- **`tests/unit/form-validation.test.ts` (21):** field order and ids; label text; every message and edge case; date minimum; the original regular expressions; **a configured endpoint is rejected**.
- **Component:** FAQ after hydration (one open at a time, close on second click, `data-collapsed` unchanged).

**Test adaptations (no assertion removed):**
- **Component tests that assert what visitors without JavaScript receive** (FAQ no-JS state, hidden filter, disabled submit on home and contact, hidden Knowledge Centre tools) now render with `renderToString` (`tests/component/server.tsx`). RTL's `render()` mounts on the client, where islands are already in their enhanced state. Enhanced-state tests were added alongside.
- **`tests/e2e/home.spec.ts`:** the M4 test "form submits nothing (button disabled until M7)" now expects the button **enabled** after hydration, and Enter to show the error summary. The privacy assertions (no non-GET request, URL unchanged) are unchanged.

**Test bug fixed:** a class-based locator in the reveal test moved on to the next pending block once the first was revealed. The element is now pinned.

## 6. Findings

| ID | Finding | Kind | Handling |
|---|---|---|---|
| M7-D1 | `/services#category` deep link landed below the section | **migration defect, fixed** (§4.2) | regression test |
| R-25 | Same-page `hashchange` on `/services` may leave the section out of view (timing-dependent) | pre-existing (static site) | preserved; redesign phase |
| E1 | Links with a `#fragment` are native `<a>` instead of `next/link` | deliberate | Next.js client navigation changes the hash without a `hashchange` event, which the filter (like `sdmc.js`) relies on. Markup unchanged; these links reload as on the static site |
| E2 | Re-validation for `<input type="date">` runs on React `onChange` (fires per value change) instead of the native `change` event | negligible | same messages; only the timing for date pickers can differ |

## 7. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M6. `git status --porcelain sdmc consenbuyerfile` → empty. The original suites ran from a scratch worktree, and `fixture_checks.py`'s own dist rebuilds happened there too.

## 8. Files

- **Created:**
  - `src/hooks/useHydrated.ts`
  - `src/modules/services/CategoryFilter.tsx`, `src/modules/knowledge-centre/KnowledgeFilter.tsx`
  - `src/modules/consultation/{validation.ts,groups.ts}`, `src/components/layout/RevealController.tsx`
  - `tests/e2e/interactions.spec.ts`, `tests/unit/form-validation.test.ts`, `tests/component/server.tsx`
  - `tests/visual/{legacy_proxy.py,run_original_suites.py}`
  - this report and `docs/nextjs/evidence/m7/`
- **Modified:**
  - `src/components/sections/FaqList.tsx` (island), `src/modules/consultation/ConsultationForm.tsx` (island)
  - `src/modules/consultation/index.ts` → `index.tsx` (`ConsultationFormFor`)
  - `src/modules/services/ServicesCatalogue.tsx`, `src/modules/knowledge-centre/KnowledgeCentre.tsx`
  - `src/components/navigation/SiteLink.tsx` (E1), `src/components/layout/SiteShell.tsx` (reveal)
  - `src/config/rules.ts` (endpoint rule)
  - `src/modules/home/HomePage.tsx`, `src/app/{contact,consultation}/page.tsx`
  - tests (adaptations above), `README.md`
- **Dependencies:** none added.

## 9. Remaining limitations

- SEO metadata, sitemap and robots, legacy `.html` redirects, security headers and CSP, and the performance comparison are M8. The JS budget grows slightly with the new islands; it is measured against the static baseline in M8.
- Cross-browser runs (Firefox, WebKit) need a browser download (decision D-7, M9).

## 10. Approval required before M8

1. Accept M7, including the fix M7-D1 and the deliberate difference E1.
2. Note R-25 (pre-existing).
3. **Decision D-1 is needed during M8:** server-capable Next.js hosting vs static export (`MIGRATION_PLAN.md §5`). It determines where redirects and security headers are configured. M8 prepares both, measures, and asks for the decision.

## 11. Next milestone

**M8: SEO, redirects, security headers and performance.** No new dependencies expected.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M7_REPORT.md`). Not pushed.
