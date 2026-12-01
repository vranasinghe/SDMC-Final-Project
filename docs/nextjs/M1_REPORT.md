# M1 Report — Next.js Foundation

**Milestone:** M1 — application foundation, dependencies, configuration validation. **Date:** 2026-12-02.
**Result:** **PASS**: every M1 acceptance criterion was met and measured (§7). **Not yet approved.** Work stops at the M1 → M2 gate.
**Approvals this milestone relied on:** M0 accepted, D-2 = reject the consultation branch, D-4 = install the pinned dependency list (owner, 2026-12-02).

## 1. Objective

Create `sdmc-nextjs/` with App Router, strict TypeScript, ESLint, Vitest, React Testing Library, Playwright and environment validation, plus a typed, Zod-validated content layer that:
- reproduces every rule of the static build's `validateConfig()`
- derives the same content as its `derive()`
- generates byte-identical design tokens

Then prove that the app builds before any page is migrated.

## 2. Starting point

| Item | Value |
|---|---|
| Branch | `migration/nextjs-m0` |
| Starting commit | `7c45652` ("docs(migration): record D-2 rejection and proposed M1 dependencies") |
| Original site source | `sdmc/` tree unchanged since `15e723c` |

## 3. Implementation summary

| Area | What was built |
|---|---|
| Project | `sdmc-nextjs/`: ESM package, versions pinned exactly as approved, `package-lock.json` committed |
| TypeScript | `strict`, `noUncheckedIndexedAccess`, `noImplicitOverride`, `verbatimModuleSyntax`, `erasableSyntaxOnly`, alias `@/*` → `src/*` |
| Next.js | App Router, `reactStrictMode`, `poweredByHeader: false`, workspace root set to the repository so `../sdmc` is readable at build time |
| Environment | `src/lib/env.ts`: `SDMC_ENV` (`staging` by default \| `production`) and `SDMC_FIXTURES` (`0`\|`1`). Fixtures in production are refused with a clear message. No other variables, no secrets |
| Content source | **Single source of truth** (decision D-3): `src/config/load.ts` reads `../sdmc/src/config/*.json` directly. Nothing is copied, so the two sites cannot diverge |
| Schemas | `src/config/schemas/`: one **strict** Zod schema per config file (16). Unknown or misspelt keys, wrong types, bad colours, icons, dates, paths and URLs are errors; nothing is silently dropped. An unrecognised extra JSON file is also an error |
| Rules | `src/config/rules.ts`. Part A: every `validateConfig()` rule, same order, **same message text**. Part B: additional checks (§4) |
| Repositories | `src/config/repositories.ts` (pure functions of config + env): `getSiteConfig`, `getBrandConfig`, `getNavigation`, `getAllServices`, `getServiceBySlug`, `getServiceCategories`, `getServicesByCategory`, `getRelatedServices`, `getIndustries`, `getConsultants`, `getPublishedArticles`, `getArticleBySlug`, `getFAQs`, plus `getContact`, `getSeo`, `getPhoto`, `getSlotPhoto`, `getLegalPublication` |
| Routing | `src/lib/routing/legacy.ts`: the single place where content's `about.html` / `services.html#tax` become `/about` / `/services#tax` |
| Tokens | `src/config/tokens.ts` + `scripts/generate-tokens.ts` → `src/styles/generated/sdmc-tokens.css`, **byte-identical** to the static build's file |
| Scripts | `validate-content.ts`, `validate-assets.ts`, `generate-tokens.ts` (Node 24 runs `.ts` natively, so no `tsx` dependency). `not-yet.ts` makes `test:visual` / `test:seo` fail with `NOT RUN` until M4 / M8 |
| App shell | placeholder `/` that renders validated content statically. `noindex, nofollow` unless `SDMC_ENV=production`. Unknown routes return 404 |
| Lint boundaries | `config/` and `lib/` may not import UI. `components/` may not import `modules/` or `app/`. `react/no-danger` everywhere except `components/seo/` (JSON-LD, M3). `import/no-cycle` |
| Dev preview | `.claude/launch.json` → `sdmc-nextjs-dev` (`npm --prefix sdmc-nextjs run dev`) |

## 4. Validation rules

**Part A, ported unchanged from `build.mjs validateConfig()`** (each has a failing test, and the parity test proves the original reports the identical message):
- exactly 6 categories and 11 services
- known category per service; unique slugs; slug format `^[a-z0-9-]+$`
- details for every service; non-empty `seoTitle`, `seoDescription`, `intro`, `audience`, `scope`, `benefits`, `faqs`; exactly 4 scope items
- SEO description length warning (70–170); no details for unknown slugs; unique SEO descriptions
- no empty category; no excluded service present
- articles: required fields, known category, `approved: true`, https references
- form endpoint `null` or `/api/…`; non-empty denied-field list
- warnings for `openingHours` and `futureEmail`
- the 10 banned demo-text patterns

**Part B, added** (the static build caught these only while rendering, or not at all):

