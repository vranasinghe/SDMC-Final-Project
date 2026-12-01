# M9 Report — Full Regression and Visual Comparison

**Milestone:** M9 — every original suite, 9 widths, cross-browser runs, a visual comparison of every page, CI. **Date:** 2026-12-02.
**Result:** **PASS**, with one item **BLOCKED (environment)**: Firefox can't start on this machine (§5). The CI workflow is written but **NOT RUN** (it needs a push, §6).
**Approval relied on:**
- M8 accepted, including the measured homepage performance (owner, 2026-12-02: "Yes, start M9").
- D-7 approved (owner, 2026-12-02): download Playwright's Firefox and WebKit.

**Not yet approved.** Work stops at the M9 → M10 gate.

## 1. Objective

`MIGRATION_PLAN.md` (M9):
- all suites, at 9 widths and cross-browser (if approved)
- a visual diff of every page
- the Lighthouse comparison

Acceptance:
- responsive 189/189
- every suite at its historical count or better
- a visual diff report
- every regression explained

## 2. What changed for M9 (decision D-1 = static export)

| Change | Why |
|---|---|
| **The e2e suite now tests the static export by default**: `out/` behind the static-host emulator (`scripts/serve-export.ts`), which applies `_headers` / `_redirects` like the host will. `E2E_TARGET=server` still tests `next start` | the export is the deployment build |
| **New `npm run check:export`** (`scripts/check-export.ts`); `npm run check` now ends with `build:export` and `check:export` | an independent verifier of `out/`: exactly the published pages, no drafts or fixtures where they must not be, robots/sitemap as published, `_redirects` = legacy table, every inline script covered by its page's CSP, the right stylesheets. Negative tests: a planted unpublished page and a removed CSP hash both fail it (`evidence/m9/check-export-negative-tests.txt`) |
| **Playwright projects** `edge`, `firefox`, `webkit`; `test:e2e` = Edge, `test:e2e:all` = all three | D-7 |
| **The export is tested over HTTPS** with a throwaway self-signed certificate. The certificate is generated with OpenSSL into the git-ignored `.generated/tls/` and is never committed | finding F-M9-2 (§5) |
| **`npm run test:visual` / `npm run test:regression`** (`scripts/regression.ts`) | the comparison with the original site in one command. It builds the original from the committed `sdmc/` in a throwaway `git worktree` under the OS temp folder, runs the Python tools, and removes the worktree. The placeholder `scripts/not-yet.ts` is deleted |
| `page_parity.py --js` | visual comparison **with JavaScript running** on both sides |
| **`engines` → Node ≥ 24, `.nvmrc`** | finding F-M9-3 |
| CSS step: Edge, or Playwright's Chromium if Edge is missing | so CI on Linux can run it |
| `.github/workflows/sdmc-nextjs.yml` | §6 |

## 3. The original site's own suites, unchanged, on both sites

The Next.js side is the **static export behind the emulator**. All suites ran in one session, with the original built from the committed `sdmc/` in a scratch worktree. Evidence: `evidence/m9/{staging,fixtures,production}/`.

| Suite | Historical | Original (today) | **Next.js export** | Notes |
|---|---|---|---|---|
| `site_checks.py` (staging) | 63/63 | 63/63 | **63/63** | |
| `interaction_checks.py` (staging / production) | 106/106 | 106 / 106 | **106 / 106** | |
| `focus_checks.py` (staging / production) | 51/51 | 51 / 51 | **51 / 51** | |
| `motion_checks.py` (staging / production) | 5/5 | 5 / 5 | **5 / 5** | |
| `responsive_checks.py`, 21 pages × 9 widths (N22) | 189/189 | 189/189 | **189/189** | the same advisories on both: 308 touch-target and 350 text advisories, all pre-existing |
| `fixture_checks.py` (fixture builds) | 16/16 | 16/16 | **16/16** | |
| `asset_checks.py` | pass | pass | **pass** | |
| `seo_checks.py` (production) | 24/24 | 24/24 | **24/24** | the 2 documented adaptations (M8 §3) |
| `expertise_hover_checks.py` | pass | 12/12 | **12/12** | one adapted line (below) |
| `photography_browser_checks.py` | pass | 42 checks, 0 failures | 42 checks, **2 "failures" = intended** | below |
| `photography_checks.py` | pass | — | not applicable | it checks only the original's `dist/` files; the Next.js assets are a verified byte-identical mirror (`validate:assets`) and the photo markup is covered by structural parity (§4) |

**Explained differences (no regression):**
- **`photography_browser_checks`:** its only two findings are `404.html` at 375 and 1440 px. The test counts any 404 response as a failed request.
  - The original serves `/404.html` as an ordinary file with status 200. The migration answers it with **status 404**, as `ROUTE_MAPPING.md` row 22 requires (the 404 page never returns 200).
  - Every photo probe on those pages passed: nothing broken, no missing alt text, no overflow.
