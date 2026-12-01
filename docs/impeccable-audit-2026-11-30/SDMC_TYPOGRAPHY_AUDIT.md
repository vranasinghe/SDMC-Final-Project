Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# Typography audit
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

**Score:7/10.** The system is legible and technically efficient; stronger editorial emphasis would improve distinction more than adding another family.

## Families and delivery
Fira Sans: headings/navigation/labels, self-hosted400/500/600/700, Latin and Latin-ext subsets. Rubik: body, self-hosted variable400–600, Latin/Latin-ext. Bootstrap Icons is the local subset icon font, not body typography.11 WOFF2 source files total; family/weight/axis/file-byte inventory is in `evidence/static-inventory.json`. `font-display:swap`; Rubik Latin and Fira Sans700 Latin are preloaded. No third-party font import/request was observed. Fonts have their preserved OFL files. Existing font checks load Fira400/500/600/700 and Rubik400/600 and confirm actual H1/body families.

Active SDMC source font-family inventory found no Poppins, Saira Condensed or Roboto declarations. Buyer-template assets are separate and not evidence of live downloads. Inherited weight/size rules can remain unused; do not infer an extra font request from a declaration alone.

## Scale and rhythm
Source `sdmc-theme.css:17–24`: display36→66px, H132→50px, H226→36px, H320→24px, body16px, small14px. Body line-height1.65; hero paragraph18px/1.7 with46ch measure; hero heading1.08. Existing all-width text/heading checks found no clipping. Full declarations with selectors/lines are available in the inventory; actual sampled styles in `evidence/parent-browser-probes.json`.

## Findings
SDMC-09: four-part uppercase breadcrumbs and long service titles consume much of the phone introduction. Logo descriptor is tiny at the140/160px mobile mark. Repeated kickers and split-colour headings flatten importance across home sections. Current responsive test advisories for12–14px secondary text are not automatic WCAG failures; there is no universal minimum font-size AA criterion.

Recommend preserving Fira Sans/Rubik while simplifying repeated emphasis, adjusting longest real breadcrumb/title compositions and preparing a client-approved responsive mark. Large service copy columns should be reviewed for comfortable reading measure rather than stretched only to fill the grid. No new font download is needed to address those issues.

Acceptance: the longest actual titles, company name and key action remain readable at320/375/390/430px and native200% browser zoom; heading order is preserved; primary emphasis is obvious; no new blocking font requests or CLS regression. Verification: rendered typography captures, font network/font-face checks, native zoom and reading-order testing. Command:`$impeccable typeset`.
