Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# Prioritized remediation plan — recommendations only
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

Confirmed action ledger:10 expert-review findings; P0=0,P1=2,P2=5,P3=3.119 mechanical warnings are separately adjudicated and are not added as119 defects. No fixes are authorized or started by this report.

### SDMC-01 — [P1] The primary booking path asks for effort before revealing it cannot send
Pages/components: index.html, consultation.html, contact.html.
Source: `sdmc/src/partials/consultation-form.html:86`, `sdmc/src/partials/consultation-form.html:93`, `sdmc/src/pages/consultation.html:3`.
Evidence: `evidence/assessment-a/consultation_1440_full.png`, `evidence/assessment-a/consultation_375_full.png`, `evidence/assessment-a/contact_1440_full.png`.
**Observed:** Book a Consultation leads to nine editable fields plus consent; only at the bottom does Preview explain that requests are not connected. Submit was observed enabled. Calling/emailing still works, so this is not a total contact blocker.
**User impact:** Book a Consultation leads to nine editable fields plus consent; only at the bottom does Preview explain that requests are not connected. Submit was observed enabled. Calling/emailing still works, so this is not a total contact blocker.
**Recommended correction:** For this preview state, place the availability notice before fields and lead with call/email. Enable the full request flow only once a real endpoint and confirmation path are approved. Use Request a consultation consistently unless appointment booking actually exists.
**Command:** `$impeccable clarify`.
**Acceptance criteria:** Offline status is visible before the first editable field; a direct call/email path is primary until an approved endpoint exists; action language matches the actual service.
**Verification:** Review first screen and form order on desktop/mobile; repeat non-transmission/validation tests using synthetic data only.

### SDMC-02 — [P1] Firm-specific proof is weaker than the photography implies
Pages/components: about.html, services/auditing.html, services/investment-analysis.html.
Source: `sdmc/src/config/consultants.json:5`, `sdmc/src/config/consultants.json:12`, `sdmc/src/pages/about.html:124`, `sdmc/src/config/service-details.json:30`.
Evidence: `evidence/assessment-a/about_1440_full.png`, `evidence/assessment-a/services_auditing_1440_full.png`, `evidence/assessment-a/services_investment-analysis_1440_full.png`.
**Observed:** A visitor sees rich professional scenes but the actual consultant has initials and a role, with no biography or approved qualifications. Auditing refers to confirmed qualifications without naming the confirmed capability. Footer correctly discloses AI-generated photography; honesty is a strength, but it does not supply proof.
**User impact:** A visitor sees rich professional scenes but the actual consultant has initials and a role, with no biography or approved qualifications. Auditing refers to confirmed qualifications without naming the confirmed capability. Footer correctly discloses AI-generated photography; honesty is a strength, but it does not supply proof.
**Recommended correction:** Obtain and display an approved consultant biography, relevant credentials and explicit service scope. Add one factual engagement example or working-process artifact with permission. Keep the initials until a real approved portrait exists; never substitute an invented staff photo or claim.
**Command:** `$impeccable shape`.
**Acceptance criteria:** Client approves the real biography, relevant credentials and exact service scope before public release. No invented proof or generated named portrait is used.
**Verification:** Client approval record, content comparison, schema review and consultant-profile inspection.

