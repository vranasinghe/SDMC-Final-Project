# SDMC — Next.js application

Next.js migration of the static SDMC website. This is a **framework migration only**: the design, content, layouts and behaviour stay exactly as they are. Content, images and page templates come from [`../sdmc`](../sdmc), and the page inventories the tests use as baselines are in [`../docs/nextjs/evidence/m0`](../docs/nextjs/evidence/m0).

**Status:** milestone **M9 (full regression)**. Every page is migrated and pixel-identical to the static site (with and without JavaScript), all interactive behaviour of `sdmc.js` runs as React client islands, and the site ships as a **static export** (`npm run build:export` → `out/`, decision D-1) with SEO metadata, legacy redirects, security headers and a hash-based CSP. The consultation form transmits nothing. In this repository, `../sdmc` holds only what the app needs to build and test (content, assets, page templates and the reference build); the full original static site is not included.

## Requirements

- Node.js 24 (`.nvmrc`; tested with 24.16). The `.ts` scripts in `scripts/` run directly on Node, which needs native TypeScript support.
- Microsoft Edge, for the Playwright end-to-end tests (project `edge`). Optional: Playwright's Firefox and WebKit (`npx playwright install firefox webkit`) for the `firefox` / `webkit` projects.
- OpenSSL on `PATH` (Git for Windows ships one): the e2e suite serves the export over HTTPS with a throwaway local test certificate.
- For the comparison against the original site (`test:visual`, `test:regression` and the `tests/visual/*.py` commands): Python 3 with Playwright, Pillow and NumPy, plus the full original static site (including `sdmc/tests` and `sdmc/tools`), which this repository does not include.
- The sibling `../sdmc` folder. Content is read from `../sdmc/src/config` (see below).

## Getting started

```sh
cd sdmc-nextjs
npm ci
npm run dev          # http://localhost:3000
```

On Windows PowerShell, use `npm.cmd` if the execution policy blocks `npm`.

## Scripts

| Script | What it does |
|---|---|
| `build:export` | **the deployment build (decision D-1 = static export, M8).** Plain files in `out/` plus `out/_headers` (security headers, per-page hash-based CSP) and `out/_redirects` (legacy `.html` URLs, 308). Production (`SDMC_ENV=production`) also runs the static site's CSS optimisation (purge + one `site.min.css`, ported from `sdmc/tools/optimise-css.py`; needs Microsoft Edge) |
| `dev` / `build` / `start` | Next.js dev server; server-mode build (two passes so the CSP hashes match, see `scripts/build.ts`); production server. Kept for the e2e suite until M10 removes the unused hosting path. `dev`, `build` and `build:export` run `sync:assets` first |
| `sync:assets` | regenerates `public/assets` (git-ignored) from `../sdmc/src/assets`, the template allow-list and `brand.json` tokens |
| `typecheck` | `tsc --noEmit` (strict, `noUncheckedIndexedAccess`) |
| `lint` | ESLint, 0 warnings allowed. Includes module-boundary and `no-danger` rules |
| `test` | all Vitest projects (`unit` + `component`) |
| `test:unit`, `test:component` | one Vitest project |
| `test:e2e` | Playwright (Edge) against the static export in `out/`, served over HTTPS on port 3100 by the static-host emulator (`scripts/serve-export.ts`, which applies `_headers` / `_redirects`). Run `npm run build:export` first. `E2E_TARGET=server` tests `next start` on `npm run build` instead |
| `test:e2e:all` | the same in Edge, Firefox and WebKit |
| `test:seo` | the SEO and security specs only (metadata, JSON-LD, robots, sitemap, redirects, headers, CSP); environment-aware |
| `validate:content` | validates `../sdmc/src/config` for the current `SDMC_ENV` |
| `validate:assets` | content asset references exist; `public/assets` is a byte-identical mirror with nothing extra; tokens match `brand.json`; every CSS `url()` resolves |
| `check:build` | publishing safeguards on the real server build output: page counts, legal drafts 404 with no draft text in production, fixtures only in staging fixture builds, clean browser bundles, CSP covers every inline script, header table and redirect table as served |
| `check:export` | publishing safeguards on the static export in `out/`: exactly the published pages, no drafts or fixtures where they must not be, robots/sitemap as published, `_redirects` = legacy table, `_headers` CSP covers every inline script, the right stylesheets |
| `check` | typecheck → lint → content → sync → assets → tests → static export → export safeguards |
| `python -I tests/visual/css_parity.py <built sdmc dir> <out>` | pixel comparison of every original page against the Next.js head (needs `npm run build`) |
| `python -I tests/visual/page_parity.py <built sdmc dir> <out> --pages index.html` | native comparison of migrated pages: whole `<body>` structure + screenshots (needs `npm run build`) |
| `python -I tests/visual/run_original_suites.py <built sdmc dir> <out> --suites interaction,focus,motion` | runs the static site's own behaviour suites, unchanged, against both sites (Next.js through `legacy_proxy.py`, which maps `.html` URLs to routes) |
| `python -I tests/visual/run_seo_checks.py <built sdmc dir> <out>` | the static site's own `seo_checks.py` against the Next.js production server, with the two documented adaptations (M8) |
| `python -I tests/visual/perf_compare.py <sdmc dir> <out> --target name=url …` | Lighthouse (the original runner) on 6 pages × 2 presets × N rounds; medians |
| `test:visual` | compares every page of `out/` with the ORIGINAL site (built from committed `sdmc/` in a throwaway git worktree): no-JS structure + pixels and pixels with JavaScript, at `--widths` (default 375,1024,1440) |
| `test:regression` | runs the original site's own `sdmc/tests` suites on both sites (`-- --suites site,interaction,…`) |

