# M10 Report — Deployment Preparation and Handover

**Milestone:** M10 — private staging and handover preparation. **Date:** 2026-12-02.

**Result: PARTIAL, by decision.** Everything that can be done without deploying is done and verified:
- the deployment build for Cloudflare Pages
- staging protection design
- the live verifier, the deploy workflow and the rollback package
- the runbooks and the handover

The deployment itself and its acceptance criteria are **BLOCKED** by the unconfirmed template licence (R-01):
- staging behind access protection (401 without credentials)
- headers verified live
- client sign-off

**Approval relied on:**
- M9 accepted (owner, 2026-12-02: "Yes, start M10").
- M10 decisions (owner, 2026-12-02):
  - template licence **not yet confirmed**
  - host **Cloudflare Pages**
  - **prepare only**, deploy nothing

**Not yet approved.** This is the last milestone; the migration ends at this gate (§9).

## 1. Objective (`MIGRATION_PLAN.md`, M10)

- Deploy to an access-controlled `noindex` staging environment, after approval of the host.
- Client review, handover documents and a rollback runbook.
- Acceptance: staging protected (401 without credentials); headers verified live; client sign-off recorded.
- Production go-live is a separate, explicit approval.

## 2. Decisions taken at the start of M10

| Question | Owner's answer | Consequence |
|---|---|---|
| Template licence confirmed for `sdmc.lk`? (R-01) | **not yet** | no deployment of any kind. `deploy-staging` refuses to run without an explicit confirmation |
| Host | **Cloudflare Pages** | `_headers` / `_redirects` generated in Pages syntax and checked against Pages' rules and limits; Cloudflare Access for staging |
| Who deploys | **prepare only** | runbooks, a manual workflow and a live verifier ready; the account and sign-in stay with the owner. I can't create accounts or enter credentials |

Also checked at the start: decision D-8 is resolved. `gh repo view` reports the repository as **PRIVATE**.

## 3. Critical finding F-M10-1: the M8/M9 `_headers` would have broken the site on Cloudflare Pages

**The behaviour:**
- When several `_headers` rules match a path, Pages applies **all** of them and joins repeated headers with a comma. A specific rule doesn't replace `/*`.
- The M8/M9 file set a CSP on `/*` (meant for the 404 page) and again on every page. On Pages each page would have received **two policies in one header**. Browsers enforce both, and the `/*` policy doesn't list the page's script hashes, so React would have been blocked on every page.

**Why the tests missed it:** my local emulator applied "the most specific rule wins". With Cloudflare's semantics added to the emulator, the old M9 output indeed served two policies in one header (`policies in one header: 2`).

**Fix:**

| Part | Change |
|---|---|
| `/*` | carries the shared headers only, never a CSP |
| each page rule | carries only that page's CSP |
| `/_next/static/*` | `Cache-Control: public, max-age=31536000, immutable` (the build files have content-hashed names) |
| **404 document** | unknown URLs only match `/*`, so its CSP is a `<meta http-equiv>` tag at the top of `<head>`. A meta CSP can't carry `frame-ancestors` (browsers ignore it there and log an error, found by the e2e console checks), so the meta variant leaves it out. `X-Frame-Options: DENY` on `/*` still forbids framing, the documented fallback (`SECURITY_MIGRATION.md` §3.3) |
| emulator | joins repeated headers like Pages |
| `check:build` | rejects a CSP on `/*`, any header key repeated across matching rules, more than 100 rules, lines over 2,000 characters (the Pages limits), and a 404 document without its meta CSP or with it after the first script |
| e2e | asserts **exactly one** anchored policy per page, so a second joined policy fails |

Negative tests: a CSP planted on `/*` gives 21 errors, and a removed 404 meta tag gives 1 error (`evidence/m10/check-build-negative-tests.txt`).

## 4. The server-hosting path is removed (planned since M8)

- `next.config.ts` now always sets `output: 'export'`. Redirects and headers live only in the host files.
- `npm run build` **is the deployment build** (the export, formerly `build:export`). The two-pass server build is gone.
- `npm run check:build` **verifies `out/`** (formerly `check:export`). The `.next` server-output verifier is gone.
- Removed: `build:export`, `check:export`, `start`, `E2E_TARGET=server`, `.generated/hosting.json`, the fixed build ID, and the `--next-server start` options of the comparison tools.
- New: `npm run preview` serves `out/` over HTTPS locally.

## 5. Deployment preparation

| Deliverable | What it does | Verified |
|---|---|---|
| `docs/nextjs/DEPLOYMENT_RUNBOOK.md` | one-time setup by the owner (licence, Pages project with Direct Upload, Cloudflare Access for the staging hostname, a service token, API token secrets), deploy (GitHub workflow or local Wrangler), live verification, go-live steps (separate approval) | reviewed against the scripts it names |
| `.github/workflows/deploy-staging.yml` | **manual only**. Refuses to run unless the licence input is `confirmed`; GitHub environment `staging`; builds the staging export, unit tests, `check:build`, then `wrangler pages deploy out --branch=staging`. Wrangler is pinned to **4.164.0** (released 2026-11-17, at least 14 days old) and used through `npx` only, not as a dependency. The project-name input reaches the shell only through an environment variable and is validated, so there's no script injection | YAML parses; **NOT RUN** (nothing is deployed) |
| `npm run verify:staging -- <url>` | live acceptance checks for the deployed staging site. Without credentials: not served (an Access login redirect or 401/403; Access's equivalent of the plan's "401"). With an Access service token from environment variables only: every page 200, the header table, **exactly one CSP covering every inline script as served**, unknown URL 404 with the meta CSP, `/About` 404 (case-sensitive), robots `Disallow`, no sitemap, every legacy URL in one hop | dry run against the local staging export: **45/45**. Without `--expect-public`, the protection check **correctly fails** on the unprotected local server |
| CI (`sdmc-nextjs.yml`) | now `build` + `check:build` | YAML parses; **NOT RUN** (needs a push) |