### SDMC-03 — [P2] Homepage repeats the same reassurance in too many large sections
Pages/components: index.html.
Source: `sdmc/src/pages/index.html:104`, `sdmc/src/pages/index.html:146`, `sdmc/src/pages/index.html:182`, `sdmc/src/pages/index.html:211`, `sdmc/src/pages/index.html:249`.
Evidence: `evidence/assessment-a/index_1440_full.png`, `evidence/assessment-a/index_375_full.png`.
**Observed:** Core expertise, six services, why choose, three principles, six audiences, process and team are all separately staged before the form. Page height was 11,963px desktop, 15,858px tablet and 19,965px phone. Similar cards and stock-pattern graphics make the journey feel like a template catalogue.
**User impact:** Core expertise, six services, why choose, three principles, six audiences, process and team are all separately staged before the form. Page height was 11,963px desktop, 15,858px tablet and 19,965px phone. Similar cards and stock-pattern graphics make the journey feel like a template catalogue.
**Recommended correction:** Keep hero, one service routing section, concise approved proof, one combined approach/process section, FAQs and a direct contact action. Move detailed audience and service content to their existing destination pages. Reduce oversized decorative glyphs and repeated illustrations.
**Command:** `$impeccable distill`.
**Acceptance criteria:** An agreed shorter home journey has one clear service-routing section, one proof section and one approach section; every remaining section supports a distinct prospect decision.
**Verification:** Annotated wireframe/content map and first-time-user service/contact task; compare desktop/mobile full-page captures.

