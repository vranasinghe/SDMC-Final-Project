# SDMC Next.js Migration — Security Migration

**Milestone:** M0 (audit). **Date:** 2026-12-01. **Status:** proposed, awaiting approval.
Baseline: `docs/SECURITY_BASELINE.md` (2026-11-28) and the code at `origin/main` @ `15e723c`.

## 1. Repository and licence exposure (urgent, outside the migration)

| Finding | Evidence (M0) | Conflict | Action needed (client / owner) |
|---|---|---|---|
| **The GitHub repository is public** | `gh repo view vranasinghe/SDMC --json visibility` → `"visibility":"PUBLIC"` | `SECURITY_BASELINE.md §2.7` ("Repository stays private… No Git remote has been configured") and `TEMPLATE_AUDIT.md §11` (the licence does not normally permit redistributing template source) | Owner decides whether to make it private. **Not changed by M0** (account setting, outward-facing). |
| The licensed template is tracked in Git | `git ls-files consenbuyerfile` → **281 files** (`consen/` + `consen-documentation/`) | Template source is distributed to anyone who can read the repository | If the repository must stay public, remove `consenbuyerfile/` from Git **and its history** (rewrites history, which conflicts with "do not modify historical milestone commits"). The safer route is to make the repository private. Owner decision. |
| Derived template CSS is tracked | `sdmc/src/assets/css/consen-base.css` (160 KB) and `consen-responsive.css` (75 KB) are refactored copies of the template's `style.css` / `responsive.css` | Same licence question | Covered by the same decision. The Next.js app will contain the same derived CSS |
| Personal contact details in public history | commit author e-mail addresses and the client's phone and e-mail in config | Expected for the website, but the repository visibility amplifies it | Covered by the same decision |

The migration does **not** depend on this decision, but **M10 (staging deployment)** must not start while the repository visibility conflicts with the licence (`RISK_REGISTER.md` R-01).

## 2. Controls to preserve (current baseline → Next.js)

