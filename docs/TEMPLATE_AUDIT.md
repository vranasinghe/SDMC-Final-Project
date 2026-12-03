# Consen Template Audit — Phase 0

**Project:** S&D Management Consultants (SDMC) website
**Audit date:** 2026-11-28
**Baseline commit:** `9d388d1` (untouched template)
**Scope:** `consenbuyerfile/consen/` (the template) and `consenbuyerfile/consen-documentation/`

The findings below came from reading the source files and running scripts over them. Numbers are measured, not estimated, unless marked "approx."

---

## 1. Original project structure

```
consenbuyerfile/
├── consen/                       ← template (19 HTML pages, 281 files total with docs, 9.4 MB)
│   ├── *.html                    ← 19 pages (see §2)
│   ├── assets/
│   │   ├── css/                  ← 13 stylesheets + css/fonts
│   │   ├── fonts/                ← Flaticon icon font
│   │   ├── webfonts/             ← Font Awesome 5 webfonts
│   │   ├── images/               ← about/ case/ fav-icon/ project/ resource/ slider/ team/ + logo.png, logo2.png
│   │   └── js/                   ← 17 scripts + vendor/ (jQuery 3.6.2, Modernizr 3.5.0)
│   └── venobox/                  ← VenoBox lightbox (css, js, min.js, gifs/pngs)
└── consen-documentation/         ← buyer documentation (index.html, css, js, img)
```

No `README`, `LICENSE` or licence-text file is included in the package (see §11).

## 2. HTML pages

| Page | Lines | `<h1>` count | Forms | Formspree | `<img>` | `<img>` without useful alt |
|---|---|---|---|---|---|---|
| 404.html | 115 | 0 | 0 | 0 | 1 | 1 |
| about.html | 1027 | 6 | 1 | 0 | 28 | 19 |
| blog-2column.html | 691 | 1 | 2 | 0 | 22 | 16 |
| blog-details.html | 606 | 1 | 3 | **1** | 12 | 4 |
| blog-grid.html | 572 | 1 | 1 | 0 | 19 | 16 |
| blog-list.html | 677 | 1 | 2 | 0 | 22 | 16 |
| contact.html | 480 | 1 | 2 | 0 | 7 | 4 |
| index-2.html | 1746 | 4 | 2 | **1** | 67 | 60 |
| index-3.html | 1142 | 5 | 1 | **1** | 38 | 36 |
| index.html | 1241 | 7 | 1 | **1** | 46 | 42 |
| landing-1.html | 1412 | 7 | 2 | **2** | 53 | 43 |
| **landing-2.html** | 1685 | 4 | 2 | **1** | 67 | 60 |
| portfolio-details.html | 453 | 1 | 1 | 0 | 9 | 4 |
| portfolio.html | 567 | 1 | 1 | 0 | 15 | 12 |
| pricing.html | 492 | 1 | 1 | 0 | 10 | 4 |
| service-details.html | 636 | 6 | 2 | **1** | 16 | 13 |
| service.html | 735 | 5 | 1 | 0 | 22 | 19 |
| team.html | 613 | 1 | 1 | 0 | 21 | 7 |
| testimonial.html | 597 | 3 | 1 | 0 | 14 | 11 |

Observations:

- **All 19 pages share the same `<title>`** ("Consen - Finance Consulting HTML5 Template", with several typos: "Finanace", "Consuting") and a generic meta description. There are no canonical, Open Graph, Twitter Card or structured-data tags.
- **Heading hierarchy is broken.** Section headings use `<h1>` (up to 7 per page), and numbers such as "1,372" and "60" are marked up as headings.
- **About 70–90% of images have an empty or missing `alt`.**
- **Every page has the same header and footer pasted in** (about 130 lines of header and 140 lines of footer each). There are no shared includes.
- **Navigation:** the main menus link to all demo pages (`index-2`, `index-3`, `landing-1`, `pricing`, etc., about 32 links each), and there are **582 `href="#"` placeholder links**.
- **Files are valid UTF-8** with no replacement characters. (Some apparent "�" characters were only a Windows console display artefact.)

### 2.1 Landing 2 section map (production homepage source)

