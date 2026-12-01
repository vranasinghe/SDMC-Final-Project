# SDMC Implementation Plan

**Date:** 2026-11-28 · **Current status:** Phases 0–6 ✅ approved. Phase 7 ✅ complete, awaiting client review. **Phase 8 (SEO + performance) does not start until Phase 7 is approved.**

## 1. Milestones

Each milestone ends with a Git commit, a written report (files changed, features, issues, tests and results, remaining tasks, approvals needed) and a pause for client review.

| # | Milestone | Main output |
|---|---|---|
| 0 | Repository audit ✅ | Git baseline, 5 docs, baseline screenshots |
| 1 | Foundation + global design system ✅ | `sdmc/` scaffold, build system, config files, token CSS, refactored base CSS, shared header/footer, specimen page, tests |
| 2 | Logo, images, typography ✅ | Placeholder SVG wordmark/icon/favicon, recoloured decorations, initials avatar, font loading, OG image, industry panels, BRAND_GUIDELINES.md |
| 3 | Homepage transformation ✅ | `index.html`: Landing 2 Sections 01–14, accessible FAQ, safe consultation form |
| 4 | Service catalogue ✅ | `services.html` (filterable) + 11 `services/<slug>.html` from one template, breadcrumbs, JSON-LD |
| 5 | Remaining pages ✅ | About (incl. consultant profile; no separate consultants page), Industries, Knowledge Centre + article template, Consultation, Contact, Privacy/Terms drafts (staging only), 404 |
| 6 | Forms + interactions ✅ | Finite decorative motion (WCAG 2.2.2), animate.css subset, focus-not-obscured (2.4.11), mobile-menu focus handling, forbidden-script build guard, BACKEND_INTEGRATION_PLAN.md |
| 7 | Responsive pass ✅ | All 21 pages × 9 widths measured (0 failures); touch targets, header fit, CTA visibility, hero decorations, accessible scroll reveal (WOW.js removed) |
| 8 | SEO + performance | Metadata, schema, sitemap, robots, image optimisation, script/CSS trimming, Lighthouse measurements |
| 9 | Accessibility + QA | WCAG 2.2 AA checks, Playwright smoke suite, final docs (TEST_REPORT, BRAND_GUIDELINES, FRONTEND_ARCHITECTURE, BACKEND_INTEGRATION_PLAN, DEPLOYMENT_GUIDE) |

Milestones 1–9 correspond to brief Phases 1–12 (several brief phases are combined where they touch the same files).

## 2. Design preservation strategy

The client chose Consen Landing 2 for its visual design. The goal is **a rebrand of that design, not a redesign.**

**Kept as-is (structure and composition):**
- Section order and rhythm: light hero-adjacent cards → light about → **dark** services → light why-choose → **dark** trust band → light grid → **dark** process with coloured band → light team → **dark** FAQ + form card → light blog → coloured CTA band → **dark** footer.
- Hero: left-aligned large two-line headline with a highlighted word, supporting text, pill CTA button, organic blob shape top-left, image area right with curve line and dots.
- Feature cards overlapping the hero bottom edge, with a coloured top bar and icon on a light circle.
- About collage: geometric dark frame, coloured frame shape, badge, eyebrow + heading + checklist + CTA.
- Four-up service cards on dark background with icon, title, text and "Read More" (becomes 3×2 for six categories, same card).
- Process band: three icons on a solid coloured band with numbered steps.
- FAQ accordion beside a form card with a notched/zig-zag edge.
- Footer: four columns on a dark textured background, bottom bar with logo and copyright.
- Corner decorations (diagonal chevron stacks, dot grids, curve lines) and the eyebrow "— Label" style.
- Button shape (pill), Fira Sans headings, spacing scale and card shadows.

**Changed deliberately:**
- Orange → purpose-mapped SDMC palette. Dark navy-black sections → Corporate Navy family. Solid orange bands (process, CTA, form card) → Navy with Red CTA and a thin Gold accent line, *not* gradients.
- Decorative rasters are recoloured programmatically (same shapes, new colours) so the silhouettes stay identical. The text badge `case-shape2.png` is redrawn as an SDMC badge without demo text.
- Hero height/heading become fluid (`clamp`, `min-height`) while matching the 1440px composition.
- Demo-only elements removed: counters, star ratings, app badges, newsletter, portfolio video buttons, fake socials.

**Guard-rails:** no new gradient styles beyond the template's existing overlays, no extra card rounding (keep template radii), no new layout patterns where a Consen one exists. Every milestone compares against `docs/baseline-screenshots/` at 1440/768/375.

## 3. Detailed Phase 1 plan: foundation and global design system

