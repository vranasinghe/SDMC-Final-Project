# SDMC Next.js Migration — Target Architecture

**Milestone:** M0 (audit). **Date:** 2026-12-01. **Status:** proposed, awaiting approval. Nothing in this document is implemented yet.

Related: `ROUTE_MAPPING.md` (URLs), `COMPONENT_MAPPING.md` (source → component), `SECURITY_MIGRATION.md` (CSP and headers), `MIGRATION_PLAN.md` (milestones and decisions).

## 1. Goals and constraints

| Goal | Constraint that shapes it |
|---|---|
| Visual and behavioural parity with the approved static site (Consen Landing 2 rebrand) | Reuse the SDMC CSS and markup class names. No redesign, no Tailwind, no UI framework |
| Static rendering of every public page | No database, auth, email, analytics, Server Actions or API routes in this migration |
| A path to a modular monolith later | Feature modules with explicit public APIs, and a repository layer that can later swap JSON for a database |
| Keep JSON config as the single source of truth | The 16 JSON files are read at build time, unchanged, and validated by typed schemas |
| Same or better accessibility, SEO, privacy and security | Every existing behavioural test keeps its assertion. CSP is not weakened silently |
| Keep `sdmc/` intact as the rollback | The new app lives in `sdmc-nextjs/`. `sdmc/` is never modified by the migration |

## 2. Repository layout (target)

```
<repo root>/
├── consenbuyerfile/          ← original licensed template (read-only reference; see RISK_REGISTER R-01)
├── docs/
│   └── nextjs/               ← migration documentation (this folder)
├── sdmc/                     ← CURRENT static site, unchanged; rollback option
└── sdmc-nextjs/              ← NEW Next.js app (created in M1)
    ├── package.json          ← pinned versions + package-lock.json
    ├── next.config.ts
    ├── tsconfig.json         ← "strict": true, noUncheckedIndexedAccess, path alias @/*
    ├── eslint.config.mjs     ← next/core-web-vitals + typescript + import/no-cycle + boundaries
    ├── vitest.config.ts
    ├── public/
    │   └── assets/           ← fonts, images, icons (same relative paths as sdmc/src/assets)
    ├── scripts/
    │   ├── generate-tokens.ts    ← brand.json → src/styles/generated/sdmc-tokens.css
    │   ├── check-build.ts        ← post-build guards ported from build.mjs checkDist()
    │   └── generate-redirects.ts ← host redirect file from the route table (if static export)
    ├── tests/                ← Playwright (TS) + adapters that run the existing Python suites
    └── src/
        ├── app/              ← routes only (thin): layout.tsx, page.tsx, not-found.tsx, robots.ts, sitemap.ts, …
        ├── modules/          ← feature modules (§3)
        ├── components/       ← shared, feature-agnostic UI (layout, media, faq, seo, brand, sections)
        ├── config/           ← the 16 JSON files + schema/ (Zod) + index.ts (typed, validated exports)
        ├── lib/              ← pure utilities: seo/, config/, env.ts, format.ts, html.ts
        ├── hooks/            ← client hooks: useDisclosure, useEscapeKey, useMediaQuery, …
        ├── styles/           ← SDMC CSS (ported source files) + vendor/bootstrap-4.6.2 + generated/
        └── types/            ← shared domain types inferred from the schemas
```

## 3. Feature modules

Each module is a folder with a single public entry (`index.ts`). Other code may import only from that entry, which ESLint enforces (`no-restricted-imports` / `eslint-plugin-boundaries`).

| Module | Owns | Public API (examples) | Depends on |
|---|---|---|---|
| `home` | homepage sections that exist only on the homepage (hero, expertise cards, about collage, why-choose, principles, process band) | `HomePage` | `services`, `industries`, `about` (consultant card), `knowledge-centre` (teaser), `consultation` (form), shared components |
| `about` | about page sections, consultant profile | `AboutPage`, `ConsultantCard` | shared |
| `services` | service repository (merge + related algorithm), catalogue, filter, detail page | `getAllServices`, `getServiceBySlug`, `getServiceCategories`, `ServicesCatalogue`, `ServiceDetail`, `ServiceCategoryGrid` | shared, `consultation` (CTA links only) |
| `industries` | industry repository and cards | `getIndustries`, `IndustryCards`, `IndustriesPage` | `services` (slug resolution) |
| `knowledge-centre` | article repository, list, filter, detail, teaser | `getPublishedArticles`, `getArticleBySlug`, `KnowledgeCentre`, `ArticleDetail`, `KnowledgeTeaser` | shared |
| `consultation` | form, validation, preview-mode policy | `ConsultationForm`, `validateConsultation` | `services` (select options) |
| `contact` | contact page | `ContactPage` | `consultation` |
| `legal` | draft legal pages and publishability gate | `isLegalPublishable`, `LegalPage` | shared |

