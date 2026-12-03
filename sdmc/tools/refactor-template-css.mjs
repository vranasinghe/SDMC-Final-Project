#!/usr/bin/env node
// One-shot, re-runnable refactor of the Consen template CSS into SDMC-owned copies.
//
// Reads (never modifies) the original template stylesheets and writes:
//   src/assets/css/consen-base.css        ← theme-default.css + style.css
//   src/assets/css/consen-responsive.css  ← responsive.css
//   ../docs/CSS_REFACTOR_MAP.md           ← every colour replacement, for review
//
// Orange is NOT globally replaced: each declaration is mapped to a semantic
// SDMC role token according to what the component does (see classify()).
// Run: node tools/refactor-template-css.mjs

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const TPL = path.resolve(ROOT, '../consenbuyerfile/consen/assets/css');
const OUT = path.join(ROOT, 'src/assets/css');
const DOC = path.resolve(ROOT, '../docs/CSS_REFACTOR_MAP.md');

const ORANGE = /#ff3[a-d]00(?:[0-9a-f]{2})?\b|#f16722\b|#d1651a\b|#c1282a\b|#fb8a42\b|#ee3c00\b|#f83d04\b|#fb3b01\b|#fe6637\b|#ff784e\b|#fe4e5b\b|#9a241c\b|#f10\b|#f00\b|rgba?\(\s*(?:255\s*,\s*(?:59|60)|204\s*,\s*48)\s*,\s*0\s*(?:,\s*[\d.]+\s*)?\)/gi;
const DARK = /#10102e\b|#11112e\b|#11102f\b|#131323(?:[0-9a-f]{2})?\b|#00132b\b|#141323\b|#211e3b\b|#050a1e\b|#001d23\b|#14212a\b|#1f2932\b|#373644\b|rgba\(\s*3\s*,\s*4\s*,\s*34\s*,\s*[\d.]+\s*\)/gi;
const HEADING_TEXT = /#232323\b|#0d0e14\b/gi;
const BODY_TEXT = /#686868\b|#616161\b/gi;

const BTN = /header-button|slider-button|consen-button|about-button|why-choose-button|btn-common|quote_button|widget-button|error-button|submit-comment|new-button|banner-button|blog-top-button|subscribe_form button|pc-btn|service-bottom-text p a|study-button|theme-btn|service-button|dtbtn|blog-button|\.btn\b/;
const ACTIVE = /owl-dot\.active|current_menu_item|pagination|widget-categories-menu ul li:hover|li\.active|li\.current|catagory-item|tag-item|portfolio_nav|sub-menu li a span|^\/\*\*\* sub menu style \*\*\*\/ \.consen_menu ul \.sub-menu$|consen_menu ?> ?ul ?> ?li ?> ?a:hover|header-top-social a:hover/;
const ON_DARK = /footer-menu|recent-post-text|footer-bottom|footer-middle|subscribe-icon|testimonial|testi-counter|em-testi|quote-title/;
const DECOR = /widget-title|\.line::after|slider2 \.slider-content p|block-quote|dreamit-ceo-title|menu-title h6:before|britcam-shape/;
const BAND = /feature-area\.new-style|brand-section\.new-style|portfolio-content|skill-thumb-content|contract-form-bg|team-title|pricing-single-items\.style|xs-bg-black|feature-back-icon|cda-icon|csd-social-icon|single_team_icon|single_portfolio_icon|go-top|process-bg|cda-content-area|consen-feature-back|abouts_titles h3:hover|tabs li a|^\.sticky$|single_team_icon a:before|case-study-thumb:hover|round_per|percent_more/;