Things only the live host can confirm are written into the runbook and the verifier as checks, not assumed:
- Pages' own `.html` handling
- what `/404.html` does
- case sensitivity
- compression

## 6. Rollback

`docs/nextjs/ROLLBACK_RUNBOOK.md` and `npm run rollback:package`:
- **What it builds:** the original site from a throwaway worktree of a given commit (`sdmc/` untouched), in production form with its CSS optimiser, plus `_headers` with the shared security headers.
- **Manifest:** the source commit, the build time and the SHA-256 of every file.
- **No reverse redirects:** on Pages, `about.html` is served at both `/about` and `/about.html`, so the migrated addresses keep working, and reverse rules would loop.
- **No CSP:** the original never ran under one.

**Local test** (`evidence/m10/rollback/`): built from `b2b0b55` (246 files) and served by the emulator.
- `/`, `/about`, `/about.html`, `/services/tax-advisory`, `/services/tax-advisory.html` and `/contact`: 200 with the original titles.
- An unknown URL: 404 with the original 404 page.
- HSTS, `nosniff` and `X-Frame-Options` present; the original optimised stylesheet.

**Not tested on a live host**, because nothing is deployed. `MIGRATION_PLAN.md` §5 step 4 (record the rollback test on staging) remains open.

## 7. Handover

`docs/nextjs/HANDOVER.md`:
- what the site is
- how to edit content (only in `sdmc/src/config`)
- everyday commands
- where everything is documented
- the **client review checklist**: pages on desktop, real iPhone and Android devices (TEST_MATRIX: the real-device check happens during the M10 client review), form behaviour, content approval, legal drafts, the photo disclosure, sign-off
- the open items with their owners

`FINAL_MIGRATION_REPORT.md` summarises M0–M10.

## 8. Verification of the final code (actual results; `evidence/m10/`)

| Check | Staging | Production |
|---|---|---|
| `npm run build` → `check:build` | pass (22 header rules) | pass (20 header rules; one optimised stylesheet; no drafts) |
| e2e, Edge + WebKit (whole suite / SEO + security) | **228/228** | **92/92** |
| `test:visual`: no-JS structure + pixels, and pixels with JavaScript, at 375/1024/1440 | **21/21 + 63/63 + 63/63** | **19/19 + 57/57 + 57/57** |
| `test:regression`: original site / interaction / focus / motion / responsive suites | **63 / 106 / 51 / 5 / 189**, the same on both sites | — |
| Original `seo_checks.py` | — | **24/24** |
| Vitest; types; lint; `npm audit --omit=dev` | 215/215; pass; pass; 0 vulnerabilities | |

- **Test fix (no assertion removed):** in one run, the WebKit scroll-reveal test sampled the pending-block count once, right after load, before hydration on a busy machine. It now waits for the state (`expect.poll`). 10/10 repeats passed, and the full run afterwards was 228/228.
- **Firefox:** still BLOCKED on this machine (F-M9-4).

## 9. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M9. `git status --porcelain sdmc consenbuyerfile` → empty.

## 10. Files

- **Created:**
  - `scripts/{verify-staging.ts,rollback-package.ts}`
  - `.github/workflows/deploy-staging.yml`
  - `docs/nextjs/{DEPLOYMENT_RUNBOOK.md,ROLLBACK_RUNBOOK.md,HANDOVER.md,M10_REPORT.md,FINAL_MIGRATION_REPORT.md}`
  - `docs/nextjs/evidence/m10/`
- **Rewritten:**
  - `scripts/build.ts` (now the export pipeline, previously `build-export.ts`, plus the 404 meta CSP)
  - `scripts/check-build.ts` (now the export verifier, previously `check-export.ts`, plus the Pages rules)
  - `next.config.ts` (export only)
  - `tests/e2e/global-setup.ts` (export only)
- **Modified:**
  - `scripts/lib/hosting.ts` (the Pages header layout, the meta CSP), `scripts/serve-export.ts` (Pages header semantics, `--root`, optional `_redirects`)
  - `src/lib/security/headers.ts` (the meta variant), `src/app/articles/[slug]/page.tsx` (the placeholder always applies to the export)
  - tests (`security-headers.test.ts`, `security.spec.ts`, `interactions.spec.ts`)
  - `tests/visual/{page_parity.py,run_original_suites.py}` (export only), `scripts/regression.ts`
  - `package.json`, `.gitignore`, `README.md`, `.github/workflows/sdmc-nextjs.yml`
- **Deleted:** `scripts/build-export.ts`, `scripts/check-export.ts` (their content moved, see above).
- **Dependencies:** none added.

## 11. Open, with owners (the migration's exit conditions)

| # | Item | Owner |
|---|---|---|
| 1 | **Template licence confirmation** (R-01), then staging deployment (`DEPLOYMENT_RUNBOOK.md` §2–§4) | purchaser, then owner |
| 2 | Cloudflare account, Pages project, Access policy, service token, API token secrets | owner |
| 3 | Pushing the branch to GitHub (for CI and the deploy workflow; dates `2026-12-01 20:00 +0530`) | owner's explicit approval |
| 4 | Live acceptance: `npm run verify:staging`, the rollback test on staging, client sign-off (`HANDOVER.md` §5) | after 1–3 |
| 5 | Production go-live and DNS | separate, explicit approval |

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M10_REPORT.md`). Not pushed.