| Rule | Severity | Static build today |
|---|---|---|
| industry → unknown service slug | error | thrown during rendering (first one only) |
| every internal `href` in content points at a generated page; `services.html#x` names a real category | error | `checkDist` broken-link check after rendering |
| `home.expertise[].photoId` exists in `photography.json` | error | silently renders no photo |
| `photography.json` key equals its `id` | error | not checked |
| implicit photo slots (service, category, banner, home slots) missing | **warning** | silently falls back to the placeholder (unchanged behaviour) |
| duplicate category / industry / FAQ / nav ids; article slug format and uniqueness | error | not checked (would produce duplicate DOM ids or pages) |
| strict types and unknown keys (Zod) | error | not checked |

With today's content: **0 errors, 0 warnings**.

## 5. Architecture decisions

| ID | Decision | Reason |
|---|---|---|
| A1 | Read content from `../sdmc/src/config` at build time, not copies | one authoritative source (brief §10); M0 decision D-3 |
| A2 | Strict schemas (`z.strictObject`) | the brief forbids silently discarding content. They already caught two fields missed in my first reading of the data: `scopeNote` (the auditing and investment-analysis **disclaimers**) and `photography.*.mobile: null` |
| A3 | Repositories are pure functions over `(config, env)`, with a cached `getContent()` entry point | testable without the file system; no circular object graphs (services reference categories by id), so they serialise safely to future client islands |
| A4 | Legal pages: behaviour kept exactly as today (built in staging only; footer links follow `legalPagesApproved`) | unifying the two switches is approval item **A-ROUTE-2**, not done silently |
| A5 | Relative `.ts` imports inside `src/config` and `src/lib` | the same modules run in Next.js, Vitest and plain Node scripts without a build step |
| A6 | File-system reads marked `turbopackIgnore` | all pages are statically generated, so the deployed server never reads content. Without the marker, output tracing pulled in the whole repository (measured warning, now 0) |
| A7 | Own Playwright `globalSetup` instead of `webServer` | measured: on Windows `webServer` stops only the `cmd.exe` wrapper, the Next process keeps port 3100, and teardown waits 150 s. The new setup spawns node without a shell: **2.5 min → 1.7 s**, port released |
| A8 | Placeholder scripts fail (`NOT RUN`) | an unimplemented check must never look like a passing one |

## 6. Dependencies (installed exactly as approved in D-4)

`next` 16.4.6, `react` / `react-dom` 19.3.1, `zod` 4.6.7. Development: `typescript` 6.0.3, `eslint` 9.39.5, `eslint-config-next` 16.4.6, `vitest` 5.1.1, `@vitejs/plugin-react` 6.3.0, `jsdom` 31.0.1, `@testing-library/react` 16.3.3, `@testing-library/dom` 10.4.2, `@playwright/test` 1.65.1, `@types/react` / `@types/react-dom` 19.3.0, `@types/node` 24.19.2. 415 packages in total.

- **TypeScript 6.0 works** with Next 16.4.6 (`next build` passes), so the 5.9 fallback was not needed.
- **`npm audit`: 0 vulnerabilities** (all and `--omit=dev`).
- **Known:** npm marks `eslint@9.39.5` as "no longer supported". ESLint 10 is blocked by `eslint-config-next`'s plugins (they declare ESLint ≤ 9, see D-4). ESLint runs only on developer machines and CI, never in the website. Revisit when `eslint-config-next` supports ESLint 10.

## 7. Acceptance criteria (actual results)

| Criterion | Command | Result |
|---|---|---|
| Dependencies install | `npm install --save-exact` | **PASS**: 415 packages |
| Lockfile generated | `package-lock.json` | **PASS** |
| TypeScript passes | `npm run typecheck` | **PASS**: 0 errors |
| ESLint passes | `npm run lint` | **PASS**: 0 errors, 0 warnings. Probes confirm the boundary and `no-danger` rules fire |
| Initial tests pass | `npm run test` | **PASS**: 108/108 (unit 107, component 1) |
| End-to-end | `npm run test:e2e` | **PASS**: 3/3 in 1.7 s |
| Content valid | `npm run validate:content` | **PASS**: staging, staging with fixtures (3 articles), production. Production with fixtures **refused** (exit 1), as required |
| Assets valid | `npm run validate:assets` | **PASS**: 166 files present, photograph byte sizes unchanged |
| Tokens byte-identical | `npm run check:tokens`; `cmp` against M0 evidence; parity test | **PASS** |
| Dev server starts | `sdmc-nextjs-dev` preview | **PASS**: ready in 519 ms, page renders the content counts, console clean (no hydration warnings) |
| Production build succeeds | `npm run build` (staging and `SDMC_ENV=production`) | **PASS**: `/` and `/_not-found` statically prerendered, **0 warnings**. Robots: staging `noindex, nofollow`, production `index, follow`. `SDMC_ENV=production SDMC_FIXTURES=1` → build fails with the fixture message |
| Full pipeline | `npm run check` (from a clean `.next`) | **PASS** |
| Original site unchanged | tracked-file hash and builds | **PASS** (§10) |

