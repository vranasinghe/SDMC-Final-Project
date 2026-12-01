# SDMC Content Approval Register

**Purpose:** track every piece of content and every asset that needs the client's confirmation before production publication.
**Status keys:** ✅ Confirmed by client · 🟡 Draft, needs approval · ⛔ Missing (client to supply) · 🚫 Excluded

## 1. Confirmed business facts (may be published)

| Item | Value | Status |
|---|---|---|
| Business name | S&D Management Consultants | ✅ |
| Short name | SDMC | ✅ |
| Domain | https://sdmc.lk | ✅ (DNS not touched) |
| Tagline | Expert Guidance. Stronger Businesses. | ✅ |
| Contact person | Sachith Sandamanna | ✅ |
| Designation | Tax Consultant & Company Secretary | ✅ |
| Address | 109/1, Fife Road, Colombo 05, Sri Lanka | ✅ |
| Telephone | +94 11 259 1359 | ✅ |
| Mobile | +94 77 226 2878 | ✅ |
| Email (current) | sandamanna@gmail.com | ✅ |
| Brand colours | Navy #12316B, Blue #1769C2, Red #B82D32, Gold #C6A15B, Grey #F5F7FA, White | ✅ |
| Eleven services | as listed in §3 | ✅ (names). Descriptions 🟡 |

## 2. Not confirmed, must not be published

| Item | Status | Notes |
|---|---|---|
| `info@sdmc.lk` | ⛔ Not verified | Configured but disabled until the mailbox works |
| Opening hours | ⛔ | Not displayed anywhere |
| Establishment year, years of experience, client counts | ⛔ | Not to be invented |
| Qualifications, memberships, certifications of any person | ⛔ | Not to be invented |
| Auditing scope and the qualification under which audits are signed | ⛔ | Auditing page wording stays scoped ("subject to confirmed scope and applicable qualifications") |
| Investment analysis regulatory position | ⛔ | No implication of licensed investment advice or guaranteed returns |
| Exact map location / Google Maps place | ⛔ | Text address + "Open in Maps" search link only, after confirmation |
| Social media profiles | ⛔ | None displayed |
| Testimonials / reviews / client logos / case studies | ⛔ | None displayed. Section replaced by service principles |
| "Creating Business Logo & Trademarks" service | 🚫 | Crossed out on the client's business card. Excluded |

## 3. Service catalogue, descriptions needing approval

| # | Category | Service | URL | Status |
|---|---|---|---|---|
| 01 | Tax Advisory & Compliance | Tax Advisory | /services/tax-advisory.html | 🟡 |
| 02 | Accounting & Auditing | Auditing | /services/auditing.html | 🟡 (scope ⛔) |
| 03 | Accounting & Auditing | Bookkeeping & Accounting | /services/bookkeeping-accounting.html | 🟡 |
| 04 | Corporate & Payroll Services | Company Secretarial Services | /services/company-secretarial.html | 🟡 |
| 05 | Corporate & Payroll Services | Filing EPF, ETF & Payroll Accounting | /services/payroll-epf-etf.html | 🟡 |
| 06 | Business & Financial Consulting | Business Consulting | /services/business-consulting.html | 🟡 |
| 07 | Business & Financial Consulting | Investment Analysis | /services/investment-analysis.html | 🟡 (regulatory ⛔) |
| 08 | Business & Financial Consulting | Financial & Operational Restructuring | /services/financial-restructuring.html | 🟡 |
| 09 | ERP & Project Consulting | Consulting on ERP Systems | /services/erp-consulting.html | 🟡 |
| 10 | ERP & Project Consulting | Project Management & Project Reports | /services/project-management.html | 🟡 |
| 11 | Training & Development | Employee Training | /services/employee-training.html | 🟡 |

**Phase 4 status:** the expanded text for all 11 pages is drafted in `sdmc/src/config/service-details.json` (`"approval": "draft"`). Each page has:
- an SEO title and meta description
- a two-paragraph overview
- 4 "what the service covers" items
- 4 audience groups and 4 potential benefits
- 2 FAQs (22 in total)

Rules followed in the drafting: no fees, deadlines, legal requirements, qualifications or guarantees.

**Items needing specific client confirmation:**

