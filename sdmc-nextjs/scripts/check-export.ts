// npm run check:export — publishing safeguards on the ACTUAL static export in out/ (the deployment
// build since decision D-1 = B). Independent of scripts/build-export.ts: it re-derives everything
// from the content and the files on disk. Run after `npm run build:export` with the same
// SDMC_ENV / SDMC_FIXTURES.
//
//  1. exactly the published pages exist as HTML (+ the 404 document); nothing unpublished, no
//     0-articles placeholder;
//  2. production: no legal draft text anywhere in out/; fixture slugs only in fixture builds;
//  3. robots.txt and sitemap.xml are exactly what the static site publishes for this environment;
//  4. out/_redirects is exactly the legacy table; out/_headers carries the security header table on
//     `/*` and, for every page, a CSP that covers every inline script and style attribute, without
//     'unsafe-inline' / 'unsafe-eval';
//  5. stylesheets: production pages link only the one optimised bundle (and it exists), staging
//     pages the 11 separate files; no page references a missing stylesheet.
import fs from 'node:fs';
import path from 'node:path';
import { CSS_BUNDLE, FONT_STYLESHEET, STYLESHEETS } from '../src/config/assets.ts';
import { readFixtureArticles, loadConfig } from '../src/config/load.ts';
import { legacyRedirects } from '../src/lib/routing/redirects.ts';
import { robotsTxt, sitemapXml } from '../src/lib/seo/crawlFiles.ts';
import { securityHeaders } from '../src/lib/security/headers.ts';
import { EXPORT_DIR, inlineScriptHashes, loadSite, styleAttributeHashes, walk } from './lib/hosting.ts';

const errors: string[] = [];
const { content, pages } = loadSite();
const env = content.env;
const rel = (f: string) => path.relative(EXPORT_DIR, f).split(path.sep).join('/');

if (!fs.existsSync(path.join(EXPORT_DIR, '_headers'))) {
  console.error('✖ out/_headers not found — run `npm run build:export` first.');
  process.exit(1);
}

// 1. pages
const expected = new Set(pages.filter((p) => p.key !== '404.html').map((p) => (p.route === '/' ? 'index.html' : `${p.route.slice(1)}.html`)));
const htmlFiles = walk(EXPORT_DIR).filter((f) => f.endsWith('.html') && !rel(f).startsWith('_next/'));
const present = new Set(htmlFiles.map(rel));
for (const e of expected) if (!present.has(e)) errors.push(`missing page ${e}`);
for (const p of present) if (!expected.has(p) && p !== '404.html' && p !== '_not-found.html') errors.push(`unpublished document in out/: ${p}`);
if (!present.has('404.html')) errors.push('missing 404.html');
if (walk(EXPORT_DIR).some((f) => f.includes('__no-articles__'))) errors.push('0-articles placeholder left in out/');

// 2. drafts and fixtures
const { config } = loadConfig();
const textFiles = walk(EXPORT_DIR).filter((f) => /\.(html|txt|js|json|xml)$/.test(f));
const scan = (needle: string) => textFiles.filter((f) => fs.readFileSync(f, 'utf8').includes(needle)).map(rel);
if (env.isProduction) {
  const needles = [config.legal.notice, ...config.legal.privacy.sections.map((s) => s.guide), ...config.legal.terms.sections.map((s) => s.guide), 'Privacy Policy (Draft)', 'Terms of Use (Draft)'];
  for (const n of needles) for (const f of scan(n)) errors.push(`draft legal content "${n.slice(0, 40)}…" in ${f}`);
}
if (!env.fixtures) for (const a of readFixtureArticles(undefined, config.articles.categories)) for (const f of scan(a.slug ?? '\u0000')) errors.push(`fixture slug "${a.slug}" in ${f}`);

// 3. crawl files
const robots = path.join(EXPORT_DIR, 'robots.txt');
if (!fs.existsSync(robots) || fs.readFileSync(robots, 'utf8') !== robotsTxt(config.site.domain, env.isProduction)) errors.push('robots.txt differs from the static site’s for this environment');
const sitemap = path.join(EXPORT_DIR, 'sitemap.xml');
if (env.isProduction) {
  if (!fs.existsSync(sitemap) || fs.readFileSync(sitemap, 'utf8') !== sitemapXml(config.site.domain, pages)) errors.push('sitemap.xml missing or different');
} else if (fs.existsSync(sitemap)) errors.push('staging must publish no sitemap.xml');

