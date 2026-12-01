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

## Phase 2: logo, images and typography (2026-11-28)

**Environment:** same as Phase 1 (Edge 158, Node 24, Python 3.14 + Playwright, Pillow 12.3, numpy 2.4).

| Test | Result |
|---|---|
| Staging build | ✅ passes with 1 expected warning (6 pages planned for later phases). **CSS image warnings went from 45 to 0.** Every `url()` in the stylesheets now resolves |
| Production build | ❌ fails as intended, now **only** on the 6 unbuilt pages |
| Orange scan of every raster in `dist/` (`tests/asset_checks.py`) | ✅ 73 images; highest orange share **0.00%** (limit 0.5%) |
| SVG checks | ✅ all SVGs parse as XML; none contain template orange. **Defect found and fixed:** 3 industry SVGs had an unescaped `&` in `<title>`, so the browser refused to render them. Visual capture caught it as broken images, and the generator now escapes XML |
| Fonts | ✅ exactly 7 faces load: Fira Sans 400/500/600/700, Rubik 400/500/600 (plus Bootstrap Icons). Computed fonts: h1 is Fira Sans, body text is Rubik |
| Image weight | ⚠ 3 inherited template files are over 150 KB (`footer-bg.jpg` 304 KB, `testi-bg.jpg` 201 KB, `about-bg2.jpg` 187 KB). These are scheduled for WebP/compression in Phase 11. Recoloured PNGs are palette-quantised where that is ≥10% smaller (1,372 KB → 607 KB total) |
| Visual capture at 1440 / 1024 / 768 / 375 / 320 | ✅ 0 console errors, 0 failed requests, 0 non-allow-listed hosts, 0 overflow, 0 broken images |
| Interaction checks | ✅ 56/56 (no regressions) |
| Manual visual review | ✅ before/after sheet for all 48 recoloured images shows identical shapes. **Two template issues found and fixed:** demo wording baked into `about-shpe.png` (redrawn as SVG), and blurred demo photo fragments inside the chevron decorations `all-shape4/6` (flattened to navy) |

Screenshots: `docs/phase-screenshots/phase-2/`.

**Not tested yet:** Firefox, WebKit, real devices, screen readers, Lighthouse.
