# Assessment A — Independent design review

Coherent professional-services design with meaningful Sri Lankan context, but structurally category-interchangeable. Corporate red/blue/navy roles are coherent; repeated stock-template sections, ornamental geometry, initials-only consultant and generic promises prevent a distinctive SDMC identity.

## Method and coverage

Every route desktop full layout and mobile/tablet fold visually inspected. Representative full responsive views: homepage desktop; consultation phone; auditing phone/tablet; filtered services phone. Desktop service full layouts inspected in purpose-made contact sheets. Not a pixel-by-pixel review of every responsive full capture.

Fresh native IAB tab first; native mobile screenshot canvas unreliable, so fallback to installed Edge/Python Playwright. Existing capture utility stalled after desktop/tablet home and was interrupted; replacement bounded read-only capture completed.

Final captures used reduced-motion preference so scroll-reveal content stayed visible and capture was stable.

## Nielsen health

**24/36 — Acceptable (66.7%).** H7 is N/A on this persuasion surface.

- **Visibility of system status: 2** — Current navigation and breadcrumbs are clear; the offline enquiry status appears only after the fields.
- **Match with real world: 3** — Familiar financial-service labels and clear steps; EPF/ETF and ERP still assume familiarity.
- **User control and freedom: 3** — Home, service links, filter reset and 404 exits are clear; no trapping overlay observed.
- **Consistency and standards: 3** — Stable red CTA, blue links, navy headings, shared cards; homepage uses substantially more decorative styles.
- **Error prevention: 2** — Required labels, input types, limits and sensitive-data warning exist; editable preview form invites wasted effort.
- **Recognition rather than recall: 3** — Grouped service catalogue, audience lists, breadcrumbs and visible menu labels; eleven-service index is lengthy.
- **Flexibility and efficiency: N/A** — Persuade surface; application accelerators and bulk operations genuinely inapplicable.
- **Aesthetic and minimalist design: 2** — Clear local hierarchy but homepage repeats many equivalent promises and card rows.
- **Error recognition and recovery: 3** — 404 names the problem and gives three useful exits; preview notice gives phone/email recovery. Real submission errors not tested.
- **Help and documentation: 3** — Specific service FAQs and preparation guidance appear in context; no need for application documentation.

## Category scores

Brand identity: 7, Colour system: 8, Typography: 7, Visual hierarchy: 6, Information architecture: 7, Photography: 7, User experience: 5, Responsive design: 7, Accessibility: unassessed, Component consistency: 8, Performance: unassessed, SEO readiness: unassessed, Content credibility: 4, Forms and interactions: 4, Professional polish: 6

Independent subtotal: **76/120** across12 assessable design categories. Do not present as a /150 total.

## Strengths

- Red is consistently reserved for action/current choice; navy establishes corporate stability, blue supports links/headings and restrained gold lifts key phrases.
- Local-context professional imagery is visually consistent; responsive crops keep participants and work legible. AI imagery is explicitly disclosed rather than represented as staff.
- Grouped service catalogue, working mobile menu/filter/FAQ, preparation hints and three useful 404 exits make the static experience predictable.

## Priority findings

### [P1] The primary booking path asks for effort before revealing it cannot send

Book a Consultation leads to nine editable fields plus consent; only at the bottom does Preview explain that requests are not connected. Submit was observed enabled. Calling/emailing still works, so this is not a total contact blocker.

Source: sdmc/src/partials/consultation-form.html:86, sdmc/src/partials/consultation-form.html:93, sdmc/src/pages/consultation.html:3

Evidence: assessment-a/consultation_1440_full.png, assessment-a/consultation_375_full.png, assessment-a/contact_1440_full.png

Action: For this preview state, place the availability notice before fields and lead with call/email. Enable the full request flow only once a real endpoint and confirmation path are approved. Use Request a consultation consistently unless appointment booking actually exists.

Suggested command: $impeccable clarify

### [P1] Firm-specific proof is weaker than the photography implies

A visitor sees rich professional scenes but the actual consultant has initials and a role, with no biography or approved qualifications. Auditing refers to confirmed qualifications without naming the confirmed capability. Footer correctly discloses AI-generated photography; honesty is a strength, but it does not supply proof.

Source: sdmc/src/config/consultants.json:5, sdmc/src/config/consultants.json:12, sdmc/src/pages/about.html:124, sdmc/src/config/service-details.json:30

Evidence: assessment-a/about_1440_full.png, assessment-a/services_auditing_1440_full.png, assessment-a/services_investment-analysis_1440_full.png

Action: Obtain and display an approved consultant biography, relevant credentials and explicit service scope. Add one factual engagement example or working-process artifact with permission. Keep the initials until a real approved portrait exists; never substitute an invented staff photo or claim.

Suggested command: $impeccable shape

### [P2] Homepage repeats the same reassurance in too many large sections

Core expertise, six services, why choose, three principles, six audiences, process and team are all separately staged before the form. Page height was 11,963px desktop, 15,858px tablet and 19,965px phone. Similar cards and stock-pattern graphics make the journey feel like a template catalogue.

