"""Synthesize independent read-only assessments and actual diagnostic evidence."""
import collections,json,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[3]; OUT=ROOT/'docs/impeccable-audit-2026-11-30'; E=OUT/'evidence'
def read(name): return json.loads((E/name).read_text(encoding='utf-8-sig'))
A=read('assessment-a.json'); B=read('assessment-b.json'); static=read('static-inventory.json'); discovery=read('discovery.json'); seo=read('seo-inventory.json'); coverage=read('css-coverage.json'); lh=read('lighthouse/summary.json'); perf=read('performance/perf-critique.json'); preserved=read('read-only-verification.json')
METHOD='Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)'
INTRO=f'''Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `{discovery['branch']}`; baseline commit: `{discovery['commit']}`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.
'''
LIMITS='''The review covers installed Edge and the current staging build. It is not a full WCAG certification, a legal/financial service-scope opinion or production field-performance assessment. No screen reader or real-device/cross-browser session was run. CSS zoom2 is an approximation, not a full browser-UI 200% zoom test. No formal external HTML conformance validator was available; DOM/heading/ID/name/attribute checks are not a substitute. Article detail and populated Knowledge Centre states have no approved content and were not rendered; fixture builds would alter dist and were deliberately not run. Real form success/server-error/privacy backend paths cannot be tested while endpoint is null. Production build, real hosting/CDN, robots/sitemap/indexing and regulated-service credentials require separate approved release verification. No client statistics, testimonials, identities or qualifications were invented.'''
SCORES=dict(A['categories']); SCORES.update({'Accessibility':8,'Performance':8,'SEO readiness':6})
score_reasons={
'Brand identity':'Coherent corporate roles and local context; temporary logo/profile and repeated template composition reduce specificity.',
'Colour system':'Consistent navy/blue/red/gold roles, sampled readable states; selected palette is not the main weakness. Letterhead is a separate unapproved alternative for this restored version.',
'Typography':'Self-hosted two-family hierarchy is legible; dense uppercase breadcrumbs, repeated kicker emphasis and tiny logo descriptor reduce polish.',
'Visual hierarchy':'Good local headings/CTAs, but too many equivalent homepage sections compete for importance.',
'Information architecture':'Six service groups and clear breadcrumbs; seven filters and eleven secondary links add browsing cost.',
'Photography':'31 coherent illustrative scenes, responsive WebP and disclosure; limited firm-specific proof and a hover badge obscuring a face.',
'User experience':'Predictable navigation; long journeys and late offline conversion disclosure waste effort.',
'Responsive design':'No measured mechanical failures at189 combinations; service contact is still very late on phone.',
'Accessibility':'Existing interaction106/106, focus51/51, motion5/5, semantic crawl and sampled LH100; no full AT, native zoom or cross-browser conformance proof.',
'Component consistency':'Shared templates and controls are stable; inherited decorative families still compete.',
'Performance':'LH mobile90–93/desktop100 and stable CLS; mobile LCP2.79–3.09s and479,973 decoded CSS bytes leave concrete improvement room. Lab only.',
'SEO readiness':'Unique metadata/valid JSON-LD; deliberate staging noindex, absent staging sitemap and untested production output mean launch readiness is conditional.',
'Content credibility':'Named consultant has no approved biography/qualifications; article list empty and service copy remains marked draft.',
'Forms and interactions':'Functional validation and safety; Book wording and editable offline preview form overpromise available action.',
'Professional polish':'A competent template adaptation that still lacks a concise, firm-specific editorial identity.'}
findings=[]
for i,item in enumerate(A['priority_issues'],1):
 findings.append(dict(id=f'SDMC-{i:02}',severity=item['severity'],title=item['title'],pages={'A1':['index.html','consultation.html','contact.html'],'A2':['about.html','services/auditing.html','services/investment-analysis.html'],'A3':['index.html'],'A4':['services/*.html'],'A5':['index.html','knowledge-centre.html']}[item['id']],locations=item['source'],evidence=['evidence/assessment-a/'+p for p in item['evidence']],observation=item['why'],impact=item['why'],recommendation=item['fix'],command=item['command'],acceptance={1:'Offline status is visible before the first editable field; a direct call/email path is primary until an approved endpoint exists; action language matches the actual service.',2:'Client approves the real biography, relevant credentials and exact service scope before public release. No invented proof or generated named portrait is used.',3:'An agreed shorter home journey has one clear service-routing section, one proof section and one approach section; every remaining section supports a distinct prospect decision.',4:'At320–430px a contextual contact action follows the service overview, before the complete secondary service catalogue; no sticky action obscures content or keyboard focus.',5:'Every Knowledge promotion clearly signals current availability, or points to approved reviewed articles. Empty and zero-match states remain honest and useful.'}[i],verification={1:'Review first screen and form order on desktop/mobile; repeat non-transmission/validation tests using synthetic data only.',2:'Client approval record, content comparison, schema review and consultant-profile inspection.',3:'Annotated wireframe/content map and first-time-user service/contact task; compare desktop/mobile full-page captures.',4:'320/375/390/430/768px screenshot and keyboard/touch journey through each service template.',5:'Navigation-to-content journey, article approval flags and empty/search state tests once content exists.'}[i]))
