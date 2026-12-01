# SDMC Test Report

Results are recorded per milestone. Only tests that were actually executed are listed.

## Phase 1: foundation and design system (2026-11-28)

**Environment:** Windows 11, Node.js v24.16.0, Python 3.14.3 + Playwright (Python), **Microsoft Edge 158 (Chromium)**. Pages were served by `build/serve.mjs` on `http://localhost:8080`. Page under test: the temporary design-system specimen (`index.html`).

### Build and safety checks

| Test | Result |
|---|---|
| Staging build | ✅ passes. 2 expected warnings: 6 planned pages not built yet; 45 CSS `url()` references to template decorations not yet migrated (list in `sdmc/build/missing-css-assets.txt`) |
| Production build | ❌ **fails as intended**. Production mode treats the two warnings above as errors until Phases 2–5 are complete |
| Negative tests (each must fail the build) | ✅ 10/10 failed correctly: Formspree form; two `<h1>`; undefined template variable; visible "Consen" text; broken link; `<img>` without alt; unknown front-matter key; 10 instead of 11 services; external form endpoint in `forms.json`; production build with unbuilt pages |
| Template engine unit checks | ✅ escaping, raw output, partials, `each` metadata, `if/else`, `unless`, strict undefined-variable errors, unclosed/unexpected block errors, front-matter parsing |
| CSS refactor | ✅ 0 orange values remain in `consen-base.css` / `consen-responsive.css` (237 colour replacements — 194 orange-family, 43 near-black navy — all listed in `docs/CSS_REFACTOR_MAP.md`). Original template files unchanged (`git diff` empty) |
| Preview server hardening | ✅ `../` path traversal → 404; encoded traversal → 403; POST → 405; unknown page → 404 |
| `dist/` contents | ✅ only whitelisted files (22 files, 1.3 MB); no demo pages, docs, `ajax-mail.js`, VenoBox or jQuery |
| Staging metadata | ✅ `noindex,nofollow` meta; `robots.txt` `Disallow: /`; canonical `https://sdmc.lk/` |

### Visual and runtime checks (`tests/visual_capture.py`)

| Width | Console errors | Failed requests (incl. 4xx) | Non-allow-listed hosts | Non-GET requests | Horizontal overflow | Broken images |
|---|---|---|---|---|---|---|
| 1440 | 0 | 0 | 0 | 0 | 0px | 0 |
| 1024 | 0 | 0 | 0 | 0 | 0px | 0 |
| 768 | 0 | 0 | 0 | 0 | 0px | 0 |
| 375 | 0 | 0 | 0 | 0 | 0px | 0 |
| 320 | 0 | 0 | 0 | 0 | 0px | 0 |

Screenshots: `docs/phase-screenshots/phase-1/`. One defect was found and fixed during this run: a 404 for `footer-bg.jpg`, which was missing from the asset manifest.

### Interaction and accessibility checks (`tests/interaction_checks.py`): 56/56 pass

- **Skip link:** it is the first Tab stop, it becomes visible, and it moves focus to `<main>`.
- **Focus ring:** keyboard focus ring is visible (3px solid). **Defect found and fixed:** the template's `a:focus { outline: none }` hid focus on every link.
- **Desktop Services dropdown:** opens on keyboard focus, Tab moves into its items, Escape closes it and returns focus to the parent link, and it lists the 6 categories.
- **Header and back-to-top:** the header becomes sticky after scrolling, and the back-to-top button appears and works.
- **Active page:** exactly one nav item has `aria-current="page"`.
- **Mobile (375px):**
  - The desktop nav is hidden and the mobile header shows.
  - The toggle is 48×48px.
  - The menu panel opens, and the submenu expands with 6 categories.
  - Escape closes the panel and focus returns to the toggle.
  - All menu targets are at least 44px tall, and there is no overflow.
- **Reduced motion:** smooth scrolling is disabled and WOW.js is not initialised.
- **Measured contrast (WCAG 2.x), 31 text elements, all pass.** The lowest results are secondary text on white at 4.76:1, section paragraphs at 4.76:1 and grey-surface text at 5.14:1. Gold on navy measures 6.65:1. The footer elements sit over a background image; they were measured against the navy wash and checked visually.

### Not tested yet (later phases)

- Firefox and WebKit (Playwright browser download needs approval).
- Real iOS/Android devices.
- Screen readers.
- Lighthouse.
- axe-core.
- Widths 390, 414, 1280 and 1920 (planned for the responsive milestone).