Source: sdmc/src/pages/index.html:104, sdmc/src/pages/index.html:146, sdmc/src/pages/index.html:182, sdmc/src/pages/index.html:211, sdmc/src/pages/index.html:249

Evidence: assessment-a/index_1440_full.png, assessment-a/index_375_full.png

Action: Keep hero, one service routing section, concise approved proof, one combined approach/process section, FAQs and a direct contact action. Move detailed audience and service content to their existing destination pages. Reduce oversized decorative glyphs and repeated illustrations.

Suggested command: $impeccable distill

### [P2] Service contact action falls behind a complete secondary catalogue on phones

Below 992px the right sidebar moves after overview, scope, audiences, benefits, process and FAQ. It then shows all eleven services before Need this service. The contextual contact action arrives very late on pages around 8,600–9,000px tall on phone. Global contact remains in the menu, so there is a workaround.

Source: sdmc/src/pages/_service.html:102, sdmc/src/pages/_service.html:105, sdmc/src/pages/_service.html:119

Evidence: assessment-a/services_auditing_375_full.png, assessment-a/services_auditing_768_full.png

Action: Place a compact contextual call/request action directly after the overview. Collapse or relocate the full service catalogue on small screens, preserving current-page context and relevant related links.

Suggested command: $impeccable adapt

### [P2] The knowledge destination is advertised more strongly than its current value

A top-level Knowledge Centre and homepage promotion imply available expertise content, but the entire destination is Articles coming soon plus seven planned-topic chips. The explicit empty state avoids deception, yet creates an avoidable emotional valley.

Source: sdmc/src/config/articles.json:11, sdmc/src/pages/knowledge-centre.html:18, sdmc/src/pages/knowledge-centre.html:57, sdmc/src/pages/index.html:353

Evidence: assessment-a/knowledge-centre_1440_full.png, assessment-a/knowledge-centre_375_fold.png

Action: Publish a small professionally reviewed starter set before promoting it prominently, or make the upcoming status clear at the navigation/promotion entry point and reduce its homepage emphasis. Keep the useful ask-a-question exit.

Suggested command: $impeccable clarify

## Page-by-page professional polish

Qualitative design polish out of10; current preview state. All listed pages visually inspected, not performance measurements.

- **index.html — 6/10:** Strong first impression; repeated promises, six-card service grid, six-card audience grid and very long page dilute focus.
- **about.html — 6/10:** Clear introduction and balanced sections; large initials-only consultant profile does little to substantiate expertise.
- **services.html — 7/10:** Six labelled categories and functioning filters improve finding a service; sparse one-card rows and seven filter choices are expensive on mobile.
- **industries.html — 6/10:** Relevant service links are useful; large repeated decorative icon panels dominate six largely similar descriptions.
- **contact.html — 6/10:** Direct phone/email/address are clear; four equal cards postpone useful mobile contact methods and offline form undercuts request copy.
- **consultation.html — 4/10:** Legible form and next-step guidance; booking promise and enabled submit conflict with offline Preview state.
- **knowledge-centre.html — 5/10:** Honest empty state and ask-a-question exit; prominent navigation promises a destination containing no articles.
- **404.html — 8/10:** Clear plain-language message and three direct recovery links; oversized decoration is the main polish issue.
- **privacy-policy.html — 4/10:** Readable draft notice and ordered sections; visibly unfinished placeholder copy is unsuitable for public trust. Scored as current preview polish, not legal adequacy.
- **terms.html — 4/10:** Readable draft layout; repeated completion badges and internal authoring instructions make it visibly unfinished. Scored as preview polish, not legal adequacy.
- **services/tax-advisory.html — 7/10:** Clear audience/scope and relevant image; generic process and mobile service index add length before contact.
- **services/auditing.html — 6/10:** Good scope caveat and readable hierarchy; confirmed qualifications remain unspecified where client confidence matters.
- **services/bookkeeping-accounting.html — 7/10:** Concrete record-keeping categories; same overly long mobile secondary navigation.
- **services/company-secretarial.html — 7/10:** Useful statutory-record and meeting-support scope; generic process and long mobile route index.
- **services/payroll-epf-etf.html — 6/10:** Relevant payroll image; long title and four-part breadcrumb create a tall mobile introduction; acronyms need first-use expansion.
- **services/business-consulting.html — 7/10:** Readable plan/review/finance steps and appropriate scene; category-interchangeable supporting promises.
- **services/investment-analysis.html — 6/10:** Clear no-guarantees caveat; actual approved scope is still vague and proof is thin.
- **services/financial-restructuring.html — 6/10:** Useful situation/option/implementation/progress structure; title and breadcrumb become cumbersome on phone.
- **services/erp-consulting.html — 7/10:** Distinct workflow scene and scope cards; product experience and actual example outcomes absent.
- **services/project-management.html — 6/10:** Scope is understandable; long title/breadcrumb and repeated process panels increase phone scroll.
- **services/employee-training.html — 7/10:** Training image conveys a different activity; practical format/deliverable detail is thin.

