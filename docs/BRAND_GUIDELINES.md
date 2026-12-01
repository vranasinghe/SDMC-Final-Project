# SDMC Brand Guidelines (web)

**Status:** working guidelines for the website, 2026-11-28. The logo is a **temporary wordmark** until the client supplies the original (see CONTENT_APPROVAL.md §5).

## 1. Identity

- **Name:** S&D Management Consultants, or SDMC for short.
- **Tagline:** *Expert Guidance. Stronger Businesses.*
- **Positioning:** professional tax, accounting and business advisory solutions for individuals and organisations in Sri Lanka. SDMC is a broad advisory firm, not only a tax office.
- **Voice:** professional, plain and practical. No superlatives we can't prove, and no statistics, testimonials or credentials unless the client has verified them.

## 2. Colour

| Colour | Hex | Role token(s) | Use for | Never use for |
|---|---|---|---|---|
| Corporate Navy | `#12316B` | `--sdmc-navy`, `--sdmc-heading`, `--sdmc-band` | Headings, large bands, sticky header, footer | — |
| Deep Navy | `#0B1F47` | `--sdmc-navy-deep`, `--sdmc-surface-dark` | Dark sections (replaces the template's near-black), page banners | — |
| Royal Blue | `#1769C2` | `--sdmc-blue`, `--sdmc-accent`, `--sdmc-link`, `--sdmc-focus` | Icons, eyebrows, highlighted words, links, accent bars, focus rings | Large body-text blocks |
| Brand Red | `#B82D32` (hover `#97242A`) | `--sdmc-red`, `--sdmc-btn`, `--sdmc-active` | Primary calls to action, current nav item, active filter, error text | Decoration, large fills |
| Premium Gold | `#C6A15B` | `--sdmc-gold`, `--sdmc-decor`, `--sdmc-accent-on-dark` | Thin rules, dot grids, curve lines; eyebrows and highlights **on navy only** | **Text on white or grey** (fails contrast at 2.4:1) |
| Soft Grey | `#F5F7FA` | `--sdmc-grey` | Alternating light sections, icon circles | — |
| White | `#FFFFFF` | `--sdmc-white` | Main surfaces | — |
| Main text | `#1E293B` | `--sdmc-text` | Strong text, labels, form values | — |
| Secondary text | `#64748B` (on grey: `#5A6A80`) | `--sdmc-body`, `--sdmc-text-muted(-on-grey)` | Paragraphs, captions | `#64748B` on Soft Grey (4.43:1 fails) |
| Border | `#E2E8F0` | `--sdmc-border` | Card borders, dividers. Form inputs use `#94A3B8` for 3:1 non-text contrast | — |

**Balance (guideline, not a rule):** white and grey surfaces about 60%, navy and blue about 30%, red about 8%, gold about 2%.

**Measured contrast (WCAG 2.x):**

| Pair | Ratio | Result |
|---|---|---|
| Navy on white | 12.52 | Pass |
| Blue on white | 5.47 | Pass |
| Red on white, and white on red | 6.07 | Pass |
| Gold on navy | 5.16 | Pass |
| Gold on deep navy | 6.65 | Pass |
| Secondary text on white | 4.76 | Pass |
| Secondary text on grey (darker shade) | 5.14 | Pass |

The colours are defined once in `sdmc/src/config/brand.json`. Components use **role tokens**, so a role's colour can change without editing any component.

## 3. Typography

| Use | Family | Weights loaded | Size |
|---|---|---|---|
| Headings, nav, buttons, labels | **Fira Sans** | 400, 500, 600, 700 | Hero 36→66px (`clamp`), H1 32→50px, section titles 26→36px, H3 20→24px |
| Body text | **Rubik** | 400, 500, 600 | 16px, line-height 1.65 |
| Fallbacks | Segoe UI, Arial, sans-serif | — | — |

Fonts are **self-hosted** (Phase 8) from `assets/fonts/` as WOFF2, latin + latin-ext subsets only, with `font-display: swap`; Rubik is one variable file covering 400–600. The two faces used above the fold (Rubik, Fira Sans 700) are preloaded. Both families are SIL Open Font Licence 1.1 (licence files ship beside the fonts). That is 5 families-weights in use, down from the template's 45+ files. Poppins, Saira Condensed, Roboto and italics have been dropped. Weight 300 appears only in unused template components and falls back to 400.

## 4. Logo

**Temporary wordmark.** A navy "S&D" monogram square with a gold base bar, then "SDMC" with a short red underline and "S&D Management Consultants" beneath.

| File | Use |
|---|---|
| `sdmc-logo.svg` | Light backgrounds |
| `sdmc-logo-light.svg` | Navy backgrounds |
| `sdmc-icon.svg` | Small spaces (square) |
| `favicon.png` (32px), `apple-touch-icon.png` (180px), `icon-512.png` | Browser and device icons |
| `og-default.png` (1200×630) | Social share image |

- **Slot sizes:** 200×50 in the desktop header and footer, 160×40 in the mobile header (140×35 under 375px). Images use `object-fit: contain`, so a replacement logo with a different aspect ratio still fits.
- **Clear space:** at least the height of the "S&D" square's cyan bar ×3 on every side.
- **Do not** recolour, stretch, add effects, or set the wordmark on photos without a navy overlay.
- **Replacement:** put the client's files at the same paths, or change `brand.json → logo`. No HTML changes are needed.

## 5. Imagery

- **Illustrative photography is integrated locally for client review.** See `image-audit/02-photography-design-system.md` and `image-audit/04-asset-manifest.json` for generated photographs, provenance, crops and approval status. Original branded panels remain preserved. Generated people and rooms never represent verified SDMC employees, clients or premises; named consultant profiles retain their neutral initials until genuine client photography is supplied.
- **People:** never attach a stock photo to a named person. Sachith Sandamanna's profile uses an "SS" initials tile until an approved photograph is supplied.
- Stock photography, when approved, may illustrate *topics* (meetings, documents, Colombo). It must not be presented as SDMC staff or offices.
- Photos placed behind text need a navy overlay of about 85–90% so the text stays readable.

## 6. Decorative elements (from the template, recoloured)

The template's decorations keep their **exact shapes**. Only their colours change, done by `sdmc/tools/recolour-images.py` and listed in `sdmc/tools/image-plan.json`:

| Element | Colour |
|---|---|
| Hero blobs, corner chevron stacks, dot grids, about-section frame, process icons | Royal Blue |
| Curve lines, diamond rule, small hero dots | Gold |
| Hero ring accent | Red |
| CTA, process and subscribe band textures | Navy |
| Former near-black textures | Deep Navy (detail preserved) |
| About-section badge | **Redrawn** (the template's version had demo wording baked in). It now shows "EXPERT GUIDANCE • STRONGER BUSINESSES" around an S&D monogram |

Rules:
- Use decorations sparingly, one or two per section, as in Landing 2.
- No new gradients beyond the template's own image overlays.
- No extra rounding: cards keep the template's 5px radius, and buttons keep the 30px pill shape.

## 7. Icons

Use **Bootstrap Icons** for all interface and service icons. Service categories are mapped as follows:

| Category | Icon |
|---|---|
| Tax | `bi-receipt` |
| Accounting | `bi-calculator` |
| Corporate | `bi-building` |
| Consulting | `bi-graph-up-arrow` |
| ERP | `bi-diagram-3` |
| Training | `bi-mortarboard` |

Decorative icons carry `aria-hidden="true"`. Icon-only buttons need a text label.
