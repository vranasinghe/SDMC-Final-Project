# M2 Report — CSS, Typography and Assets

**Milestone:** M2 — styles, fonts, icons, images and design tokens. **Date:** 2026-12-02.
**Result:** **PASS**: all M2 acceptance criteria were met and measured (§6). **Not yet approved.** Work stops at the M2 → M3 gate.
**Approval relied on:** M1 accepted (owner, 2026-12-02).

## 1. Objective

Make the Next.js app load the static site's stylesheets, fonts, icons, images and design tokens **with no visual change**: same colours, typography, cascade order and images. Prove it with representative visual comparisons. No page markup is migrated in M2 (that is M3–M6).

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `7c9ee9f` ("feat(nextjs): establish application foundation") |
| Original site source | `sdmc/` unchanged since `15e723c` |

## 3. Approach and decisions

| ID | Decision | Reason |
|---|---|---|
| B1 | **Serve the original stylesheets unchanged at their original URLs** (`/assets/css/…`, `/assets/vendor/bootstrap/…`) and link them with plain `<link>` tags in the root layout, in the original order. They are **not** imported through the bundler | The brief asks to avoid unnecessary CSS rewrites and keep the cascade order. Bundler imports would rewrite every relative `url()` (75 references) to hashed paths and break the existing font preloads (the preloaded URL would no longer match the font file, causing double downloads). Serving the same files at the same paths keeps the cascade, preloads and `url()`s identical by construction. Performance optimisation (purging, bundling) is re-evaluated in M8 with measurements |
| B2 | **`public/assets` is generated, not committed.** `scripts/sync-assets.ts` copies `sdmc/src/assets/{css,fonts,images}` plus the allow-listed template file (`bootstrap.min.css`, per `sdmc/build/asset-manifest.json`) and writes the tokens from `brand.json`. It runs automatically before `dev` and `build` | One authoritative source for assets, as for content (no divergence, no second 8.5 MB copy in Git). Files are copied byte for byte; the already-optimised WebP images are **not** re-processed |
| B3 | `sdmc-letterhead.css` and `sdmc.js` are **not served** | The letterhead sheet is linked by no page and uses undefined variables (M0 R-14); not serving it rules out accidental activation. `sdmc.js` is replaced by React in M7 |
| B4 | The token CSS is generated straight into `public/assets/css/sdmc-tokens.css`. M1's committed copy (`src/styles/generated/`) and its `generate:tokens` / `check:tokens` scripts are **removed** | The file is served, not imported, so a second copy would only be a divergence risk. The byte-identity check moved into `validate:assets`, and the M1 parity test still compares the generator with the original `tokensCss()` |
| B5 | Icons (`sdmc-icon.svg`, `favicon.png`, `apple-touch-icon.png`) are linked through the Metadata API with the same order and attributes as `head.html` | Closes M1 gap **K-1** (favicon 404) |
| B6 | **Deviation from the M0 plan: focal-point inline styles are NOT converted to classes in M2.** The 55 `style="object-position: …"` attributes stay inline (ported as-is by the M3 Photograph component) | Measured risk of a visual change: the CSS already has more specific rules such as `.sdmc-hero-photo img { object-position: 50% 50% }` (mobile), `.sdmc-banner-photo img { … 75% 50% }` and `.sdmc-expertise-photo .sdmc-photo img { … 50% 30% }`. Today the inline style always wins. A utility class (specificity 0,1,0) would lose to these rules (0,1,1+), so the **mobile hero crop would change**. CSP compatibility (R-03) moves to M8: there are only **3 distinct focal values** (`50% 50%`, `50% 30%`, `75% 50%`), so a policy using `'unsafe-hashes'` with three SHA-256 hashes for style attributes can allow exactly those, without touching markup or weakening `style-src` |

### 3.1 Verified facts