extras=[
dict(id='SDMC-06',severity='P2',title='Inherited CSS dominates the render-blocking payload',pages=['all pages'],locations=['sdmc/src/partials/head.html:34','sdmc/src/assets/css/consen-base.css:1','sdmc/src/assets/css/consen-responsive.css:1','sdmc/build/asset-manifest.json:5'],evidence=['evidence/css-coverage.json','evidence/lighthouse/summary.json','evidence/performance/perf-critique.json'],observation='11 active stylesheets total479,973 decoded bytes. Bootstrap162,264 + template base159,988 + template responsive74,741 =396,993 bytes. CDP observed limited used rule-character ranges across42 page/viewport runs. Mobile LH LCP is2.79–3.09s despite good overall scores.',impact='More blocking requests, parsing and style work than this static site needs; slower first impression on constrained mobile devices.',recommendation='Evaluate the existing post-build CSS optimizer in an isolated approved build, preserve interaction/width safelists, bundle delivery and regression-test before changing the release pipeline. Do not delete uncovered CSS solely from one coverage run.',command='$impeccable optimize',acceptance='An explicit delivery budget and optimized release command are documented; critical styles/fonts/hover/focus/FAQ/menu remain correct at every supported width; mobile LCP improves without CLS or access regression.',verification='Repeat comparable Lighthouse and network measurements on the optimized release candidate; rerun all-width and interactive regressions.'),
dict(id='SDMC-07',severity='P2',title='Identity approval and visual authority need one durable record',pages=['all pages'],locations=['sdmc/src/config/brand.json:2','docs/BRAND_GUIDELINES.md:12','sdmc/src/assets/images/brand/sdmc-logo.svg:1','sdmc/src/config/consultants.json:12'],evidence=['evidence/letterhead-verification.json','evidence/client-letterhead.png','evidence/static-inventory.json','evidence/discovery.json'],observation='The live restored palette differs from the supplied letterhead conversion. The user explicitly requested the prior palette, so this is not a live CSS bug. The logo is still flagged temporary, no PRODUCT.md/DESIGN.md exists, and letterhead-specific assets/styles remain inactive.',impact='Later refinements can oscillate between different interpretations of the brand, weakening consistency and increasing rework.',recommendation='Record the restored palette as the current chosen direction and obtain a definitive client-approved logo/identity decision before any future letterhead remapping. Document the shipped design and product audience in a later authorized phase.',command='$impeccable document',acceptance='One approved identity record distinguishes active palette/logo from archived alternatives; generated tokens, logo variants and social assets agree with that record.',verification='Compare approval record, config, actual SVG/raster artwork and computed browser colours. Preserve archived originals.'),
dict(id='SDMC-08',severity='P3',title='Some inherited micro-surfaces bypass semantic colour tokens',pages=['global selection and legacy selectors'],locations=['sdmc/src/assets/css/consen-base.css:250','sdmc/src/assets/css/consen-base.css:262','sdmc/src/assets/css/sdmc-photography.css:9'],evidence=['evidence/static-inventory.json','evidence/css-coverage.json'],observation='Selection uses literal#4FC1F0/#454545; overlay RGBA triples repeat deep navy rather than deriving from a shared overlay token. Inactive blog/social selectors contain additional literal shades. No target#ff3c00/#ff3b00 was found in the active SDMC source-colour inventory.',impact='Small off-system details and fragile future palette changes; declarations in absent widgets are not current visible colour defects.',recommendation='Theme live selection/placeholder/overlay roles through shared tokens. Remove dead selector families only after coverage and regressions confirm they are not required.',command='$impeccable colorize',acceptance='Live custom colours have a documented semantic purpose; selection remains readable and future palette changes do not require hunting RGBA literals.',verification='Select text, inspect placeholder/focus/overlay styles in desktop/mobile; static scan plus rendered regression.'),
dict(id='SDMC-09',severity='P3',title='Long uppercase breadcrumbs and logo descriptor weaken small-screen reading',pages=['long-title service pages','shared header'],locations=['sdmc/src/assets/css/sdmc-sections.css:243','sdmc/src/assets/css/sdmc-sections.css:245','sdmc/src/partials/logo.html:1','sdmc/src/pages/_service.html:102'],evidence=['evidence/assessment-a/services_payroll-epf-etf_375_fold.png','evidence/assessment-a/services_financial-restructuring_375_fold.png','evidence/assessment-b/revealed-responsive.json'],observation='Long service titles plus a four-part uppercase breadcrumb create a large introduction on phones. The temporary logo descriptor becomes very small. Text-size advisories are readability opportunities, not automatic WCAG failures; no clipping was measured.',impact='Visitors spend more screen space interpreting navigation and have less room for service-specific value.',recommendation='Reduce breadcrumb emphasis or collapse secondary ancestors visually while keeping accessible current-page context. Refine the responsive logo and use the existing Fira Sans/Rubik scale consistently.',command='$impeccable typeset',acceptance='Longest real titles remain readable at320–430px; important service content/contact is reached sooner; no heading hierarchy, zoom or focus regression.',verification='Longest-title captures, actual browser zoom and assistive-technology reading-order review.'),
dict(id='SDMC-10',severity='P3',title='Expertise-hover icon obscures the illustrative subject',pages=['index.html core expertise cards'],locations=['sdmc/src/assets/css/sdmc-photography.css:7','sdmc/src/assets/css/sdmc-photography.css:14','sdmc/src/pages/index.html:44'],evidence=['evidence/expertise-hover-1.png','evidence/expertise-hover-2.png','evidence/expertise-hover-3.png'],observation='The icon is intentionally retained by the user request, but its white circular badge sits over the left subject/face on the tax hover photograph. The text is readable and the hover remains functional.',impact='The feature intended to add visual impact hides part of its own photo and reduces photographic polish.',recommendation='Keep the requested icon/text, but art-direct the crop or relocate/reduce the badge into a safe image area with client approval. Do not remove the requested content or generate an employee portrait.',command='$impeccable polish',acceptance='Icon, title and description remain visible while faces and main activity stay clear at default/hover/focus and all supported card widths.',verification='Mouse/keyboard/touch-state screenshots using the actual generated assets; contrast and stable-dimension checks.')]
findings+=extras
counts=collections.Counter(f['severity'] for f in findings)
def write(name,text): (OUT/name).write_text(text.strip()+'\n',encoding='utf-8')
def table(head,rows): return '| '+' | '.join(head)+' |\n|'+'|'.join('---' for _ in head)+'|\n'+'\n'.join('| '+' | '.join(str(x).replace('|','/').replace('\n',' ') for x in row)+' |' for row in rows)
def finding_md(f):
 return '\n'.join([f"### {f['id']} — [{f['severity']}] {f['title']}",f"Pages/components: {', '.join(f['pages'])}.",f"Source: {', '.join('`'+p+'`' for p in f['locations'])}.",f"Evidence: {', '.join('`'+p+'`' for p in f['evidence'])}.",'**Observed:** '+f['observation'],'**User impact:** '+f['impact'],'**Recommended correction:** '+f['recommendation'],'**Command:** `'+f['command']+'`.','**Acceptance criteria:** '+f['acceptance'],'**Verification:** '+f['verification'],''])
