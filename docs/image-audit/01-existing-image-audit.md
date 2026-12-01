# Existing image audit — before implementation

Architecture: dependency-free Node.js static generator, escaped HTML partials, JSON content, Bootstrap CSS and vanilla JavaScript. No framework migration or dependency installation required.

Source: sdmc/src; generated output: sdmc/dist; original licensed template: consenbuyerfile. docs contains prior screenshots and test reports (evidence, not website assets). All source HTML/CSS/JS/JSON image references were scanned; complete machine-readable inventory and duplicate hashes are in existing-image-inventory.json.

21 published pages: homepage, services, 11 service details, about, contact, consultation, industries, Knowledge Centre, privacy, terms, 404. Six category identifiers: tax, accounting, corporate, consulting, erp, training. Service identifiers and URLs remain fixed. Knowledge Centre contains zero approved articles; preserve its honest empty state.

Active image slots (visually confirmed branded panels, not photographs): homepage hero-bg2.jpg, about-2.png (also About), why-choose.png (homepage); shared breadcrumb braitcam.png and section background imagery. Service details currently repeat their category SVG rather than showing unique activities. Industry SVGs and Bootstrap icons are suitable and retained. No verified founder/client/team photographs exist; consultant initials SVG and temporary wordmarks must remain until real client assets arrive.

Brand: navy #12316B, deep navy #0B1F47, blue #1769C2, red #B82D32, muted gold #C6A15B. Preserve fonts Fira Sans / Rubik and all content. Generated images are illustrative activities, never verified SDMC people or premises.

Baseline risks: PNG placeholder panels and decoration inflate image bytes; full-width background hero has no mobile art direction; repeated service media; portraits and logo are explicitly placeholders. Existing build validates broken CSS assets/internal links. Inventory lists every original with dimensions, bytes, references and recommendation.

Inventoried 292 source/template images; 24 duplicate hash groups. Original files are preserved.

## sdmc/src/assets/images/about/about-2.png
Dimensions: [585, 531]; size: 4344 bytes; priority: high.
Usage/components: sdmc/src/pages/about.html, sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html
Recommendation: Replace active template photography with locally generated illustrative photography

## sdmc/src/assets/images/about/about-badge.svg
Dimensions: ['499', '254']; size: 1317 bytes; priority: low.
Usage/components: sdmc/src/pages/about.html, sdmc/src/pages/index.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/about/about-bg.png
Dimensions: [1920, 957]; size: 5606 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/about/about-bg2.jpg
Dimensions: [1920, 848]; size: 11345 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/about/about-shape4.png
Dimensions: [101, 100]; size: 297 bytes; priority: low.
Usage/components: sdmc/src/pages/about.html, sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/about/ceo-bg.png
Dimensions: [1920, 709]; size: 57252 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/brand/apple-touch-icon.png
Dimensions: [180, 180]; size: 2547 bytes; priority: preserve.
Usage/components: sdmc/src/config/brand.json
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/brand/favicon.png
Dimensions: [32, 32]; size: 1106 bytes; priority: preserve.
Usage/components: sdmc/src/config/brand.json
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/brand/icon-512.png
Dimensions: [512, 512]; size: 5627 bytes; priority: preserve.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/brand/og-default.png
Dimensions: [1200, 630]; size: 17888 bytes; priority: preserve.
Usage/components: sdmc/src/config/seo.json
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/brand/sdmc-icon.svg
Dimensions: ['64', '64']; size: 564 bytes; priority: preserve.
Usage/components: sdmc/src/config/brand.json
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/brand/sdmc-logo-light.svg
Dimensions: ['200', '50']; size: 1024 bytes; priority: preserve.
Usage/components: sdmc/src/config/brand.json
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/brand/sdmc-logo.svg
Dimensions: ['200', '50']; size: 996 bytes; priority: preserve.
Usage/components: sdmc/src/config/brand.json
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/consultants/sachith-sandamanna.svg
Dimensions: ['370', '400']; size: 4226 bytes; priority: preserve.
Usage/components: sdmc/src/config/consultants.json
Recommendation: Preserve original; genuine client files pending where config says placeholder