- **Colours:** all 11 brief colours plus `blue-hover` and `text-muted-on-grey` match `brand.json`, unchanged; the served token file is byte-identical to the static build's.
- **Fonts:** Fira Sans 400/500/600/700, Rubik (variable) and the bootstrap-icons subset are self-hosted, `font-display: swap`; the same two files are preloaded; 0 external font requests.
- **Icons:** the bootstrap-icons subset (76 glyphs) is served unchanged, so the icon library is unchanged.
- **React's resource hints:** React 19 adds `<link rel="preload" as="style">` hints for the stylesheets, plus an early copy of the font preloads, near the top of `<head>`. These only make downloads start sooner; they do not change which styles apply. The visual comparison (§5) proves the result is pixel-identical. Recorded for the M8 performance review.

## 4. Implementation summary

| File | Purpose |
|---|---|
| `src/config/assets.ts` | single definition of the served asset set: synced dirs, excluded files, stylesheet order, font preloads, template allow-list reader |
| `scripts/sync-assets.ts` | regenerates `public/assets` (232 files, 8.5 MB) |
| `scripts/validate-assets.ts` | extended: (1) content references exist and photograph sizes are unchanged; (2) `public/assets` is a byte-identical mirror with nothing extra; (3) tokens match `brand.json`; (4) every CSS `url()` resolves and none are third-party |
| `src/app/layout.tsx` | icons, theme colour, font preloads, `fonts.css`, then the 10 stylesheets in the original order |
| `tests/unit/assets.test.ts` | stylesheet list and font preloads are checked **against `sdmc/src/partials/head.html` itself**, so the two cannot drift; excluded files are never served |
| `tests/e2e/assets.spec.ts` | in a real browser: stylesheet order via `document.styleSheets`, all assets 200, fonts load (Fira Sans headings, Rubik body, icons), no external requests, token values, letterhead and `sdmc.js` return 404 |
| `tests/e2e/smoke.spec.ts` | K-1 exception removed; the console must now be completely clean |
| `tests/visual/css_parity.py` | the visual comparison (§5) |
| `package.json` | `sync:assets`, `predev`, `prebuild`; `check` now runs the sync and the asset mirror check |
| `.gitignore` | `public/assets/` |

**Dependencies:** none added or changed. `npm audit` still reports 0 vulnerabilities (no lockfile change).

## 5. Visual comparison (evidence: `evidence/m2/`)

