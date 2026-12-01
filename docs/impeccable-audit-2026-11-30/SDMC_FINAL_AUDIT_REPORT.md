Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# Final SDMC audit report
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

## Executive conclusion
The site is technically dependable and visually coherent, but still reads as a high-quality recoloured Consen adaptation. Its weakest points are firm-specific proof and the conversion contract, followed by editorial repetition and mobile contact order. More photos/animation or an arbitrary palette change would leave those causes intact. Preserve the useful architecture and selected colours; focus a later approved phase on those actual decisions.

Nielsen24/36(66.7%,Acceptable), H7 N/A. SDMC98/150 across15 assessed categories. P0=0; P1=2; P2=5; P3=3. These are bounded expert judgements, not certifications. Complete scores/evidence and every priority's acceptance criteria appear in the critique and remediation plan.

## Deliverables
- [SDMC_IMPECCABLE_CRITIQUE.md](SDMC_IMPECCABLE_CRITIQUE.md)
- [SDMC_BRAND_AND_COLOUR_AUDIT.md](SDMC_BRAND_AND_COLOUR_AUDIT.md)
- [SDMC_TYPOGRAPHY_AUDIT.md](SDMC_TYPOGRAPHY_AUDIT.md)
- [SDMC_IMAGE_ASSET_AUDIT.md](SDMC_IMAGE_ASSET_AUDIT.md)
- [SDMC_RESPONSIVE_AUDIT.md](SDMC_RESPONSIVE_AUDIT.md)
- [SDMC_ACCESSIBILITY_AUDIT.md](SDMC_ACCESSIBILITY_AUDIT.md)
- [SDMC_SEO_PERFORMANCE_AUDIT.md](SDMC_SEO_PERFORMANCE_AUDIT.md)
- [SDMC_PAGE_BY_PAGE_SCORECARD.md](SDMC_PAGE_BY_PAGE_SCORECARD.md)
- [SDMC_PRIORITIZED_REMEDIATION_PLAN.md](SDMC_PRIORITIZED_REMEDIATION_PLAN.md)
- [SDMC_FINAL_AUDIT_REPORT.md](SDMC_FINAL_AUDIT_REPORT.md)

## Architecture/discovery
Dependency-free Node>=18 static generator, escaped HTML partials,JSON config,Bootstrap4.6.2 CSS,subset Bootstrap Icons, self-hosted Fira Sans/Rubik and plain JavaScript.21 current preview pages, six categories,11 services,zero approved articles.12 source templates; `_service.html` expands11 routes; `_article.html` is source-only until approved content exists. Original buyer template is preserved under consenbuyerfile; only whitelist assets and sdmc/src assets enter dist. docs contains roughly199MB of earlier audit/screenshot material and is not the deployable site. Correct existing commands:`npm run build` then`npm run serve` fromsdmc; neither build nor fixture regeneration was executed in this audit. Existing server8080 was reused and left running.

No AGENTS.md,PRODUCT.md or DESIGN.md was found in the checked project/ancestor paths. Context tool mistakenly reports no visual implementation despite the concrete HTML target; actual code/rendered evidence was used. No context/config repair was performed. Installed v4.7.0 skill/reference was the methodology; no skill update performed.

## Verification ledger
- A:21 routes×3 sizes,126 captures; every desktop full layout and responsive fold inspected; representative complete responsive layouts manually reviewed.
- B:189 normal +189 reduced-motion all-content responsive cases,zero measured failures;233 local URL crawl; no observed missing asset,broken fragment,JS exception,duplicate ID,missing alt,heading gap or unnamed control.
- Existing site63/63,interaction106/106,focus51/51,motion5/5,photography/integrity and asset/font suites pass. One155KiB native-image advisory.
- Detector:source pages0,partials0 with unresolved template stylesheet warnings;dist119 candidates across9 rules, adjudicated with false-positive/unconfirmed/style-only distinctions.
- Native overlay injection unavailable(read-only title/script API); no user-visible overlay or live-server claimed. Both assessment browsers closed; existing user preview remains.
- Lighthouse six valid runs:mobile performance90–93,desktop100; sampled accessibility/best-practices100;SEO69 due intentional noindex. Mobile LCP2.79–3.09s; no field-data claim.
- Source/build/dist hash verification: 535 unchanged files; added/removed/modified production files:0/0/0. Detailed proof:`evidence/read-only-verification.json`.

## Approval requirements and untested areas
The review covers installed Edge and the current staging build. It is not a full WCAG certification, a legal/financial service-scope opinion or production field-performance assessment. No screen reader or real-device/cross-browser session was run. CSS zoom2 is an approximation, not a full browser-UI 200% zoom test. No formal external HTML conformance validator was available; DOM/heading/ID/name/attribute checks are not a substitute. Article detail and populated Knowledge Centre states have no approved content and were not rendered; fixture builds would alter dist and were deliberately not run. Real form success/server-error/privacy backend paths cannot be tested while endpoint is null. Production build, real hosting/CDN, robots/sitemap/indexing and regulated-service credentials require separate approved release verification. No client statistics, testimonials, identities or qualifications were invented.

## Evidence index
`evidence/discovery.json`: branch/commit/tree/routes/dependencies/guidance. `context.txt`: one context run. `assessment-a.*`: independent design findings/scores; `assessment-a/`:126 screenshots. `assessment-b.*` and`assessment-b/`:raw scans,adjudication,crawl,viewport/keyboard/form/motion results,screenshots. `static-inventory.json`:510 colour declarations,font/image inventories. `css-coverage.json`:bounded rule-use coverage. `letterhead-verification.json` and`client-letterhead.png`:original-client-asset comparison. `seo-inventory.json`:current staging metadata/schema. `lighthouse/`:six raw reports,logs,commands,settings. `performance/`:all-page unthrottled measurements. `parent-browser-probes.json`:rendered styles,section heights,small interaction samples; `expertise-hover-*.png`:badge/photo safe area. Official snapshot/trend status are reported in final chat after persistence, not claimed in advance here.

## Closing planning questions
1. For a later approved phase, prioritize **conversion clarity**, **a shorter/more distinctive homepage**, or **mobile service contact**?
2. Scope that later plan to **the top three issues**, **all ten findings**, or **client proof and release readiness first**?

Audit ends here. No implementation work is started.