## sdmc/src/assets/images/industries/established.svg
Dimensions: ['371', '330']; size: 4311 bytes; priority: low.
Usage/components: sdmc/src/config/industries.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/industries/individuals.svg
Dimensions: ['371', '330']; size: 4293 bytes; priority: low.
Usage/components: sdmc/src/config/industries.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/industries/services.svg
Dimensions: ['371', '330']; size: 4291 bytes; priority: low.
Usage/components: sdmc/src/config/industries.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/industries/sme.svg
Dimensions: ['371', '330']; size: 4290 bytes; priority: low.
Usage/components: sdmc/src/config/industries.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/industries/startups.svg
Dimensions: ['371', '330']; size: 4268 bytes; priority: low.
Usage/components: sdmc/src/config/industries.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/industries/trading.svg
Dimensions: ['371', '330']; size: 4274 bytes; priority: low.
Usage/components: sdmc/src/config/industries.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/a.png
Dimensions: [70, 70]; size: 1584 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/all-shape.png
Dimensions: [247, 213]; size: 3954 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service-details.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/all-shape2.png
Dimensions: [111, 111]; size: 2253 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/all-shape3.png
Dimensions: [311, 281]; size: 3802 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/all-shape4.png
Dimensions: [133, 280]; size: 2880 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/all-shape5.png
Dimensions: [309, 281]; size: 3788 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/all-shape6.png
Dimensions: [133, 283]; size: 3118 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/b.png
Dimensions: [70, 70]; size: 1686 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/blog-bg.png
Dimensions: [1920, 803]; size: 15246 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/box-bg.png
Dimensions: [295, 351]; size: 3133 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/box-bg2.png
Dimensions: [370, 363]; size: 2162 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/box-bg3.png
Dimensions: [278, 370]; size: 8680 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/box-bg4.png
Dimensions: [377, 272]; size: 8425 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/braitcam.png
Dimensions: [1920, 520]; size: 11329 bytes; priority: high.
Usage/components: sdmc/src/assets/css/consen-base.css, sdmc/src/assets/css/sdmc-sections.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Replace active template photography with locally generated illustrative photography

## sdmc/src/assets/images/resource/bx-bg.png
Dimensions: [270, 259]; size: 2294 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/c.png
Dimensions: [70, 70]; size: 1598 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/pricing.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/call-bg.png
Dimensions: [1545, 230]; size: 14223 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/call-bg2.jpg
Dimensions: [1920, 450]; size: 6465 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/case-shape2.png
Dimensions: [476, 213]; size: 2964 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/cda1.jpg
Dimensions: [1920, 622]; size: 8490 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/counter-bg23.jpg
Dimensions: [1920, 257]; size: 26307 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/date.png
Dimensions: [14, 14]; size: 361 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/dot-grid.png
Dimensions: [174, 174]; size: 2383 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/earth.png
Dimensions: [286, 244]; size: 6908 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/faq-bg.jpg
Dimensions: [1920, 722]; size: 9934 bytes; priority: high.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Replace active template photography with locally generated illustrative photography

## sdmc/src/assets/images/resource/faq-bg2.jpg
Dimensions: [1920, 789]; size: 10735 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/feature-bg.jpg
Dimensions: [1920, 726]; size: 16712 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/footer-bg.jpg
Dimensions: [1920, 656]; size: 45571 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, sdmc/src/assets/css/sdmc-theme.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/footer-bg.png
Dimensions: [1920, 703]; size: 14167 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/hand.png
Dimensions: [18, 18]; size: 598 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/line-shape.png
Dimensions: [315, 32]; size: 914 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/port.png
Dimensions: [370, 160]; size: 2124 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/process-bg.png
Dimensions: [1920, 560]; size: 17420 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/process-bg2.jpg
Dimensions: [1170, 301]; size: 25312 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/process-i1.png
Dimensions: [61, 56]; size: 798 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/process-i2.png
Dimensions: [61, 56]; size: 735 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/question.png
Dimensions: [22, 22]; size: 506 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/quote1.png
Dimensions: [30, 30]; size: 1013 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/service-bg.png
Dimensions: [1920, 865]; size: 11966 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/service-bg2.jpg
Dimensions: [1920, 886]; size: 11959 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/skill-bg.png
Dimensions: [1920, 691]; size: 9699 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/skill-bg2.jpg
Dimensions: [1920, 685]; size: 24252 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/square-line.png
Dimensions: [470, 22]; size: 673 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/srd3.jpg
Dimensions: [370, 464]; size: 4008 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/sub-bg.jpg
Dimensions: [1170, 246]; size: 11401 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/subscribe-bg.png
Dimensions: [1170, 168]; size: 2442 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/testi-bg.jpg
Dimensions: [1920, 938]; size: 12235 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/testimonial-bg.png
Dimensions: [1920, 742]; size: 2939 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/why-choose-bg.png
Dimensions: [1920, 742]; size: 70180 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/resource/why-choose.png
Dimensions: [570, 605]; size: 3048 bytes; priority: high.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Replace active template photography with locally generated illustrative photography