function classify(sel, prop, kind) {
  const s = sel.toLowerCase().replace(/\s+/g, ' ').trim();
  if (/:focus/.test(s)) return 'focus';
  if (kind === 'dark' && prop === 'color') return 'heading';
  if (/process-icon-thumb:before/.test(s)) return 'decor';          // circle behind process icons on the navy band
  if (/dreamit-service-box:hover \.em-service-icon1:after/.test(s)) return 'band'; // icon circle on blue hover card
  if (/^\.loader(?![\w-])/.test(s)) return 'band';   // loader spinner
  if (BTN.test(s)) {
    if (kind === 'dark') return /^\/\*form button\*\/ \.quote_button button$|^\.quote_button button$/.test(s) ? 'btn' : 'btn-hover';
    if (/quote_button button:hover/.test(s)) return 'btn-hover';
    return 'btn';
  }
  if (kind === 'dark') return /sticky/.test(s) ? 'band' : 'surface-dark';
  if (ACTIVE.test(s)) return 'active';
  if (ON_DARK.test(s)) return 'accent-on-dark';
  if (DECOR.test(s)) return 'decor';
  if (BAND.test(s) && /background/.test(prop)) return 'band';
  return 'accent';
}

function tokenFor(value, role) {
  let alpha = 1;
  const hex8 = value.match(/^#[0-9a-f]{6}([0-9a-f]{2})$/i);
  if (hex8) alpha = parseInt(hex8[1], 16) / 255;
  const fn = value.match(/^rgba?\(([^)]*)\)$/i);
  if (fn) {
    const parts = fn[1].split(',').map((x) => x.trim());
    if (parts.length === 4) alpha = parseFloat(parts[3]);
  }
  if (alpha < 0.999) return `color-mix(in srgb, var(--sdmc-${role}) ${(alpha * 100).toFixed(1)}%, transparent)`;
  return `var(--sdmc-${role})`;
}

const report = [];
const counts = {};