| Line | Section (class) | Demo content | SDMC target section |
|---|---|---|---|
| 48 | `loader-wrapper` | Split-panel preloader | Keep, recolour, shorten, respect reduced motion |
| 55 | Header top bar | "Welcome! to Consen…", 4 fake social links | Location / phone / email top bar |
| 93 | Main menu `#sticky-header` + logo2.png | Home/About/Services/Portfolio/Team/Blog/Contact, "Request a Quote" | SDMC nav + "Book a Consultation" |
| 131 | Mobile menu (MeanMenu) | Same links | SDMC nav (accessible) |
| 157 | `slider-area slider2` | "The Financial Planning Guide", filler copy, orange shapes | Hero (Section 01) |
| 203 | Off-canvas sidebar (`info-group`) | Lorem-style copy, Chicago address, "(+001) 123-456-7890", opening hours | Remove, or reuse with verified contact details only |
| 260 | `feature-area` | Business Planning / Cloud Solutions / Customers Support | Three expertise cards (Section 02) |
| 362 | `about-area style-three` | "We Are Global Stakeholder Over 2000+ Companies", 85%/95% circles | About (Section 03), no stats |
| 435 | `service-area style-three` | 4 IT services ("Content Startegy", "IT Consulting") | Six service categories (Section 04) |
| 549 | `why-choose-us-area` | "The Fatest Way To Achieve Technology Consulting" | Why choose SDMC (Section 05) |
| 611 | `testimonial-area` | 7 fake reviews, "1,372 Happy Customers", "100% Satisfaction" | Service principles (Section 06) |
| 852 | `case-study-area style-three` | Isotope portfolio (6 placeholder projects + YouTube video links) | Industries we serve (Section 07) |
| 1048 | `process-area style-two` | Idea Generate / System Design / Report Analysis | Consultation process (Section 08) |
| 1131 | `team_area` | Silvia Garden, Monalisha Shen, Bubli Khanam | Consultants (Section 09), SS placeholder |
| 1213 | `faq-area` + "Free Consultant" form | 4 filler FAQs + **Formspree form** | FAQ (Section 10) + consultation form (Section 11) |
| 1313 | `blog-area style-two` | 3 fake posts (2023), fake authors | Knowledge Centre (Section 12), empty state |
| 1436 | `subscribe-area style-two` | "+98 376 (2890) 100", example@gmail.com | Final CTA (Section 13) |
| 1467 | Footer middle | Filler "About Us", generic service links, newsletter input, Google Play / App Store badges | SDMC footer (Section 14) |
| 1561 | Footer bottom | "© 2023 Consen … Design By Dream-IT" | SDMC copyright (credit to be confirmed, see §11) |
| 1594 | `scroll-area` | Back-to-top | Keep, recolour |

## 3. Demo content inventory (must not reach production)

| Type | Examples | Where |
|---|---|---|
| Brand identity | "Consen", logo.png / logo2.png (Consen mark), favicon | All pages |
| Fake contact details | "Chicago 12, Melborne City, USA", "(+001) 123-456-7890", "+98 376 (2890) 100", `tel:09837393403`, "Example @gmail.com", "example@gmail.com" | Landing 2 sidebar, subscribe band, footer, contact page |
| Unverified opening hours | "Week Days: 09.00 to 18.00 Sunday: Closed" | Sidebar |
| Fake statistics | "2000+ Companies", "1,372 Happy Customers", "100% Satisfaction", 85%/95% circles, "60 Members / 70 Projects / 90 Client" | Landing 2, about, service |
| Fake testimonials | Philip Anthorpy, Shilpa Shethy, David Alexon (with star ratings) | Landing 2, about, service, testimonial |
| Fake team | Silvia Garden, Monalisha Shen, Bubli Khanam | Landing 2, about, team |
| Fake blog posts | "Popular Consultants are big Meetup 2023", authors Alex Collins, Julia Moris, Amantha | Landing 2, blog pages |
| Fake partners / brands | allian.png, figma.png, google.png, redit.png, brand-1…5 | about, service, team |
| Fake portfolio / case studies | "Consulting for Business Organizations" × 6, YouTube demo video `youtu.be/BS4TUd7FJSg` (35 links) | Landing 2, portfolio |
| Social links | Facebook, Twitter, Instagram, LinkedIn, Pinterest, Dribbble, YouTube all `href="#"` | All pages |
| App store badges | google-play.png, app-store.png | Footers |
| Filler copy | "Appropriately enhance principle-cent…", "Holisticly pursue…", "Dramatically cultivate…" | Everywhere |
| Text baked into images | `about/about-shpe.png`, a circular badge reading "BUSINESS IT SOFT IS THE BEST FINANCE CONSULTING" (*corrected in Phase 2: Phase 0 wrongly named `case-shape2.png`, which is only a curve line*) | Landing 2 about section |
| Placeholder hidden as decoration | `resource/case-shape.png` is a grey "250 X 251" photo placeholder used as a rotating why-choose decoration (*found in Phase 3; removed*) | Landing 2 why-choose |
| Quote-mark watermarks | `resource/earth.png` and `testimonial-bg.png` contain quote glyphs that imply testimonials (*found in Phase 3; not used behind the principles section*) | Landing 2 testimonials |
| Orange variants missed in Phase 0 | `#FF3D00` (feature card border), `#fe6637` (process icon circle), `#ff784e`, `#ee3c00`, `#f83d04`, `#fb3b01`, `#fe4e5b`, `#9a241c`, `rgb(204,48,0)` glow (*found in Phase 3 by hue scan; all mapped to roles*) | style.css |
| Photo fragments baked into decorations | `resource/all-shape4.png`, `all-shape6.png`: the corner chevron stacks mask blurred demo photography (*found in Phase 2*) | Landing 2 decorations |
| Demo map | Google Maps embed of **New York, NY, USA** | contact.html |

