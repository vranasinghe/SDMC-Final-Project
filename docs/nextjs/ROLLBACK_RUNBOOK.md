# SDMC — Rollback Runbook

**Prepared in M10 (2026-12-02).** It implements `MIGRATION_PLAN.md` §5 "Rollback procedure" for the chosen host, Cloudflare Pages. **It has not been tested on a live host:** nothing is deployed (licence pending, R-01). It was tested locally (§4).

## 1. What a rollback is

Replace the Next.js site with the **original static site** (`sdmc/`), built in its production form, on the same Pages project.

- Content stays identical: both sites read `sdmc/src/config`, and the pages are pixel-identical (M9).
- What a rollback removes: the per-page CSP, the JSON-LD placement in `<body>` and the framework JavaScript.
- `sdmc/` stays buildable on `main` until the Next.js site is approved and has run for an agreed period (`MIGRATION_PLAN.md` §5, step 1).

## 2. Prepare the package (before go-live, and whenever `sdmc/` changes)

```powershell
cd sdmc-nextjs
npm run rollback:package                 # or: npm run rollback:package -- --ref <commit>
```

`scripts/rollback-package.ts` does the following:
1. Builds the original from a throwaway `git worktree` of the given commit (`sdmc/` itself is never touched).
2. Runs `node build/build.mjs --env=production` and the original CSS optimiser.
3. Writes `rollback-package/site/`: the dist, plus `_headers` with the shared security headers (HSTS, `nosniff`, referrer policy, permissions policy, `X-Frame-Options: DENY`, COOP).
4. Writes `rollback-package/MANIFEST.txt`: the source commit, the build time and the SHA-256 of every file.

Archive the folder with the release notes. It's git-ignored, so keep it outside Git, for example in the client's file store.

### Why there are no reverse redirects

The plan anticipated reverse redirects (`/about` → `/about.html`). They're **not used on Cloudflare Pages**:
- Pages serves `about.html` at `/about` and redirects `/about.html` to `/about` itself (documented Pages behaviour; to confirm on staging).
- So the migrated site's addresses keep working after a rollback without any redirect, and reverse rules would create a loop there.

On a host without that behaviour, generate reverse redirects from `src/lib/routing/redirects.ts` (each route → its `.html` page, 308).

### Why the rollback has no CSP

The original never ran under a CSP. Its photographs use inline `style` attributes (`object-position`). Adding a policy during an emergency rollback would introduce untested behaviour. The shared security headers still apply.

## 3. Roll back (repository owner, or with the owner's sign-in)

1. Decide and record the reason and the time.
2. Upload: `npx --yes wrangler@4.164.0 pages deploy rollback-package/site --project-name=<project> --branch=<production branch>`. Or use the Pages dashboard: Deployments → upload.
   - **Faster alternative:** Pages keeps earlier deployments. If a previous deployment of the original site exists, use *Rollback to this deployment* in the dashboard.
3. Verify:
   - `/`, `/about`, `/about.html` and `/services/tax-advisory` answer, showing the original pages.
   - An unknown URL gives the original 404 page.
   - The response headers include HSTS, `nosniff` and `X-Frame-Options`.
4. Production only: re-submit the sitemap in the search console if it changed. The original's canonical URLs end in `.html`; the Next.js site's don't.

## 4. Local test (M10, evidence in `evidence/m10/rollback/`)

The package was built from the M10 commit and served by the static-host emulator (`node scripts/serve-export.ts --root=rollback-package/site`). It was checked for pages, extensionless addresses, the 404 page and the headers (see the M10 report).
