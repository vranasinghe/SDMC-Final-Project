Method: dual-agent (A: /root/design_assessment_a · B: /root/technical_assessment_b)
# Page-by-page scorecard
Audit date: 30 November 2026, Asia/Colombo. Target: `sdmc/src/pages/index.html` and all21 current local routes, `http://localhost:8080/`.

Branch: `main`; baseline commit: `04d3efbe2b06b2f403585d574587c52f9e7d00bc`. The working tree already contained uncommitted implementation changes; the commit alone is not the audited revision. Exact source/build/dist hashes are preserved in `evidence/production-baseline-hashes.json`.

Strictly read-only: no website source, generated site, content, palette, images, endpoints, Git history or production deployment changed. Existing local preview left running. Only audit documents, evidence and the authorized official critique snapshot are written. Context ran once for this audit; no missing PRODUCT.md/DESIGN.md/AGENTS.md was invented and no configuration drift was repaired.

All21 actual built routes were reviewed at desktop with tablet/mobile fold captures. Scores are independent design-polish judgements, not automatic accessibility/performance grades. Lighthouse was sampled only on home,tax service and contact; all other pages have no individual Lighthouse score. Article detail/populated Knowledge states are N/A because no approved article exists. Legal drafts are not assessed for legal adequacy.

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

## Whole-site categories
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

Total98/150 across15 assessable categories; Nielsen24/36 with H7 N/A. The12 independent visual categories retain Assessment A's76/120; parent added Accessibility8,Performance8,SEO readiness6 from B/diagnostics with limitations. No untested category receives an arbitrary score.

Evidence: `evidence/assessment-a/` for all126 captures, `assessment-a.json` for score provenance and `assessment-b.json` for technical coverage. Individual page observations should drive local improvements rather than a complete framework rewrite.