## sdmc/src/assets/images/resource/work-process-bg.png
Dimensions: [1920, 943]; size: 119926 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/services/accounting.svg
Dimensions: ['770', '450']; size: 6704 bytes; priority: low.
Usage/components: sdmc/src/config/services.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/services/consulting.svg
Dimensions: ['770', '450']; size: 6248 bytes; priority: low.
Usage/components: sdmc/src/config/services.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/services/corporate.svg
Dimensions: ['770', '450']; size: 6775 bytes; priority: low.
Usage/components: sdmc/src/config/services.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/services/erp.svg
Dimensions: ['770', '450']; size: 6752 bytes; priority: low.
Usage/components: sdmc/src/config/services.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/services/tax.svg
Dimensions: ['770', '450']; size: 6724 bytes; priority: low.
Usage/components: sdmc/src/config/services.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/services/training.svg
Dimensions: ['770', '450']; size: 6744 bytes; priority: low.
Usage/components: sdmc/src/config/services.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/banner.jpg
Dimensions: [1920, 870]; size: 11755 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/banner2.jpg
Dimensions: [1920, 870]; size: 11755 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/circle1.png
Dimensions: [54, 53]; size: 740 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/circle2.png
Dimensions: [9, 9]; size: 162 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/circle3.png
Dimensions: [30, 30]; size: 510 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/hero-bg.png
Dimensions: [1920, 900]; size: 11847 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/hero-bg2.jpg
Dimensions: [1920, 890]; size: 18491 bytes; priority: high.
Usage/components: sdmc/src/pages/index.html, sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Replace active template photography with locally generated illustrative photography

## sdmc/src/assets/images/slider/line.png
Dimensions: [675, 300]; size: 3811 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/shape2.png
Dimensions: [481, 460]; size: 14723 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/shape3.png
Dimensions: [404, 287]; size: 2495 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## sdmc/src/assets/images/slider/white-dot.png
Dimensions: [117, 117]; size: 2444 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/fonts/Flaticon.svg
Dimensions: None; size: 192525 bytes; priority: low.
Usage/components: consenbuyerfile/consen/assets/css/flaticon.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/ab-shape.png
Dimensions: [212, 222]; size: 9320 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/ab1.png
Dimensions: [60, 67]; size: 120421 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/ab2.png
Dimensions: [60, 66]; size: 120467 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about-2.png
Dimensions: [585, 531]; size: 11348 bytes; priority: low.
Usage/components: sdmc/src/pages/about.html, sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html
Recommendation: Replace active template photography with locally generated illustrative photography

