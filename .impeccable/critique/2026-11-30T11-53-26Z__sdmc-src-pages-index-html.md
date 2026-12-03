---
target: SDMC full website read-only design critique and UI/UX audit
total_score: 24
max_score: 36
na_heuristics: 7
p0_count: 0
p1_count: 2
target_identity: "file:C:\\Users\\LENOVO\\Downloads\\consen-finance-and-consulting-template-2026-09-06-08-56-04-utc\\sdmc\\src\\pages\\index.html"
target_fingerprint: "sha256:72db01bb258f3f3fa16bb34b027c7de073705d01fd9701135f38c6ba868cc70a"
target_path: "C:\\Users\\LENOVO\\Downloads\\consen-finance-and-consulting-template-2026-09-06-08-56-04-utc\\sdmc\\src\\pages\\index.html"
timestamp: 2026-11-30T11-53-26Z
slug: sdmc-src-pages-index-html
---
Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)

# SDMC Impeccable critique

Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

## Executive verdict

Coherent professional-services design with meaningful Sri Lankan context, but structurally category-interchangeable. Corporate red/blue/navy roles are coherent; repeated stock-template sections, ornamental geometry, initials-only consultant and generic promises prevent a distinctive SDMC identity.

The site has a dependable technical foundation and a coherent conventional palette. The missing impact is primarily editorial: too many equivalent assurances and grids, limited client-verified proof, and a conversion path that offers more than the preview can perform. Another palette swap or more animation would not resolve those causes.

**Nielsen:24/36, Acceptable(66.7%).** H7 is genuinely N/A for this persuasion surface. The applicable maximum is36, not40. **SDMC:98/150**, across15 assessed categories. Scores are expert judgements grounded in recorded observations, not external certification; all objective test coverage is listed separately. Rubric:0–2 unavailable/broken,3–4 material weakness,5–6 usable with significant gaps,7–8 strong with limits,9–10 exceptional verified execution. No category is awarded10 here.

## Nielsen usability heuristics
| # | Nielsen heuristic | Score | Evidence |
|---|---|---|---|
| 1 | Visibility of system status | 2/4 | Current navigation and breadcrumbs are clear; the offline enquiry status appears only after the fields. |
| 2 | Match with real world | 3/4 | Familiar financial-service labels and clear steps; EPF/ETF and ERP still assume familiarity. |
| 3 | User control and freedom | 3/4 | Home, service links, filter reset and 404 exits are clear; no trapping overlay observed. |
| 4 | Consistency and standards | 3/4 | Stable red CTA, blue links, navy headings, shared cards; homepage uses substantially more decorative styles. |
| 5 | Error prevention | 2/4 | Required labels, input types, limits and sensitive-data warning exist; editable preview form invites wasted effort. |
| 6 | Recognition rather than recall | 3/4 | Grouped service catalogue, audience lists, breadcrumbs and visible menu labels; eleven-service index is lengthy. |
| 7 | Flexibility and efficiency | N/A | Persuade surface; application accelerators and bulk operations genuinely inapplicable. |
| 8 | Aesthetic and minimalist design | 2/4 | Clear local hierarchy but homepage repeats many equivalent promises and card rows. |
| 9 | Error recognition and recovery | 3/4 | 404 names the problem and gives three useful exits; preview notice gives phone/email recovery. Real submission errors not tested. |
| 10 | Help and documentation | 3/4 | Specific service FAQs and preparation guidance appear in context; no need for application documentation. |

