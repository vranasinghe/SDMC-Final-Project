# SDMC-Final-Project

The official website of **S&D Management Consultants (SDMC)**, a Sri Lankan firm providing tax, accounting, auditing, financial advisory and management consultancy services.

The site is built with **Next.js** and **React** in **TypeScript**, and ships as a fully static export with SEO metadata, legacy URL redirects, security headers and a hash-based Content Security Policy.

---

## Contents

- [Features](#features)
- [Tech stack](#tech-stack)
- [Repository structure](#repository-structure)
- [Getting started](#getting-started)
- [Available scripts](#available-scripts)
- [Configuration](#configuration)
- [Managing content](#managing-content)
- [Testing and quality](#testing-and-quality)
- [Deployment](#deployment)
- [Continuous integration](#continuous-integration)
- [Third-party assets](#third-party-assets)
- [License](#license)

---

## Features

- **Pages:** Home, About, Services (with a detail page per service), Industries, Knowledge Centre (with article pages), Consultation, Contact, Privacy Policy and Terms.
- **Content-driven:** all text, services, industries, FAQs and contact details come from validated JSON files, so most updates need no code changes.
- **Static export:** the whole site builds to plain HTML, CSS and JavaScript that any static host can serve.
- **SEO:** per-page titles and descriptions, Open Graph metadata, JSON-LD structured data, `robots.txt` and `sitemap.xml`.
- **Security:** strict security headers and a per-page, hash-based Content Security Policy, with no inline script left uncovered.
- **Legacy redirects:** old `.html` URLs permanently redirect (308) to the new routes.
- **Environment-aware:** staging builds are `noindex, nofollow`; production builds are indexable and ship a single optimised stylesheet.
- **Accessible, responsive UI:** skip link, keyboard-friendly navigation, a mobile menu and reduced-motion support.
- **Privacy by design:** the consultation form validates input in the browser and does not transmit any data.

## Tech stack

| Area | Technology |
|---|---|
| Framework | [Next.js](https://nextjs.org/) 16 (App Router, static export) |
| UI | [React](https://react.dev/) 19 |
| Language | [TypeScript](https://www.typescriptlang.org/) 6 (strict) |
| Content validation | [Zod](https://zod.dev/) 4 |
| Unit and component tests | [Vitest](https://vitest.dev/), [Testing Library](https://testing-library.com/) |
| End-to-end tests | [Playwright](https://playwright.dev/) (Edge, Firefox, WebKit) |
| Linting | [ESLint](https://eslint.org/) 9 with `eslint-config-next` |
| Styling | Bootstrap 4 base plus the site's own stylesheets |

## Repository structure

```text
SDMC-Final-Project/
├── sdmc-nextjs/                  Next.js application
│   ├── src/
│   │   ├── app/                  routes (pages, robots.txt, sitemap.xml)
│   │   ├── modules/              feature modules: home, services, about, industries,
│   │   │                         knowledge-centre, consultation, contact, legal
│   │   ├── components/           shared UI: layout, navigation, media, sections, seo
│   │   ├── config/               content loader, Zod schemas, validation rules, repositories
│   │   ├── hooks/                client-side React hooks
│   │   └── lib/                  environment, routing, security headers, SEO helpers
│   ├── scripts/                  build, export, asset sync and validation scripts
│   ├── tests/                    unit, component, integration, end-to-end and visual tests
│   └── package.json
├── sdmc/                         site content and source assets (read at build time)
│   ├── src/config/               content as JSON (site, services, industries, FAQs, ...)
│   ├── src/assets/               stylesheets, fonts and images
│   ├── src/pages/, src/partials/ page front-matter and templates
│   └── build/                    reference build used by the parity tests
├── consenbuyerfile/              base template stylesheet (Bootstrap)
├── docs/nextjs/evidence/m0/      page inventories used as test baselines
└── .github/workflows/            continuous integration
```

The application reads its content and assets from the sibling `sdmc/` folder, so keep both folders together.

## Getting started

### Prerequisites

- **Node.js 24** (see `sdmc-nextjs/.nvmrc`). The build scripts are TypeScript files run directly by Node, which needs Node 24.
- **npm** (bundled with Node.js).
- **Microsoft Edge**, for the production CSS optimisation and the default end-to-end test browser.

### Installation

```bash
git clone https://github.com/vranasinghe/SDMC-Final-Project.git
cd SDMC-Final-Project/sdmc-nextjs
npm ci
```

### Run locally

```bash
npm run dev
```

Then open <http://localhost:3000>. The development server copies the assets from `sdmc/` into `public/assets/` before it starts.

> On Windows PowerShell, use `npm.cmd` instead of `npm` if the execution policy blocks scripts.

## Available scripts

Run these from `sdmc-nextjs/`.

| Command | Description |
|---|---|
| `npm run dev` | Start the development server at `http://localhost:3000`. |
| `npm run build:export` | **Deployment build.** Writes the static site to `out/`, including `_headers` and `_redirects`. |
| `npm run check:export` | Check the export: published pages only, sitemap, robots.txt, redirects and CSP coverage. |
| `npm run check` | Full pipeline: typecheck, lint, content and asset validation, tests, export and export checks. |
| `npm run typecheck` | Type-check the project with `tsc --noEmit`. |
| `npm run lint` | Lint with ESLint (no warnings allowed). |
| `npm test` | Run the unit, component and integration tests with Vitest. |
| `npm run test:e2e` | Run the Playwright end-to-end tests in Edge against the static export. |
| `npm run test:e2e:all` | Run the end-to-end tests in Edge, Firefox and WebKit. |
| `npm run test:seo` | Run only the SEO and security end-to-end tests. |
| `npm run validate:content` | Validate the content JSON in `sdmc/src/config`. |
| `npm run sync:assets` | Regenerate `public/assets/` from `sdmc/src/assets`. |
| `npm run validate:assets` | Check that every referenced asset exists and matches its source. |

## Configuration

The build is configured with environment variables. There are no secrets and no `.env` file.

| Variable | Values | Default | Effect |
|---|---|---|---|
| `SDMC_ENV` | `staging`, `production` | `staging` | `staging` marks every page `noindex, nofollow`. `production` makes pages indexable, removes unpublished pages and bundles one optimised stylesheet. |
| `SDMC_FIXTURES` | `0`, `1` | `0` | Loads sample articles for testing. Not allowed when `SDMC_ENV=production`. |

## Managing content

All site content lives in `sdmc/src/config/` as JSON files, for example `site.json`, `services.json`, `service-details.json`, `faqs.json`, `contact.json` and `navigation.json`.

1. Edit the relevant JSON file.
2. Run `npm run validate:content` from `sdmc-nextjs/`.
3. Fix any reported problems. Validation lists every issue at once, and unknown or misspelt keys count as errors.

Images, fonts and stylesheets live in `sdmc/src/assets/`. Edit them there; `public/assets/` is generated and not committed.

## Testing and quality

- **Unit and component tests** cover content validation, routing, metadata, security headers, form validation and UI components.
- **Integration tests** check that content, page metadata and SEO output match the reference build in `sdmc/build/`.
- **End-to-end tests** serve the static export over HTTPS with its real headers and redirects, then check pages, navigation, interactions, SEO and security in a real browser.
- **ESLint** enforces module boundaries: `config/` and `lib/` never import UI, and shared components never import feature modules.

Run everything before a release:

```bash
npm run check
```

## Deployment

The site deploys as static files.

```bash
cd sdmc-nextjs
npm ci
SDMC_ENV=production npm run build:export
npm run check:export
```

On Windows PowerShell, set the variable first:

```powershell
$env:SDMC_ENV = 'production'; npm run build:export
```

Upload the contents of `sdmc-nextjs/out/` to the host. The export includes:

- `_headers`: security headers and the per-page Content Security Policy.
- `_redirects`: permanent redirects from legacy `.html` URLs.

Netlify and Cloudflare Pages read both files automatically. On other hosts, set up the same headers and redirects in the host's own configuration.

If the host builds from the repository instead, use:

| Setting | Value |
|---|---|
| Root directory | `sdmc-nextjs` |
| Build command | `npm run build:export` |
| Output directory | `out` |
| Node.js version | `24` |
| Environment variable | `SDMC_ENV=production` |

## Continuous integration

GitHub Actions (`.github/workflows/sdmc-nextjs.yml`) runs on pushes and pull requests that change `sdmc-nextjs/` or `sdmc/src/`, and can also be started manually.

- **Verify** (staging and production): typecheck, lint, content and asset validation, tests, static export, export checks and an `npm audit` of runtime dependencies.
- **End-to-end** (staging export): Playwright tests in Edge, Firefox and WebKit.

## Third-party assets

- [Bootstrap](https://getbootstrap.com/) 4.6, MIT License.
- Fira Sans and Rubik fonts, SIL Open Font License (licence files in `sdmc/src/assets/fonts/`).

## License

Copyright © S&D Management Consultants. All rights reserved.

This is proprietary software (`UNLICENSED`). No part of it may be copied, modified or distributed without written permission from S&D Management Consultants.