## consenbuyerfile/consen/assets/images/about/about-bg.png
Dimensions: [1920, 957]; size: 13587 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about-bg2.jpg
Dimensions: [1920, 848]; size: 191970 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about-shape2.png
Dimensions: [222, 232]; size: 6323 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about-shape4.png
Dimensions: [101, 100]; size: 174 bytes; priority: low.
Usage/components: sdmc/src/pages/about.html, sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about-shpe.png
Dimensions: [499, 254]; size: 11362 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about.png
Dimensions: [627, 495]; size: 27468 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about2.png
Dimensions: [606, 607]; size: 27404 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/about3.png
Dimensions: [616, 652]; size: 2614 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/awoard.jpg
Dimensions: [170, 227]; size: 101646 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/about/ceo-bg.png
Dimensions: [1920, 709]; size: 24790 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/case/1.jpg
Dimensions: [990, 400]; size: 4565 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index-3.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/service-details.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/fav-icon/icon.png
Dimensions: [36, 36]; size: 1181 bytes; priority: low.
Usage/components: sdmc/src/config/brand.json, consenbuyerfile/consen/404.html, consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index-3.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service-details.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/logo.png
Dimensions: [200, 50]; size: 2976 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index-3.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service-details.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/logo2.png
Dimensions: [200, 50]; size: 3078 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index-3.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/case1.png
Dimensions: [370, 459]; size: 1471 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/case2.png
Dimensions: [371, 459]; size: 1432 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/case3.png
Dimensions: [371, 459]; size: 1432 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/prt1.jpg
Dimensions: [423, 500]; size: 2815 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/prt2.jpg
Dimensions: [423, 500]; size: 2815 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/prt3.jpg
Dimensions: [423, 500]; size: 2815 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/prt4.jpg
Dimensions: [423, 500]; size: 2815 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/study1.png
Dimensions: [371, 330]; size: 1320 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/study2.png
Dimensions: [371, 330]; size: 1320 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/study3.png
Dimensions: [371, 330]; size: 1320 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/study4.png
Dimensions: [371, 330]; size: 1320 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/study5.png
Dimensions: [371, 330]; size: 1320 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/project/study6.png
Dimensions: [371, 330]; size: 1320 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/1-side-img.png
Dimensions: [570, 620]; size: 2550 bytes; priority: low.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/404.png
Dimensions: [728, 338]; size: 2993 bytes; priority: low.
Usage/components: consenbuyerfile/consen/404.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/a.png
Dimensions: [70, 70]; size: 1850 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/abouts_1.png
Dimensions: [535, 400]; size: 2108 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/abouts_2.png
Dimensions: [535, 400]; size: 2108 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/all-shape.png
Dimensions: [247, 213]; size: 5427 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service-details.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/all-shape2.png
Dimensions: [111, 111]; size: 2300 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/all-shape3.png
Dimensions: [311, 281]; size: 10432 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/all-shape4.png
Dimensions: [133, 280]; size: 6062 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/all-shape5.png
Dimensions: [309, 281]; size: 4581 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/all-shape6.png
Dimensions: [133, 283]; size: 7638 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/allian.png
Dimensions: [141, 42]; size: 398 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/app-store.png
Dimensions: [139, 47]; size: 2499 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/b.png
Dimensions: [70, 70]; size: 2112 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/basic.png
Dimensions: [60, 60]; size: 1011 bytes; priority: low.
Usage/components: consenbuyerfile/consen/pricing.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/big-dot.png
Dimensions: [126, 126]; size: 2402 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/bl1.jpg
Dimensions: [370, 280]; size: 1544 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/bl2.jpg
Dimensions: [370, 280]; size: 1544 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/bl3.jpg
Dimensions: [370, 280]; size: 1544 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-1.jpg
Dimensions: [730, 493]; size: 3240 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-list.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-2.jpg
Dimensions: [730, 493]; size: 3240 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-list.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-3.jpg
Dimensions: [730, 493]; size: 3240 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-list.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-4.jpg
Dimensions: [730, 493]; size: 3240 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-list.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-5.jpg
Dimensions: [730, 493]; size: 3240 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-list.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-6.jpg
Dimensions: [730, 493]; size: 3240 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-list.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-bg.png
Dimensions: [1920, 803]; size: 5869 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-icon.png
Dimensions: [24, 24]; size: 563 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-sm-1.jpg
Dimensions: [370, 250]; size: 1332 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-grid.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog-sm-2.jpg
Dimensions: [370, 250]; size: 1332 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-grid.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog1.png
Dimensions: [370, 250]; size: 1332 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog2.png
Dimensions: [370, 250]; size: 1332 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/blog3.png
Dimensions: [370, 250]; size: 1332 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/box-bg.png
Dimensions: [295, 351]; size: 2743 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/box-bg2.png
Dimensions: [370, 363]; size: 1274 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/box-bg3.png
Dimensions: [278, 370]; size: 14051 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/box-bg4.png
Dimensions: [377, 272]; size: 13574 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/br1.png
Dimensions: [186, 33]; size: 1049 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/br2.png
Dimensions: [188, 28]; size: 1055 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/br3.png
Dimensions: [174, 33]; size: 991 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/br4.png
Dimensions: [176, 30]; size: 1118 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/braitcam.png
Dimensions: [1920, 520]; size: 41308 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, sdmc/src/assets/css/sdmc-sections.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Replace active template photography with locally generated illustrative photography