### 1A. Scaffold and build system
1. Create `sdmc/` per ARCHITECTURE.md §1, with `package.json` (scripts `build`, `build:prod`, `serve`, `test`; **no dependencies**) and add `sdmc/dist/` to `.gitignore`.
2. Write `build/template.mjs` (escape-by-default engine, partials, each/if, front-matter, strict missing-variable errors).
3. Write `build/build.mjs`: clean `dist/`, load and validate config, render pages and the 11 service pages, copy assets via `asset-manifest.json`, emit robots/sitemap, run post-build checks (internal links, banned strings, one `<h1>`).
4. Write `build/serve.mjs` (static server for `dist/` on `localhost:8080`).
5. Create `asset-manifest.json` listing only the vendor files Landing 2 needs (bootstrap css, bootstrap-icons + fonts, meanmenu css/js, animate.css, jQuery, wow.js, Owl if retained) plus neutral images.

### 1B. Centralised configuration
6. Create `site.json`, `contact.json`, `brand.json`, `navigation.json`, `services.json` (6 categories + 11 services with titles, slugs, summaries; detail fields stubbed as drafts), `consultants.json`, `faqs.json` (7 questions, draft answers), `industries.json`, `articles.json` (`[]`), `seo.json`, `forms.json` (`endpoint: null`).

### 1C. Design system CSS
7. `sdmc-theme.css`: `:root` tokens generated from `brand.json` (`--sdmc-navy`, `--sdmc-navy-deep #0B1F47`, `--sdmc-blue`, `--sdmc-red`, `--sdmc-red-hover`, `--sdmc-gold`, `--sdmc-grey`, `--sdmc-text`, `--sdmc-text-muted`, `--sdmc-text-muted-on-grey #5A6A80`, `--sdmc-border`, shadows, radii matching the template, transitions); fluid type scale; `.consen-btn` variants (primary Red, secondary outline Navy/White); links; eyebrow style; cards; form controls with visible focus; skip link; `prefers-reduced-motion` block.
8. `consen-base.css`: copy template `style.css` + `theme-default.css`; replace each of the about 175 orange declarations with the token for its purpose (the mapping table in TEMPLATE_AUDIT.md §4.1); map near-black navies to navy tokens; remove the font `@import`s; strip rules for sections SDMC will not use (pricing, calendar, barfiller, etc.) only where they are verified unused.
9. `sdmc-responsive.css`: same treatment for `responsive.css` (3 orange values) and `meanmenu.min.css` override (1 value, overridden in SDMC CSS rather than editing the vendor file).

### 1D. Shared layout partials
10. `head.html` (meta, fonts with preconnect, CSS order, robots per env), `topbar.html` (Colombo 05 · +94 11 259 1359 · sandamanna@gmail.com, no hours, no socials), `header.html` (logo slot, nav from config, Services dropdown with 6 categories, active state, Book a Consultation red button), `mobile-nav.html`, `footer.html` (4 columns per brief, copyright), `scripts.html`.
11. A temporary `index.html` that renders header + footer + a design-system specimen section (buttons, headings, cards, form controls, colour swatches) to validate the system before the homepage build in Phase 3.

### 1E. Verification
12. Build passes with all checks. Playwright capture of the specimen page at 1440/768/375; zero console errors; network allow-list holds; keyboard pass through the nav; contrast spot checks.
13. Commit `Phase 1: build system, configuration and SDMC design system`, then report.

**Phase 1 non-goals:** homepage section content, service pages, images/logo (Phase 2), form logic (Phase 6).

## 4. Browser testing strategy

| Level | Tool | Browsers | When |
|---|---|---|---|
| Build checks | `build.mjs` | n/a | Every build |
| Visual capture | Python Playwright | Edge (installed); Chrome if present | Every milestone (1440/768/375, plus the full 9-width set in Milestone 7) |
| Smoke suite (13 checks from brief §18) | Python Playwright + network guard | Edge; Firefox/WebKit if `playwright install` is approved (downloads browsers, needs approval) | From Milestone 6, full run in Milestone 9 |
| Accessibility | axe-core (only if approved as a test-only download) + manual keyboard/screen-reader spot checks | Edge | Milestones 6 and 9 |
| Performance | Lighthouse via Edge DevTools or `npx lighthouse` (download needs approval) | Edge | Milestone 8 |

Limitations are recorded honestly in TEST_REPORT.md (e.g. no real iOS Safari device testing unless available).

## 5. Risks and blockers

| Risk | Impact | Mitigation |
|---|---|---|
| No licensed photography in the package | Homepage looks unfinished with grey blocks | Branded graphic placeholders now. Client decision on photos (CONTENT_APPROVAL §6) |
| No original logo | Brand identity incomplete | Placeholder wordmark in a fixed slot. Swap via `brand.json` |
| Licence terms unconfirmed | Footer credit / distribution | Keep repo private. Confirm licence (CONTENT_APPROVAL §7) |
| Service scope claims (auditing, investment) | Regulatory misrepresentation | Scoped wording, client approval required |
| `consen-base.css` refactor size (7,605 lines) | Regressions in unused areas | Only production pages are verified. Unused rules removed incrementally with visual checks |
| Header/footer markup differences between template pages | Inconsistent shared partials | One canonical header/footer from Landing 2, applied to all pages by the build |