HEUR=table(['#','Nielsen heuristic','Score','Evidence'],[(i,h['name'],'N/A' if h['score'] is None else f"{h['score']}/4",h['evidence']) for i,h in enumerate(A['heuristics'],1)])
CATS=table(['SDMC category','Score','Basis'],[(k,f'{v}/10',score_reasons[k]) for k,v in SCORES.items()])
PAGES=table(['Page','Design polish','Evidence-based observation'],[(p['route'],f"{p['polish']}/10",p['reason']) for p in A['pages']])
DETECT=table(['Rule','Warnings','Interpretation'],[(k,v['count'], {'low-contrast':'Static/predicted states; no confirmed meaningful-text failure in sampled rendered states. 21 selector-less predictions remain unconfirmed.','dark-glow':'Intentional accessible input focus rings; retain.','bounce-easing':'Inherited declaration warnings; runtime motion suite passes.','gray-on-color':'Stylistic heuristic; sampled colour pair clears AA.','repeated-container-text':'Optional-field guidance, intentional.','em-dash-overuse':'Link disambiguation/copy punctuation, not a blocker.'}.get(k,'Style candidate; no associated functional failure.')) for k,v in B['detector']['dist']['rules'].items()])
LH=table(['Route/preset','Performance','Accessibility','SEO','LCP','CLS','TBT','Transferred payload'],[(r['route']+' / '+r['preset'],r['scores']['performance'],r['scores']['accessibility'],r['scores']['seo'],r['metrics']['largest-contentful-paint']['display'],round(r['metrics']['cumulative-layout-shift']['value'],6),r['metrics']['total-blocking-time']['display'],r['metrics']['total-byte-weight']['display']) for r in lh['runs']])
top=[findings[i-1] for i in [1,2,3,4,6]]
critique=f'''{METHOD}

# SDMC Impeccable critique

{INTRO}
## Executive verdict

{A['design_specificity']}

The site has a dependable technical foundation and a coherent conventional palette. The missing impact is primarily editorial: too many equivalent assurances and grids, limited client-verified proof, and a conversion path that offers more than the preview can perform. Another palette swap or more animation would not resolve those causes.

**Nielsen:24/36, Acceptable(66.7%).** H7 is genuinely N/A for this persuasion surface. The applicable maximum is36, not40. **SDMC:98/150**, across15 assessed categories. Scores are expert judgements grounded in recorded observations, not external certification; all objective test coverage is listed separately. Rubric:0–2 unavailable/broken,3–4 material weakness,5–6 usable with significant gaps,7–8 strong with limits,9–10 exceptional verified execution. No category is awarded10 here.

## Nielsen usability heuristics
{HEUR}

## SDMC-specific scores
{CATS}

## What works
'''+ '\n'.join('- '+s for s in A['strengths'])+f'''

## Five priority issues
'''+ '\n'.join(finding_md(f) for f in top)+f'''
Full ledger: `SDMC_PRIORITIZED_REMEDIATION_PLAN.md` contains all10 findings and acceptance criteria. Counts: P0={counts['P0']}, P1={counts['P1']}, P2={counts['P2']}, P3={counts['P3']}. P1 items are conversion/content-readiness gaps, not proven security failures or a request to activate transmissions.

## Page-by-page design polish
{PAGES}

These are qualitative current-preview design scores, not page-specific Lighthouse scores. All21 desktop full layouts and mobile/tablet folds were inspected. Article detail is N/A because no approved article is published. The legal drafts are scored as visible draft polish, not legal adequacy or a defect in staging.

## Cognitive load and emotional journey

Six main navigation entries plus CTA, seven filters, six service cards, six audience cards and eleven sidebar service links increase simultaneous choices. Category grouping and breadcrumbs mitigate recall. Similar blocks repeat before the conversion action. The entry is calm and capable; exploration becomes repetitive; weak firm-specific proof and empty Knowledge reduce confidence; the late offline notice weakens the ending. Clear phone/email and a helpful404 provide recovery.

## Persona red flags
- Individual taxpayer: ERP/EPF/ETF terminology needs context and the offline status should be known before data entry.
- SME owner: the service catalogue is useful, but home repetition and a late contextual contact action slow selection.
- Corporate decision-maker: generated working scenes are not credentials; needs the real approved capability, scope and consultant biography.
- Slow-connection mobile visitor: nearly20,000px home capture, stacked card rows and late service contact add effort; blocking CSS and2.79–3.09s sampled mobile LCP warrant optimization.
- Keyboard/screen-reader visitor: sampled keyboard operation/focus is strong; actual screen-reader and native browser-zoom testing remain outstanding. Do not equate semantic/automated passes with complete conformance.

## Deterministic and browser evidence

Source pages:0 findings across12 templates. Partials:0 with unresolved `{{ root }}` stylesheet warnings. Existing built output:119 candidate warnings across9 rules. Those are not119 validated bugs.

{DETECT}

No reliable user-visible overlay was available. Native browser title assignment and script creation failed on its read-only evaluation API; no live-server was started. The fallback used fresh installed-Edge browser contexts, screenshots, computed layers and a guarded local crawl. Exact errors and adjudication are in `evidence/assessment-b.json`.

## Technical and performance evidence

21 pages ×9 widths=189 normal-mode checks, plus189 reduced-motion/all-content checks, zero measured failures. Crawl:233 local URLs, no missing references/broken fragments/JS exceptions. Site63/63, interaction106/106, focus51/51, motion5/5 pass; photography/original-integrity and asset/font checks pass. A native155KiB category master is an advisory; cards select smaller responsive files.

{LH}

All sampled Lighthouse best-practices scores100. Lighthouse12.6.0 used cached local tooling, installed Edge and default mobile simulation/desktop preset. These are localhost lab measurements, not field results. Accessibility100 on samples is not a WCAG compliance statement. SEO69 is driven by deliberate staging noindex, not proof the metadata is broken. Mobile LCP2.79–3.09s exceeds the2.5s good-experience target; production field data is unavailable. [LCP methodology](https://web.dev/articles/lcp).

## Suggested sequence for a later approved phase

1. Clarify the offline conversion before fields; make call/email the truthful primary action until endpoint approval.
2. Obtain real approved proof and confirm the chosen identity/regulated service scope.
3. Distill homepage into distinct service/proof/process/contact decisions; adapt mobile service contact placement.
4. Evaluate CSS delivery optimization with full regression coverage, then typography/image-safe-area polish.
5. Re-audit, review real devices/AT/zoom and validate an approved production build before publication.

## Limitations and approval boundaries
{LIMITS}

## Questions for the next planning phase

1. Which priority should lead a future approved phase: **conversion clarity**, **a shorter/more distinctive homepage**, or **mobile service contact**?
2. What scope should a future plan cover: **the top three issues**, **all ten findings**, or **client proof and launch-readiness first**?
'''
write('SDMC_IMPECCABLE_CRITIQUE.md',critique)
palette_rows=[]
purposes={'navy':'headings,bands,corporate identity','navy-deep':'dark surfaces/photo overlays','blue':'links,icons,focus cues','blue-hover':'hover state','red':'primary CTA/active choice','red-hover':'CTA hover','gold':'restrained emphasis on dark surfaces','grey':'neutral section/card surface','white':'main surfaces and text on dark','text':'primary body/strong copy','text-muted':'supporting text on white','text-muted-on-grey':'readable secondary text on grey','border':'structure/dividers'}
for k,v in static['palette'].items(): palette_rows.append((k,v,purposes.get(k,'see role mapping')))
significant=[c for c in static['colourDeclarations'] if c['linkedInCurrentBuild'] and (c['selector']=='::selection' or ('sdmc-photography.css' in c['file'] and 'rgb(' in c['value']) or c['selector'] in ['li.menu-icon a','a.social-icon-color2'])]
write('SDMC_BRAND_AND_COLOUR_AUDIT.md',f'''{METHOD}
# Brand and colour audit
{INTRO}
**Score:8/10.** The current palette is coherent; visual monotony and hierarchy contribute more to the perceived mismatch than incompatible hue choices. Keep the user's selected colours while refining their distribution.

## Active palette and roles
{table(['Token','Value','Purpose'],palette_rows)}

Red consistently signals action; blue is functional; navy provides large bands/overlays; gold highlights key phrases on dark. The old60/30/8/2 balance in guidelines is a design suggestion, not a measured screen-area result. No pixel-area percentages are fabricated. The home contains many repeated dark/white bands and split-colour headings, giving similar emphasis to too many messages. Natural photos bring additional colours and are not palette errors.

## Client asset comparison
The supplied one-page letterhead was freshly rendered and its SHA256 matches the prior recorded original:42a650ccc68231115135f6765501862dd349a83c450f8e3104342c332f3f94fc. Its print-CMYK gradient rendering differs: cyan#00AEEF, deep blue#2E3092, red#ED1C24, dark red#620000, black#231F20. Those are a documented rendering, not intrinsic universal CMYK hex values. The latest user instruction restored the previous web palette; this audit does not override it or assume a new letterhead approval. Its logo artwork differs from the current temporary wordmark. SeeSDMC-07 and `evidence/client-letterhead.png`.

## Complete declaration inventory
`evidence/static-inventory.json` records510 colour-related source declarations with file,line,selector,property,value and linked/inactive status. Nine of ten source stylesheets are linked; `sdmc-letterhead.css` is retained but inactive. Generated tokens and Bootstrap are inventoried separately in coverage. Literal counts are not visible area or unique physical colours.

Target legacy oranges#ff3c00/#ff3b00 and common#f16722/#fb8a42 were not found in the active SDMC declaration inventory. Existing raster/CSS orange checks also pass. Original buyer-template files are retained; their unrelated declarations must not be treated as active website styling. Additional inherited social/blog colours exist in linked CSS but absent widgets; validate use before deletion. Intentional role aliases (blue-hover/navy) are not accidental duplicated palette colours.

{table(['File:line','Selector','Current value','Purpose/correction'],[(c['file']+':'+str(c['line']),c['selector'],c['value'],'Overlay/selection or inherited widget; normalize to semantic roles after confirming rendered use.') for c in significant])}

No confirmed meaningful-text contrast failure was established in sampled rendered states.46 detector candidates require the adjudication in the accessibility report. Gold-on-white must not become a small-text style in future changes; preserve current dark-surface role. Focus-ring glow flags are accessibility cues and must not be removed as decoration.

## Remediation and acceptance
SDMC-07 records identity authority; SDMC-08 covers live token leaks. Use `$impeccable document` and `$impeccable colorize` only in a later approved phase. Confirm one active identity, token-controlled micro-surfaces, readable selection/focus/overlay states, and complete desktop/mobile regression before replacing colours. No colours changed in this audit.
''')
write('SDMC_TYPOGRAPHY_AUDIT.md',f'''{METHOD}
# Typography audit
{INTRO}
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
''')
asset_rows=[]
manifest=json.loads((ROOT/'docs/image-audit/04-asset-manifest.json').read_text())
for a in manifest['assets']:
 native=a.get('dimensions'); proposed='Generate only after real placement/content approval' if not a['generationSource'] else '1920×1080 native if high-DPR hero softness is confirmed' if a['assetId']=='hero-business-consultation' else '1120×1400 or larger native4:5 with safe badge area' if '/expertise/' in a['replacementPath'] else '1920×640 native3:1; quiet text area; retain until a replacement is justified' if '/banners/' in a['replacementPath'] or a['assetId'].endswith('background') else '1200×900 native4:3 for cards; retain current adequate master' if '/categories/' in a['replacementPath'] else '1600×1200 native4:3; retain current master unless closer review justifies replacement'
 priority='P3 composition' if '/expertise/' in a['replacementPath'] else 'Review/retain' if a['generationSource'] else 'Pending; no replacement needed now'
 asset_rows.append((a['assetId'],a['intendedPage'],str(native),a.get('fileSize'),proposed,priority))
