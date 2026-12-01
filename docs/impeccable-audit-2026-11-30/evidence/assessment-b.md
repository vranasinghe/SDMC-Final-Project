# Assessment B — isolated technical evidence

Strictly read-only. Target `sdmc/src/pages/index.html`; slug `sdmc-src-pages-index-html`. No A findings or previous critique reports consumed. No production writes, builds, fixtures, optimization, commits, external requests, or real contact submissions.

## Deterministic scan

Installed `C:/Users/LENOVO/.agents/skills/impeccable/scripts/impeccable.cmd detect --json` ran on `sdmc/src/pages`, `sdmc/src/partials`, and the existing `sdmc/dist`. Raw stdout, stderr, and exit status are retained separately. The12 source templates produced0 findings; unresolved partial stylesheet references limit source-only colour evaluation. Existing dist scan produced119 warnings across9 rules, including inherited CSS; these are candidate alerts, not119 validated bugs.

- `border-accent-on-rounded`: 2; exact file/line/snippet list in assessment-b.json and raw JSON.
- `bounce-easing`: 19; exact file/line/snippet list in assessment-b.json and raw JSON.
- `cramped-padding`: 2; exact file/line/snippet list in assessment-b.json and raw JSON.
- `dark-glow`: 21; exact file/line/snippet list in assessment-b.json and raw JSON.
- `em-dash-overuse`: 1; exact file/line/snippet list in assessment-b.json and raw JSON.
- `gray-on-color`: 14; exact file/line/snippet list in assessment-b.json and raw JSON.
- `low-contrast`: 46; exact file/line/snippet list in assessment-b.json and raw JSON.
- `repeated-container-text`: 2; exact file/line/snippet list in assessment-b.json and raw JSON.
- `side-tab`: 12; exact file/line/snippet list in assessment-b.json and raw JSON.

## Adjudication

- 119 detector warnings are not119 bugs. Shared CSS warnings repeat across pages; line0 HTML reports cannot identify exact selector.
- 21 dark-glow alerts correspond to intentional blue input focus ring: sdmc-theme.css:264-269. Accessibility focus cue, not a defect.
- 19 bounce-easing alerts reference inherited template CSS. Runtime motion suite adjudicates actual animation activity; do not infer active infinite movement from declarations.
- 46 low-contrast: 45 static hover-state predictions plus1 pale decorative number. 60 actual hover states sampled.6 white-on-#f6f5f5 service buttons are false positives: red ::before is painted behind white text (home-service-hover.png); helper ancestor-only contrast also misses pseudo-elements. Footer logo no-text anchor also yields meaningless1:1.
- The #CBD5E1 service numbers are aria-hidden decorative numbers; service titles carry actual meaning. Not a meaningful-text contrast failure.
- 21 identical #12316b-on-#12316b predictions were not reproduced in sampled actual nav/CTA states. Do not declare all impossible; scanner supplies no selector at line0, so exact mapping is a limitation.
- gray-on-color(14) is a style heuristic: #B1B2B4 on#0B1F47 exceeds AA contrast, not a contrast failure.
- repeated-container-text(2) flags5 optional labels: intentional form field guidance.
- side-tab(12), border-accent-on-rounded(2), cramped-padding(2), em-dash-overuse(1) are style heuristics, not functional/accessibility failures by themselves; no associated overflow/clipping observed.
- Disabled sending, preview notices, unapproved legal/article content, staging noindex, and direct404.html200 are deliberate scope controls. Missing URLs actually return404.

## Browser and coverage

Fresh native IAB tab observed the homepage. Both title mutation and script-element creation preflight failed in the documented read-only evaluation surface. Exact errors are in JSON. Per Impeccable fallback flow, live-server was not started and no overlay was injected, so no user-visible overlay is claimed. Purpose-built existing Edge/Playwright QA then ran with a request guard blocking nonlocal and non-GET traffic.

21 built pages and233 unique local HTML/image/srcset/font/CSS/JS references were inspected; no missing refs or broken fragments. Every built page has one H1 and one main; no duplicate IDs, heading-level gaps, absent alt attributes, or unnamed controls were found. Actual top-level and nested missing paths return styled404 responses; direct404.html returns200 as expected. No JS exceptions in independent crawl.

Representative homepage, catalogue, consultation and tax-detail pages have desktop1440/mobile375 screenshots and CSS zoom2 screenshots. Zoom is a browser-zoom approximation and must not be reported as full browser UI zoom verification.60 hover states sampled; pseudo-element compositing limitation is explicitly adjudicated.

## Existing suites

- responsive: exit0. ADVISORY targetsAdvisory: 308 unique (see report); ADVISORY textAdvisory: 350 unique (see report)
- site: exit0. ; 63/63 checks passed
- interaction: exit0. ; 106/106 checks passed
- focus: exit0. ; 51/51 checks passed
- motion: exit0. ; 5/5 checks passed
- photography: exit0.   "failures": []; }
- asset: exit0. WARN assets/images/sdmc/categories/category-tax-compliance.webp: 155 KB (optimise in Phase 11); asset checks: passed
- Additional reduced-motion all-content responsive pass: 189 cases; 0 failures. This complements the normal-mode suite by exposing pending reveal content without editing DOM or source.

## Limits and cleanup

No screen-reader assistive-technology run. Contrast helper computes ancestor background colours and misses pseudo-elements/background imagery, so apparent low readings require screenshot/computed-layer adjudication. Exhaustive interactive hover/focus state verification on every21 pages was not attempted. Responsive script checks visible loaded content and sticky header: opacity-zero pending reveal blocks are skipped until revealed, and its post-scroll second probe contributes header measurements only. Thus189 passing cases are not an exhaustive full-scroll responsive-layout certification. Motion suite separately scrolls all pages. CSS unused/conflict inventory and sequential performance benchmarks belong to parent. Owned Playwright browsers and the native IAB tab are closed. No critique visualization server was started; localhost8080 is intentionally left running. Evidence scripts/results/screenshots are deliberate audit artifacts, not temp files.