## 4. CSS colour audit

### 4.1 Orange (`#ff3c00` / `#ff3b00` and variants)

| File | Occurrences | By property |
|---|---|---|
| style.css (7,605 lines) | **172** | background 73, color 64, border 15, background-color 11, border-color 3, border-left 2, border-top 1, border-bottom 1, border-left-color 1, background-image 1 |
| responsive.css (4,553 lines) | 3 | background 3 |
| theme-default.css (1,202 lines) | 3 | border-color, outline-color, border |
| meanmenu.min.css (vendor) | 1 | background (mobile menu) |

Related warm colours that also belong to the orange family: `#ff3a00` (×2), `rgba(255,59,0,0.902)` (a gradient overlay), `#d1651a → #c1282a` (gradient ×3), `#fb8a42`, `#f16722`, `#b618c1 → #f3593d` (gradient). There are 11 `linear-gradient`s in total.

**Proposed purpose-based mapping** (not a global replace):

| Template use of orange | SDMC colour |
|---|---|
| Primary CTA buttons (`.consen-btn`, slider button, form submit) | Brand Red `#B82D32`, hover `#97242A` |
| Active nav item, selected filter, current pagination | Brand Red |
| Section subtitles / eyebrows ("What We Do?") | Royal Blue `#1769C2` on light backgrounds; Gold `#C6A15B` on navy |
| Heading highlight spans ("Guide", "Companies") | Royal Blue on light; Gold on navy (large text only) |
| Icon fills, card top borders, accent bars | Royal Blue |
| Large filled bands (process band, subscribe/CTA band) | Corporate Navy `#12316B` with subtle Gold detail |
| Decorative dots and lines | Gold or Royal Blue at reduced opacity |
| Focus outline (theme-default) | Royal Blue with a 2px offset |
| Back-to-top, preloader | Navy / Royal Blue |

### 4.2 Dark and neutral colours (kept, re-tokenised)

The template's dark sections use near-black navy: `#10102e` (×14), `#0d0e14`, `#11112e`, `#131323`, `#00132b`, `rgba(3,4,34,…)`. These map naturally to Corporate Navy (`#12316B`) or a deeper navy shade (proposed `#0B1F47`), which keeps the light/dark rhythm of the original sections. Body text is `#686868` and headings `#232323`. These become `#1E293B` (main text) and `#64748B` (secondary text).

### 4.3 Brand-colour contrast checks (measured, WCAG 2.x)

| Foreground on background | Ratio | Result |
|---|---|---|
| Navy #12316B on white | 12.52 | AA/AAA |
| Royal Blue #1769C2 on white | 5.47 | AA |
| Brand Red #B82D32 on white / white on Red | 6.07 | AA |
| Red hover #97242A on white | 8.07 | AAA |
| **Gold #C6A15B on white** | **2.43** | **Fails** (decoration only, never text) |
| Gold on Navy #12316B | 5.16 | AA |
| Main text #1E293B on white | 14.63 | AAA |
| Secondary #64748B on white | 4.76 | AA |
| **Secondary #64748B on Soft Grey #F5F7FA** | **4.43** | **Fails AA for body text.** Use a darker secondary (approx. `#5A6A80`) on grey surfaces |
| Royal Blue on Soft Grey | 5.10 | AA |