| Page | Item | Status |
|---|---|---|
| Auditing | Scope note: "provided within the firm's confirmed scope and applicable qualifications". Scope items are generic (review of records, process review, reporting, improvement points) | ⛔ Confirm audit scope and signing qualification |
| Investment Analysis | Scope note: within approved scope, no guaranteed returns, "not a substitute for advice from a licensed investment adviser where one is required"; the FAQ says plainly "We do not guarantee outcomes or returns" | ⛔ Confirm regulatory position |
| Company Secretarial | The FAQ names Sachith Sandamanna, Tax Consultant & Company Secretary, as leading the service | 🟡 Confirm |
| ERP Consulting | The FAQ says the service is consulting and guidance (it does not say SDMC sells software) | 🟡 Confirm whether any software is resold or partnered |
| Payroll / EPF & ETF | The wording is "assistance with EPF and ETF filing", not "filing on your behalf" | 🟡 Confirm the exact role |
| All pages | The "How a consultation works" steps reuse the homepage's 3-step process | 🟡 |
| All pages | Related services: other services in the same category first, then services from other categories (generated automatically) | — |
| Services page | Filter labels: Tax & Compliance · Accounting & Auditing · Corporate & Payroll · Business Consulting · ERP & Projects · Training | 🟡 |

## 4. Draft copy needing approval

| Section | Content | Status |
|---|---|---|
| Hero, About intro, Services intro, CTA | Wording supplied in the brief | 🟡 (supplied by brief; confirm final) |
| Why choose SDMC: 4 commitments | Client-focused approach; Comprehensive professional services; Practical business guidance; Confidential and responsible service | 🟡 Proposed commitments, not verified achievements |
| Service principles (replaces testimonials) | To be drafted | 🟡 |
| Industries: 6 segments | Individuals & Professionals; SMEs; Startups & Entrepreneurs; Established Companies; Service-Based Businesses; Trading & Commercial Businesses | 🟡 |
| Consultation process (3 steps) | Wording from the brief | 🟡 |
| Industry one-line summaries (Phase 1, `industries.json`) | e.g. "Support for personal tax and financial matters." (6 lines) | 🟡 Drafted by developer |
| FAQ answers (Phase 1, `faqs.json`) | 7 answers built only from confirmed facts; contact details pulled from `contact.json` | 🟡 Drafted by developer |
| Short category labels (`services.json → short`) | e.g. "Tax & Compliance", "Accounting & Finance" | 🟡 |
| Homepage copy (`src/config/home.json`) | All section text in one file. Wording from the brief, except where marked "developer draft" | 🟡 |
| Service principles (replaces testimonials) | Confidentiality · Clear communication · Care and accuracy, each with one line (`home.json → principles`) | 🟡 Developer draft |
| About-section bullet points | Taxation and compliance guidance · Accounting, bookkeeping and auditing · Company secretarial and payroll support · Business, ERP and project consultancy | 🟡 Developer draft (derived from the confirmed service list) |
| Why-choose one-line explanations | One sentence under each of the 4 commitments | 🟡 Developer draft |
| Consultation form: extra service option | "Not sure yet — general enquiry" added after the 11 services | 🟡 Confirm (the brief listed 11 options) |
| Consultation form: preferred time options | No preference / Morning / Afternoon (no clock times, so no unverified opening hours are implied) | 🟡 |
| FAQ: 7 questions | Answers drafted only from confirmed facts | 🟡 |
| Mission and vision (About page) | To be drafted as proposals | 🟡 |
| Form preview-mode notice and privacy acknowledgement wording | Drafted in SECURITY_BASELINE.md §2 | 🟡 |
| Consultation mode options (e.g. in person / phone / online) | "Subject to availability" | 🟡 Confirm which modes are offered |
| Privacy Policy, Terms of Use | **Phase 5:** draft *outlines* (`src/config/legal.json`): section headings plus guidance on what each must cover. Each page shows a "Draft — not legally binding" notice and is `noindex`. **Excluded from production builds** and from the footer until `site.json → legalPagesApproved` is true | ⛔ Needs client/legal review (incl. Sri Lanka Personal Data Protection Act obligations) |
| About: proposed mission | "To provide individuals and businesses in Sri Lanka with clear, practical and responsible professional guidance on tax, accounting and business matters." | 🟡 Proposed |
| About: proposed vision | "To be a trusted advisory partner that helps our clients make informed decisions and build stronger businesses." | 🟡 Proposed |
| About: approach (4 steps) | Listen first · Explain clearly · Agree next steps · Handle with care | 🟡 Developer draft |
| About: intro paragraph 2 | Mentions the Fife Road, Colombo 05 location and an approach of understanding requirements first | 🟡 |
| Industries: per-segment text and service mapping | One paragraph per segment plus 3 relevant services each (`industries.json → text, serviceSlugs`) | 🟡 Developer draft |
| Knowledge Centre intro | "Every article is reviewed before publication and lists its official references" — a **process commitment** the client must be willing to keep | 🟡 Confirm |
| Article disclaimer | "General information only and not professional advice for your specific situation…" on every article | 🟡 Confirm wording |
| Contact page | "Please contact us before visiting so we can arrange a suitable time" (no opening hours shown) | 🟡 Confirm |
| Consultant page | No separate `consultants.html`: the profile sits on About (`about.html#consultants`) and the homepage | 🟡 Confirm (the brief listed `consultants.html` as a proposed structure) |
| Knowledge Centre articles | None published. Empty state shown | ⛔ Draft topics below |

