# SDMC — Deployment Runbook (Cloudflare Pages)

**Prepared in M10 (2026-12-02). Nothing has been deployed.**
- The host is Cloudflare Pages (owner decision, 2026-12-02).
- Deployment is **blocked until the template licence is confirmed** (risk R-01, `CONTENT_APPROVAL.md` §7).
- Production go-live is a **separate, explicit approval** (`MIGRATION_PLAN.md`, M10).

## 1. What gets deployed

`npm run build` in `sdmc-nextjs/` writes a static site to `sdmc-nextjs/out/`:

| File | Purpose |
|---|---|
| HTML, `/_next/static/…`, `/assets/…` | the site |
| `_headers` | security headers on `/*`, one hash-based CSP per page, immutable caching for `/_next/static/*` |
| `_redirects` | one 308 per legacy `.html` URL |
| `404.html` | served by Pages for unknown paths, with its CSP as a `<meta>` tag |

- **Staging builds** (the default, `SDMC_ENV` unset): add `noindex,nofollow`, `X-Robots-Tag`, `robots.txt` `Disallow: /`, no sitemap, and the separate stylesheets. They publish the draft legal pages for review.
- **Production builds** (`SDMC_ENV=production`): add the sitemap, `index,follow` and the optimised single stylesheet. Drafts are removed.

**Always run `npm run check:build` after the build.** It refuses an output that breaks any publishing rule, including the Cloudflare `_headers` rules below.

### Cloudflare-specific rule (finding F-M10-1)

When several `_headers` rules match a path, Pages applies all of them and **joins** repeated headers with a comma. A CSP on `/*` and a CSP on `/about` would therefore become two enforced policies, which would block the site's scripts. The generator never repeats a header key across rules, `check:build` enforces it, and the local emulator joins headers the same way, so the tests would catch it.

## 2. One-time setup (repository owner; I can't create accounts or enter credentials)

1. **Licence (R-01):** the purchaser confirms the Envato licence covers `sdmc.lk`. Record it in `CONTENT_APPROVAL.md` §7.
2. **Cloudflare account and Pages project:**
   - create a project with **Direct Upload**, not "connect to Git". The production build runs a browser for the CSS step, which the Pages build image doesn't guarantee.
   - note the project name, for example `sdmc`. Pages gives it `<project>.pages.dev`; a `staging` branch deployment gets `staging.<project>.pages.dev`.
3. **Access protection for staging (must be in place before the first upload):**
   - Cloudflare Zero Trust → Access → add a self-hosted application for the staging hostname, or enable the Pages project's access policy for preview deployments.
   - Policy: allow only the named reviewers' e-mail addresses (one-time PIN). Check the current plan limits.
   - For `npm run verify:staging`, create an Access **service token** and allow it in the same policy.
4. **Choose how to deploy:**
   - **from GitHub** (recommended): push the repository (needs the owner's explicit OK, with commit dates `2026-12-01 20:00 +0530`). Add the repository secrets `CLOUDFLARE_API_TOKEN` (an API token scoped to "Cloudflare Pages: Edit" for this account) and `CLOUDFLARE_ACCOUNT_ID`, and create a GitHub environment `staging`, optionally with required reviewers. Then use the workflow **deploy-staging** (§3).
   - **from this machine:** run `npx --yes wrangler@4.164.0 login` yourself in a terminal (a browser sign-in), then follow §3 B.

## 3. Deploy the staging site

**A. GitHub Actions** (`.github/workflows/deploy-staging.yml`, manual only):
- Actions → *deploy-staging* → *Run workflow*.
- Inputs: the Pages project name, and the licence confirmation typed as `confirmed`. Without it, the run refuses.
- The run executes `npm ci --ignore-scripts`, the unit tests, `npm run build` (staging), `npm run check:build`, then `wrangler pages deploy out --branch=staging`.

**B. This machine:**

```powershell
cd sdmc-nextjs
npm ci
npm run build
npm run check:build
npx --yes wrangler@4.164.0 pages deploy out --project-name=<project> --branch=staging
```

## 4. Verify the live staging site (acceptance for M10)

```powershell
$env:CF_ACCESS_CLIENT_ID = '<service token id>'      # set by the owner, never committed
$env:CF_ACCESS_CLIENT_SECRET = '<service token secret>'
npm run verify:staging -- https://staging.<project>.pages.dev
```

`scripts/verify-staging.ts` checks:

| Check | Expected |
|---|---|
| without credentials | not served: an Access login redirect or 401/403. The plan's "401" criterion is met by Access's equivalent |
| every page | 200, the header table, **exactly one CSP** covering every inline script as served, no `X-Powered-By` |
| unknown URL | 404 with the 404 page and its CSP meta tag (R-20) |
| `/About` | 404, so paths are case-sensitive (F-M9-1) |
| `robots.txt` | `Disallow: /` |
| `sitemap.xml` | 404 |
| every legacy `.html` URL | its route in one hop |

Then, by hand:
- Cloudflare compresses responses with Brotli or gzip; confirm with the browser's network panel.
- Check the client-review list in `HANDOVER.md` §5 on real iOS and Android devices.

**Pages behaviours to confirm live** (documented by Cloudflare; not reproducible locally):
- `/about.html` is redirected to `/about` by Pages itself as well, which is harmless (same target as our `_redirects`).
- `/404.html` may be redirected to `/404`. Either way it must not be served as a 200 page in production. If it is, record it: it carries `noindex`.

## 5. Production go-live (NOT part of M10; separate written approval)

1. The client has signed off staging (`HANDOVER.md` §5).
2. Build the rollback package first: `npm run rollback:package` (`ROLLBACK_RUNBOOK.md`).
3. Run `SDMC_ENV=production npm run build`, then `SDMC_ENV=production npm run check:build`. Upload as the Pages **production** branch.
4. DNS for `sdmc.lk` (a separate approval). Then confirm HSTS: add `preload` only after every subdomain serves HTTPS.
5. Re-run the production checks against the live domain:
   - the original SEO suite: `python -I tests/visual/run_seo_checks.py <a production-built sdmc/ worktree> <out-dir> --next https://sdmc.lk`
   - Lighthouse: `python -I tests/visual/perf_compare.py <sdmc dir> <out-dir> --target live=https://sdmc.lk`
