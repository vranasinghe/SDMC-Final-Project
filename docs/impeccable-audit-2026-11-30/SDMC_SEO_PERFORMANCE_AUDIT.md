Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# SEO and performance audit
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

**Performance8/10; SEO readiness6/10.** Distinguish current preview behavior from release obligations.

## SEO metadata and indexing
21 unique titles and descriptions; title lengths37–74, descriptions90–164. Some longest titles deserve display-length refinement, not an invented hard indexing limit. Canonical/OG URLs are absolute and company-domain based; JSON-LD parses, uses organization/service/breadcrumb data and has no review/rating fabrication. No generated portrait is used in Person schema. Full page metadata/schema inventory:`evidence/seo-inventory.json`.

The actual output has `noindex,nofollow`, `robots.txt:Disallow:/`, no staging sitemap and visible unapproved legal drafts. This is deliberate. Production source contains separate robots/sitemap/draft-exclusion branches, but that build was not run because this audit cannot mutate dist. Lighthouse SEO69 is driven by is-crawlable/noindex; canonical/title/description checks otherwise pass on the sampled routes. Do not remove safeguards from preview to increase a score. Release gate R01: an approved production artifact must have the intended indexability,sitemap,canonical,schema and draft exclusions before publication. No public search ranking or Search Console status is claimed.

## Lighthouse12.6.0 — actual cached-tool runs
| Route/preset | Performance | Accessibility | SEO | LCP | CLS | TBT | Transferred payload |
|---|---|---|---|---|---|---|---|
| index.html / mobile | 92 | 100 | 69 | 3.0 s | 0.000258 | 0 ms | Total size was 797 KiB |
| index.html / desktop | 100 | 100 | 69 | 0.7 s | 0.00016 | 0 ms | Total size was 890 KiB |
| services/tax-advisory.html / mobile | 90 | 100 | 69 | 3.1 s | 0.000151 | 120 ms | Total size was 358 KiB |
| services/tax-advisory.html / desktop | 100 | 100 | 69 | 0.5 s | 0.000214 | 0 ms | Total size was 387 KiB |
| contact.html / mobile | 93 | 100 | 69 | 2.8 s | 3.9e-05 | 0 ms | Total size was 322 KiB |
| contact.html / desktop | 100 | 100 | 69 | 0.7 s | 0.000154 | 0 ms | Total size was 394 KiB |

All six best-practices scores100. Runtime errors:none. Default Lighthouse mobile simulated network/CPU settings and desktop preset; source stayed unchanged. Six local samples, not a statistical field distribution. Mobile LCP2.79–3.09s is above the2.5s good-experience target; use [LCP lab/field methodology](https://web.dev/articles/lcp). TBT is not field INP. Raw JSON,settings,commands,logs and user agent:`evidence/lighthouse/`.

## All-page unthrottled diagnostic
- mobile: all21 pages, average decoded bodies793,185 bytes, worst local LCP280ms, worst CLS0; homepage1,066,172 decoded bytes/42 requests/LCP172ms/CLS0.
- desktop: all21 pages, average decoded bodies823,553 bytes, worst local LCP184ms, worst CLS0.012; homepage1,178,140 decoded bytes/46 requests/LCP184ms/CLS0.

Those totals are decoded response bodies, not compressed wire bytes. Lighthouse total-byte-weight is a different loading/viewport method and must not be compared as identical payload. No third-party page asset hosts were observed. The original existing runner and full data are preserved under `evidence/performance/`.

## CSS/fonts/JS
11 render-blocking stylesheets,479,973 decoded bytes. Inherited Bootstrap/base/responsive account for396,993 bytes(82.7%).
| Stylesheet | Decoded bytes | Observed used rule-character fraction |
|---|---|---|
| sdmc-sections.css | 35048 | 76.49% |
| sdmc-theme.css | 26010 | 62.63% |
| bootstrap.min.css | 162264 | 3.84% |
| sdmc-responsive.css | 3538 | 28.92% |
| consen-responsive.css | 74741 | 8.57% |
| bootstrap-icons-subset.css | 4213 | 87.46% |
| sdmc-tokens.css | 1046 | 92.53% |
| consen-base.css | 159988 | 18.38% |
| sdmc-photography.css | 5277 | 93.54% |
| animate-subset.css | 2319 | 12.48% |
| fonts.css | 5529 | 0.00% |

Coverage spans all21 routes×375/1440px plus hover,FAQ,filter,mobile menu. It is not a safe deletion list: unvisited states,widths,comments,@font-face and nested rules affect the ratio. In particular fonts.css0% rule-use does not mean fonts are unused; font checks prove loading. Current JS is a single small plain-JavaScript site file rather than a framework/plugin stack; body-response measurements average18KiB JS and163KiB fonts. Source fonts are self-hosted/subsetted and use swap; no remote font import detected.

Parent Event Timing probes after a scripted FAQ click reported one interaction at120ms mobile and32ms desktop, with pointer/click entries sharing the same interaction ID. Those are two small local samples, not six independent interactions or a field INP score. Raw events and exact view state:`evidence/parent-browser-probes.json`.

SDMC-06 recommends evaluating the existing optimizer through an approved release pipeline, then measuring comparable throttled runs and mobile service/contact tasks. No optimizer,build,package install or performance fix was run during the audit.