**Dependency rules**
1. `app/` → `modules/*` (public entries) → `components/`, `lib/`, `hooks/`, `config/`, `types/`.
2. `components/`, `lib/`, `hooks/` **never** import from `modules/`. That keeps shared code feature-agnostic.
3. Modules may depend on each other only along the arrows in the table. `home` is a composition module and nothing depends on it.
4. No cycles. `import/no-cycle` (or `dependency-cruiser`) runs in CI from M1.
5. Config JSON is imported only by `src/config/index.ts` and repositories (server-only, guarded with the `server-only` package). Client Components receive plain props.

**Path to a modular monolith:** each module's repository functions are the seam. Today they read validated JSON at build time. Later, a module can replace its repository with a database-backed implementation and add its own route handlers under `app/api/<module>/` without touching other modules. Out of scope for M0–M10.

## 4. Rendering model

| Aspect | Decision |
|---|---|
| Router | App Router |
| Default | React Server Components. All public pages are statically pre-rendered at build time |
| Dynamic routes | `generateStaticParams` + `export const dynamicParams = false` for `/services/[slug]` and `/articles/[slug]`. Unknown params → HTTP 404 |
| Client Components | only the islands in `COMPONENT_MAPPING.md §4`: StickyHeader, MobileNav, DesktopDropdownEscape, BackToTop, Reveal, FaqAccordion, CategoryFilter, KnowledgeFilter, ConsultationForm |
| Data fetching | none at runtime. Config is imported at build time |
| Environment | `SDMC_ENV=staging|production` (same as today, default `staging`) and `SDMC_FIXTURES=1` (staging only). Parsed once in `lib/env.ts` with Zod. Production with fixtures throws |
| Output | Decision **D-1** (`MIGRATION_PLAN.md §5`): server-capable hosting with all pages static (recommended), or `output: 'export'` |

## 5. Styling architecture

The CSS cascade order is a parity requirement. Today `head.html` links, in order:

1. `assets/vendor/bootstrap/bootstrap.min.css` (4.6.2, template vendor file, MIT)
2. `bootstrap-icons-subset.css` (76 glyphs, generated)
3. `animate-subset.css` (4 effects, generated)
4. `sdmc-tokens.css` (**generated** from `brand.json`)
5. `consen-base.css` (refactored template CSS, orange → role tokens; regenerated by `tools/refactor-template-css.mjs`)
6. `sdmc-theme.css`
7. `sdmc-sections.css`
8. `consen-responsive.css`
9. `sdmc-responsive.css`
10. `sdmc-photography.css`

Plus `fonts.css` (linked before them). `sdmc-letterhead.css` exists in `src/assets/css/` and is copied to `dist/`, but **no page links it**, and it references an undefined `--sdmc-cyan` token. It is an orphan to resolve before M2 (see `RISK_REGISTER.md` R-14).

**Target:**
- Import the same files, in the same order, as global CSS from `src/app/layout.tsx`. Next.js keeps import order within a layout. A visual test pins the cascade.
- Keep the files as **source** (unminified, maintainable). Do **not** copy the production `site.min.css`. That file is a purge result tied to today's markup and would silently drop React-only states.
- Re-evaluate purging after M7 with the real component markup and interactive states (open menu, invalid field, filter states, `.sticky`, `.sdmc-reveal-pending`, `.animated`). Use the current `tools/optimise-css.py` approach (real-browser selector test with state classes kept), not a regex purger.
- `sdmc-tokens.css` is regenerated from `brand.json` by `scripts/generate-tokens.ts` (byte-identical to the current output).
- CSS Modules are not used for ported styles, because the template class names are global by design. New SDMC-only components introduced later may use CSS Modules.
- Bootstrap 4.6.2 stays (no Bootstrap 5). The BS5 utilities SDMC markup uses (`g-4`, `g-5`, `gy-5`, `text-md-end`) are defined in `sdmc-theme.css` and must stay.

## 6. Fonts, images and icons