### SDMC-04 — [P2] Service contact action falls behind a complete secondary catalogue on phones
Pages/components: services/*.html.
Source: `sdmc/src/pages/_service.html:102`, `sdmc/src/pages/_service.html:105`, `sdmc/src/pages/_service.html:119`.
Evidence: `evidence/assessment-a/services_auditing_375_full.png`, `evidence/assessment-a/services_auditing_768_full.png`.
**Observed:** Below 992px the right sidebar moves after overview, scope, audiences, benefits, process and FAQ. It then shows all eleven services before Need this service. The contextual contact action arrives very late on pages around 8,600–9,000px tall on phone. Global contact remains in the menu, so there is a workaround.
**User impact:** Below 992px the right sidebar moves after overview, scope, audiences, benefits, process and FAQ. It then shows all eleven services before Need this service. The contextual contact action arrives very late on pages around 8,600–9,000px tall on phone. Global contact remains in the menu, so there is a workaround.
**Recommended correction:** Place a compact contextual call/request action directly after the overview. Collapse or relocate the full service catalogue on small screens, preserving current-page context and relevant related links.
**Command:** `$impeccable adapt`.
**Acceptance criteria:** At320–430px a contextual contact action follows the service overview, before the complete secondary service catalogue; no sticky action obscures content or keyboard focus.
**Verification:** 320/375/390/430/768px screenshot and keyboard/touch journey through each service template.

### SDMC-05 — [P2] The knowledge destination is advertised more strongly than its current value
Pages/components: index.html, knowledge-centre.html.
Source: `sdmc/src/config/articles.json:11`, `sdmc/src/pages/knowledge-centre.html:18`, `sdmc/src/pages/knowledge-centre.html:57`, `sdmc/src/pages/index.html:353`.
Evidence: `evidence/assessment-a/knowledge-centre_1440_full.png`, `evidence/assessment-a/knowledge-centre_375_fold.png`.
**Observed:** A top-level Knowledge Centre and homepage promotion imply available expertise content, but the entire destination is Articles coming soon plus seven planned-topic chips. The explicit empty state avoids deception, yet creates an avoidable emotional valley.
**User impact:** A top-level Knowledge Centre and homepage promotion imply available expertise content, but the entire destination is Articles coming soon plus seven planned-topic chips. The explicit empty state avoids deception, yet creates an avoidable emotional valley.
**Recommended correction:** Publish a small professionally reviewed starter set before promoting it prominently, or make the upcoming status clear at the navigation/promotion entry point and reduce its homepage emphasis. Keep the useful ask-a-question exit.
**Command:** `$impeccable clarify`.
**Acceptance criteria:** Every Knowledge promotion clearly signals current availability, or points to approved reviewed articles. Empty and zero-match states remain honest and useful.
**Verification:** Navigation-to-content journey, article approval flags and empty/search state tests once content exists.

### SDMC-06 — [P2] Inherited CSS dominates the render-blocking payload
Pages/components: all pages.
Source: `sdmc/src/partials/head.html:34`, `sdmc/src/assets/css/consen-base.css:1`, `sdmc/src/assets/css/consen-responsive.css:1`, `sdmc/build/asset-manifest.json:5`.
Evidence: `evidence/css-coverage.json`, `evidence/lighthouse/summary.json`, `evidence/performance/perf-critique.json`.
**Observed:** 11 active stylesheets total479,973 decoded bytes. Bootstrap162,264 + template base159,988 + template responsive74,741 =396,993 bytes. CDP observed limited used rule-character ranges across42 page/viewport runs. Mobile LH LCP is2.79–3.09s despite good overall scores.
**User impact:** More blocking requests, parsing and style work than this static site needs; slower first impression on constrained mobile devices.
**Recommended correction:** Evaluate the existing post-build CSS optimizer in an isolated approved build, preserve interaction/width safelists, bundle delivery and regression-test before changing the release pipeline. Do not delete uncovered CSS solely from one coverage run.
**Command:** `$impeccable optimize`.
**Acceptance criteria:** An explicit delivery budget and optimized release command are documented; critical styles/fonts/hover/focus/FAQ/menu remain correct at every supported width; mobile LCP improves without CLS or access regression.
**Verification:** Repeat comparable Lighthouse and network measurements on the optimized release candidate; rerun all-width and interactive regressions.

### SDMC-07 — [P2] Identity approval and visual authority need one durable record
Pages/components: all pages.
Source: `sdmc/src/config/brand.json:2`, `docs/BRAND_GUIDELINES.md:12`, `sdmc/src/assets/images/brand/sdmc-logo.svg:1`, `sdmc/src/config/consultants.json:12`.
Evidence: `evidence/letterhead-verification.json`, `evidence/client-letterhead.png`, `evidence/static-inventory.json`, `evidence/discovery.json`.
**Observed:** The live restored palette differs from the supplied letterhead conversion. The user explicitly requested the prior palette, so this is not a live CSS bug. The logo is still flagged temporary, no PRODUCT.md/DESIGN.md exists, and letterhead-specific assets/styles remain inactive.
**User impact:** Later refinements can oscillate between different interpretations of the brand, weakening consistency and increasing rework.
**Recommended correction:** Record the restored palette as the current chosen direction and obtain a definitive client-approved logo/identity decision before any future letterhead remapping. Document the shipped design and product audience in a later authorized phase.
**Command:** `$impeccable document`.
**Acceptance criteria:** One approved identity record distinguishes active palette/logo from archived alternatives; generated tokens, logo variants and social assets agree with that record.
**Verification:** Compare approval record, config, actual SVG/raster artwork and computed browser colours. Preserve archived originals.

### SDMC-08 — [P3] Some inherited micro-surfaces bypass semantic colour tokens
Pages/components: global selection and legacy selectors.
Source: `sdmc/src/assets/css/consen-base.css:250`, `sdmc/src/assets/css/consen-base.css:262`, `sdmc/src/assets/css/sdmc-photography.css:9`.
Evidence: `evidence/static-inventory.json`, `evidence/css-coverage.json`.
**Observed:** Selection uses literal#4FC1F0/#454545; overlay RGBA triples repeat deep navy rather than deriving from a shared overlay token. Inactive blog/social selectors contain additional literal shades. No target#ff3c00/#ff3b00 was found in the active SDMC source-colour inventory.
**User impact:** Small off-system details and fragile future palette changes; declarations in absent widgets are not current visible colour defects.
**Recommended correction:** Theme live selection/placeholder/overlay roles through shared tokens. Remove dead selector families only after coverage and regressions confirm they are not required.
**Command:** `$impeccable colorize`.
**Acceptance criteria:** Live custom colours have a documented semantic purpose; selection remains readable and future palette changes do not require hunting RGBA literals.
**Verification:** Select text, inspect placeholder/focus/overlay styles in desktop/mobile; static scan plus rendered regression.

### SDMC-09 — [P3] Long uppercase breadcrumbs and logo descriptor weaken small-screen reading
Pages/components: long-title service pages, shared header.
Source: `sdmc/src/assets/css/sdmc-sections.css:243`, `sdmc/src/assets/css/sdmc-sections.css:245`, `sdmc/src/partials/logo.html:1`, `sdmc/src/pages/_service.html:102`.
Evidence: `evidence/assessment-a/services_payroll-epf-etf_375_fold.png`, `evidence/assessment-a/services_financial-restructuring_375_fold.png`, `evidence/assessment-b/revealed-responsive.json`.
**Observed:** Long service titles plus a four-part uppercase breadcrumb create a large introduction on phones. The temporary logo descriptor becomes very small. Text-size advisories are readability opportunities, not automatic WCAG failures; no clipping was measured.
**User impact:** Visitors spend more screen space interpreting navigation and have less room for service-specific value.
**Recommended correction:** Reduce breadcrumb emphasis or collapse secondary ancestors visually while keeping accessible current-page context. Refine the responsive logo and use the existing Fira Sans/Rubik scale consistently.
**Command:** `$impeccable typeset`.
**Acceptance criteria:** Longest real titles remain readable at320–430px; important service content/contact is reached sooner; no heading hierarchy, zoom or focus regression.
**Verification:** Longest-title captures, actual browser zoom and assistive-technology reading-order review.

### SDMC-10 — [P3] Expertise-hover icon obscures the illustrative subject
Pages/components: index.html core expertise cards.
Source: `sdmc/src/assets/css/sdmc-photography.css:7`, `sdmc/src/assets/css/sdmc-photography.css:14`, `sdmc/src/pages/index.html:44`.
Evidence: `evidence/expertise-hover-1.png`, `evidence/expertise-hover-2.png`, `evidence/expertise-hover-3.png`.
**Observed:** The icon is intentionally retained by the user request, but its white circular badge sits over the left subject/face on the tax hover photograph. The text is readable and the hover remains functional.
**User impact:** The feature intended to add visual impact hides part of its own photo and reduces photographic polish.
**Recommended correction:** Keep the requested icon/text, but art-direct the crop or relocate/reduce the badge into a safe image area with client approval. Do not remove the requested content or generate an employee portrait.
**Command:** `$impeccable polish`.
**Acceptance criteria:** Icon, title and description remain visible while faces and main activity stay clear at default/hover/focus and all supported card widths.
**Verification:** Mouse/keyboard/touch-state screenshots using the actual generated assets; contrast and stable-dimension checks.

## R01 — conditional production-release verification (not a staging defect)
Validate an explicitly approved production artifact's robots,indexability,sitemap,canonical URLs,schema and exclusion of unapproved articles/legal pages. Current intentional noindex and absent staging sitemap must remain until that approved release. Source:`sdmc/build/build.mjs`, `sdmc/src/config/site.json`, `sdmc/src/config/articles.json`. Verify with the existing production SEO tests against that approved artifact, not by rebuilding during this read-only audit.

## Roadmap and dependencies
1. Truthful conversion:SDMC-01; use `$impeccable clarify`. Keep sending disabled; phone/email primary until a separately approved endpoint and privacy flow exist.
2. Approved proof/identity:SDMC-02/07; client must supply/approve actual biography,credentials,logo and exact service scope. Use `$impeccable shape`/`$impeccable document` after permission. Never fill gaps with invented claims.
3. Editorial/mobile hierarchy:SDMC-03/04/05; use `$impeccable distill` and `$impeccable adapt`. Preserve real content/URLs while consolidating repetition and moving contextual actions earlier.
4. Delivery and detail:SDMC-06/08/09/10; use `$impeccable optimize`, `$impeccable colorize`, `$impeccable typeset`, then `$impeccable polish`. Retain chosen palette and requested hover icon/text while resolving safe areas.
5. Re-run critique and targeted regressions; complete manual AT/native zoom/cross-browser/device and approved production release verification. No automatic publication follows an audit pass.

The user decides the priority/scope of any later implementation. Client approval is required for identity,credentials,service scope,publication/legal copy,article content,real portraits,case examples and data-transmission policy. Routine technical work still needs a new implementation instruction because this phase is read-only.