## 5. Typography audit

- **Google Fonts import** (`theme-default.css` line 8, render-blocking `@import`): Fira Sans (18 styles: 9 weights × roman/italic), **Poppins (18 styles)**, **Saira Condensed (9 weights)**. That is **45 font files requested**. `style.css` line 6125 also has `@import` of Roboto 300.
- **What is actually used:**
  - `font-family: 'Fira Sans'` in 48 declarations (headings, buttons, labels).
  - `Poppins` is the default `h1–h6` family in theme-default.css.
  - `body` declares `font-family: 'Rubik'`, **but Rubik is never loaded**, so body text currently falls back to the system sans-serif (Arial on Windows). This is why the brief refers to "Fira Sans and Rubik": Rubik is intended but missing.
  - **Saira Condensed: 0 uses. Roboto: 0 meaningful uses. Italics: 0 uses.**
  - Weights in use: 500 (×59), 600 (×39), 400 (×11), 700 (×5), 300 (×4).
- **Recommendation:** load **Fira Sans 400/500/600/700** and **Rubik 400/500** (8 files instead of 45+). Set headings to Fira Sans, which the template already uses for most headings, so Poppins can be dropped. Load fonts with `<link rel="preconnect">` plus `<link>` and `display=swap` instead of `@import`. Self-hosting is an option for Phase 11.
- **Hero heading** is a fixed 66px with a fixed 890px hero height (`.slider2`). Convert both to `clamp()` and `min-height` while keeping the desktop composition.

### Icon fonts

| Library | Size | Landing 2 usage |
|---|---|---|
| Font Awesome 5 (all.min.css + webfonts) | Large | 10 icons (social, play, arrow-up, heart, align-left, times-circle) |
| Bootstrap Icons | Large | 18 icons |
| Flaticon | Small | 1 icon (`flaticon-email`) |

Recommendation: standardise on **Bootstrap Icons** (the broadest current use) plus inline SVG service icons, and drop Font Awesome and Flaticon from production if no remaining markup needs them. Verify per page before removing.

## 6. Responsive breakpoints (responsive.css)

`1200–1600`, `992–1199`, `992–1140`, `768–991`, `600–767`, `480–599`, `320–479`, plus `min-width: 992` and `min-width: 1200`. These are desktop-first `max-width` ranges. The baseline screenshots show **no horizontal overflow** at 1440/768/375 on Landing 2 (`html, body { overflow-x: hidden }` hides any overflow, which can also hide real layout bugs).

## 7. JavaScript dependency audit (Landing 2)

Loaded in order at the end of `<body>` (all synchronous, except Modernizr which loads in `<head>`):

| Script | Purpose | Used by Landing 2? | SDMC recommendation |
|---|---|---|---|
| vendor/modernizr-3.5.0.min.js (head) | Feature detection | No `Modernizr` or `no-js` references in L2 or theme.js | **Remove** (render-blocking, unused) |
| vendor/jquery-3.6.2.min.js | Base library | Yes | Keep |
| popper.min.js + bootstrap.min.js | Bootstrap JS (dropdowns, collapse) | **No** `data-bs-*`/collapse/dropdown markup found on L2; dropdowns are CSS-hover | Remove from pages that don't use Bootstrap JS components |
| owl.carousel.min.js | Carousels | `.testimonial_list` only | Keep only if a carousel remains (Section 06 likely static). Re-evaluate |
| jquery.counterup.min.js + waypoints.min.js | Number counters | Testimonial counters (fake stats) | **Remove** with the fake statistics |
| wow.js | Scroll reveal (54 elements) | Yes | Keep, reduce count, disable under `prefers-reduced-motion` |
| imagesloaded.pkgd.min.js + isotope.pkgd.min.js | Portfolio filter grid | Portfolio filter | Keep only if Industries/Services filtering uses it. Plain JS filtering is lighter |
| **venobox/venobox.js + venobox/venobox.min.js** | Lightbox | Portfolio + YouTube links | **Duplicate import (same library loaded twice on all 19 pages).** Remove both unless a lightbox is needed |
| animated-text.js | Headline text animation | CSS linked, no animated headline found in L2 | Remove from homepage |
| jquery.meanmenu.js | Mobile menu | Yes | Keep (with accessibility fixes) or replace with a small accessible toggle |
| jquery.scrollUp.js | Back-to-top | theme.js calls `$.scrollUp` **and** also has a custom `.go-top` handler | Keep one implementation only |
| theme.js | Initialises all plugins | Yes | Replace with a trimmed `sdmc.js` |
| jquery.barfiller.js | Progress bars | No `#bar1` on L2 | Remove |
| ajax-mail.js | Formspree AJAX handler | **Not loaded by any page** | Do not ship (see §8) |
| jquery.nav.js, particls.js, bootstrap-icons, animated-text | Misc | Not used by L2 | Exclude |
| Inline script (L2 line 1644) | Off-canvas sidebar toggles, calls `.magnificPopup()` | Sidebar toggle yes. **Magnific Popup is never loaded** (guarded by a length check, so no error) | Fold into `sdmc.js` |

