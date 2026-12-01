Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# Brand and colour audit
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

**Score:8/10.** The current palette is coherent; visual monotony and hierarchy contribute more to the perceived mismatch than incompatible hue choices. Keep the user's selected colours while refining their distribution.

## Active palette and roles
| Token | Value | Purpose |
|---|---|---|
| navy | #12316B | headings,bands,corporate identity |
| navy-deep | #0B1F47 | dark surfaces/photo overlays |
| blue | #1769C2 | links,icons,focus cues |
| blue-hover | #12316B | hover state |
| red | #B82D32 | primary CTA/active choice |
| red-hover | #97242A | CTA hover |
| gold | #C6A15B | restrained emphasis on dark surfaces |
| grey | #F5F7FA | neutral section/card surface |
| white | #FFFFFF | main surfaces and text on dark |
| text | #1E293B | primary body/strong copy |
| text-muted | #64748B | supporting text on white |
| text-muted-on-grey | #5A6A80 | readable secondary text on grey |
| border | #E2E8F0 | structure/dividers |

Red consistently signals action; blue is functional; navy provides large bands/overlays; gold highlights key phrases on dark. The old60/30/8/2 balance in guidelines is a design suggestion, not a measured screen-area result. No pixel-area percentages are fabricated. The home contains many repeated dark/white bands and split-colour headings, giving similar emphasis to too many messages. Natural photos bring additional colours and are not palette errors.

## Client asset comparison
The supplied one-page letterhead was freshly rendered and its SHA256 matches the prior recorded original:42a650ccc68231115135f6765501862dd349a83c450f8e3104342c332f3f94fc. Its print-CMYK gradient rendering differs: cyan#00AEEF, deep blue#2E3092, red#ED1C24, dark red#620000, black#231F20. Those are a documented rendering, not intrinsic universal CMYK hex values. The latest user instruction restored the previous web palette; this audit does not override it or assume a new letterhead approval. Its logo artwork differs from the current temporary wordmark. SeeSDMC-07 and `evidence/client-letterhead.png`.

## Complete declaration inventory
`evidence/static-inventory.json` records510 colour-related source declarations with file,line,selector,property,value and linked/inactive status. Nine of ten source stylesheets are linked; `sdmc-letterhead.css` is retained but inactive. Generated tokens and Bootstrap are inventoried separately in coverage. Literal counts are not visible area or unique physical colours.

Target legacy oranges#ff3c00/#ff3b00 and common#f16722/#fb8a42 were not found in the active SDMC declaration inventory. Existing raster/CSS orange checks also pass. Original buyer-template files are retained; their unrelated declarations must not be treated as active website styling. Additional inherited social/blog colours exist in linked CSS but absent widgets; validate use before deletion. Intentional role aliases (blue-hover/navy) are not accidental duplicated palette colours.

| File:line | Selector | Current value | Purpose/correction |
|---|---|---|---|
| sdmc/src/assets/css/consen-base.css:262 | ::selection | #4fc1f0 | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/consen-base.css:263 | ::selection | #454545 | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/consen-base.css:1373 | li.menu-icon a | #e04b85 | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/consen-base.css:5833 | a.social-icon-color2 | linear-gradient(135deg, #b618c1 0%, #f3593d 100%) | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/consen-base.css:5836 | a.social-icon-color2 | #fff | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/sdmc-photography.css:9 | .sdmc-expertise-photo::after | linear-gradient(180deg, rgb(11 31 71 / 8%) 0%, rgb(11 31 71 / 35%) 28%, rgb(11 31 71 / 94%) 48%, var(--sdmc-navy-deep) 100%) | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/sdmc-photography.css:26 | .sdmc-hero::before | linear-gradient(90deg, var(--sdmc-navy-deep) 0%, rgb(11 31 71 / 96%) 38%, rgb(11 31 71 / 30%) 65%, rgb(11 31 71 / 5%) 100%) | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/sdmc-photography.css:42 | .sdmc-breadcrumb-area:has(.sdmc-banner-photo img)::before | rgb(11 31 71 / 88%) | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |
| sdmc/src/assets/css/sdmc-photography.css:46 | .sdmc-cta .subscribe:has(.sdmc-cta-photo img)::before | rgb(11 31 71 / 90%) | Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use. |

No confirmed meaningful-text contrast failure was established in sampled rendered states.46 detector candidates require the adjudication in the accessibility report. Gold-on-white must not become a small-text style in future changes; preserve current dark-surface role. Focus-ring glow flags are accessibility cues and must not be removed as decoration.

## Remediation and acceptance
SDMC-07 records identity authority; SDMC-08 covers live token leaks. Use `$impeccable document` and `$impeccable colorize` only in a later approved phase. Confirm one active identity, token-controlled micro-surfaces, readable selection/focus/overlay states, and complete desktop/mobile regression before replacing colours. No colours changed in this audit.
