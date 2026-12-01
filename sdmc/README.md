# SDMC website (source)

Static website for **S&D Management Consultants**, built from a customised copy of the Consen template.
No frameworks and no npm dependencies; requires Node.js 18+ (tested on Node 24).

```powershell
npm run build          # staging build → dist/ (noindex, robots Disallow)
npm run build:prod     # production build (strict: fails on unbuilt pages / missing assets)
npm run serve          # preview dist/ at http://localhost:8080
```

| Folder | Purpose |
|---|---|
| `src/config/` | **All content and settings** — company, contact, brand colours, navigation, services, consultants, FAQs, industries, articles, SEO, forms. Edit here, not in HTML. |
| `src/pages/` | One file per page. Starts with a `<!--@page {...} -->` JSON block (title, description, nav, breadcrumb…). `_service.html` renders all 11 service pages (from Phase 4). |
| `src/partials/`, `src/layouts/` | Shared head, top bar, header/nav, footer, breadcrumb, scripts. |
| `src/assets/` | SDMC-owned CSS/JS/images. `consen-base.css` / `consen-responsive.css` are the refactored template CSS. |
| `build/` | `build.mjs` (generator + safety checks), `template.mjs` (engine), `serve.mjs`, `asset-manifest.json` (the only template files allowed into `dist/`). |
| `tools/` | `refactor-template-css.mjs` — regenerates the refactored template CSS (overwrites hand edits). |
| `tests/` | Python Playwright checks: `visual_capture.py`, `interaction_checks.py`. |
| `dist/` | Generated, git-ignored. **The only folder ever deployed.** |

**Replacing the temporary logo / consultant photo:** drop the client files at the paths in
`src/config/brand.json` (`logo.src`, `logo.light`, `logo.icon`, favicons) and set `consultants.json → photo`.
The layout reserves fixed boxes, so no HTML changes are needed.

**Safety checks the build enforces:** valid config (6 categories, 11 services, no excluded service),
form endpoint must be `null` or a same-origin `/api/` path, no Formspree/demo strings anywhere in `dist/`,
no visible "Consen" text, exactly one `<h1>` per page, no `<img>` without `alt`, no broken internal links,
no forms posting to external URLs.

See `../docs/` for the audit, architecture, security baseline, content approvals and test reports.