theme.js initialises 7 Owl carousels, WOW, counterUp, Isotope, VenoBox, scrollUp, a jQuery accordion (FAQ), 3 barfillers, tabs, circle-percent animations and a calendar widget on every page, whether or not the elements exist.

**Accessibility issues found in JS-driven widgets:**
- **FAQ accordion:** built from `<a>` toggles without `aria-expanded`, `aria-controls` or button semantics. It uses jQuery `slideUp/slideDown`.
- **MeanMenu:** injects the toggle without `aria-expanded`. Keyboard support is limited.
- **Off-canvas sidebar:** opens on click, with no focus trap and no Escape handling.
- **Preloader:** hides content until JS adds `body.loaded`. If JS fails, the page stays covered.
- **WOW.js:** sets `visibility:hidden` on 54 elements until they scroll into view. If JS fails, they stay hidden.

## 8. Forms and external endpoints

| Page | Form | Action | Risk |
|---|---|---|---|
| landing-2.html L1261 | "Free Consultant" (name, email, phone, message) | `https://formspree.io/f/myyleorq` POST | **Critical.** Native POST sends visitor data to the template author's Formspree inbox |
| landing-1.html (×2), index.html, index-2.html, index-3.html, blog-details.html, service-details.html L440 | Contact / comment forms | `https://formspree.io/f/myyleorq` POST | **Critical** (same endpoint; 8 forms on 7 pages) |
| contact.html L212 | Contact form | `#` POST | Submits to the page itself (no data leaves, but reloads and implies success) |
| Footer newsletter (all pages) | Email input | no `<form>` action / `#` | Fake: implies a newsletter exists |
| Sidebar search (blog, service-details) | Search | `#` GET | Non-functional |

`assets/js/ajax-mail.js` would intercept `#dreamit-form` and XHR-post to `form.action`, showing "Thank you message sent.!". **It is not referenced by any page**, so submissions are plain browser POSTs to Formspree. Either way, data would leave the site.

**Other external requests** (measured via Playwright network capture of local Landing 2): only `fonts.googleapis.com` and `fonts.gstatic.com`. Static references in source:
- 35 × `https://youtu.be/BS4TUd7FJSg` (VenoBox video links, loaded only on click)
- Google Maps embed (New York) on contact.html
- `formspree.io` × 8

**No analytics, tag managers, tracking pixels or third-party chat widgets were found.**

## 9. Image asset audit

**Major finding: the buyer package contains no real photography.** Every photographic slot is a grey placeholder showing its own dimensions (e.g. `slider/hero-bg2.jpg` = "1920 X 890", `resource/why-choose.png` = "570 X 605", `team-1.jpg` = "370 X 400", blog and portfolio images = "370 X 250" / "371 X 330"). The photos visible on the public demo site are **not** included and are not licensed to us. As a result, the local template renders with grey blocks (see `docs/baseline-screenshots/landing-2_local_*`).

The images referenced by the 10 pages that matter for SDMC (130 references, approx. 2.3 MB) break down as follows.

**Orange decorative rasters (≥5% orange pixels), all need recolouring or SVG replacement:**