## SDMC-specific scores
| SDMC category | Score | Basis |
|---|---|---|
| Brand identity | 7/10 | Coherent corporate roles and local context; temporary logo/profile and repeated template composition reduce specificity. |
| Colour system | 8/10 | Consistent navy/blue/red/gold roles, sampled readable states; selected palette is not the main weakness. Letterhead is a separate unapproved alternative for this restored version. |
| Typography | 7/10 | Self-hosted two-family hierarchy is legible; dense uppercase breadcrumbs, repeated kicker emphasis and tiny logo descriptor reduce polish. |
| Visual hierarchy | 6/10 | Good local headings/CTAs, but too many equivalent homepage sections compete for importance. |
| Information architecture | 7/10 | Six service groups and clear breadcrumbs; seven filters and eleven secondary links add browsing cost. |
| Photography | 7/10 | 31 coherent illustrative scenes, responsive WebP and disclosure; limited firm-specific proof and a hover badge obscuring a face. |
| User experience | 5/10 | Predictable navigation; long journeys and late offline conversion disclosure waste effort. |
| Responsive design | 7/10 | No measured mechanical failures at189 combinations; service contact is still very late on phone. |
| Accessibility | 8/10 | Existing interaction106/106, focus51/51, motion5/5, semantic crawl and sampled LH100; no full AT, native zoom or cross-browser conformance proof. |
| Component consistency | 8/10 | Shared templates and controls are stable; inherited decorative families still compete. |
| Performance | 8/10 | LH mobile90–93/desktop100 and stable CLS; mobile LCP2.79–3.09s and479,973 decoded CSS bytes leave concrete improvement room. Lab only. |
| SEO readiness | 6/10 | Unique metadata/valid JSON-LD; deliberate staging noindex, absent staging sitemap and untested production output mean launch readiness is conditional. |
| Content credibility | 4/10 | Named consultant has no approved biography/qualifications; article list empty and service copy remains marked draft. |
| Forms and interactions | 4/10 | Functional validation and safety; Book wording and editable offline preview form overpromise available action. |
| Professional polish | 6/10 | A competent template adaptation that still lacks a concise, firm-specific editorial identity. |

## What works
- Red is consistently reserved for action/current choice; navy establishes corporate stability, blue supports links/headings and restrained gold lifts key phrases.
- Local-context professional imagery is visually consistent; responsive crops keep participants and work legible. AI imagery is explicitly disclosed rather than represented as staff.
- Grouped service catalogue, working mobile menu/filter/FAQ, preparation hints and three useful 404 exits make the static experience predictable.

## Five priority issues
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

Full ledger: `SDMC_PRIORITIZED_REMEDIATION_PLAN.md` contains all10 findings and acceptance criteria. Counts: P0=0, P1=2, P2=5, P3=3. P1 items are conversion/content-readiness gaps, not proven security failures or a request to activate transmissions.

## Page-by-page design polish
| Page | Design polish | Evidence-based observation |
|---|---|---|
| index.html | 6/10 | Strong first impression; repeated promises, six-card service grid, six-card audience grid and very long page dilute focus. |
| about.html | 6/10 | Clear introduction and balanced sections; large initials-only consultant profile does little to substantiate expertise. |
| services.html | 7/10 | Six labelled categories and functioning filters improve finding a service; sparse one-card rows and seven filter choices are expensive on mobile. |
| industries.html | 6/10 | Relevant service links are useful; large repeated decorative icon panels dominate six largely similar descriptions. |
| contact.html | 6/10 | Direct phone/email/address are clear; four equal cards postpone useful mobile contact methods and offline form undercuts request copy. |
| consultation.html | 4/10 | Legible form and next-step guidance; booking promise and enabled submit conflict with offline Preview state. |
| knowledge-centre.html | 5/10 | Honest empty state and ask-a-question exit; prominent navigation promises a destination containing no articles. |
| 404.html | 8/10 | Clear plain-language message and three direct recovery links; oversized decoration is the main polish issue. |
| privacy-policy.html | 4/10 | Readable draft notice and ordered sections; visibly unfinished placeholder copy is unsuitable for public trust. Scored as current preview polish, not legal adequacy. |
| terms.html | 4/10 | Readable draft layout; repeated completion badges and internal authoring instructions make it visibly unfinished. Scored as preview polish, not legal adequacy. |
| services/tax-advisory.html | 7/10 | Clear audience/scope and relevant image; generic process and mobile service index add length before contact. |
| services/auditing.html | 6/10 | Good scope caveat and readable hierarchy; confirmed qualifications remain unspecified where client confidence matters. |
| services/bookkeeping-accounting.html | 7/10 | Concrete record-keeping categories; same overly long mobile secondary navigation. |
| services/company-secretarial.html | 7/10 | Useful statutory-record and meeting-support scope; generic process and long mobile route index. |
| services/payroll-epf-etf.html | 6/10 | Relevant payroll image; long title and four-part breadcrumb create a tall mobile introduction; acronyms need first-use expansion. |
| services/business-consulting.html | 7/10 | Readable plan/review/finance steps and appropriate scene; category-interchangeable supporting promises. |
| services/investment-analysis.html | 6/10 | Clear no-guarantees caveat; actual approved scope is still vague and proof is thin. |
| services/financial-restructuring.html | 6/10 | Useful situation/option/implementation/progress structure; title and breadcrumb become cumbersome on phone. |
| services/erp-consulting.html | 7/10 | Distinct workflow scene and scope cards; product experience and actual example outcomes absent. |
| services/project-management.html | 6/10 | Scope is understandable; long title/breadcrumb and repeated process panels increase phone scroll. |
| services/employee-training.html | 7/10 | Training image conveys a different activity; practical format/deliverable detail is thin. |