- **`expertise_hover_checks`:** it hard-codes the expected card links as `services.html#tax`. A patched copy changes only that line to the extensionless routes (D-5); it's kept as `evidence/m9/staging/expertise_hover_checks_m9_adapted.py`. Everything else ran unchanged: **12/12**.
- **`site_checks` on production:** **60/63 on both sites, identically.** The suite is written for staging and expects the draft legal pages, which production deliberately doesn't publish. Staging: 63/63 on both.

## 4. Visual comparison of every page (N23)

Criterion in the plan: at most 0.5 % of pixels and at most 2 px height change per page. **Applied: threshold 0**, every pixel and the exact height.

| Comparison (Next.js export vs the original) | Captures | Result |
|---|---|---|
| Staging, **no JavaScript**: whole-body structure + full-page pixels at 375 / 1024 / 1440 | 21 pages; 63 | **21/21 identical; 62/63 pixel-identical**. The odd one out was `industries` at 1440 px (6 px); **0 px in 3 of 3 repeats** (`parity-industries-1440-repeat.txt`). This is the transient photo noise documented since M3 |
| Staging, **with JavaScript**: full-page pixels at **all 9 widths** (320–1920) | 189 | **189/189 pixel-identical** |
| Production (optimised CSS on both), no JavaScript: structure + pixels at 3 widths | 19 pages; 57 | **19/19 identical; 57/57 pixel-identical** |
| Production, with JavaScript, 3 widths | 57 | **57/57 pixel-identical** |

**Tool change:** `page_parity.py --js` keeps JavaScript on, with reduced motion as in the M0 capture procedure, and compares pixels only. The structure check stays a no-JS check, because that is the authoritative check of the markup.

## 5. Cross-browser (N21, decision D-7)

**Download (approved):** Playwright 1.65.1's Firefox 159.0 (126 MB) and WebKit 27.2 (62 MB), plus two small helpers (FFmpeg 1.3 MB, `winldd`). They came from `cdn.playwright.dev` (Microsoft) into `%LOCALAPPDATA%\ms-playwright`. **On disk: about 535 MB.** They're test-only and can be deleted at any time.

| Browser | Staging export, the whole e2e suite | Production export, SEO + security | Fixture export, SEO + security |
|---|---|---|---|
| Edge (Chromium) | **114/114** | **46/46** | **56/56** |
| WebKit (Safari engine) | **114/114** | **46/46** | **56/56** |
| Firefox | **BLOCKED (environment)** | BLOCKED | BLOCKED |

Combined: 228/228 staging, 92/92 production and 112/112 fixtures (Edge + WebKit).

### Findings

- **F-M9-1 (test tooling):** Windows file names are case-insensitive, so the emulator served `/services/Tax-Advisory` from `tax-advisory.html` with status 200.
  - The emulator now matches case exactly, like the Linux file systems of typical static hosts, where the URL returns 404.
  - **M10:** confirm the chosen host is case-sensitive. Otherwise mixed-case URLs serve duplicate pages; the canonical URLs limit the SEO impact.
- **F-M9-2 (WebKit and `upgrade-insecure-requests`):** in WebKit, every subresource of `http://127.0.0.1` was rewritten to `https://` and failed.
  - The CSP directive is correct for the HTTPS-only production site. Chromium exempts loopback addresses and WebKit doesn't.
  - Fixed in the **test setup**, which now serves over HTTPS as production does. The policy was not weakened.
- **WebKit-specific test adaptations (no assertion removed):**
  - On the 404 route, Chromium logs the document's own 404 status to the console and WebKit doesn't. The test now allows that one message but doesn't require it.
  - The "sticky header when the page opens scrolled" test relied on scroll restoration after a reload, which WebKit doesn't do. It now opens the page at a deep fragment (`/industries#startups`). The behaviour under test is unchanged.
- **Firefox BLOCKED:** Playwright's Firefox build doesn't start on this machine (Windows 11 Home, build 26300).
  - Windows reports "side-by-side configuration is incorrect" (Application log, `SideBySide`): *Dependent Assembly mozglue … could not be found*.
  - `mozglue.dll` is present and the install is complete (`INSTALLATION_COMPLETE`). The binary is unsigned.
  - This is an incompatibility between that build and this Windows build, not a site defect. I didn't keep trying workarounds on the machine.
  - The CI workflow runs Firefox on Linux (§6); that is NOT RUN until a push.

## 6. CI workflow (`.github/workflows/sdmc-nextjs.yml`) — **NOT RUN**

- **`verify` (staging and production):**
  - `npm ci --ignore-scripts`. I checked in M9 that no dependency has an install script.
  - typecheck, lint, content and asset validation, unit tests
  - `build:export` and `check:export`
  - `npm audit --omit=dev --audit-level=high`, which gives 0 vulnerabilities locally
- **`e2e` (Edge, Firefox, WebKit):** against the staging export. Artifacts are uploaded on failure.
- **Settings:** read-only repository permissions, no secrets, no deployment, `NEXT_TELEMETRY_DISABLED=1`, Node from `.nvmrc`.
- **Validated locally:**
  - the YAML parses; jobs and steps are as above
  - every command it runs passes on this machine (§7)
  - `npm ci --dry-run --ignore-scripts` resolves
