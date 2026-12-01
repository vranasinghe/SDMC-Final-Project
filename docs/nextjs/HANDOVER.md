# SDMC Next.js Site — Handover

**Prepared in M10 (2026-12-02).**
- Branch: `migration/nextjs-m0`, local commits only, not pushed.
- `main` is untouched, and the static site in `sdmc/` is still the real website and the rollback.

## 1. What this is

A **framework migration** of the S&D Management Consultants website from a custom static build (`sdmc/`) to **Next.js 16** (App Router, React 19, TypeScript), in `sdmc-nextjs/`.

- **No redesign:** every page is pixel-identical to the original, with and without JavaScript (M9).
- **Ships as a static export** (decision D-1) for Cloudflare Pages.
- **The consultation form sends nothing.** There is no backend; its endpoint is `null` by design, and validation rejects any configured endpoint until a backend is approved.

## 2. Editing content

All content lives in **`sdmc/src/config/*.json`** (16 files). Both sites read it, and Next.js reads it at build time (decision D-3).
- Edit only there.
- `npm run validate:content` checks every rule, with the same messages as the original build.
- Page titles, descriptions and breadcrumbs come from the front-matter in `sdmc/src/pages/*.html`.
- Images and CSS come from `sdmc/src/assets`; `npm run sync:assets` copies them, and every build does that automatically.
- **Articles:** add approved articles to `articles.json` (`approved: true`). Unapproved articles are rejected. Test fixtures appear only in staging fixture builds (`SDMC_FIXTURES=1`).
- **Legal pages:** drafts are visible on staging only. In production they're removed until `legal.json` marks them published.

## 3. Everyday commands (`sdmc-nextjs/`, Node 24)

| Task | Command |
|---|---|
| install | `npm ci` |
| develop | `npm run dev` → http://localhost:3000 (the development server sends none of the security headers) |
| full check (CI equivalent) | `npm run check` (types, lint, content, assets, unit tests, build, build safeguards) |
| deployment build | `npm run build` (staging), or `SDMC_ENV=production npm run build`, then `npm run check:build` |
| preview the build | `npm run preview` → https://127.0.0.1:8097 (self-signed test certificate; accept the browser warning) |
| browser tests | `npm run test:e2e` (Edge) · `npm run test:e2e:all` (+ Firefox, WebKit) · `npm run test:seo` |
| compare with the original | `npm run test:visual` · `npm run test:regression` (need Python 3 with Playwright, Pillow and NumPy) |
| check a deployed staging site | `npm run verify:staging -- <url>` (`DEPLOYMENT_RUNBOOK.md` §4) |
| rollback package | `npm run rollback:package` (`ROLLBACK_RUNBOOK.md`) |

## 4. Where things are

| Topic | Location |
|---|---|
| Architecture and module boundaries | `docs/nextjs/ARCHITECTURE.md`, `sdmc-nextjs/README.md` |
| Routes, legacy URLs, redirects | `docs/nextjs/ROUTE_MAPPING.md`, `src/lib/routing/` |
| SEO metadata and JSON-LD | `src/lib/seo/` (tested against the original build engine) |
| Security headers and CSP | `src/lib/security/headers.ts`, `scripts/lib/hosting.ts`, `docs/nextjs/SECURITY_MIGRATION.md` |
| Deployment / rollback | `docs/nextjs/DEPLOYMENT_RUNBOOK.md`, `docs/nextjs/ROLLBACK_RUNBOOK.md` |
| Milestone evidence | `docs/nextjs/M0_REPORT.md` … `M10_REPORT.md`, `docs/nextjs/evidence/` |
| Final summary | `docs/nextjs/FINAL_MIGRATION_REPORT.md` |

## 5. Client review on staging (to record before go-live)

Reviewers sign in through Cloudflare Access with their e-mail address.

| # | Check | Device | Result / reviewer / date |
|---|---|---|---|
| 1 | Every page reads correctly: home, about, services and each of the 11 service pages, industries, Knowledge Centre, consultation, contact | desktop | |
| 2 | Same on a real **iPhone (Safari)** and an **Android phone (Chrome)**: menu, dropdowns, FAQ, services filter | phones | |
| 3 | Consultation form: errors appear correctly; a valid entry shows "Your request has not been sent" (nothing is transmitted, by design) | any | |
| 4 | Contact details and service descriptions are correct and approved | any | |
| 5 | Draft legal pages (`/privacy-policy`, `/terms`): content reviewed, or confirmed to stay unpublished | any | |
| 6 | Photographs: the illustrative-photo disclosure in the footer is acceptable | any | |
| 7 | Sign-off: the staging site may become the production site (separate go-live approval) | — | |

## 6. Open items handed over

| Item | Owner | Status |
|---|---|---|
| **Template licence** for `sdmc.lk` (R-01, `CONTENT_APPROVAL.md` §7); also whether the "Design By Dream-IT" credit must stay | purchaser | **blocks any deployment** |
| Cloudflare account, Pages project, Access policy, API token (`DEPLOYMENT_RUNBOOK.md` §2) | owner | not started |
| Pushing the branch to GitHub (needed for CI and the deploy workflow; commit dates `2026-12-01 20:00 +0530`) | owner approval | not pushed |
| CI workflow: first real run | after the push | written, NOT RUN |
| Firefox tests (cannot start on the development PC, F-M9-4) | CI on Linux | BLOCKED locally |
| Mobile performance: homepage 85 / 4.1 s against the revised targets of 90 / 3.5 s (lab); accepted at the M8 gate | client | accepted; reducing JavaScript further would be work beyond the migration |
| Original project: Phase 8 approval and Phase 9 still open (`MIGRATION_PLAN.md` §1) | client | open |
| Consultation backend (`docs/BACKEND_INTEGRATION_PLAN.md`) | client | future project |
| `services` accessibility 96: decorative numbers (R-21, pre-existing) | client (design change) | open |
