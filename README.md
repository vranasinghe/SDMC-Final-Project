# SDMC-Final-Project

S&D Management Consultants website, built with Next.js.

- `sdmc-nextjs/` — the Next.js app. See [sdmc-nextjs/README.md](sdmc-nextjs/README.md) for setup, scripts and deployment.
- `sdmc/` — the site content (`src/config`), images (`src/assets`) and page templates the app reads at build time. Edit content here.

Deployment build (static export to `sdmc-nextjs/out/`):

```bash
cd sdmc-nextjs
npm ci
SDMC_ENV=production npm run build:export
```
