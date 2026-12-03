# SDMC Website — Next.js Application

The website of **S&D Management Consultants** (tax, accounting and business advisory, Colombo, Sri Lanka), rebuilt on **Next.js** from the original static site in [`../sdmc`](../sdmc).

This is a **framework migration**. The design, content, layout and behaviour are unchanged: every page matches the original structurally and pixel for pixel, with and without JavaScript. The original test suites pass against both sites.

| | |
|---|---|
| **Framework** | Next.js 16 (App Router) · React 19 · TypeScript 6 (strict) |
| **Content** | JSON in `../sdmc/src/config`, validated with Zod at build time |
| **Output** | Static export (`out/`) for Cloudflare Pages |
| **Testing** | Vitest · Playwright (Edge, WebKit, Firefox) · parity tooling against the original site |
| **Runtime** | Node.js 24 (build only; the deployed site is static files) |

> **Status:** deployment-ready, **not yet deployed**. Staging deployment waits for confirmation of the template licence; see [`../docs/nextjs/HANDOVER.md`](../docs/nextjs/HANDOVER.md). The static site in `../sdmc` remains the live website and the rollback.

---

## Contents

- [Features](#features)
- [Quick start](#quick-start)
- [Requirements](#requirements)
- [Scripts](#scripts)
- [Configuration](#configuration)
- [Architecture](#architecture)
- [Security](#security)
- [Quality assurance](#quality-assurance)
- [Deployment](#deployment)
- [Documentation](#documentation)
- [License](#license)

## Features

- **21 pages:** home, about, services (6 categories, 11 service pages), industries, Knowledge Centre, consultation, contact, legal drafts (staging only) and a custom 404.
- **Interactive behaviour as small React client islands:**
  - mobile navigation and dropdowns
  - sticky header and back-to-top
  - FAQ accordion
  - services and Knowledge Centre filters
  - consultation form validation
  - scroll reveal

  Without JavaScript, every page still works.
- **SEO:** per-page title and description, canonical, Open Graph, Twitter cards, JSON-LD (`ProfessionalService`, `BreadcrumbList`, `Service`), `robots.txt` and `sitemap.xml`. Legacy `.html` addresses are redirected permanently (308) to the new extensionless routes.
- **Privacy by design:** no analytics, no third-party requests, no cookies. The consultation form **transmits nothing**: no submission endpoint is configured, and content validation rejects one until a backend is approved.
- **Accessibility parity with the original:** keyboard operation, visible focus, skip link, reduced-motion support, and live regions for filter results.

## Quick start

```sh
cd sdmc-nextjs
npm ci
npm run dev                 # development server: http://localhost:3000
```

Build and preview the deployable site:

```sh
npm run build               # static export in out/ (staging by default)
npm run check:build         # publishing safeguards on out/
npm run preview             # https://127.0.0.1:8097 (local test certificate)
```

On Windows PowerShell, use `npm.cmd` if the execution policy blocks `npm`.

## Requirements

| Requirement | Purpose |
|---|---|
| **Node.js 24** (see `.nvmrc`) | build and scripts. The `.ts` scripts run natively on Node |
| The sibling **`../sdmc`** folder | content, page metadata, images and stylesheets are read from it |
| **Microsoft Edge** | end-to-end tests (`edge` project) and the production CSS step; Playwright's Chromium works too |
| **OpenSSL** on `PATH` | the e2e suite serves the build over HTTPS with a throwaway local certificate (Git for Windows includes OpenSSL) |
| *Optional:* Playwright Firefox / WebKit | cross-browser runs: `npx playwright install firefox webkit` |
| *Optional:* Python 3 with Playwright, Pillow and NumPy | comparison against the original site (`test:visual`, `test:regression`) |

## Scripts

### Develop and build

| Script | Description |
|---|---|
| `dev` | Next.js development server (security headers are not applied in development) |
| `build` | **deployment build:** static export to `out/`, including the host files `_headers` and `_redirects`. Production builds also purge and bundle the CSS into one stylesheet |
| `preview` | serves `out/` locally over HTTPS, applying `_headers` and `_redirects` as Cloudflare Pages does |
| `check` | the full quality gate: typecheck → lint → content → assets → unit tests → build → build safeguards |

### Quality

| Script | Description |
|---|---|
| `typecheck` / `lint` | strict TypeScript; ESLint with zero warnings, including module-boundary rules |
| `test` (`test:unit`, `test:component`) | Vitest: content rules, SEO, security headers, CSS optimiser, components |
| `test:e2e` / `test:e2e:all` | Playwright against the built site: Edge, or Edge + Firefox + WebKit |
| `test:seo` | SEO and security specs only |
| `validate:content` / `validate:assets` | content rules (same messages as the original build); asset mirror and references |
| `check:build` | publishing safeguards on `out/`: exactly the published pages, no drafts in production, robots/sitemap, redirects, headers within Cloudflare's limits, a CSP covering every inline script |
| `test:visual` | compares every page with the original site: structure and pixels, with and without JavaScript |
| `test:regression` | runs the original site's own test suites against both sites |

### Operations

| Script | Description |
|---|---|
| `verify:staging -- <url>` | acceptance checks against a **deployed** staging site: access protection, headers, one CSP per page, 404, redirects |
| `rollback:package` | builds the original static site in production form, ready to upload as a rollback |
| `sync:assets` | regenerates `public/assets` from `../sdmc/src/assets` (runs automatically before `dev` and `build`) |

## Configuration

| Variable | Values | Default | Effect |
|---|---|---|---|
| `SDMC_ENV` | `staging`, `production` | `staging` | **staging:** `noindex`, `robots.txt` disallows crawling, no sitemap, draft legal pages visible. **production:** indexable, sitemap, drafts removed, optimised single stylesheet |
| `SDMC_FIXTURES` | `0`, `1` | `0` | adds test fixture articles (staging only; refused in production) |

There are no secrets and no `.env` files.

### Editing content

All content lives in **`../sdmc/src/config/*.json`**, the single source of truth for both sites.

- **Page metadata:** titles, descriptions and breadcrumbs come from the front-matter of `../sdmc/src/pages/*.html`.
- **Images and stylesheets:** edit them in `../sdmc/src/assets`.
- **Validation:** `npm run validate:content` reports every problem at once. Unknown keys are errors, and nothing is silently dropped.

## Architecture

```text
src/
  app/          routes (thin): metadata + page composition
  modules/      feature modules: home, services, about, industries, knowledge-centre,
                consultation, contact, legal (each with an index.ts public API)
  components/   shared UI: layout, navigation, media, sections, seo
  config/       Zod schemas, loader, cross-file rules, repositories, page metadata
  lib/          environment, routing (legacy URLs, redirects), SEO, security headers
  hooks/        client hooks
scripts/        build, check-build, preview server, verify-staging, rollback-package, regression
tests/          unit/ · integration/ (parity with the original build engine) · component/ · e2e/ · visual/
```

- **Server-first rendering.** Pages are prerendered at build time. Only interactive pieces ship as client components.
- **Unchanged styling.** The original stylesheets are linked in their original cascade order and at their original URLs, so no CSS is rewritten.
- **Enforced boundaries.** ESLint rules: `config/` and `lib/` stay UI-free, and shared `components/` never import feature `modules/` or routes.

## Security

| Control | Implementation |
|---|---|
| Content Security Policy | **hash-based, per page.** No `unsafe-inline` and no `unsafe-eval`. Every inline script is hashed from the build output, and `check:build` fails if one isn't covered |
| HTTP headers | HSTS, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `X-Frame-Options`, `Cross-Origin-Opener-Policy`; `X-Robots-Tag` on staging |
| Cloudflare Pages | Pages applies every matching `_headers` rule and joins repeated headers, so each header is set exactly once per path (verified locally and by `verify:staging`) |
| Supply chain | exact versions, a committed lockfile, `npm ci --ignore-scripts` in CI, `npm audit` (0 high or critical findings) |
| Data | no forms transmit data, no storage, no cookies, no third-party requests |

## Quality assurance

The migration is verified against the original site rather than by inspection:

- **Visual parity:** every page compared at threshold 0 with the original, structure and pixels, with and without JavaScript, at up to 9 viewport widths (320–1920 px).
- **Behaviour:** the original site's own suites (site, interaction, focus, motion, responsive, fixture, SEO) run unchanged against both sites, with identical results.
- **Content and SEO logic:** tested against the original build engine as an oracle. The production CSS bundle is byte-identical to the original optimiser's output.
- **Unit, component and end-to-end tests:** in Edge and WebKit. Firefox runs in CI on Linux.

**Continuous integration:** `.github/workflows/sdmc-nextjs.yml` verifies both environments and runs the e2e suite in three browsers.

## Deployment

The site deploys as static files to **Cloudflare Pages**, with the staging site protected by Cloudflare Access. Staging deployment uses the manual workflow `.github/workflows/deploy-staging.yml`, which requires an explicit licence confirmation.

Step-by-step guides:

- [Deployment runbook](../docs/nextjs/DEPLOYMENT_RUNBOOK.md): one-time setup, deploying staging, live verification, go-live.
- [Rollback runbook](../docs/nextjs/ROLLBACK_RUNBOOK.md): returning to the original static site.

Production go-live and DNS changes require separate approval.

## Documentation

| Document | Contents |
|---|---|
| [Handover](../docs/nextjs/HANDOVER.md) | day-to-day operation, client review checklist, open items |
| [Final migration report](../docs/nextjs/FINAL_MIGRATION_REPORT.md) | summary of milestones M0–M10 and their evidence |
| [Architecture](../docs/nextjs/ARCHITECTURE.md) · [Route mapping](../docs/nextjs/ROUTE_MAPPING.md) · [Security](../docs/nextjs/SECURITY_MIGRATION.md) | design decisions |
| [Milestone reports](../docs/nextjs) | `M0_REPORT.md` … `M10_REPORT.md`, with evidence in `evidence/` |

## License

Proprietary and not licensed for reuse (`UNLICENSED` in `package.json`). The visual design derives from a commercially licensed template; see [`../docs/CONTENT_APPROVAL.md`](../docs/CONTENT_APPROVAL.md) §7.