- **Not validated:** a real GitHub Actions run, which needs the workflow pushed. Pushing needs your explicit approval and the agreed commit date.
- **Out of CI by design:** the comparison with the original site (Python tooling) and Lighthouse (timing-sensitive; needs a stable machine). Both run locally through `npm run test:visual` / `test:regression` and `tests/visual/perf_compare.py`.

## 7. Everything else (actual results)

| Check | Result |
|---|---|
| `tsc --noEmit`, ESLint (0 warnings) | pass |
| Vitest | **211/211** (18 files) |
| `check:export`: staging / production / staging fixtures | pass / pass / pass (CSP covers every inline script: 106 on 22 documents / 98 on 20 / 123 on 25) |
| CSS bundle vs the original `optimise-css.py` (production) | **byte-identical** after the CRLF → LF normalisation (`evidence/m9/production/css-bundle-identity.txt`) |
| Retained server path: `npm run build`, `check:build`, e2e with `E2E_TARGET=server` (Edge) | pass, pass, **114/114** (`evidence/m9/npm-wiring/`) |
| `npm run test:visual -- --widths 375` / `npm run test:regression -- --suites motion` | 21/21 + 21/21 + 21/21 / 5/5 on both; the throwaway worktrees were removed |
| Lighthouse | **not re-measured in M9**. The production export is unchanged since the M8 final measurement (M8 §6.5); M9 changed only tests, tooling and the CSS step's browser fallback. M8's medians stand |

## 8. Process incident (handled)

- **What happened:** the first full regression run (`evidence/m9/regression-steps.txt`) invalidated its own later stages. The cleanup between stages called `powershell.exe`, which isn't on this Bash's `PATH`, so an emulator started for the hover check kept port 3100.
- **Effect:** later stages either couldn't start ("next start exited") or **talked to that stale emulator**, which still held the staging header and redirect tables.
- **Handling:**
  - Nothing from those stages is reported.
  - The cleanup was fixed (full path, verified against a dummy listener). Every stage after the staging suites ran again with the ports freed before and after each stage (`regression-steps-2.txt`).
  - The industries repeat was first run against the wrong original build (production dist vs staging export). That run was discarded and repeated with matching builds.

## 9. Findings

| ID | Finding | Kind | Handling |
|---|---|---|---|
| F-M9-1 | Case-insensitive file serving on Windows (emulator) | test tooling, **fixed**; host check for M10 | §5 |
| F-M9-2 | WebKit applies `upgrade-insecure-requests` to loopback | test environment, **fixed** (tests run over HTTPS) | §5 |
| F-M9-3 | `engines` claimed Node ≥ 20.9, but the build scripts need native TypeScript (Node ≥ 22.18; verified on 24) | **fixed** (`>=24.0.0`, `.nvmrc`) | |
| F-M9-4 | Firefox can't start on this Windows build (SxS `mozglue`) | environment | BLOCKED; CI on Linux |
| — | `/404.html` returns 404 (original: 200) | intended (`ROUTE_MAPPING` row 22) | §3 |
| — | P-1 homepage performance (M8) | accepted at the M8 gate | unchanged |

## 10. Files

- **Created:**
  - `scripts/{check-export.ts,regression.ts}`, `.nvmrc`
  - `.github/workflows/sdmc-nextjs.yml`
  - this report and `docs/nextjs/evidence/m9/`
- **Modified:**
  - `scripts/serve-export.ts` (case-exact, `--https`), `scripts/lib/purge-runner.ts` (Chromium fallback)
  - `playwright.config.ts` (projects, HTTPS origin), `tests/e2e/global-setup.ts` (export default, HTTPS)
  - `tests/e2e/{assets,home,shell}.spec.ts` (origin instead of a hard-coded `http://127.0.0.1`), `tests/e2e/{security,shell}.spec.ts` (WebKit adaptations, §5)
  - `tests/visual/page_parity.py` (`--js`)
  - `package.json` / `package-lock.json` (scripts, engines), `README.md`
- **Deleted:** `scripts/not-yet.ts`.
- **Dependencies:** none added. Playwright browsers (D-7) live outside the repository.

## 11. Original source preservation

`git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`, **identical** to M0–M8. `git status --porcelain sdmc consenbuyerfile` → empty. Every original build ran in scratch worktrees, which have been removed.

## 12. Approval required before M10

1. Accept M9, including:
   - Firefox BLOCKED (F-M9-4)
   - the CI workflow written but NOT RUN
   - the explained differences in §3
2. **M10 needs these decisions** (`MIGRATION_PLAN.md`, M10: private staging plus handover preparation):
   - **the static host.** Requirements found in M8 and M9: per-path headers (`_headers`), 308 redirects (`_redirects`), status 404 for unknown paths, case-sensitive paths, HTTPS. Netlify and Cloudflare Pages read the generated files directly.
   - **staging access protection** (HTTP auth or the platform's access control)
   - **permission to deploy** to that access-controlled `noindex` staging site
   - **pushing to GitHub:** needed for the CI run and most hosts. It requires your explicit OK, with the agreed date `2026-12-01 20:00 +0530`.
   - **template licence confirmation** before any deployment (risk R-01, open since M0)

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M9_REPORT.md`). Not pushed.
