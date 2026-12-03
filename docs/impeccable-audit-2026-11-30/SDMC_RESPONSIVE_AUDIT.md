Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# Responsive audit
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

**Score:7/10.** Mechanical reliability is strong; mobile journey length remains a meaningful design issue.

## Actual coverage
21 pages at320,375,390,430,768,1024,1280,1440,1920px:189 normal-mode cases, zero measured failures. A second independent189-case reduced-motion run makes all reveal blocks naturally visible and also has zero failures. It covers overflow,clipping,overlap,minimum-target/text,image and header checks. A separately captured all21 routes at1440/768/375,126 fold/full images. Every desktop full layout and mobile/tablet fold was inspected; not every responsive full image was inspected pixel by pixel.

Evidence:`evidence/assessment-b/responsive/responsive-report.json` (actual directory listed in B artifacts if runner used another nested name), `evidence/assessment-b/revealed-responsive.json`, `evidence/assessment-a/` and `evidence/assessment-b/`. See `evidence/assessment-b.md` for exact suite provenance. Normal run has308 target-height and350 small-text advisories across page/width combinations; these are repeated advisory instances, not658 unique failing components.

## User-impact observations
SDMC-03: home capture height11,963px desktop,15,858px tablet,19,965px phone before the inspected FAQ state changed. Height varies with viewport/expanded content. Parent probe after an FAQ click records a different height and is explicitly not the same capture state. This is a repetition/attention issue despite zero overflow.

SDMC-04: service sidebar moves below the entire article below992px; the contact card follows all11 service links. A corporate visitor can still use global navigation, but contextual conversion is unnecessarily distant. SDMC-09: long uppercase breadcrumbs and service titles make a tall phone introduction. Services one/two-card desktop rows and six large abstract industry panels have disproportionate empty area.

The hero intentionally separates text and a subject crop below992px; subjects remain visible in the reviewed views. Hover/focus expertise remains keyboard-operable; touch visitors retain whole-card links without needing photo reveal to understand the action. No stretched content photos were established.

## Acceptance for later fixes
Preserve the zero-failure structural baseline at all9 widths, simplify repetitive home decisions, move service contact after overview, and review the longest actual service titles and zoomed layouts. Test actual mobile devices/orientations and native browser zoom before claiming comprehensive responsive accessibility. No responsive CSS was changed here.