> The `tests/visual/*.py` commands, `test:visual` and `test:regression` compare against the original static site, so they need its full source (`sdmc/tests`, `sdmc/tools`). That source is not in this repository, so these commands do not run here. Every other script works with the files included.

## Environment

| Variable | Values | Default | Effect |
|---|---|---|---|
| `SDMC_ENV` | `staging`, `production` | `staging` | staging is `noindex, nofollow`; production makes pages indexable |
| `SDMC_FIXTURES` | `0`, `1` | `0` | loads test fixture articles. **Refused when `SDMC_ENV=production`** |

There are no secrets and no `.env` file. `NODE_ENV` (Next's dev/prod mode) is independent of `SDMC_ENV`.

## Content: one source of truth

The app does **not** keep its own copy of the content. `src/config/load.ts` reads the 16 JSON files in `../sdmc/src/config` at build time, validates them with Zod (`src/config/schemas`) and the cross-file rules (`src/config/rules.ts`), and `src/config/repositories.ts` derives the typed content model. Edit content in `../sdmc/src/config` only; both sites pick it up.

Validation fails on invalid content, listing every problem at once. Unknown or misspelt keys are errors; nothing is silently dropped. Every rule of the static build's `validateConfig()` is reproduced with the same message, and `tests/integration/parity.test.ts` checks this against the original `build.mjs`.

## Structure

```text
src/
  app/            routes (thin)
  components/     shared UI: layout/ (SiteShell, Header, Footer, TopBar, PageBanner, …), navigation/ (MobileNav, DropdownItem, StickyHeaderBar, Breadcrumb, SiteLink), media/, sections/, seo/
  config/         schemas, loader, rules, repositories, page metadata (from sdmc/src/pages front-matter), tokens, asset list; the public API is src/config/index.ts
  hooks/          client hooks (useScrollThreshold, useHydrated)
  lib/            env validation, legacy .html → route mapping
public/assets/    GENERATED by sync:assets (git-ignored): css, fonts, images, vendor; served at /assets/…
scripts/          build (server), build-export (deployment), check-build, check-export, serve-export (local static-host emulator), regression, sync/validate
tests/            unit/, integration/ (parity with the original build), component/, e2e/, visual/
```

**Styles and assets:** the original stylesheets are linked with plain `<link>` tags in the root layout, in the original cascade order, at their original `/assets/…` URLs. They are not imported through the bundler, so no CSS is rewritten and every relative `url()` keeps working. Edit styles and images in `../sdmc/src/assets` only.

Feature modules live in `src/modules/*` (`home`, `services`, `about`, `industries`, `knowledge-centre`, `consultation`, `contact`, `legal`), each exposing an `index.ts`. ESLint already enforces the boundaries: `config/` and `lib/` must not import UI, and `components/` must not import `modules/` or `app/`.
