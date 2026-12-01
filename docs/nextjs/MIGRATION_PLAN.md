# SDMC Next.js Migration — Plan (M0–M10)

**Milestone:** M0 (audit). **Date:** 2026-12-01. **Status:** proposed, awaiting approval.
**Branch:** `migration/nextjs-m0`, created from `origin/main` @ `15e723c` (local only, no upstream, not pushed).

## 1. Ground rules (from the brief, applied to every milestone)

- The approved Consen Landing 2 layout is not redesigned. `sdmc/` is never modified by the migration and stays the rollback.
- The new app lives in `sdmc-nextjs/`. One local commit per milestone, after verification. **No push, no deployment, no hosting purchase, no DNS change** without explicit approval.
- Historical milestone commits are not rewritten.
- No invented business facts, testimonials, ratings, statistics, qualifications or legal claims.
- No database, authentication, e-mail, analytics or external form submission.
- The migration milestones (M0–M10) are separate from the original phase workflow. **The original Phase 8 approval and Phase 9 remain open.** The migration does not approve or close them.

## 2. Milestone report template

Every milestone report (committed as `docs/nextjs/M<n>_REPORT.md`) contains:
1. Scope and objectives
2. Files created or modified
3. Implementation decisions
4. Test commands
5. Actual test results (measured, with logs)
6. Before/after evidence where relevant
7. Identified issues
8. Remaining risks
9. Approval requirements
10. The local commit hash

Work stops at each approval gate.

## 3. Milestones

| # | Name | Scope | Exit criteria (measurable) | Key risks |
|---|---|---|---|---|
| **M0** | Audit, preservation, planning | this document set; reproduce baselines | 9 documents committed; baselines re-measured; no application code changed; `sdmc/` untouched | R-01, R-02, R-03 |
| **M1** | Foundation, dependencies, config validation | `sdmc-nextjs/` scaffold (App Router, TS strict, ESLint, Vitest), pinned dependencies, Zod schemas porting every `validateConfig()` rule, typed config loader, env parsing, repositories (services merge, related, industries, articles), `generate-tokens.ts` | `tsc`, `eslint`, `vitest` all green; N4 (every negative case fails), N5 (repository output deep-equals the current build), tokens CSS byte-identical; `next build` passes with a placeholder page; `npm audit` reviewed | R-05, R-07 |
| **M2** | Design system: fonts, images, tokens, CSS | copy fonts/images/icons to `public/assets` (allow-list), port the 10 stylesheets in cascade order with root-absolute `url()`s, resolve the orphan `sdmc-letterhead.css`, focal-point classes instead of inline styles | `asset_checks.py` passes; every CSS `url()` resolves; specimen route visually matches the static site; no orange; 7 font faces load | R-08, R-14 |
| **M3** | Shared layout and components | root layout, metadata builder, TopBar, Header (desktop + mobile markup), PageBanner/Breadcrumb, Footer, Logo, Photograph, CtaBand, FaqList, JsonLd; StickyHeader, MobileNav, DropdownEscape, BackToTop islands | header/footer DOM matches the static site (structural diff); N16 hydration clean; N17 network clean; JS budget recorded (N28) | R-04, R-06 |
| **M4** | Homepage visual parity | 13 homepage sections | `visual_diff.py` home at 375/1024/1440 ≤ threshold; homepage subset of responsive checks 9/9; Lighthouse home recorded | R-04, R-06 |
| **M5** | Service catalogue + 11 routes | `/services`, `/services/[slug]` (`generateStaticParams`, `dynamicParams = false`), CategoryFilter, sidebar, related, service JSON-LD | N8 11/11; N9 404s; visual diff for the services pages; category hash pre-selection works on load and in-page | R-09 |
| **M6** | Remaining pages + content gates | about, industries, knowledge centre (+ article template), consultation, contact, legal (gated), not-found | all 21 staging / 19 production pages render; `site_checks.py` passes against Next.js; N27 draft leak scan 0; fixture build works | R-10 |
| **M7** | Interactivity, accessibility, form privacy | Reveal, FaqAccordion, KnowledgeFilter, ConsultationForm (+ validation), reduced motion, no-JS | interaction 106/106, focus 51/51, motion 5/5, fixture 16/16 against Next.js; N14 0 transmissions; N15 no-JS parity; N6 hook clean-up tests | R-11, R-12 |
| **M8** | SEO, performance, redirects, security headers | Metadata API, robots/sitemap, JSON-LD, redirect table, headers, CSP (hash-based), CSS purge re-evaluation, compression | SEO 24/24 (adapted canonicals); N10 redirects; N12; N13; N25 CSP 0 violations; N26 headers; Lighthouse targets in `PERFORMANCE_BASELINE.md §5` | R-03, R-04 |
| **M9** | Full regression + visual comparison | all suites, 9 widths, cross-browser (if approved), visual diff of every page, Lighthouse comparison | responsive 189/189; every suite at the historical count or better; visual diff report; every regression explained | R-13 |
| **M10** | Private staging + handover prep | deploy to an access-controlled, `noindex` staging environment (after approval of the host), client review, handover docs, rollback runbook | staging protected (401 without credentials); headers verified live; client sign-off recorded. **Production go-live is a separate, explicit approval** | R-01, R-15 |

