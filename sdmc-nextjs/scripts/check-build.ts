// npm run check:build — publishing safeguards on the ACTUAL deployment build (the static export in
// out/). Independent of scripts/build.ts: it re-derives everything from the content and the files on
// disk. Run after `npm run build` with the same SDMC_ENV / SDMC_FIXTURES.
//
//  1. exactly the published pages exist as HTML (+ the 404 document); nothing unpublished, no
//     0-articles placeholder;
//  2. production: no legal draft text anywhere in out/; fixture slugs only in fixture builds;
//  3. robots.txt and sitemap.xml are exactly what the static site publishes for this environment;
//  4. out/_redirects is exactly the legacy table;
//  5. out/_headers, under Cloudflare Pages rules (F-M10-1: matching rules are ALL applied and
//     repeated headers joined): the security header table on `/*`; no header key in more than one
//     rule that can match the same path; every page's own rule has a CSP covering every inline
//     script and style attribute, without 'unsafe-inline'/'unsafe-eval'; the 404 document carries
//     its CSP as a meta tag; at most 100 rules and 2,000 characters per line (Pages limits);
//  6. stylesheets: production pages link only the one optimised bundle (and it exists), staging
//     pages the 11 separate files; no page references a missing stylesheet.
import fs from 'node:fs';
import path from 'node:path';
import { CSS_BUNDLE, FONT_STYLESHEET, STYLESHEETS } from '../src/config/assets.ts';
import { loadConfig, readFixtureArticles } from '../src/config/load.ts';
import { legacyRedirects } from '../src/lib/routing/redirects.ts';
import { robotsTxt, sitemapXml } from '../src/lib/seo/crawlFiles.ts';
import { securityHeaders } from '../src/lib/security/headers.ts';
import { EXPORT_DIR, IMMUTABLE_CACHE, cspMeta, inlineScriptHashes, loadSite, styleAttributeHashes, walk } from './lib/hosting.ts';

const errors: string[] = [];
const { content, pages } = loadSite();
const env = content.env;
const rel = (f: string) => path.relative(EXPORT_DIR, f).split(path.sep).join('/');

if (!fs.existsSync(path.join(EXPORT_DIR, '_headers'))) {
  console.error('✖ out/_headers not found — run `npm run build` first.');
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

// 4. redirects
const redirects = fs.readFileSync(path.join(EXPORT_DIR, '_redirects'), 'utf8').trim().split('\n').sort();
const table = legacyRedirects(pages).map((r) => `${r.source} ${r.destination} 308`).sort();
if (JSON.stringify(redirects) !== JSON.stringify(table)) errors.push(`_redirects differs from the legacy table (${redirects.length} vs ${table.length})`);

// 5. headers
const headersText = fs.readFileSync(path.join(EXPORT_DIR, '_headers'), 'utf8');
const rules = new Map<string, Map<string, string>>();
let current: Map<string, string> | null = null;
for (const line of headersText.split('\n')) {
  if (line.length > 2000) errors.push(`_headers line longer than 2,000 characters (Cloudflare Pages limit): ${line.slice(0, 60)}…`);
  if (!line.trim()) continue;
  if (!line.startsWith(' ')) {
    if (rules.has(line.trim())) errors.push(`_headers: duplicate rule ${line.trim()}`);
    current = new Map(); rules.set(line.trim(), current); continue;
  }
  const i = line.indexOf(':');
  current?.set(line.slice(0, i).trim(), line.slice(i + 1).trim());
}
if (rules.size > 100) errors.push(`_headers has ${rules.size} rules (Cloudflare Pages limit: 100)`);
const all = rules.get('/*');
for (const { key, value } of securityHeaders(env.isProduction)) if (all?.get(key) !== value) errors.push(`_headers /*: ${key} should be "${value}"`);
if (env.isProduction && all?.has('X-Robots-Tag')) errors.push('_headers: X-Robots-Tag must not be sent in production');
if (all?.has('Content-Security-Policy')) errors.push('_headers /*: must not set Content-Security-Policy (it would be joined with every page’s own CSP)');
for (const [source, hs] of rules) {
  if (source === '/*') continue;
  for (const key of hs.keys()) if (all?.has(key)) errors.push(`_headers ${source}: ${key} is also set on /* (Cloudflare would join both values)`);
}
if (rules.get(IMMUTABLE_CACHE.source)?.get('Cache-Control') !== IMMUTABLE_CACHE.headers[0]?.value) errors.push(`_headers: ${IMMUTABLE_CACHE.source} immutable caching missing`);
let covered = 0;
for (const f of htmlFiles) {
  const r = rel(f).replace(/\.html$/, '');
  const html = fs.readFileSync(f, 'utf8');
  const isNotFound = r === '404' || r === '_not-found';
  const csp = isNotFound ? cspMeta(html) : rules.get(r === 'index' ? '/' : `/${r}`)?.get('Content-Security-Policy');
  if (!csp) { errors.push(`${rel(f)}: no Content-Security-Policy (${isNotFound ? 'meta tag' : 'page rule'})`); continue; }
  if (!isNotFound && cspMeta(html)) errors.push(`${rel(f)}: unexpected CSP meta tag`);
  if (/unsafe-inline|unsafe-eval/.test(csp)) errors.push(`${rel(f)}: CSP allows unsafe-inline/unsafe-eval`);
  if (isNotFound && html.indexOf('http-equiv="Content-Security-Policy"') > html.indexOf('<script')) errors.push(`${rel(f)}: the CSP meta tag must come before the first script`);
  for (const h of inlineScriptHashes(html)) if (csp.includes(`'sha256-${h}'`)) covered++; else errors.push(`${rel(f)}: inline script sha256-${h} not covered by its CSP`);
  for (const h of styleAttributeHashes(html)) if (!csp.includes(`'sha256-${h}'`)) errors.push(`${rel(f)}: style attribute sha256-${h} not allowed by its CSP`);
}

// 6. stylesheets
const separate = [FONT_STYLESHEET, ...STYLESHEETS];
for (const f of htmlFiles) {
  const links = [...fs.readFileSync(f, 'utf8').matchAll(/<link rel="stylesheet" href="([^"]+)"/g)].map((m) => m[1] ?? '');
  const want = env.isProduction ? [CSS_BUNDLE] : separate;
  if (JSON.stringify(links) !== JSON.stringify(want)) errors.push(`${rel(f)}: stylesheets ${JSON.stringify(links)} (expected ${env.isProduction ? 'the one bundle' : 'the 11 separate files in order'})`);
  for (const l of links) if (!fs.existsSync(path.join(EXPORT_DIR, l.slice(1)))) errors.push(`${rel(f)}: links missing stylesheet ${l}`);
}

if (errors.length) {
  console.error(`✖ Build safeguards failed (SDMC_ENV=${env.env}${env.fixtures ? ', fixtures' : ''}) with ${errors.length} error(s):\n${errors.slice(0, 40).map((e) => `  • ${e}`).join('\n')}`);
  process.exit(1);
}
console.log(`✔ Build safeguards passed (SDMC_ENV=${env.env}${env.fixtures ? ', fixtures' : ''}): ${expected.size} published pages + 404, nothing unpublished; ${env.isProduction ? 'no draft text; sitemap as published' : 'no sitemap (staging)'}; robots.txt exact; ${table.length} redirects; _headers ${rules.size} rules within Cloudflare limits, no header repeated across rules; CSP covers all ${covered} inline scripts on ${htmlFiles.length} documents (404 via meta tag); ${env.isProduction ? 'one optimised stylesheet' : '11 separate stylesheets'}`);