### 7.1 What the tests cover

- **Parity with the original build** (`tests/integration/parity.test.ts`, 34 tests). The original `build.mjs` is loaded as an oracle through a temporary patched copy (original file untouched):
  - both validators accept the real config, and for **25 rule mutations** report the same messages
  - categories, services (every merged field), related services for all 11, industries, articles with fixtures (order, dates, related), FAQ placeholder text, and tokens are deep-equal
  - **Mutation check:** breaking the related-services rotation made the parity test fail; restoring it made it pass. The test is not vacuous.
- **Validation** (`tests/unit/validation.test.ts`): all 25 original rules, 7 schema failure types, 8 Part B rules, the photo warning, multiple errors reported at once, and fixture article rules.
- **Repositories, environment, routing:** ordering, routes, lookups (unknown slug → `undefined`), disclaimers kept, related rules, navigation, the publication rules (no articles; fixtures staging-only; production refuses fixtures; legal gating) and env defaults and errors.
- **e2e:**
  - `/` returns 200 with lang, robots `noindex, nofollow`, 0 failed responses, 0 third-party requests and 0 non-GET requests
  - content is in the pre-rendered HTML
  - `/does-not-exist` and `/services/does-not-exist` return **404**

## 8. Defects

| Kind | Item |
|---|---|
| Existing (original site) | unchanged from M0 §8 (R-21, R-22, R-03, R-14, F-03, F-04) |
| Found and fixed in M1 | (1) my first schemas missed `scopeNote` and nullable `mobile`; the strict validation caught both. (2) Turbopack output tracing included the whole repository (fixed, A6). (3) Playwright teardown hang on Windows (fixed, A7). (4) Test bug in the article parity projection (fixed) |
| **Known gap introduced by an incomplete milestone** | **K-1:** `/favicon.ico` returns 404. Brand icons are migrated in M2 (assets) and M8 (metadata). The e2e test tolerates exactly that one console error **only while** `/favicon.ico` is 404. It fails on any other error, and the exception must be removed in M2 |
| Newly introduced defects | none known |

## 9. Remaining limitations

- No pages, styles or components are migrated yet (M2–M7). `test:visual` and `test:seo` are `NOT RUN` by design.
- Content is read from `../sdmc` at **build time**, so a deployment build needs the whole repository, not `sdmc-nextjs/` alone. This is recorded for M10.
- GitHub Actions is **not** configured yet. The brief schedules CI with the regression milestones; it can be brought forward on request.
- Security headers, CSP, redirects and the static-export decision (D-1) are M8.

## 10. Original source preservation

- `git ls-files -s sdmc consenbuyerfile | sha256sum` → `95f9999a…6c10e`: **identical** to M0. `git status --porcelain sdmc consenbuyerfile` → empty.
- The original still builds in a clean worktree: staging and production both "Build OK, 0 warnings".
- The parity oracle writes its patched copy to the OS temp directory and deletes it. `sdmc/build/build.mjs` is only read.

## 11. Files

- **Created:** `sdmc-nextjs/` (39 files: configs, lockfile, 13 source files, 4 scripts, 11 test files, generated tokens, `README.md`) and `docs/nextjs/M1_REPORT.md`.
- **Modified:** `.claude/launch.json` (adds the `sdmc-nextjs-dev` preview).
- Not committed: `node_modules/`, `.next/`, test output, `next-env.d.ts` (all git-ignored).

## 12. Commands executed (summary)

```sh
npm install --no-fund --no-audit --save-exact      # in sdmc-nextjs/
npm audit ; npm audit --omit=dev                   # 0 / 0
npm run validate:content                           # + SDMC_FIXTURES=1, SDMC_ENV=production, and production+fixtures (refused)
npm run validate:assets ; npm run generate:tokens ; npm run check:tokens
npx tsc --noEmit ; npx eslint --max-warnings=0 .
npx vitest run                                     # 108/108
npx next build ; SDMC_ENV=production npx next build ; SDMC_ENV=production SDMC_FIXTURES=1 npx next build  # last one fails as intended
npx playwright test                                # 3/3
npm run check                                      # full pipeline from a clean .next
node build/build.mjs ; node build/build.mjs --env=production   # original site, in a scratch worktree
```

## 13. Approval required before M2

1. Accept M1.
2. Note **K-1** (favicon 404 until M2) and the ESLint 9 support status (§6).
3. M2 scope as planned: copy fonts, images and icons into `public/assets` (allow-list), port the 11 stylesheets in the **actual** M0 cascade order with root-absolute `url()`s, keep `sdmc-letterhead.css` inactive, keep `overflow-x: hidden` on `html` and `body` (M0 F-03), and replace the 55 inline focal-point styles with classes (R-03). **No visual change.** Proven with the M0 capture tool on a style specimen route.

## 14. Next milestone

**M2: CSS, typography and assets.** It needs no new dependencies.

**Local commit:** the commit that adds this report (`git log -- docs/nextjs/M1_REPORT.md`). Not pushed.