## 4. Dependencies between milestones

```
M0 ─► M1 ─► M2 ─► M3 ─┬─► M4 ─┐
                      ├─► M5 ─┼─► M7 ─► M8 ─► M9 ─► M10
                      └─► M6 ─┘
```

M4, M5 and M6 can overlap after M3. They touch different modules but share layout components, so they run sequentially in practice to keep one approval gate at a time.

## 5. Deployment strategy comparison (decision D-1)

Both options keep every public page statically rendered. Neither is chosen or purchased in M0.

| Criterion | A. Server-capable Next.js hosting (static pages + Node/edge runtime available) | B. Static export (`output: 'export'`) on any static host |
|---|---|---|
| Hosting cost | Usually a paid tier for **commercial** use on managed Next.js platforms (for example, Vercel's free Hobby tier is limited to non-commercial use). A self-managed VPS running `next start` is cheap but adds maintenance. Exact prices to be confirmed at M10 | Lowest. Static hosts (Cloudflare Pages, Netlify, GitHub Pages, S3+CDN, or existing shared hosting for `sdmc.lk`) have free or low-cost tiers. The current `dist/` could use the same host |
| Static rendering compatibility | full: SSG pages served from the CDN | full for this site: no runtime features are needed |
| Image optimisation | `next/image` optimiser available, but **not planned** (assets are pre-optimised) | default `next/image` loader unavailable (`unoptimized` required). No impact, because we use plain `<img>` |
| Redirects | `next.config` `redirects()` (308), generated from the route table | **`redirects()` ignored**. Host-level rules needed (`_redirects`, `vercel.json`, Nginx/Apache), generated from the same table |
| Security headers | `next.config` `headers()` per route. Hash-based CSP via generated per-route headers | host config file (`_headers`, `.htaccess`, …), generated. Some hosts cannot set per-route headers. Meta CSP fallback loses `frame-ancestors` |
| 404 status | native | host must map unknown paths to `404.html` with status 404 (most static hosts support this) |
| Future backend (modular monolith) | route handlers / server code can be added later on the same deployment | needs a separate API service (or a later move to option A) |
| Template licensing | output contains the derived template CSS. Licence must cover deployment to `sdmc.lk` (unconfirmed, CONTENT_APPROVAL §7) | same |
| Rollback | redeploy previous build, or switch DNS/route back to the `sdmc/dist` static site | same; plus the simplest option of re-uploading `sdmc/dist` to the same static host |
| Operational complexity | higher if self-hosted (Node process, updates, TLS) | lowest |

**Recommendation (for approval, not a decision):** build the app **hosting-agnostic** (`ARCHITECTURE.md §10`) and decide at M8 with the measured CSP/headers behaviour. If the client wants the lowest cost and no backend soon → **B**. If the backend (`BACKEND_INTEGRATION_PLAN.md` stage A) is expected within the next year → **A**.

### Rollback procedure (any option)

1. Keep `sdmc/` buildable on `main` until the Next.js site is approved and has been live for an agreed period.
2. Before go-live, build `sdmc/dist` (production + optimise) and archive it with its commit hash.
3. Rollback = redeploy the archived `sdmc/dist` (or switch the host/DNS back). Because the route mapping changes `.html` URLs, rollback also needs **reverse redirects** (`/about` → `/about.html`), prepared with the forward table.
4. Record the rollback test on staging in M10.

## 6. Decisions requiring approval

| ID | Decision | Options | Recommendation | Needed by |
|---|---|---|---|---|
| D-1 | Deployment model | A server-capable / B static export | hosting-agnostic build; decide at M8 | M8 |
| D-2 | Base of the migration branch | `origin/main` (15e723c), or after merging `codex/clarify-consultation-contact` (54a8846, **unmerged**, changes the consultation form, CTA copy, `forms.json`, `home.json`, `navigation.json` and tests) | merge or reject 54a8846 **before M1**, so the migration ports the final approved behaviour | M1 |
| D-3 | Config location | read `sdmc/src/config` directly / copy with an equality check | read directly during the migration | M1 |
| D-4 | Dependency list and Next.js version | latest stable ≥ 14 days old, pinned | list presented at M1 start | M1 |
| D-5 | URL scheme | extensionless (`/about`) per the brief / keep `.html` | extensionless + redirects | M5 |
| D-6 | CSP strategy | hash-based / `'unsafe-inline'` (weakening) | hash-based | M8 |
| D-7 | Firefox/WebKit browser download for tests | approve / skip | approve | M9 |
| D-8 | Repository visibility and template in Git | make private / remove template / accept risk | make private | **before M10** (recommended now) |

## 7. Acceptance criteria for the whole migration

- 21 staging / 19 production / 18 sitemap pages, identical content to `sdmc/` for the same config.
- Every existing suite passes at its historical count against the Next.js build: site 63, interaction 106, focus 51, motion 5, fixture 16, responsive 189, SEO 24 (with adapted canonical URLs), plus asset checks.
- New checks N1–N29 pass (or are reported as not runnable with a reason).
- Visual diff within threshold on every page at 375/1024/1440.
- Lighthouse within the targets in `PERFORMANCE_BASELINE.md §5`.
- Zero non-GET requests from the form, zero third-party requests, zero CSP violations.
- `sdmc/` untouched and still builds.