| Asset | Size | Use |
|---|---|---|
| slider/shape2.png, shape3.png, line.png, circle1–3.png | 481×460 etc. | Hero blobs, curve line and dots |
| resource/all-shape.png, all-shape2–6.png | various | Section corner decorations (all pages) |
| resource/red-dot.png | 174×174 | Dot grid (all pages) |
| about/about-shpe.png, about-shape4.png | 499×254, 101×100 | About collage frame, light-bulb badge |
| resource/case-shape2.png | 476×213 | Curve line only (recoloured gold in Phase 2) |
| about/about-shpe.png | 499×254 | Curve line + **text badge with demo wording**. Redrawn as `about/about-badge.svg` in Phase 2 |
| resource/box-bg3.png, box-bg4.png, port.png, call-bg.png, counter-bg23.jpg, process-bg2.jpg, sub-bg.jpg, subscribe-bg.png, square-line.png | CSS backgrounds | Card hovers, process band, subscribe band |
| resource/date.png, hand.png, quote1.png, process-i2.png | small icons | Blog date, misc |
| resource/main1–3.png, service-icon5–8.png, service-icon/2/3.png, a/b/c.png, blog-icon.png | 50–70px | Raster icons with orange accents |
| resource/details-icon1–4.jpg | 70×70 (approx. 35 KB each) | Service details icons, oversized JPEGs |
| logo.png, logo2.png, fav-icon/icon.png | 200×50, 36×36 | Consen brand (replace) |

**Neutral decorations reusable as-is:** `white-dot.png`, `case-shape.png`, `about-2.png` (dark geometric frame), `big-dot.png`, `small-dot.png`, and background textures (`about-bg.png`, `blog-bg.png`, `faq-bg.jpg`, `service-bg.png`, `testimonial-bg.png`, `why-choose-bg.png`, `footer-bg.jpg` dark city photo at 304 KB). The textures need visual confirmation that they contain no third-party identifiable content, and they need compressing.

**Oversized assets:** `footer-bg.jpg` 304 KB, `skill-bg2.jpg` 226 KB, `testi-bg.jpg` 201 KB, `about-bg2.jpg` 187 KB, `process-bg.png` 161 KB, `sub-bg.jpg` 156 KB. These are candidates for WebP conversion.

## 10. Accessibility and performance summary (baseline)

| Area | Finding |
|---|---|
| Skip link | None |
| Landmarks | Header/footer are `<div>`s. No `<main>` or `<nav>` landmarks in several places |
| Headings | Multiple `<h1>` per page, numbers as headings |
| Alt text | 70–90% empty or missing |
| Focus | Default focus outline overridden by `outline-color` in theme-default (orange). Several hover-only states |
| Form labels | Placeholder-only inputs, no `<label>` |
| Motion | WOW, preloader and Owl autoplay, with no `prefers-reduced-motion` handling |
| Render blocking | 14 stylesheets in `<head>`, chained `@import` for fonts, Modernizr in `<head>` |
| JS weight | 17 scripts on every page, incl. a duplicate VenoBox |
| Page height (L2) | 9,215px desktop, 11,782px tablet, 16,037px mobile |

Lighthouse was **not** run in Phase 0. Measured scores will be recorded in `docs/TEST_REPORT.md` in later phases.

## 11. Licensing observations

- The download folder name (`…-template-2026-09-06-08-56-04-utc`) matches the **Envato Elements** download naming pattern. The package contains **no licence file**, only the documentation footer "Copyright © 2023 Consen all rights reserved. Design By Dream IT." and a support e-mail.
- **To confirm with the purchaser:** the licence type (Envato Elements item licence registered to the project `sdmc.lk`, or an Envato Market Regular Licence), and whether the footer "Design By Dream-IT" credit must be kept. Neither licence normally permits redistributing the template source, so **the repository must stay private.**
- Bundled third-party libraries carry their own licences (Bootstrap MIT, jQuery MIT, Font Awesome Free, Owl Carousel MIT, WOW.js, Isotope (GPLv3/commercial), VenoBox MIT). Licence headers inside vendor files are preserved by not editing those files. **Isotope's commercial licence** is a reason to prefer plain-JS filtering if filtering is needed.
- Demo photography is not included and must not be copied from the live demo.

## 12. Baseline screenshots (executed)

Captured 2026-11-28 with Playwright (Python) driving **Microsoft Edge 158 (Chromium)**. The capture scrolled through each page so WOW.js revealed content.

| Target | Sizes | Files |
|---|---|---|
| Local buyer-file Landing 2 (`file://`) | 1440×900, 768×1024, 375×812 | `docs/baseline-screenshots/landing-2_local_<size>_{full,fold}.png` |
| Public demo Landing 2 (design reference only) | same | `…_demo_<size>_{full,fold}.jpg` |

Result: 6/6 captures succeeded, **0 console errors, 0 failed requests, no horizontal overflow** detected at any size. Raw log: `docs/baseline-screenshots/capture-log.json`.

The demo screenshots show third-party stock photography. They are internal visual references only and must never be deployed or published.