These are qualitative current-preview design scores, not page-specific Lighthouse scores. All21 desktop full layouts and mobile/tablet folds were inspected. Article detail is N/A because no approved article is published. The legal drafts are scored as visible draft polish, not legal adequacy or a defect in staging.

## Cognitive load and emotional journey

Six main navigation entries plus CTA, seven filters, six service cards, six audience cards and eleven sidebar service links increase simultaneous choices. Category grouping and breadcrumbs mitigate recall. Similar blocks repeat before the conversion action. The entry is calm and capable; exploration becomes repetitive; weak firm-specific proof and empty Knowledge reduce confidence; the late offline notice weakens the ending. Clear phone/email and a helpful404 provide recovery.

### Official cognitive-load checklist

| Item | Assessment | Evidence |
|---|---|---|
| Single focus | Needs work | Repeated full-scale home decisions compete before contact. |
| Chunking | Partial | Six-service/six-audience groups are clear, but larger than the heuristic preference. |
| Grouping | Pass | Categories, cards and breadcrumbs visibly associate related content. |
| Visual hierarchy | Partial | Primary CTA is clear locally; equivalent sections flatten whole-page priority. |
| One thing at a time | Partial | Service browsing combines filters, catalogue and consultation prompts. |
| Minimal choices | Needs work | Six main entries plus CTA, seven filters and eleven secondary service links. |
| Working memory | Pass | Breadcrumbs, labels and direct contact options reduce recall. |
| Progressive disclosure | Partial | Menus/FAQs disclose; the mobile secondary service catalogue remains expanded. |

Two clear failures imply moderate cognitive-load risk under the checklist; four partial concerns need task testing rather than an automatic standards-violation label. Choice-count heuristics are not WCAG requirements.

## Persona red flags
- Individual taxpayer: ERP/EPF/ETF terminology needs context and the offline status should be known before data entry.
- SME owner: the service catalogue is useful, but home repetition and a late contextual contact action slow selection.
- Corporate decision-maker: generated working scenes are not credentials; needs the real approved capability, scope and consultant biography.
- Slow-connection mobile visitor: nearly20,000px home capture, stacked card rows and late service contact add effort; blocking CSS and2.79–3.09s sampled mobile LCP warrant optimization.
- Keyboard/screen-reader visitor: sampled keyboard operation/focus is strong; actual screen-reader and native browser-zoom testing remain outstanding. Do not equate semantic/automated passes with complete conformance.

## Deterministic and browser evidence

Source pages:0 findings across12 templates. Partials:0 with unresolved `{ root }` stylesheet warnings. Existing built output:119 candidate warnings across9 rules. Those are not119 validated bugs.