## consenbuyerfile/consen/assets/images/resource/brand-1.png
Dimensions: [400, 267]; size: 1469 bytes; priority: low.
Usage/components: consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/brand-2.png
Dimensions: [400, 267]; size: 1469 bytes; priority: low.
Usage/components: consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/brand-3.png
Dimensions: [400, 267]; size: 1469 bytes; priority: low.
Usage/components: consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/brand-4.png
Dimensions: [400, 267]; size: 1469 bytes; priority: low.
Usage/components: consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/brand-5.png
Dimensions: [400, 267]; size: 1469 bytes; priority: low.
Usage/components: consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/bx-bg.png
Dimensions: [270, 259]; size: 2083 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/c.png
Dimensions: [70, 70]; size: 1795 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/pricing.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/call-bg.png
Dimensions: [1545, 230]; size: 23129 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/call-bg2.jpg
Dimensions: [1920, 450]; size: 10571 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/case-shape.png
Dimensions: [250, 251]; size: 757 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/case-shape2.png
Dimensions: [476, 213]; size: 3062 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/cda1.jpg
Dimensions: [1920, 622]; size: 11203 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/counter-bg23.jpg
Dimensions: [1920, 257]; size: 36970 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/date.png
Dimensions: [14, 14]; size: 423 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/details-icon1.jpg
Dimensions: [70, 70]; size: 37286 bytes; priority: low.
Usage/components: consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/details-icon2.jpg
Dimensions: [70, 70]; size: 35028 bytes; priority: low.
Usage/components: consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/details-icon3.jpg
Dimensions: [70, 70]; size: 36073 bytes; priority: low.
Usage/components: consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/details-icon4.jpg
Dimensions: [70, 70]; size: 36657 bytes; priority: low.
Usage/components: consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/dreamit-shape.png
Dimensions: [158, 159]; size: 2767 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/earth.png
Dimensions: [286, 244]; size: 11220 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/faq-bg.jpg
Dimensions: [1920, 722]; size: 10471 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Replace active template photography with locally generated illustrative photography