Draft Knowledge Centre topics (not to be published without client review and official Sri Lankan sources such as the Inland Revenue Department, the Department of Labour/EPF and the Registrar of Companies):
1. Understanding the importance of business bookkeeping
2. Preparing for a professional tax consultation
3. Managing payroll records effectively

## 5. Brand assets: temporary placeholders and replacements

| Asset | Temporary placeholder (Phase 2) | Replace with | Where it's referenced | Status |
|---|---|---|---|---|
| Primary logo | **Created (Phase 1):** "S&D" navy monogram + "SDMC" wordmark + "S&D Management Consultants", red underline, gold base bar (`sdmc/src/assets/images/brand/sdmc-logo.svg`, 200×50). Marked as a placeholder inside the file | Client's original digital logo (SVG preferred, else ≥1000px transparent PNG) | `brand.json → logo.src` | ⛔ |
| Light logo (dark backgrounds) | **Created:** white/gold variant (`sdmc-logo-light.svg`) | Client's light/reversed logo | `brand.json → logo.light` | ⛔ |
| Icon / favicon | **Created:** "S&D" monogram (`sdmc-icon.svg`, `favicon.png` 32px, `apple-touch-icon.png` 180px, `icon-512.png`) | Derived from approved logo | `brand.json → logo.icon, favicon, appleTouchIcon` | ⛔ |
| Consultant photograph | **Created (Phase 2):** "SS" initials in a gold-ringed navy circle on a deep-navy textured tile, 370×400 (`assets/images/consultants/sachith-sandamanna.svg`). Name and designation shown as page text | Client-approved professional photograph (portrait, ≥740×800) | `consultants.json → photo` | ⛔ |
| Open Graph share image | **Created (Phase 2):** monogram, name, tagline, "Tax · Accounting · Business Advisory", Colombo 05, 1200×630 (`brand/og-default.png`) | Approved branded image | `seo.json → ogImage` | ⛔ |
| Industry card images (6) | **Created (Phase 2):** branded navy texture panels, 371×330 (`assets/images/industries/<id>.svg`) | Approved photography per segment | `industries.json → image` | ⛔ |
| About-section badge | **Redrawn (Phase 2):** tagline "EXPERT GUIDANCE • STRONGER BUSINESSES" around an S&D monogram (`about/about-badge.svg`). Replaces the template badge that had demo wording | Keep, or the client's own seal if they have one | page markup (Phase 3) | 🟡 |

All placeholders sit in fixed-size slots, so a real file can replace them by changing one config path without any layout change. No stock photograph will ever be attached to Sachith Sandamanna's name.

## 6. Photography (blocker)

The purchased template contains **no real photos**, only grey "1920 X 890"-style placeholders. The photos on the public Consen demo are not ours to use. The design needs licensed imagery for:

| Slot | Template size | Suggested subject (stock, not presented as SDMC staff/office) |
|---|---|---|
| Hero background | 1920×890 | Colombo business district / abstract finance, with navy overlay |
| About collage | 585×531 + frames | Documents, calculator, meeting table (no identifiable "staff") |
| Why choose SDMC | 570×605 | Advisory meeting (generic) |
| Industries (6 cards) | 371×330 | One per segment |
| Knowledge Centre covers | 370×250 | Per category (or branded graphic covers) |
| Service detail headers (11) | 770×450 | Per service (or branded illustrated headers) |

**Options:** (a) the client supplies licensed or own photography; (b) the client approves purchase from a stock library; (c) branded navy/blue graphic panels with SVG illustrations in place of photos. Until decided, the build uses option (c) placeholders so no unlicensed images are used.

**Phase 2 status:** option (c) panels are in place for every photo slot: hero background, why-choose image, CSS background slots (`tools/image-plan.json → panels`), six industry panels, and the consultant tile. Each sits at the template's slot size, so photos can replace them one by one.

## 7. Template licence confirmation

| Question | Status |
|---|---|
| Licence type (Envato Elements item licence / Envato Market Regular) and that it is registered for `sdmc.lk` | ⛔ Purchaser to confirm |
| Whether the footer credit "Design By Dream-IT" must be kept | ⛔ Purchaser to confirm (kept as an optional footer line until confirmed) |