## Cognitive-load checklist

- **wall_of_options:** Partial failure: six main nav items plus CTA, seven service filters, six service cards, six audience cards, eleven sidebar service links. Grouping mitigates the service index.
- **memory_bridge:** Pass: breadcrumb/category and repeated phone/email reduce recall; no multi-step data-entry flow.
- **hidden_navigation:** Pass with caveat: mobile menu labels clear once opened, but primary contact hidden until menu opened on service details.
- **jargon_barrier:** Partial failure: ERP and EPF/ETF appear before expansion; first-timers must translate.
- **visual_noise_floor:** Failure at page level: repeated patterned graphics, cards, badges, photos and split-colour headlines compete for sustained attention.
- **inconsistent_pattern:** Mostly pass: shared controls consistent. Preview-specific action meaning conflicts with Book wording.
- **multi_task_demand:** Partial failure: services intro combines seven filters, category browsing and consultation guidance.
- **context_switch:** Partial failure: important suitability proof still requires a call; actual scope/credentials not provided on page.

## Emotional journey

- Entry peak: large, calm navy hero and recognisable local professional scene feel capable and approachable.
- Exploration valley: serial promises and repeated grids slow discovery; imagery supplies warmth but little verifiable differentiation.
- Decision valley: consultant initials, vague confirmed scope and empty Knowledge Centre weaken confidence before sharing requirements.
- Conversion valley: booking language and long editable form end in an offline Preview notice. Direct phone/email provide recovery.
- Error ending: 404 is comparatively confident and helpful, with clear next destinations.

## Persona red flags

- **Alex:** Can use contact links/menu/filter quickly, but complete service index and long process repetition slow comparison; offline form causes unnecessary work. Application shortcuts are not a relevant requirement here.
- **Jordan:** Clear Book CTA attracts first-time visitor, but Preview explanation is late; EPF/ETF and ERP labels assume knowledge, and auditing scope remains ambiguous.
- **Sam:** Visible labels and readable heading structure are positive. Tiny logo descriptor and dense uppercase breadcrumbs are visual-readability concerns; keyboard/screen-reader/contrast compliance not established by A. Initial Tab attempt did not produce reliable focus evidence; do not infer a failure.
- **Riley:** Preview form is enabled despite offline notice, and legal drafts visibly contain completion instructions. No real or synthetic form submission was made; refresh/data retention/error network behaviour untested.
- **Casey:** Phone hero CTAs and menu rows are large. Consultation form stacks many fields; offline availability appears after them. Service contact box follows eleven secondary links; no persistent direct call control in the phone header.

## Minor observations

- All eleven service pages share the same safe layout; appropriate reuse, but scope and outcomes should create meaningful differences.
- Services desktop has very sparse one/two-card rows; mobile uses excessive space before first actual service and between repeated blocks.
- Long service titles plus four-part uppercase breadcrumbs produce tall phone heroes but no clipping was observed.
- Industries route uses a large photo then six large abstract icon panels; the panels communicate less than their area warrants.
- Legal drafts clearly identify their status. Their presence in preview is not itself a legal violation; public launch readiness requires separate review.
- No colour-remapping recommendation: current red/blue direction is coherent. Biggest opportunity is editorial compression and verified proof.

## Questions to consider

- What verifiable fact should a prospect remember about SDMC after five seconds?
- Which sections materially change a prospect's decision to call?
- Would calling or requesting a callback be a more truthful primary action until submission is live?

## Limits and handoff

- **routes:** 21
- **sizes:** [1440, 768, 375]
- **screenshots:** 126
- **inspection:** Every route desktop full layout and mobile/tablet fold visually inspected. Representative full responsive views: homepage desktop; consultation phone; auditing phone/tablet; filtered services phone. Desktop service full layouts inspected in purpose-made contact sheets. Not a pixel-by-pixel review of every responsive full capture.
- **runtime:** Fresh native IAB tab first; native mobile screenshot canvas unreliable, so fallback to installed Edge/Python Playwright. Existing capture utility stalled after desktop/tablet home and was interrupted; replacement bounded read-only capture completed.
- **reduced_motion:** Final captures used reduced-motion preference so scroll-reveal content stayed visible and capture was stable.
- **overflow:** 0px recorded at all63 route/width combinations. Not proof of all breakpoints or zoom states.
- **interactions:** Mobile menu open, Accounting & Auditing service filter, FAQ expand inspected. Submit enabled observed. No form values entered, no form submit, no article fixtures, no real external requests intentionally triggered.
- **uninspected:** Article detail route not published because article list empty; no populated or filtered Knowledge article state available. Real booking success/network error, screen reader and 200% zoom not tested.
- **cleanup:** Own native tab closed and viewport reset; own Playwright browsers closed; existing localhost server left running. Temporary scripts removed.