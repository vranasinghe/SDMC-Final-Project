# SDMC — S&D Management Consultants

A corporate website for S&D Management Consultants, presenting tax, accounting and business advisory services in Sri Lanka. The project combines a customised Consen template with a small static site generator built on Node.js.

The website uses HTML, CSS and JavaScript without a frontend framework or npm runtime dependencies. Content, navigation and brand settings are maintained in JSON configuration files.

## Project status

The default build is a **staging preview** with search indexing disabled. It currently generates 21 pages, including draft legal pages and 11 service detail pages.

Consultation forms validate input in the browser, but the current configuration has no connected submission endpoint. Visitors should contact SDMC by telephone or email. No appointment is confirmed through the website. A live enquiry workflow requires separate implementation and approval.

Outstanding content, identity assets and service-scope details are tracked in the [content approval register](docs/CONTENT_APPROVAL.md).

## Features

- Service catalogue organised into six categories, with 11 individual service pages.
- About, industries, contact and consultation pages.
- Knowledge Centre templates for approved articles; no articles are currently published.
- Responsive navigation, service filtering and FAQ interactions.
- Keyboard navigation, visible focus states and reduced-motion support.
- Configurable branding and self-hosted Fira Sans and Rubik fonts.
- Responsive WebP photography with lazy loading and an illustrative-image disclosure.
- Page metadata, canonical URLs and structured data, with production sitemap generation.
- Automated browser, responsive, asset and performance checks.

## Technology

- **Website:** HTML templates, CSS, Bootstrap 4.6 and plain JavaScript.
- **Build:** Node.js built-in modules and a custom template engine.
- **Content:** JSON files under `sdmc/src/config/`.
- **Validation:** Python, Playwright and image-processing tools.
- **Performance measurement:** Lighthouse and browser-based probes.

## Getting started

### Requirements

- Git to clone the repository.
- Node.js 18 or newer; tested with Node.js 24.
- npm, included with Node.js.

Python is only needed for test suites and asset-processing tools. It is not required to build or preview the website.

### Clone, build and preview

```sh
git clone https://github.com/vranasinghe/SDMC.git
cd SDMC/sdmc
npm run build
npm run serve
```

Open **[http://127.0.0.1:8080/](http://127.0.0.1:8080/)**. The server binds to the local IPv4 address; this URL also avoids ambiguity when another application responds to `localhost` over IPv6.

No `npm install` step is required for the build or preview server. On Windows PowerShell, use `npm.cmd` instead of `npm` if execution policy blocks the npm PowerShell script.

To use another port:

```sh
npm run serve -- --port=8081
```

Open `http://127.0.0.1:8081/` for that server. Stop the preview with `Ctrl+C`.

The preview serves generated files and does not rebuild automatically. After editing source files, rerun `npm run build` and refresh the browser.

## Repository structure

```text
SDMC/
├── sdmc/
│   ├── src/
│   │   ├── config/       # Content, contact details and brand settings
│   │   ├── pages/        # Page, service and article templates
│   │   ├── partials/     # Reusable navigation, footer, forms and components
│   │   ├── layouts/      # Page layout wrappers
│   │   └── assets/       # Stylesheets, scripts, fonts and images
│   ├── build/            # Static generator, template engine and preview server
│   ├── tests/            # Browser, asset, responsive and performance checks
│   ├── tools/            # Development and asset-processing utilities
│   └── dist/             # Generated website; excluded from version control
├── docs/                 # Architecture, brand, approvals and audits
├── consenbuyerfile/       # Preserved original template resources
└── README.md
```

Keep `consenbuyerfile/` available: the build uses an allow-listed selection of original template resources. Edit the active website under `sdmc/src/`, rather than the original template or generated output.

## Editing content and branding

Update the relevant file under `sdmc/src/config/`, then rebuild:

- `site.json` and `contact.json`: business identity and contact information.
- `brand.json`: colour tokens, typography and logo paths.
- `navigation.json`: shared navigation and call-to-action links.
- `services.json` and `service-details.json`: service categories and detailed content.
- `home.json`, `about.json` and `industries.json`: page content.
- `consultants.json`, `faqs.json` and `articles.json`: consultant information, FAQs and approved articles.
- `photography.json`: image placement and responsive image configuration.
- `forms.json`, `legal.json` and `seo.json`: form settings, legal content and metadata.

Layout changes belong in `src/pages/`, `src/partials/` or `src/layouts/`. Follow the [brand guidelines](docs/BRAND_GUIDELINES.md). The current wordmark is temporary; generated photographs are illustrative and must not be presented as actual staff, clients or company premises.

## Build and release workflow

Run these commands from `sdmc/`:

```sh
npm run build        # Staging: noindex and robots Disallow
npm run serve        # Local preview with Brotli/gzip support
npm run build:prod   # Production output with production validation
```

The production build excludes pages marked as drafts and generates production `robots.txt` and `sitemap.xml` files. With the current approvals, it produces 19 pages. Counts change as approved content is added.

**A production build does not deploy the website.** Publish only after the required content and release approvals. Deploy the contents of `sdmc/dist/` to a static host configured for Brotli or gzip compression. The bundled preview server is a development tool.

After local production validation, run `npm run build` again to restore staging indexing protections. Do not edit `dist/` directly; each build regenerates it.

## Testing

Install the optional test dependencies in your preferred Python environment:

```sh
python -m pip install playwright Pillow numpy
```

Browser tests use installed Microsoft Edge where available, with a Chromium fallback. If needed, install the Playwright browser:

```sh
python -m playwright install chromium
```

Build the website and leave the preview server running. In another terminal, run the checks from `sdmc/`:

```sh
python -I tests/site_checks.py --base http://127.0.0.1:8080
python -I tests/interaction_checks.py --base http://127.0.0.1:8080
python -I tests/focus_checks.py --base http://127.0.0.1:8080
python -I tests/motion_checks.py --base http://127.0.0.1:8080
python -I tests/responsive_checks.py --base http://127.0.0.1:8080
python -I tests/asset_checks.py --base http://127.0.0.1:8080
python -I tests/photography_checks.py
```

The production SEO suite expects a production build, including its sitemap and indexing directives:

```sh
npm run build:prod
python -I tests/seo_checks.py --base http://127.0.0.1:8080
npm run build
```

For visual regression, performance tooling and additional asset utilities, see the [developer README](sdmc/README.md). Lighthouse uses additional tooling described there. Automated accessibility checks support review; they do not replace manual assistive-technology testing.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Brand guidelines](docs/BRAND_GUIDELINES.md)
- [Content approval register](docs/CONTENT_APPROVAL.md)
- [Security baseline](docs/SECURITY_BASELINE.md)
- [Backend integration plan](docs/BACKEND_INTEGRATION_PLAN.md)
- [Implementation plan](docs/IMPLEMENTATION_PLAN.md)
- [Test report](docs/TEST_REPORT.md)
- [Developer README](sdmc/README.md)

Generated output, local logs and selected diagnostic artifacts are excluded from version control. Some audit documents reference evidence available only in the original local workspace.

## Maintenance and licensing

Keep changes focused, update the relevant documentation and run checks appropriate to the affected behaviour. Use synthetic data for form tests, and keep credentials and visitor information out of source control.

The package is marked `UNLICENSED`. Original Consen template resources and third-party assets retain their supplied licensing terms; this README does not change those terms.