write('SDMC_IMAGE_ASSET_AUDIT.md',f'''{METHOD}
# Image and visual-asset audit
{INTRO}
**Score:7/10.**31 generated illustrative photographs,115 WebP masters/derivatives, nine prompt-ready future assets. No replacement image was generated during the audit. Existing integrity checks confirm292 original assets preserved. The current built library has208 image files/8,052,288 bytes; this is disk/library size, not one-page network weight.

## Provenance and authenticity
Source `docs/image-audit/04-asset-manifest.json` contains generation prompts,paths,source hashes,dimensions,size,approval and focal positions. Generated assets remain pending client approval. Footer discloses illustrative AI activity; none is assigned to the named consultant or Person structured data. Consultant uses genuine neutral initials while photo/bio/qualifications are absent. No new stock licence was fabricated. Original template/brand licensing and client approval still require the original business records; this audit is not a copyright licence clearance.

## Optimization and composition
Primary hero:1664×936 native WebP with768×576 mobile crop, eager/high priority. Typical home/category/service masters1448×1086; banner masters1671×557; expertise1120×1400. Responsive source sets/dimensions/sizes, object-fit and below-fold lazy loading are implemented.31 scenes are distinct by file/hash; similar recurring generated appearances are not verified real identities. No obvious major anatomy defect was established in reviewed captures; a human/editorial review at original resolution is still required, not a guarantee that every pixel is artifact-free.

Native category-tax-compliance is158,912 bytes(155KiB), above the existing150KiB advisory; smaller card derivatives normally load. The one exact duplicate built-image hash group is slider/banner.jpg and banner2.jpg, retained template backgrounds. Not31 duplicate generated photos. Some retained originals and inactive letterhead assets are copied but not directly referenced by current markup. The static unused list also misses OG meta-content references; do not delete it blindly.

SDMC-10 is visually confirmed: a white icon badge covers the left subject in tax hover. Keep the user-requested icon/text and move it to a safe photo area or art-direct the crop. A larger native hero can be considered after high-DPR review; artificial upscaling is not a substitute. Suitable SVG industry graphics/icons should remain unless their size/placement—not their format—is the issue.

## Replacement/review inventory
{table(['Asset','Intended placement','Current master dimensions','Master bytes','Recommended specification/direction','Priority'],asset_rows)}

Each existing scene should retain realistic local-context activity, neutral daylight and no embedded claims/confidential text. Client portrait/logo approval takes precedence over invented replacements. Empty Knowledge article assets remain pending until reviewed content exists. Safe-area screenshots:`evidence/expertise-hover-1.png` through3; complete visual library:`evidence/current-photography-contact-sheet.jpg`. Commands:`$impeccable adapt` for crops and `$impeccable polish` for safe areas, after approval.
''')
write('SDMC_RESPONSIVE_AUDIT.md',f'''{METHOD}
# Responsive audit
{INTRO}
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
''')
write('SDMC_ACCESSIBILITY_AUDIT.md',f'''{METHOD}
# Accessibility audit — WCAG2.2 AA evaluation boundaries
{INTRO}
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
''')
perf_lines=[]
for device in ['mobile','desktop']:
 rows=[v for k,v in perf.items() if k.endswith('@'+device)]; home=perf['index.html@'+device]
 perf_lines.append(f"- {device}: all{len(rows)} pages, average decoded bodies{sum(v['total'] for v in rows)/len(rows):,.0f} bytes, worst local LCP{max(v['lcpMs'] for v in rows)}ms, worst CLS{max(v['cls'] for v in rows)}; homepage{home['total']:,} decoded bytes/{home['requests']} requests/LCP{home['lcpMs']}ms/CLS{home['cls']}.")
