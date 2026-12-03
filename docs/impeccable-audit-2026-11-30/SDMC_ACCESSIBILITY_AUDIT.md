Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# Accessibility audit — WCAG2.2 AA evaluation boundaries
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

**Score:8/10 for tested implementation quality, not certification.** [WCAG2.2 normative specification](https://www.w3.org/TR/WCAG22/).

## Tested results
- All21 pages: one H1/main, no observed heading gaps, duplicate IDs, missing alt attributes or unnamed controls in the guarded DOM crawl.
- Site63/63; interaction106/106 including skip link, FAQ keys, menu Escape/focus return, visible focus and form error summary/required fields; focus51/51; motion5/5.
- Normal/reduced-motion responsive each189 cases with zero failures; reduced motion reveals content and suppresses looping/long motion. No default active animation>5s or infinite loop was observed in the motion suite.
- Lighthouse accessibility100 on six sampled page/preset runs. It does not assess every success criterion, every state or actual assistive-technology use.
- Forms retain labels,hints,aria-invalid/error-summary/live status and sensitive-data warning. Synthetic tests caused no transmission or browser storage. Endpoint remains null; real server success/error is untested.

## Automated warnings versus confirmed failures
119 detector candidates across9 rules.46 low-contrast warnings are mostly static hover predictions;60 runtime states sampled. Six service-button warnings ignore the red pseudo-element behind white text. Decorative aria-hidden numbers are not meaningful reading text.21 navy-on-navy predictions lack exact selector/line0 and remain unconfirmed, not silently erased.21 dark-glow warnings identify intentional input focus rings.14 gray-on-colour stylistic flags clear AA in the sampled pair. No meaningful-text contrast failure was confirmed by the observed rendered samples; this is not exhaustive proof over every image pixel/state.

## Manual observations and remaining work
SDMC-01: late offline disclosure is a comprehension/task-effort problem even though validation works. SDMC-04: mobile contact ordering adds navigation burden. SDMC-09: small descriptor/caps readability warrants refinement, but a12–14px advisory is not itself a normative failure. The AA target-size rule is24×24px with exceptions, whereas44×44 is the enhanced threshold; under44px advisories must not be labelled AA failures automatically. [W3C target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).

CSS zoom2 screenshots on four routes only approximate zoom. Native browser-UI200% zoom, NVDA/JAWS/VoiceOver, real touch devices, Firefox/Safari and a full criterion-by-criterion manual evaluation were not run. Native browser screenshot viewport limitations and inability to inject an overlay are recorded, not treated as conformance results. HTML was inspected through parser/DOM heuristics; no formal HTML validator result is claimed.

No positive automated score should authorize removal of visible focus rings or premature WCAG compliance claims. Acceptance for a later release: preserve current guards and keyboard behavior; complete actual AT, native zoom and all relevant manual criteria; document genuine exceptions and retest every corrected component.