function refactor(css, file) {
  // drop font @imports (fonts are loaded once via <link> in the page head)
  css = css.replace(/@import\s+url\([^)]*fonts\.googleapis[^)]*\)\s*;?/g, (m) => {
    report.push({ file, sel: '@import', prop: '—', from: m.slice(0, 60) + '…', to: '(removed — fonts loaded in <head>)' });
    return '/* SDMC: Google Fonts @import removed — loaded via <link> in <head> */';
  });

  return css.replace(/([^{}]+)\{([^{}]*)\}/g, (whole, selRaw, body) => {
    let sel = selRaw;
    const selKey = sel.replace(/\/\*[\s\S]*?\*\//g, (c) => c).trim();
    // Scope the template's global `a.active` (it would hijack any active link) to the FAQ accordion.
    if (/^(\s*\/\*[^*]*\*\/)?\s*a\.active\s*$/.test(sel)) {
      report.push({ file, sel: 'a.active', prop: 'selector', from: 'a.active', to: '.accordion a.active (scoped)' });
      sel = sel.replace(/a\.active/, '.accordion a.active');
    }
    // Mirror every `.consen-section-title h5` selector onto `.sdmc-kicker` so eyebrows can be
    // <p class="sdmc-kicker"> (not a heading) while looking identical to the template's h5.
    if (/consen-section-title[^,{]*\bh5\b/.test(sel)) {
      const parts = sel.split(',');
      const extra = parts.filter((x) => /consen-section-title[^,]*\bh5\b/.test(x)).map((x) => x.replace(/\bh5\b/, '.sdmc-kicker'));
      sel = parts.concat(extra).join(',');
    }
    const newBody = body.split(';').map((decl) => {
      const idx = decl.indexOf(':');
      if (idx < 0) return decl;
      const prop = decl.slice(0, idx).trim().toLowerCase();
      let val = decl.slice(idx + 1);
      const orig = val;
      if (prop === 'font-family') {
        val = val
          .replace(/'Fira Sans'(\s*,\s*sans-serif)?/gi, 'var(--sdmc-font-heading)')
          .replace(/'Poppins'(\s*,\s*sans-serif)?/gi, 'var(--sdmc-font-heading)')
          .replace(/'Rubik'(\s*,\s*sans-serif)?/gi, 'var(--sdmc-font-body)');
      } else {
        val = val.replace(ORANGE, (c) => {
          const role = classify(selKey, prop, 'orange');
          counts[role] = (counts[role] || 0) + 1;
          const t = tokenFor(c, role);
          report.push({ file, sel: selKey, prop, from: c, to: t });
          return t;
        });
        val = val.replace(DARK, (c) => {
          const role = classify(selKey, prop, 'dark');
          counts[`dark→${role}`] = (counts[`dark→${role}`] || 0) + 1;
          const t = tokenFor(c, role);
          report.push({ file, sel: selKey, prop, from: c, to: t });
          return t;
        });
        if (prop === 'color') {
          val = val.replace(HEADING_TEXT, () => 'var(--sdmc-heading)').replace(BODY_TEXT, () => 'var(--sdmc-body)');
          if (/^\s*a\s*$/.test(selKey)) val = val.replace(/#43baff/i, 'var(--sdmc-link)');
        }
      }
      return val === orig ? decl : decl.slice(0, idx + 1) + val;
    }).join(';');
    return `${sel}{${newBody}}`;
  });
}

const header = (src) => `/*!
 * SDMC — refactored copy of the Consen template stylesheet(s): ${src}
 * GENERATED by sdmc/tools/refactor-template-css.mjs from consenbuyerfile/ (originals untouched).
 * Orange values were mapped to semantic SDMC role tokens (see docs/CSS_REFACTOR_MAP.md).
 * Tokens are defined in assets/css/sdmc-tokens.css (generated from src/config/brand.json).
 * After generation this file is maintained by hand; re-running the tool overwrites it.
 */
`;

const readT = (f) => fs.readFileSync(path.join(TPL, f), 'utf8');
fs.mkdirSync(OUT, { recursive: true });
const base = refactor(readT('theme-default.css'), 'theme-default.css') + '\n\n/* ===== style.css ===== */\n' + refactor(readT('style.css'), 'style.css');
const resp = refactor(readT('responsive.css'), 'responsive.css');
fs.writeFileSync(path.join(OUT, 'consen-base.css'), header('theme-default.css + style.css') + base);
fs.writeFileSync(path.join(OUT, 'consen-responsive.css'), header('responsive.css') + resp);

// verification: no orange left
const leftovers = [base, resp].flatMap((c) => c.match(ORANGE) || []);

const rows = report.map((r) => `| ${r.file} | \`${r.sel.replace(/\|/g, '\\|').replace(/\s+/g, ' ').slice(0, 90)}\` | ${r.prop} | \`${r.from}\` | \`${r.to}\` |`);
fs.writeFileSync(DOC, `# CSS Refactor Map — Consen orange → SDMC role tokens

Generated by \`sdmc/tools/refactor-template-css.mjs\`. Each row is one replaced value.
Role tokens resolve to brand colours in \`sdmc-tokens.css\` (from \`src/config/brand.json\`):

| Role token | Colour | Purpose |
|---|---|---|
| \`--sdmc-btn\` / \`--sdmc-btn-hover\` | Red #B82D32 / #97242A | Primary calls to action |
| \`--sdmc-active\` | Red | Selected nav state, active filter/pagination/dots |
| \`--sdmc-accent\` | Royal Blue #1769C2 | Icons, eyebrows, highlights, accent bars on light surfaces |
| \`--sdmc-accent-on-dark\` | Gold #C6A15B | Hovers/highlights on navy surfaces (footer, dark bands) |
| \`--sdmc-decor\` | Gold | Thin decorative lines/bars only (never body text on white) |
| \`--sdmc-band\` | Navy #12316B | Large filled panels/bands, sticky header, back-to-top |
| \`--sdmc-surface-dark\` | Deep navy #0B1F47 | Former near-black section/background colours |
| \`--sdmc-focus\` | Royal Blue | Focus borders/outlines |

**Totals:** ${Object.entries(counts).map(([k, v]) => `${k}: ${v}`).join(' · ')} · **orange remaining: ${leftovers.length}**

| File | Selector | Property | From | To |
|---|---|---|---|---|
${rows.join('\n')}
`);

console.log('replacements:', counts);
console.log('orange remaining:', leftovers.length);
if (leftovers.length) process.exit(1);