**Method** (`tests/visual/css_parity.py`):
- **A:** the original page from `sdmc/build/serve.mjs` (fresh staging build in a scratch worktree).
- **B:** the Next.js production server (`next start`) at `/`, with the **original page's `<body>` markup** placed into it.
- Both screenshots therefore contain identical body markup; the only difference is the M2 code under test, i.e. how the `<head>` loads CSS, fonts and images.
- JavaScript is blocked on both sides (`sdmc.js` and Next's chunks), so interactivity (M7) cannot affect the result.
- Captures use the deterministic M0 procedure (M0 F-02/F-03 fixes): Microsoft Edge, device scale 1, reduced motion, animations off, every lazy image scrolled in and decoded, clipped to the viewport width.
- **Threshold: 0%.** Any pixel differing by more than 16/255 on a channel, any page-height change, or any difference in `document.styleSheets` order is a failure. No masks.

**Result:**

| Pages | Widths | Captures | Differing pixels | Height changes | Stylesheet order |
|---|---|---|---|---|---|
| all 21 staging pages | 375, 768, 1440 | **63** | **0.0000% on every capture** | **0** | identical on all 63 |

**Sensitivity check (the comparison can fail):** swapping two stylesheets (`sdmc-theme.css` ↔ `consen-responsive.css`) and rebuilding made **21/21 captures fail** at 1440. The order check failed on all of them, with pixel differences up to **11.32%** (consultation) and height changes (4312 → 4420 px). The original order was then restored and verified. Log: `evidence/m2/css-parity-mutation-check.txt`.

Files: `css-parity.json` (per-capture results), `css-parity.txt`, `css-parity-mutation-check.txt`. Passing screenshots are not kept: identical images add no information, and they are reproducible with the script.

## 6. Acceptance criteria

| Criterion | Evidence | Result |
|---|---|---|
| Active colours unchanged | token file byte-identical (`validate:assets`, M1 parity test); browser reads the 11 brief values (`assets.spec.ts`) | **PASS** |
| Typography unchanged | the same font files and `fonts.css`, byte-identical; Fira Sans and Rubik computed in the browser; 63/63 pixel-identical | **PASS** |
| CSS order correct | checked against `head.html` (unit), `document.styleSheets` (e2e), all 63 captures | **PASS** |
| Existing images preserved | 232 served files byte-identical to source; photograph byte sizes unchanged; no re-optimisation | **PASS** |
| Fonts load | e2e: Fira Sans, Rubik and bootstrap-icons loaded, 0 external requests | **PASS** |
| Icons render | bootstrap-icons subset served unchanged and loaded; captures identical (icons appear on every page) | **PASS** |
| All asset references resolve | 166 content references; 75 CSS `url()`s; 0 failed responses in e2e | **PASS** |
| Representative visual comparisons pass | 63/63 at 0.0000%, threshold 0, sensitivity proven | **PASS** |
| Original site unchanged | §8 | **PASS** |

**Commands and results:**

| Command | Result |
|---|---|
| `npm run check` (from a clean `.next` and `public/assets`) | PASS: typecheck, lint (0 warnings), content valid, 232 files synced, assets valid, **113/113** tests, build (`/`, `/_not-found` static, 0 warnings) |
| `npm run test:e2e` | **8/8** |
| `python -I tests/visual/css_parity.py … --widths 375,768,1440` | **63/63 identical** (303 s) |

## 7. Defects

| Kind | Item |
|---|---|
| Existing (original site) | unchanged from M0 §8 |
| Resolved | **K-1** favicon 404 (closed by B5) |
| Found and avoided | the planned focal-point class conversion would have changed the mobile hero crop (B6); not done |
| Newly introduced | none known |

## 8. Original source preservation

- `git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0 and M1. `git status --porcelain sdmc consenbuyerfile` → empty.
- The original was built only in a scratch worktree. The sync script only **reads** `sdmc/src/assets` and `sdmc/build/asset-manifest.json`.

## 9. Remaining limitations

- The 11 stylesheets are served as separate, unminified files (about 320 KB), exactly as on the staging static site. The static site's optional production step (`tools/optimise-css.py`: purge plus one bundle) is **not** reproduced yet. It is re-evaluated in M8 against the performance baseline.
- Cache headers for `/assets/*` (unhashed URLs) are a hosting decision (M8/M10).
- The comparison runs with JavaScript blocked; JS-driven states are covered by the M7 interaction suites.
- No page markup, components or routes yet (M3–M6). `test:visual` (Next-rendered pages vs original) arrives in M4.

## 10. Files

- **Created:** `src/config/assets.ts`, `scripts/sync-assets.ts`, `tests/unit/assets.test.ts`, `tests/e2e/assets.spec.ts`, `tests/visual/css_parity.py`, `docs/nextjs/M2_REPORT.md`, `docs/nextjs/evidence/m2/` (3 files).
- **Modified:** `src/app/layout.tsx`, `scripts/validate-assets.ts`, `tests/e2e/smoke.spec.ts`, `package.json`, `.gitignore`, `README.md`.
- **Removed:** `scripts/generate-tokens.ts`, `src/styles/generated/sdmc-tokens.css` (B4).

## 11. Approval required before M3

1. Accept M2.
2. Accept deviation **B6**: focal-point styles stay inline, and CSP handles them in M8 with three hashes.
3. M3 scope as planned: the shared layout and components (TopBar, Header with desktop and mobile navigation, Footer, skip link, Breadcrumb, PageBanner, Photograph, CTA band, FAQ list, JsonLd, BackToTop), reusing the original markup and classes. Measured by structural DOM comparison against the static site, plus 0 hydration warnings.

## 12. Next milestone

**M3: shared components.** No new dependencies.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M2_REPORT.md`). Not pushed.
