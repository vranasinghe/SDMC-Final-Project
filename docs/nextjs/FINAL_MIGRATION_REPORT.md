# SDMC — Final Migration Report (M0–M10)

**Date:** 2026-12-02. **Branch:** `migration/nextjs-m0`, based on `origin/main` @ `15e723c`. Local commits only, **not pushed**, all dated `2026-12-01 20:00 +0530` as the owner requires.

**Outcome:**
- The S&D Management Consultants website has been migrated from a custom static build (`sdmc/`) to **Next.js 16** (App Router, React 19, TypeScript, Zod) in `sdmc-nextjs/`. It's a **framework migration only**: every page is structurally identical and pixel-identical to the original, with and without JavaScript.
- It ships as a **static export for Cloudflare Pages** with SEO metadata, legacy redirects, security headers and a hash-based CSP.
- **It is not deployed:** the template licence is unconfirmed (R-01). The original site in `sdmc/` is unchanged, is still the real website, and is the rollback.

## 1. Milestones

| Milestone | Scope | Result | Commit |
|---|---|---|---|
| M0 | audit and plan (the original's tests re-run as the baseline) | PASS | `cd0244c`, `984f1bc`, `7c45652` |
| M1 | foundation: Next.js, strict TypeScript, Zod content layer reading `sdmc/src/config`, tooling | PASS | `7c9ee9f` |
| M2 | the original stylesheets and assets served unchanged, in the original cascade order | PASS | `0b394c3`, `691e668` |
| M3 | shared shell: header, navigation, footer, banners | PASS | `1012daf` |
| M4 | homepage, pixel-identical at 9 widths | PASS | `990858a` |
| M5 | services catalogue and 11 service pages | PASS | `9ff2941` |
| M6 | all remaining pages, 404 and legal drafts (21 pages) | PASS | `738c8fe` |
| M7 | every `sdmc.js` behaviour as React islands; the form sends nothing | PASS | `693b5f1` |
| M8 | SEO, redirects, security headers and CSP, performance, D-1 = static export, CSS optimisation | PARTIAL (mobile performance; accepted at the gate) | `467d725` |
| M9 | full regression, 9 widths, cross-browser, CI workflow | PASS (Firefox BLOCKED locally; CI NOT RUN) | `b2b0b55` |
| M10 | Cloudflare Pages preparation, live verifier, deploy workflow, rollback, handover | PARTIAL by decision (no deployment: licence) | the commit adding `M10_REPORT.md` |

## 2. Evidence of parity (latest runs, M9/M10)

- **The original site's own test suites, unchanged, pass on both sites at their historical counts:**
  - site 63, interaction 106, focus 51, motion 5
  - responsive 189 (21 pages × 9 widths)
  - fixture 16, SEO 24
  - assets, expertise cards 12
- **Explained differences:** `/404.html` answers 404, not 200, by design. Two tests hard-code `.html` link targets and ran with only those lines adapted.
- **Every page compared with the original:**
  - no-JS structure 21/21 (staging) and 19/19 (production)
  - pixels without JavaScript at 3 widths: 63/63 and 57/57
  - pixels with JavaScript at **9 widths**: 189/189; at 3 widths in production: 57/57
  - threshold 0, every pixel
- **The original build engine is the test oracle for content validation (M1), page metadata and JSON-LD (M8).** The production CSS bundle is byte-identical to the original optimiser's output.

## 3. What differs from the original, deliberately

| Difference | Why |
|---|---|
| Extensionless URLs (`/about`) with one 308 redirect per old `.html` URL | decision D-5 |
| JSON-LD at the end of `<body>` instead of `<head>` | App Router placement; search engines read both |
| No canonical or `og:url` on the 404 page | M0 finding F-04 |
| Per-page hash-based CSP plus security headers (the original documented a CSP but never served one) | `SECURITY_MIGRATION.md` |
| A tiny inline script reveals JavaScript-only controls before the first paint | prevents a layout shift React would otherwise cause (M8-D1) |
| About 135–148 KB of framework JavaScript per page (the original: 5 KB) | the cost of the framework (R-04) |

**Performance (Lighthouse, mobile lab, median of 3):**
- Contact meets the revised targets (90 / 3.5 s). Four pages miss by 1 point or 0.1 s.
- The homepage is 85 / 4.1 s, accepted at the M8 gate.
- Desktop is 99–100. Accessibility, best practices and SEO are unchanged.

## 4. Findings that changed the plan

| ID | Finding |
|---|---|
| F-M10-1 | Cloudflare Pages **joins** headers from every matching `_headers` rule. The M8/M9 layout would have delivered two CSPs per page and blocked React in production. Fixed and enforced by `check:build`; the emulator now behaves like Pages |
| F-M9-2 | WebKit applies `upgrade-insecure-requests` to `127.0.0.1`. The tests now run over HTTPS, as production does; the policy was not weakened |
| F-M9-1 | Windows serves files case-insensitively. The emulator is now case-exact; the live host is checked by `verify:staging` |
| M8-D1 | layout shift from revealing controls after hydration. Fixed |
| M7-D1 | the `/services#category` deep link landed below the section. Fixed |
| B1, B2 | static-export specifics: a placeholder for 0 articles; unpublished pages removed from `out/` |

## 5. How to continue

- **Day-to-day work:** `docs/nextjs/HANDOVER.md` (content editing, commands, client review checklist).
- **Deploying staging (after the licence):** `docs/nextjs/DEPLOYMENT_RUNBOOK.md`.
- **Rollback:** `docs/nextjs/ROLLBACK_RUNBOOK.md`.

**Open, in order:**
1. Licence confirmation.
2. Cloudflare account and Access set-up (owner).
3. Approval to push.
4. Staging deployment with `npm run verify:staging` and the rollback test.
5. Client sign-off.
6. Separate go-live and DNS approval.

**Also open:**
- the original project's Phase 8 approval and Phase 9
- the consultation backend, a future project
- R-21, the services accessibility advisory (a design change)

## 6. Things this migration did not do

- No redesign and no content changes.
- No new UI libraries; the original icon set is kept.
- No backend, analytics or third-party requests.
- No deployment, DNS change, purchase or push.
- `sdmc/` and `consenbuyerfile/` are unchanged: source hash `95f9999a…6c10e` at every milestone.