// 4. host files
const redirects = fs.readFileSync(path.join(EXPORT_DIR, '_redirects'), 'utf8').trim().split('\n').sort();
const table = legacyRedirects(pages).map((r) => `${r.source} ${r.destination} 308`).sort();
if (JSON.stringify(redirects) !== JSON.stringify(table)) errors.push(`_redirects differs from the legacy table (${redirects.length} vs ${table.length})`);
const rules = new Map<string, Map<string, string>>();
let current: Map<string, string> | null = null;
for (const line of fs.readFileSync(path.join(EXPORT_DIR, '_headers'), 'utf8').split('\n')) {
  if (!line.trim()) continue;
  if (!line.startsWith(' ')) { current = new Map(); rules.set(line.trim(), current); continue; }
  const i = line.indexOf(':');
  current?.set(line.slice(0, i).trim(), line.slice(i + 1).trim());
}
const all = rules.get('/*');
for (const { key, value } of securityHeaders(env.isProduction)) if (all?.get(key) !== value) errors.push(`_headers /*: ${key} should be "${value}"`);
if (env.isProduction && all?.has('X-Robots-Tag')) errors.push('_headers: X-Robots-Tag must not be sent in production');
let covered = 0;
for (const f of htmlFiles) {
  const r = rel(f).replace(/\.html$/, '');
  const route = r === 'index' ? '/' : r === '404' || r === '_not-found' ? '/*' : `/${r}`;
  const csp = rules.get(route)?.get('Content-Security-Policy') ?? all?.get('Content-Security-Policy');
  if (!csp) { errors.push(`${rel(f)}: no Content-Security-Policy`); continue; }
  if (/unsafe-inline|unsafe-eval/.test(csp)) errors.push(`${rel(f)}: CSP allows unsafe-inline/unsafe-eval`);
  const html = fs.readFileSync(f, 'utf8');
  for (const h of inlineScriptHashes(html)) if (csp.includes(`'sha256-${h}'`)) covered++; else errors.push(`${rel(f)}: inline script sha256-${h} not covered by its CSP`);
  for (const h of styleAttributeHashes(html)) if (!csp.includes(`'sha256-${h}'`)) errors.push(`${rel(f)}: style attribute sha256-${h} not allowed by its CSP`);
}

// 5. stylesheets
const separate = [FONT_STYLESHEET, ...STYLESHEETS];
for (const f of htmlFiles) {
  const links = [...fs.readFileSync(f, 'utf8').matchAll(/<link rel="stylesheet" href="([^"]+)"/g)].map((m) => m[1] ?? '');
  const want = env.isProduction ? [CSS_BUNDLE] : separate;
  if (JSON.stringify(links) !== JSON.stringify(want)) errors.push(`${rel(f)}: stylesheets ${JSON.stringify(links)} (expected ${env.isProduction ? 'the one bundle' : 'the 11 separate files in order'})`);
  for (const l of links) if (!fs.existsSync(path.join(EXPORT_DIR, l.slice(1)))) errors.push(`${rel(f)}: links missing stylesheet ${l}`);
}

if (errors.length) {
  console.error(`✖ Export safeguards failed (SDMC_ENV=${env.env}${env.fixtures ? ', fixtures' : ''}) with ${errors.length} error(s):\n${errors.slice(0, 40).map((e) => `  • ${e}`).join('\n')}`);
  process.exit(1);
}
console.log(`✔ Export safeguards passed (SDMC_ENV=${env.env}${env.fixtures ? ', fixtures' : ''}): ${expected.size} published pages + 404, nothing unpublished; ${env.isProduction ? 'no draft text; sitemap as published' : 'no sitemap (staging)'}; robots.txt exact; ${table.length} redirects; CSP covers all ${covered} inline scripts on ${htmlFiles.length} documents; ${env.isProduction ? 'one optimised stylesheet' : '11 separate stylesheets'}`);