## consenbuyerfile/consen/assets/images/resource/faq-bg2.jpg
Dimensions: [1920, 789]; size: 18131 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/feature-bg.jpg
Dimensions: [1920, 726]; size: 14793 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/figma.png
Dimensions: [141, 42]; size: 398 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/footer-bg.jpg
Dimensions: [1920, 656]; size: 311637 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, sdmc/src/assets/css/sdmc-theme.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/footer-bg.png
Dimensions: [1920, 703]; size: 52496 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/footer1.png
Dimensions: [70, 70]; size: 224 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/footer2.png
Dimensions: [70, 70]; size: 224 bytes; priority: low.
Usage/components: consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/fv1.png
Dimensions: [60, 56]; size: 118895 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/fv2.png
Dimensions: [60, 60]; size: 118760 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/fv3.png
Dimensions: [56, 56]; size: 119299 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/google-play.png
Dimensions: [138, 47]; size: 3014 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/google.png
Dimensions: [141, 42]; size: 398 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/hand.png
Dimensions: [18, 18]; size: 408 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/iab1.jpg
Dimensions: [1920, 520]; size: 11521 bytes; priority: low.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/img-1.png
Dimensions: [215, 170]; size: 730 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/img-2.png
Dimensions: [215, 170]; size: 730 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/img-3.png
Dimensions: [215, 170]; size: 730 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/line-shape.png
Dimensions: [315, 32]; size: 914 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/main1.png
Dimensions: [60, 60]; size: 1693 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/main2.png
Dimensions: [60, 60]; size: 1550 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/main3.png
Dimensions: [60, 60]; size: 1280 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/port.png
Dimensions: [370, 160]; size: 2571 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/portfolio-details.jpg
Dimensions: [495, 495]; size: 2125 bytes; priority: low.
Usage/components: consenbuyerfile/consen/portfolio-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/premium.png
Dimensions: [60, 60]; size: 1126 bytes; priority: low.
Usage/components: consenbuyerfile/consen/pricing.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/process-bg.png
Dimensions: [1920, 560]; size: 165007 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/process-bg2.jpg
Dimensions: [1170, 301]; size: 39488 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/process-i1.png
Dimensions: [61, 56]; size: 426 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/process-i2.png
Dimensions: [61, 56]; size: 426 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/process-shape.png
Dimensions: [278, 278]; size: 2113 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/question.png
Dimensions: [22, 22]; size: 506 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/quote1.png
Dimensions: [30, 30]; size: 660 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/red-dot.png
Dimensions: [174, 174]; size: 2592 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service-details.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/redit.png
Dimensions: [141, 42]; size: 398 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-bg.png
Dimensions: [1920, 865]; size: 37623 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-bg2.jpg
Dimensions: [1920, 886]; size: 11815 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon.png
Dimensions: [38, 38]; size: 788 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon2.png
Dimensions: [40, 40]; size: 884 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon3.png
Dimensions: [38, 38]; size: 826 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon4.png
Dimensions: [38, 38]; size: 953 bytes; priority: low.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon5.png
Dimensions: [54, 54]; size: 1307 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon6.png
Dimensions: [50, 50]; size: 1365 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon7.png
Dimensions: [50, 50]; size: 1143 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-icon8.png
Dimensions: [50, 46]; size: 883 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/service-top-img.png
Dimensions: [375, 136]; size: 1381 bytes; priority: low.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/sket.png
Dimensions: [141, 42]; size: 398 bytes; priority: low.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/skill-bg.png
Dimensions: [1920, 691]; size: 30031 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/skill-bg2.jpg
Dimensions: [1920, 685]; size: 231474 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/skill-shape.png
Dimensions: [44, 44]; size: 347 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/skill.png
Dimensions: [627, 495]; size: 2781 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/small-dot.png
Dimensions: [49, 38]; size: 553 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/square-line.png
Dimensions: [470, 22]; size: 1618 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/sr1.jpg
Dimensions: [350, 250]; size: 1367 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/sr2.jpg
Dimensions: [350, 250]; size: 1367 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/sr3.jpg
Dimensions: [350, 250]; size: 1367 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/srd1.jpg
Dimensions: [770, 450]; size: 2956 bytes; priority: low.
Usage/components: consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/srd2.jpg
Dimensions: [300, 250]; size: 1097 bytes; priority: low.
Usage/components: consenbuyerfile/consen/service-details.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/srd3.jpg
Dimensions: [370, 464]; size: 52054 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/srv1.png
Dimensions: [91, 71]; size: 119517 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/srv2.png
Dimensions: [91, 71]; size: 119034 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/srv3.png
Dimensions: [91, 71]; size: 119786 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/standard.png
Dimensions: [60, 60]; size: 1238 bytes; priority: low.
Usage/components: consenbuyerfile/consen/pricing.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/sub-bg.jpg
Dimensions: [1170, 246]; size: 159876 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/sub-img.jpg
Dimensions: [370, 246]; size: 1403 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/subscribe-bg.png
Dimensions: [1170, 168]; size: 2669 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/team-1.jpg
Dimensions: [370, 400]; size: 1329 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/team-2.jpg
Dimensions: [370, 400]; size: 1329 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/team-3.jpg
Dimensions: [370, 400]; size: 1329 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/team.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testi-bg.jpg
Dimensions: [1920, 938]; size: 205964 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testi-icon.png
Dimensions: [40, 31]; size: 118071 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testi-img.png
Dimensions: [549, 506]; size: 19131 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testi1.png
Dimensions: [76, 76]; size: 262 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testi2.png
Dimensions: [76, 76]; size: 262 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testi3.png
Dimensions: [76, 76]; size: 262 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testimonial-bg.png
Dimensions: [1920, 742]; size: 18627 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/testimonial-map.png
Dimensions: [747, 714]; size: 48203 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/why-choose-bg.png
Dimensions: [1920, 742]; size: 70180 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/resource/why-choose.png
Dimensions: [570, 605]; size: 2578 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Replace active template photography with locally generated illustrative photography

## consenbuyerfile/consen/assets/images/resource/work-process-bg.png
Dimensions: [1920, 943]; size: 63663 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/banner-img.png
Dimensions: [549, 506]; size: 19131 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/banner-img2.png
Dimensions: [616, 550]; size: 23479 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/banner-sp.png
Dimensions: [151, 151]; size: 120666 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index-3.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/banner.jpg
Dimensions: [1920, 870]; size: 19931 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/banner2.jpg
Dimensions: [1920, 870]; size: 19931 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/call.png
Dimensions: [60, 60]; size: 849 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/circle1.png
Dimensions: [54, 53]; size: 475 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/circle2.png
Dimensions: [9, 9]; size: 145 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/circle3.png
Dimensions: [30, 30]; size: 327 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/hero-bg.png
Dimensions: [1920, 900]; size: 11542 bytes; priority: low.
Usage/components: sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/hero-bg2.jpg
Dimensions: [1920, 890]; size: 12644 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/assets/css/style.css
Recommendation: Replace active template photography with locally generated illustrative photography

