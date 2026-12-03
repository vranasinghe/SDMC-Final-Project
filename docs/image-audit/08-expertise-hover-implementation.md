# Expertise card hover photography

Added three distinct Sri Lankan corporate activity photographs for the homepage core-expertise cards. The white default cards and original wording are retained. Each whole card is now a link to the same service category; hover or keyboard focus reveals the matching photo with a navy text scrim. On touch devices, links remain available without a hover requirement. Reduced motion disables the fade. No JavaScript is needed for the reveal.

Assets are illustrative generated photographs, not SDMC staff/client portraits. Approval remains pending client review; the shared AI photography disclosure is retained. All three have native 1120×1400 WebP masters plus 480px and 768px variants, explicitly sized, lazy-loaded and self-hosted. Nine files added; the complete library now contains 31 generated photographs and 115 WebP files. All 292 original assets remain unchanged.

Mapping:
- Tax & Compliance → expertise-tax-compliance → services.html#tax
- Accounting & Finance → expertise-accounting-finance → services.html#accounting
- Business & Corporate Advisory → expertise-business-corporate → services.html#consulting

Validation:
- Staging build: 21 pages, zero warnings.
- 12 card/viewport checks at 375, 768, 1024 and 1440px: photo loads, correct unique image, readable hover text, keyboard reveal, stable dimensions and correct links; normal-motion hover also passes.
- Existing homepage interaction/accessibility suite: 106/106 passed.
- Homepage responsive sweep: all eight requested widths passed, zero failures.
- Manifest, WebP dimensions, source sets and original preservation checks pass; no detector findings; whitespace check passes.
- Earlier performance measurements in report 05 belong to the preceding photography milestone and do not include these three new hover photos.

Changed application files: build/build.mjs, src/config/home.json, src/pages/index.html, src/assets/css/sdmc-photography.css, src/config/photography.json; new photographs under src/assets/images/sdmc/expertise/. Optimizer extended to support 4:5 expertise compositions. New targeted test: tests/expertise_hover_checks.py. This report, generation-output records, prompts and the asset manifest record provenance. Screenshots and test reports: expertise-hover/.

## Generation prompts

### expertise-tax-compliance
Create one photorealistic commercial corporate photograph, portrait 4:5 composition ideally 1200x1500. Authentic Sri Lankan South Asian adults in a modest modern Colombo office, candid working expressions, natural daylight, neutral realistic colour, natural skin texture, anatomically correct hands and believable office objects. Professional tropical office clothing. Place faces and main activity in UPPER HALF with comfortable safe margins, lower half shows quiet desk and folders to allow an HTML text overlay. No writing, logos, signage, certificates, readable financial information or statistics, no handshakes, no artificial blue/red tint. Fictional illustrative professionals, not verified SDMC staff or clients. An experienced Sri Lankan female tax advisor with short hair and glasses helping a male small business owner sort expense receipts and tax records at a desk, plain folders, a calculator, concentrated helpful expressions.

### expertise-accounting-finance
Create one photorealistic commercial corporate photograph, portrait 4:5 composition ideally 1200x1500. Authentic Sri Lankan South Asian adults in a modest modern Colombo office, candid working expressions, natural daylight, neutral realistic colour, natural skin texture, anatomically correct hands and believable office objects. Professional tropical office clothing. Place faces and main activity in UPPER HALF with comfortable safe margins, lower half shows quiet desk and folders to allow an HTML text overlay. No writing, logos, signage, certificates, readable financial information or statistics, no handshakes, no artificial blue/red tint. Fictional illustrative professionals, not verified SDMC staff or clients. A Sri Lankan male accountant in his late thirties in a light blue shirt reconciling a ledger with a calculator and laptop while a female finance colleague reviews supporting records. Close candid working scene, two distinct people.

### expertise-business-corporate
Create one photorealistic commercial corporate photograph, portrait 4:5 composition ideally 1200x1500. Authentic Sri Lankan South Asian adults in a modest modern Colombo office, candid working expressions, natural daylight, neutral realistic colour, natural skin texture, anatomically correct hands and believable office objects. Professional tropical office clothing. Place faces and main activity in UPPER HALF with comfortable safe margins, lower half shows quiet desk and folders to allow an HTML text overlay. No writing, logos, signage, certificates, readable financial information or statistics, no handshakes, no artificial blue/red tint. Fictional illustrative professionals, not verified SDMC staff or clients. A Sri Lankan senior woman business consultant in a beige blazer discussing an operating plan with a younger male company director, reviewing a plain company binder at a small meeting table, attentive thoughtful expressions.