| Asset | Today | Target | Why |
|---|---|---|---|
| Fonts | self-hosted WOFF2 (Fira Sans 400/500/600/700, Rubik variable; latin + latin-ext), `fonts.css`, 2 preloads | same files in `public/assets/fonts/`, same `fonts.css`, same 2 `<link rel="preload">` in the root layout | `next/font/local` would rename and re-subset files and change `font-family` names used by the CSS. Revisit only if a measurement shows a benefit |
| Photographs | 31 generated photographs, 115 pre-optimised WebP variants with explicit `srcset`/`sizes`/`width`/`height`, focal points, lazy loading, a hero with `fetchpriority="high"` and a mobile `<source>` | plain `<picture>`/`<img>` via `components/media/Photograph.tsx`, the same `srcset` from `photography.json`, the hero preload preserved | the assets are already optimised. `next/image` would re-encode them (server hosting) or require `unoptimized` (static export), and would change markup (wrapper, `srcset` widths) that the tests check. ESLint `@next/next/no-img-element` is disabled for this component with a documented reason |
| Decorations | recoloured template PNG/SVG under `assets/images/resource/` etc., referenced from CSS `url()` | same files in `public/assets/images/…`. CSS `url()` paths rewritten to root-absolute `/assets/...` during the M2 port | keeps the allow-list explicit |
| Icons | Bootstrap Icons subset font + CSS | same files | the build guard "every `bi-*` used exists in the subset" is ported to `check-build.ts` |

## 7. Configuration and validation

- JSON files stay byte-identical. M1 decides (decision **D-3**) whether `sdmc-nextjs` **reads `sdmc/src/config/` directly** (one source, both apps stay in sync) or **copies** them with a CI equality check. Recommendation: read directly through a path alias during the migration, so a single edit updates both sites while `sdmc/` remains the rollback.
- `src/config/schema/` holds one Zod schema per file, plus cross-file refinements that port every rule in `build.mjs → validateConfig()` (listed in `COMPONENT_MAPPING.md §6`). Validation runs at build time (`next build` fails on error) and in Vitest.
- Types are inferred from the schemas (`z.infer`), so components cannot drift from the data.
- Raw HTML in config is not supported (it isn't used today). FAQ answers that reference contact details (`{{ contact.telephone.display }}`) are resolved by a small typed interpolation helper that allows only a whitelist of contact paths. It is not a general template engine.

## 8. SEO architecture

- `lib/seo/buildMetadata.ts` produces Metadata API objects from a typed `PageMeta`: title (suffix pattern from `seo.json`), description, robots by environment and draft state, `alternates.canonical`, Open Graph (type, site name, locale `en_LK`, image 1200×630), Twitter card.
- `metadataBase = new URL('https://sdmc.lk')`.
- JSON-LD: `ProfessionalService` (home), `BreadcrumbList` (inner pages), `Service` (service pages), `Article` (approved articles only). Rendered by `components/seo/JsonLd.tsx` with `<`, `>` and `&` escaped as `<`, `>` and `&`, and with a build-time guard rejecting `aggregateRating` / `review`.
- `app/robots.ts` and `app/sitemap.ts` reproduce the current environment rules.
- `<html lang="en">` from `site.json → language`.

## 9. Testing architecture (summary; see `TEST_MATRIX.md`)

- **Type and lint:** `tsc --noEmit`, `next lint` / ESLint (including no-cycle and boundaries).
- **Unit:** Vitest for schemas, repositories, validation, JSON-LD and metadata builders, and hooks (with jsdom).
- **Build guards:** `scripts/check-build.ts` over the build output.
- **Behaviour:** the existing Python Playwright suites are pointed at the Next.js server with a `--base` URL and a route-map adapter (`.html` → extensionless). Selectors stay valid because markup classes are preserved. A Playwright TS suite is added for checks that need framework awareness (hydration, no-JS, network interception).
- **Visual:** `tests/visual_diff.py` compares Next.js captures against a Phase 8 capture of `sdmc/` taken in M0/M9 with the same widths.

## 10. Hosting-agnostic constraints

The architecture must work under both deployment options in `MIGRATION_PLAN.md §5`:
- no runtime-only features (no Middleware-dependent behaviour, no ISR, no `next/image` optimisation);
- headers and redirects defined in **one table** (`src/config/routes.ts` + `security-headers.ts`) and emitted either as `next.config` `headers()`/`redirects()` or as a host config file.