| Rule | Warnings | Interpretation |
|---|---|---|
| border-accent-on-rounded | 2 | Style candidate; no associated functional failure. |
| bounce-easing | 19 | Inherited declaration warnings; runtime motion suite passes. |
| cramped-padding | 2 | Style candidate; no associated functional failure. |
| dark-glow | 21 | Intentional accessible input focus rings; retain. |
| em-dash-overuse | 1 | Link disambiguation/copy punctuation, not a blocker. |
| gray-on-color | 14 | Stylistic heuristic; sampled colour pair clears AA. |
| low-contrast | 46 | Static/predicted states; no confirmed meaningful-text failure in sampled rendered states. 21 selector-less predictions remain unconfirmed. |
| repeated-container-text | 2 | Optional-field guidance, intentional. |
| side-tab | 12 | Style candidate; no associated functional failure. |

No reliable user-visible overlay was available. Native browser title assignment and script creation failed on its read-only evaluation API; no live-server was started. The fallback used fresh installed-Edge browser contexts, screenshots, computed layers and a guarded local crawl. Exact errors and adjudication are in `evidence/assessment-b.json`.

## Technical and performance evidence

21 pages ×9 widths=189 normal-mode checks, plus189 reduced-motion/all-content checks, zero measured failures. Crawl:233 local URLs, no missing references/broken fragments/JS exceptions. Site63/63, interaction106/106, focus51/51, motion5/5 pass; photography/original-integrity and asset/font checks pass. A native155KiB category master is an advisory; cards select smaller responsive files.

| Route/preset | Performance | Accessibility | SEO | LCP | CLS | TBT | Transferred payload |
|---|---|---|---|---|---|---|---|
| index.html / mobile | 92 | 100 | 69 | 3.0 s | 0.000258 | 0 ms | Total size was 797 KiB |
| index.html / desktop | 100 | 100 | 69 | 0.7 s | 0.00016 | 0 ms | Total size was 890 KiB |
| services/tax-advisory.html / mobile | 90 | 100 | 69 | 3.1 s | 0.000151 | 120 ms | Total size was 358 KiB |
| services/tax-advisory.html / desktop | 100 | 100 | 69 | 0.5 s | 0.000214 | 0 ms | Total size was 387 KiB |
| contact.html / mobile | 93 | 100 | 69 | 2.8 s | 3.9e-05 | 0 ms | Total size was 322 KiB |
| contact.html / desktop | 100 | 100 | 69 | 0.7 s | 0.000154 | 0 ms | Total size was 394 KiB |

All sampled Lighthouse best-practices scores100. Lighthouse12.6.0 used cached local tooling, installed Edge and default mobile simulation/desktop preset. These are localhost lab measurements, not field results. Accessibility100 on samples is not a WCAG compliance statement. SEO69 is driven by deliberate staging noindex, not proof the metadata is broken. Mobile LCP2.79–3.09s exceeds the2.5s good-experience target; production field data is unavailable. [LCP methodology](https://web.dev/articles/lcp).

## Suggested sequence for a later approved phase

1. Clarify the offline conversion before fields; make call/email the truthful primary action until endpoint approval.
2. Obtain real approved proof and confirm the chosen identity/regulated service scope.
3. Distill homepage into distinct service/proof/process/contact decisions; adapt mobile service contact placement.
4. Evaluate CSS delivery optimization with full regression coverage, then typography/image-safe-area polish.
5. Re-audit, review real devices/AT/zoom and validate an approved production build before publication.

## Limitations and approval boundaries
The review covers installed Edge and the current staging build. It is not a full WCAG certification, a legal/financial service-scope opinion or production field-performance assessment. No screen reader or real-device/cross-browser session was run. CSS zoom2 is an approximation, not a full browser-UI 200% zoom test. No formal external HTML conformance validator was available; DOM/heading/ID/name/attribute checks are not a substitute. Article detail and populated Knowledge Centre states have no approved content and were not rendered; fixture builds would alter dist and were deliberately not run. Real form success/server-error/privacy backend paths cannot be tested while endpoint is null. Production build, real hosting/CDN, robots/sitemap/indexing and regulated-service credentials require separate approved release verification. No client statistics, testimonials, identities or qualifications were invented.

## Questions for the next planning phase

1. Which priority should lead a future approved phase: **conversion clarity**, **a shorter/more distinctive homepage**, or **mobile service contact**?
2. What scope should a future plan cover: **the top three issues**, **all ten findings**, or **client proof and launch-readiness first**?