| # | Current control | Where it lives now | Next.js equivalent | Verification |
|---|---|---|---|---|
| 1 | No form transmits data while `forms.json.endpoint` is `null` | no `action`, JS `preventDefault`, `sendToEndpoint` unreachable | `<form noValidate>` with **no `action`, no Server Action, no `formAction`, no API route**. The endpoint branch is not ported | Playwright: valid submit → **0 non-GET requests**, 0 requests to any new URL after submit; HTML has no `action=` |
| 2 | No false success / no "appointment confirmed" | status text in `sdmc.js`, `notAppointmentNote` | same strings | string assertions in interaction tests |
| 3 | No Web Storage / cookies for form data | not used | not used. **Next.js sets no cookies on static pages.** Verify no `localStorage`/`sessionStorage`/IndexedDB writes and no `Set-Cookie` | Playwright storage inspection + response header scan |
| 4 | Sensitive-field deny-list | `forms.json → deniedFieldNames`, build check | Zod refinement on the form field definitions | unit test |
| 5 | Endpoint must be `null` or a same-origin `/api/…` path | `validateConfig` | Zod (`z.null()` in this migration; the `/api/` branch is rejected outright until a backend milestone is approved) | unit test |
| 6 | No third-party runtime requests | build self-hosting guard; test network guards allow only localhost | `check-build.ts` port + Playwright allow-list. Also verify Next.js adds no telemetry/runtime calls in the browser (it doesn't by default; `next telemetry` is build-time CLI only; disable with `NEXT_TELEMETRY_DISABLED=1` in CI) | network allow-list test on every page |
| 7 | Forbidden template scripts (VenoBox, ajax-mail, Owl, MeanMenu, Modernizr, Magnific, Isotope, jQuery, theme.js, …) | `build.mjs → FORBIDDEN_FILES` | the same regex over the build output (`.next/` server+static, or `out/`) and `package-lock.json` (none of these may become dependencies) | negative test: plant a file → build fails |
| 8 | Banned demo strings (`formspree`, `myyleorq`, `dreamitsolution`, `example@`, `123-456`, lorem ipsum, …) and no visible "Consen" | `BANNED` list + text scan | ported unchanged to `check-build.ts` over HTML, CSS, JS and RSC payloads | negative test |
| 9 | JSON-LD safety (`<` escaped, parses, no ratings or reviews) | `jsonLd()` + post-build check | see §5 | unit + build check |
| 10 | Drafts never in production (legal drafts, unapproved articles, fixtures) | `draftOnly`, `approved: true`, `--fixtures` refusal | see `ROUTE_MAPPING.md §6`. **New leak surfaces in Next.js:** RSC payload files, client chunks, `.next/server` HTML. All are scanned | production build scan for draft strings ("Draft outline for review", legal section headings, fixture slugs) |
| 11 | Secrets out of Git | `.gitignore` `.env*` | same, plus no `NEXT_PUBLIC_*` variables in this migration (anything with that prefix is inlined into client JS) | grep in CI |
| 12 | Staging `noindex` + `Disallow: /` | `pageContext` + robots writer | Metadata API `robots` + `app/robots.ts`. **Plus** HTTP auth on the staging host (M10) and an `X-Robots-Tag: noindex, nofollow` header on staging | SEO checks on staging and production builds |
| 13 | Preview server hardening (no traversal, GET/HEAD only) | `serve.mjs` | not applicable to `next start`. Hosting platform responsibility. `next start` must not be exposed without the security headers below | M8 header test |

## 3. Content Security Policy

### 3.1 The documented policy has never been enforced

`SECURITY_BASELINE.md §4` recommends:

```
default-src 'self'; script-src 'self'; style-src 'self'; font-src 'self';
img-src 'self' data:; connect-src 'self'; frame-ancestors 'none';
form-action 'self'; base-uri 'self'
```

It is a recommendation for a future host. No server in the repository sends it, and no test loads the site under it. **M0 found that the current static site already violates it:** `partials/photograph.html` writes `style="object-position: …"` on photographs. That is **55 inline `style` attributes across 18 built pages**, which `style-src 'self'` blocks. Under that CSP the photographs would fall back to centred cropping (a visual regression), and the browser console would fill with violations.

### 3.2 What Next.js changes

| Concern | Static site today | Next.js App Router (statically rendered) |
|---|---|---|
| Inline `<script>` | none except `application/ld+json` (data, not executed) | **Next.js emits inline scripts on every page** for the RSC flight data (`self.__next_f.push(…)`) and bootstrapping. `script-src 'self'` alone **breaks hydration** |
| Nonce-based CSP | n/a | Next.js supports nonces through Middleware, but a per-request nonce **forces dynamic rendering**, which defeats static rendering and is impossible with `output: 'export'` |
| Hash-based CSP | n/a | Feasible for static output: a post-build script hashes every inline `<script>` per page and emits a per-route `script-src 'self' 'sha256-…'` header (host config) or meta tag. Hashes change on every build, so the header file must be generated in the same pipeline |
| Inline `style` attributes | 55 (focal points) | React `style={{}}` also renders attributes. Avoid: move focal points to generated classes (`.sdmc-focal-75-50 { object-position: 75% 50% }`) or a CSS custom property set via class |
| Styles injected by Next.js | n/a | Global CSS becomes `<link>` stylesheets (OK with `style-src 'self'`). Verify that no `<style>` tags are injected in production (dev mode injects them, so CSP testing must use a production build) |

### 3.3 Proposed policy (to be tested in M8; not weakened silently)

```
default-src 'self';
script-src 'self' 'sha256-<per-page inline hashes>';
style-src 'self';
img-src 'self' data:;
font-src 'self';
connect-src 'self';
object-src 'none';
base-uri 'self';
form-action 'self';
frame-ancestors 'none';
upgrade-insecure-requests
```

- `'unsafe-inline'` and `'unsafe-eval'` are **not** allowed in production. Next.js production builds don't need `eval`. Dev mode does, which is why CSP is tested only against production builds.
- `frame-ancestors` works only as an HTTP header (ignored in `<meta>`). If the host cannot send per-route headers, the fallback is `X-Frame-Options: DENY` plus a meta CSP. That fallback must be documented as a deliberate, approved choice.
- `form-action 'self'` is kept. With no `action` attribute the form cannot post anywhere anyway.
- **Fallback if per-page hashes prove unworkable on the chosen host:** `script-src 'self' 'unsafe-inline'` is a weakening. It needs explicit client approval, a written risk note, and a compensating test that no third-party script or inline event handler exists. Not to be adopted by default.

### 3.4 CSP acceptance tests (M8)

1. Every page loads in a production build with the CSP header, with **0 CSP violation reports** (`securitypolicyviolation` listener + console).
2. Hydration works under the CSP: mobile menu, FAQ, filters and form validation all behave.
3. Photographs keep their focal positions (visual diff ≤ the M9 threshold).
4. Negative test: inject an inline `<script>` without a hash → blocked.

## 4. HTTP security headers (production)

| Header | Value | Notes |
|---|---|---|
| `Content-Security-Policy` | §3.3 | per-route if hash-based |
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` | add `preload` only after the client confirms all subdomains are HTTPS |
| `X-Content-Type-Options` | `nosniff` | already sent by `serve.mjs` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | already sent by `serve.mjs` |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=(), interest-cohort=()` | |
| `X-Frame-Options` | `DENY` | legacy backup for `frame-ancestors` |
| `Cross-Origin-Opener-Policy` | `same-origin` | |
| `X-Powered-By` | **removed** (`poweredByHeader: false` in `next.config`) | Next.js sends `X-Powered-By: Next.js` by default |
| `Cache-Control` | long `immutable` for `/_next/static/*`, `/assets/fonts/*`, `/assets/images/*`; short or `no-cache` for HTML | performance, not security |
| Compression | Brotli/gzip for HTML, CSS, JS, SVG, XML and JSON | required (already noted in Phase 8) |
| Staging only | `X-Robots-Tag: noindex, nofollow` + HTTP Basic Auth or platform access protection | |

Where headers are configured depends on decision D-1: `next.config` `headers()` (server hosting) or a host file generated by `scripts/` (static export). In both cases the values come from one typed module (`src/config/security-headers.ts`), and an M8 test fetches each route and asserts the headers.

## 5. JSON-LD escaping

- Generate objects from validated config only (the current `jsonLd()` logic, ported).
- Serialise with `JSON.stringify` and then replace `<` → `<`, `>` → `>`, `&` → `&` and ` `/` `. That is stricter than today (today escapes only `<`), and still valid JSON.
- Render with `<script type="application/ld+json" dangerouslySetInnerHTML={{ __html: json }} />`. This is the **only** permitted use of `dangerouslySetInnerHTML`, enforced by an ESLint rule with a single allow-listed file.
- Build guard: parse every JSON-LD block, reject `aggregateRating`, `review` and `Review`, and allow `Article` only for `approved: true` articles.
- Under CSP, `application/ld+json` is not executed and needs no hash.

## 6. Supply chain (new risk introduced by npm dependencies)

The current build has **zero npm dependencies**. The migration adds a dependency tree (Next.js, React, TypeScript, ESLint, Vitest, Zod, Playwright).

| Control | Detail |
|---|---|
| Pin exact versions | `package-lock.json` committed. Exact versions in `package.json` for runtime packages (`next`, `react`, `react-dom`, `zod`) |
| Minimal runtime deps | runtime: `next`, `react`, `react-dom`, `zod` (build-time validation only; must not reach client bundles). Everything else is a devDependency |
| Audit | `npm audit --omit=dev` at every milestone. Fix or document every high/critical finding |
| Install hygiene | `npm ci` in CI, `--ignore-scripts` where feasible, review any package with an install script |
| Licence check | all runtime dependency licences compatible with commercial use (MIT/ISC/Apache-2.0); report generated in M1 |
| Version policy | the latest **stable** Next.js release at M1 time that is at least 14 days old, checked against its published security advisories |
| Approval | **installing packages downloads code from npm.** M1 starts only after approval of the dependency list (approval item A-M1-1) |

## 7. Privacy

- No analytics, tag managers, pixels, chat widgets, maps embeds or social embeds (unchanged).
- Next.js runtime makes **no** browser-side third-party requests. Confirmed by the network allow-list test on every page in M7/M9.
- Vercel Analytics / Speed Insights, if Vercel is chosen, are **opt-in packages and must not be installed**.
- The generated photographs carry a footer disclosure that they are illustrative (not SDMC staff or offices). This must survive the port (`Footer.tsx`).