## consenbuyerfile/consen/assets/images/slider/hero-img.png
Dimensions: [600, 539]; size: 2843 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/hero-line.png
Dimensions: [361, 376]; size: 2726 bytes; priority: low.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/hero-shape.png
Dimensions: [452, 337]; size: 9030 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/hero-shape2.png
Dimensions: [361, 376]; size: 2648 bytes; priority: low.
Usage/components: consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/line.png
Dimensions: [675, 300]; size: 4542 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, sdmc/src/assets/css/consen-base.css, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/assets/css/style.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/shape2.png
Dimensions: [481, 460]; size: 27792 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/shape3.png
Dimensions: [404, 287]; size: 3254 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/images/slider/white-dot.png
Dimensions: [117, 117]; size: 2444 bytes; priority: low.
Usage/components: sdmc/src/pages/index.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/landing-2.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/webfonts/fa-brands-400.svg
Dimensions: None; size: 730302 bytes; priority: low.
Usage/components: consenbuyerfile/consen/assets/css/all.min.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/webfonts/fa-regular-400.svg
Dimensions: None; size: 144715 bytes; priority: low.
Usage/components: consenbuyerfile/consen/assets/css/all.min.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/assets/webfonts/fa-solid-900.svg
Dimensions: None; size: 914125 bytes; priority: low.
Usage/components: consenbuyerfile/consen/assets/css/all.min.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/close.gif
Dimensions: [20, 20]; size: 1144 bytes; priority: low.
Usage/components: consenbuyerfile/consen/venobox/venobox.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/next.gif
Dimensions: [30, 30]; size: 1177 bytes; priority: low.
Usage/components: consenbuyerfile/consen/venobox/venobox.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/preload-circle.png
Dimensions: [576, 32]; size: 15933 bytes; priority: low.
Usage/components: consenbuyerfile/consen/venobox/venobox.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/preload-dots.png
Dimensions: [768, 11]; size: 14158 bytes; priority: low.
Usage/components: consenbuyerfile/consen/venobox/venobox.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/preload-ios.png
Dimensions: [384, 32]; size: 31122 bytes; priority: low.
Usage/components: consenbuyerfile/consen/venobox/venobox.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/preload-quads.png
Dimensions: [384, 10]; size: 11132 bytes; priority: low.
Usage/components: consenbuyerfile/consen/venobox/venobox.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/preload.png
Dimensions: [576, 32]; size: 15933 bytes; priority: low.
Usage/components: No filename reference found; unused or indirect template resource.
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen/venobox/prev.gif
Dimensions: [30, 30]; size: 1177 bytes; priority: low.
Usage/components: consenbuyerfile/consen/venobox/venobox.css
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen-documentation/img/favicon.png
Dimensions: [36, 36]; size: 1181 bytes; priority: low.
Usage/components: sdmc/src/config/brand.json
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets

## consenbuyerfile/consen-documentation/img/logo.png
Dimensions: [200, 50]; size: 2976 bytes; priority: low.
Usage/components: consenbuyerfile/consen/about.html, consenbuyerfile/consen/blog-2column.html, consenbuyerfile/consen/blog-details.html, consenbuyerfile/consen/blog-grid.html, consenbuyerfile/consen/blog-list.html, consenbuyerfile/consen/contact.html, consenbuyerfile/consen/index-2.html, consenbuyerfile/consen/index-3.html, consenbuyerfile/consen/index.html, consenbuyerfile/consen/landing-1.html, consenbuyerfile/consen/landing-2.html, consenbuyerfile/consen/portfolio-details.html, consenbuyerfile/consen/portfolio.html, consenbuyerfile/consen/pricing.html, consenbuyerfile/consen/service-details.html, consenbuyerfile/consen/service.html, consenbuyerfile/consen/team.html, consenbuyerfile/consen/testimonial.html
Recommendation: Retain suitable SVGs/decorations; do not introduce unused assets