cssrows=[(r['url'].split('/')[-1],r['totalBytes'],f"{r['observedUsedFraction']*100:.2f}%") for r in coverage['stylesheets']]
write('SDMC_SEO_PERFORMANCE_AUDIT.md',f'''{METHOD}
# SEO and performance audit
{INTRO}
**Performance8/10; SEO readiness6/10.** Distinguish current preview behavior from release obligations.

## SEO metadata and indexing
21 unique titles and descriptions; title lengths37–74, descriptions90–164. Some longest titles deserve display-length refinement, not an invented hard indexing limit. Canonical/OG URLs are absolute and company-domain based; JSON-LD parses, uses organization/service/breadcrumb data and has no review/rating fabrication. No generated portrait is used in Person schema. Full page metadata/schema inventory:`evidence/seo-inventory.json`.

The actual output has `noindex,nofollow`, `robots.txt:Disallow:/`, no staging sitemap and visible unapproved legal drafts. This is deliberate. Production source contains separate robots/sitemap/draft-exclusion branches, but that build was not run because this audit cannot mutate dist. Lighthouse SEO69 is driven by is-crawlable/noindex; canonical/title/description checks otherwise pass on the sampled routes. Do not remove safeguards from preview to increase a score. Release gate R01: an approved production artifact must have the intended indexability,sitemap,canonical,schema and draft exclusions before publication. No public search ranking or Search Console status is claimed.

## Lighthouse12.6.0 — actual cached-tool runs
{LH}

All six best-practices scores100. Runtime errors:none. Default Lighthouse mobile simulated network/CPU settings and desktop preset; source stayed unchanged. Six local samples, not a statistical field distribution. Mobile LCP2.79–3.09s is above the2.5s good-experience target; use [LCP lab/field methodology](https://web.dev/articles/lcp). TBT is not field INP. Raw JSON,settings,commands,logs and user agent:`evidence/lighthouse/`.

## All-page unthrottled diagnostic
'''+ '\n'.join(perf_lines)+f'''

Those totals are decoded response bodies, not compressed wire bytes. Lighthouse total-byte-weight is a different loading/viewport method and must not be compared as identical payload. No third-party page asset hosts were observed. The original existing runner and full data are preserved under `evidence/performance/`.

## CSS/fonts/JS
11 render-blocking stylesheets,479,973 decoded bytes. Inherited Bootstrap/base/responsive account for396,993 bytes(82.7%).
{table(['Stylesheet','Decoded bytes','Observed used rule-character fraction'],cssrows)}

Coverage spans all21 routes×375/1440px plus hover,FAQ,filter,mobile menu. It is not a safe deletion list: unvisited states,widths,comments,@font-face and nested rules affect the ratio. In particular fonts.css0% rule-use does not mean fonts are unused; font checks prove loading. Current JS is a single small plain-JavaScript site file rather than a framework/plugin stack; body-response measurements average18KiB JS and163KiB fonts. Source fonts are self-hosted/subsetted and use swap; no remote font import detected.

Parent Event Timing probes after a scripted FAQ click reported one interaction at120ms mobile and32ms desktop, with pointer/click entries sharing the same interaction ID. Those are two small local samples, not six independent interactions or a field INP score. Raw events and exact view state:`evidence/parent-browser-probes.json`.

SDMC-06 recommends evaluating the existing optimizer through an approved release pipeline, then measuring comparable throttled runs and mobile service/contact tasks. No optimizer,build,package install or performance fix was run during the audit.
''')
write('SDMC_PAGE_BY_PAGE_SCORECARD.md',f'''{METHOD}
# Page-by-page scorecard
{INTRO}
All21 actual built routes were reviewed at desktop with tablet/mobile fold captures. Scores are independent design-polish judgements, not automatic accessibility/performance grades. Lighthouse was sampled only on home,tax service and contact; all other pages have no individual Lighthouse score. Article detail/populated Knowledge states are N/A because no approved article exists. Legal drafts are not assessed for legal adequacy.

{PAGES}

## Whole-site categories
{CATS}

Total98/150 across15 assessable categories; Nielsen24/36 with H7 N/A. The12 independent visual categories retain Assessment A's76/120; parent added Accessibility8,Performance8,SEO readiness6 from B/diagnostics with limitations. No untested category receives an arbitrary score.

Evidence: `evidence/assessment-a/` for all126 captures, `assessment-a.json` for score provenance and `assessment-b.json` for technical coverage. Individual page observations should drive local improvements rather than a complete framework rewrite.
''')
write('SDMC_PRIORITIZED_REMEDIATION_PLAN.md',f'''{METHOD}
# Prioritized remediation plan — recommendations only
{INTRO}
Confirmed action ledger:10 expert-review findings; P0=0,P1=2,P2=5,P3=3.119 mechanical warnings are separately adjudicated and are not added as119 defects. No fixes are authorized or started by this report.

'''+ '\n'.join(finding_md(f) for f in findings)+f'''
## R01 — conditional production-release verification (not a staging defect)
Validate an explicitly approved production artifact's robots,indexability,sitemap,canonical URLs,schema and exclusion of unapproved articles/legal pages. Current intentional noindex and absent staging sitemap must remain until that approved release. Source:`sdmc/build/build.mjs`, `sdmc/src/config/site.json`, `sdmc/src/config/articles.json`. Verify with the existing production SEO tests against that approved artifact, not by rebuilding during this read-only audit.

## Roadmap and dependencies
1. Truthful conversion:SDMC-01; use `$impeccable clarify`. Keep sending disabled; phone/email primary until a separately approved endpoint and privacy flow exist.
2. Approved proof/identity:SDMC-02/07; client must supply/approve actual biography,credentials,logo and exact service scope. Use `$impeccable shape`/`$impeccable document` after permission. Never fill gaps with invented claims.
3. Editorial/mobile hierarchy:SDMC-03/04/05; use `$impeccable distill` and `$impeccable adapt`. Preserve real content/URLs while consolidating repetition and moving contextual actions earlier.
4. Delivery and detail:SDMC-06/08/09/10; use `$impeccable optimize`, `$impeccable colorize`, `$impeccable typeset`, then `$impeccable polish`. Retain chosen palette and requested hover icon/text while resolving safe areas.
5. Re-run critique and targeted regressions; complete manual AT/native zoom/cross-browser/device and approved production release verification. No automatic publication follows an audit pass.

The user decides the priority/scope of any later implementation. Client approval is required for identity,credentials,service scope,publication/legal copy,article content,real portraits,case examples and data-transmission policy. Routine technical work still needs a new implementation instruction because this phase is read-only.
''')
files=['SDMC_IMPECCABLE_CRITIQUE.md','SDMC_BRAND_AND_COLOUR_AUDIT.md','SDMC_TYPOGRAPHY_AUDIT.md','SDMC_IMAGE_ASSET_AUDIT.md','SDMC_RESPONSIVE_AUDIT.md','SDMC_ACCESSIBILITY_AUDIT.md','SDMC_SEO_PERFORMANCE_AUDIT.md','SDMC_PAGE_BY_PAGE_SCORECARD.md','SDMC_PRIORITIZED_REMEDIATION_PLAN.md','SDMC_FINAL_AUDIT_REPORT.md']
write('SDMC_FINAL_AUDIT_REPORT.md',f'''{METHOD}
# Final SDMC audit report
{INTRO}
## Executive conclusion
The site is technically dependable and visually coherent, but still reads as a high-quality recoloured Consen adaptation. Its weakest points are firm-specific proof and the conversion contract, followed by editorial repetition and mobile contact order. More photos/animation or an arbitrary palette change would leave those causes intact. Preserve the useful architecture and selected colours; focus a later approved phase on those actual decisions.

Nielsen24/36(66.7%,Acceptable), H7 N/A. SDMC98/150 across15 assessed categories. P0=0; P1=2; P2=5; P3=3. These are bounded expert judgements, not certifications. Complete scores/evidence and every priority's acceptance criteria appear in the critique and remediation plan.

## Deliverables
'''+ '\n'.join(f'- [{name}]({name})' for name in files)+f'''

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
- Source/build/dist hash verification: {preserved['unchangedFiles']} unchanged files; added/removed/modified production files:{len(preserved['added'])}/{len(preserved['removed'])}/{len(preserved['modified'])}. Detailed proof:`evidence/read-only-verification.json`.

## Approval requirements and untested areas
{LIMITS}

## Evidence index
`evidence/discovery.json`: branch/commit/tree/routes/dependencies/guidance. `context.txt`: one context run. `assessment-a.*`: independent design findings/scores; `assessment-a/`:126 screenshots. `assessment-b.*` and`assessment-b/`:raw scans,adjudication,crawl,viewport/keyboard/form/motion results,screenshots. `static-inventory.json`:510 colour declarations,font/image inventories. `css-coverage.json`:bounded rule-use coverage. `letterhead-verification.json` and`client-letterhead.png`:original-client-asset comparison. `seo-inventory.json`:current staging metadata/schema. `lighthouse/`:six raw reports,logs,commands,settings. `performance/`:all-page unthrottled measurements. `parent-browser-probes.json`:rendered styles,section heights,small interaction samples; `expertise-hover-*.png`:badge/photo safe area. Official snapshot/trend status are reported in final chat after persistence, not claimed in advance here.

## Closing planning questions
1. For a later approved phase, prioritize **conversion clarity**, **a shorter/more distinctive homepage**, or **mobile service contact**?
2. Scope that later plan to **the top three issues**, **all ten findings**, or **client proof and release readiness first**?

Audit ends here. No implementation work is started.
''')
(E/'audit-data.json').write_text(json.dumps(dict(method=METHOD,nielsen=A['heuristics'],nielsenTotal=24,nielsenMax=36,naHeuristics=[7],categoryScores=SCORES,categoryTotal=sum(SCORES.values()),categoryMax=150,pageScores=A['pages'],findings=findings,severityCounts={k:counts[k] for k in ['P0','P1','P2','P3']},deliverables=files),indent=2),encoding='utf-8')
print('Wrote10 reports; Nielsen24/36; SDMC',sum(SCORES.values()),'/150; findings',dict(counts))
