// npm run check:build — publishing safeguards, verified on the ACTUAL `next build` output (.next).
// Run after a build; the environment is read from SDMC_ENV/SDMC_FIXTURES like the build itself.
//
//  1. every page the static site publishes for this environment exists as prerendered HTML with
//     status 200 (21 in staging, 19 in production; + fixture articles in staging fixture builds);
//  2. production: the legal drafts are prerendered as 404 and NO draft content (legal notice,
//     section headings, guidance, "(Draft)" titles) appears in any served file;
//  3. fixture articles appear only in staging fixture builds — never in production or in normal
//     staging output;
//  4. nothing in the browser bundles (.next/static) contains draft or fixture content;
//  5. (M8) the headers and redirects Next.js will actually serve (.next/routes-manifest.json): every
//     inline script of every prerendered page is covered by the CSP that applies to its route, every
//     style attribute by the style hashes, no 'unsafe-inline'/'unsafe-eval', the security header
//     table on the catch-all rule, and exactly the legacy redirect table (308).
import fs from 'node:fs';
import path from 'node:path';
import { readFixtureArticles } from '../src/config/load.ts';
import { ContentValidationError, loadConfig } from '../src/config/load.ts';
import { allPages } from '../src/config/pages.ts';
import { buildContent } from '../src/config/repositories.ts';
import { parseEnv } from '../src/lib/env.ts';
import { legacyRedirects } from '../src/lib/routing/redirects.ts';
import { securityHeaders } from '../src/lib/security/headers.ts';
import { collectInlineHashes } from './lib/hosting.ts';

const NEXT = path.join(process.cwd(), '.next');
const APP = path.join(NEXT, 'server', 'app');
const errors: string[] = [];

function walk(dir: string): string[] {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(dir, e.name)) : [path.join(dir, e.name)]));
}
const routeFile = (route: string) => path.join(APP, route === '/' ? 'index' : route.slice(1));
function status(route: string): number | null {
  const meta = `${routeFile(route)}.meta`;
  if (!fs.existsSync(meta)) return fs.existsSync(`${routeFile(route)}.html`) ? 200 : null;
  return (JSON.parse(fs.readFileSync(meta, 'utf8')) as { status?: number }).status ?? 200;
}

try {
  if (!fs.existsSync(APP)) throw new Error('.next/server/app not found — run `npm run build` first');
  const env = parseEnv(process.env);
  const { config } = loadConfig();
  const fixtures = readFixtureArticles(undefined, config.articles.categories);
  const content = buildContent(config, env, env.fixtures ? fixtures : []);
  const pages = allPages(content);

  // 1. published pages
  for (const p of pages) {
    if (p.key === '404.html') continue; // served for unknown URLs (checked below)
    const s = status(p.route);
    if (s !== 200) errors.push(`${p.route}: expected a prerendered page with status 200, found ${s ?? 'nothing'}`);
  }
  if (status('/_not-found') !== 404 && !fs.existsSync(path.join(APP, '_not-found.html'))) errors.push('/_not-found: custom 404 page missing');

  // Served files: prerendered app output + browser bundles (server chunks are never sent to browsers).
  const served = [...walk(APP).filter((f) => /\.(html|rsc|body|txt|json|meta)$/.test(f)), ...walk(path.join(NEXT, 'static'))];
  const scan = (needle: string) => served.filter((f) => fs.readFileSync(f, 'utf8').includes(needle)).map((f) => path.relative(NEXT, f));

  // 2. legal drafts
  const legalPublished = !env.isProduction;
  const draftNeedles = [config.legal.notice, ...config.legal.privacy.sections.map((s) => s.guide), ...config.legal.terms.sections.map((s) => s.guide), 'Privacy Policy (Draft)', 'Terms of Use (Draft)'];
  for (const route of ['/privacy-policy', '/terms']) {
    const s = status(route);
    if (legalPublished && s !== 200) errors.push(`${route}: staging must publish the draft (status 200), found ${s}`);
    if (!legalPublished && s !== 404) errors.push(`${route}: production must not publish the draft (expected 404), found ${s}`);
  }
  if (!legalPublished) for (const n of draftNeedles) for (const f of scan(n)) errors.push(`draft legal content in production output: "${n.slice(0, 50)}…" in ${f}`);

  // 3. fixtures
  for (const a of fixtures) {
    const route = `/articles/${a.slug}`;
    const s = status(route);
    if (env.fixtures && s !== 200) errors.push(`${route}: fixture build must include the fixture article, found ${s}`);
    if (!env.fixtures) {
      if (s !== null) errors.push(`${route}: fixture article present in a non-fixture build (status ${s})`);
      for (const f of scan(a.slug ?? '')) errors.push(`fixture slug "${a.slug}" in ${env.env} output: ${f}`);
    }
  }

  // 4. browser bundles never carry draft or fixture content
  for (const f of walk(path.join(NEXT, 'static'))) {
    const t = fs.readFileSync(f, 'utf8');
    for (const n of [config.legal.notice, ...fixtures.map((a) => a.slug ?? '')]) if (n && t.includes(n)) errors.push(`browser bundle ${path.relative(NEXT, f)} contains "${n.slice(0, 40)}"`);
  }

  // 5. served headers, CSP coverage and redirects (server hosting build)
  const manifest = JSON.parse(fs.readFileSync(path.join(NEXT, 'routes-manifest.json'), 'utf8')) as {
    headers: Array<{ source: string; headers: Array<{ key: string; value: string }> }>;
    redirects: Array<{ source: string; destination: string; statusCode?: number; internal?: boolean }>;
  };
  const cspOf = (source: string) => manifest.headers.find((r) => r.source === source)?.headers.find((h) => h.key === 'Content-Security-Policy')?.value;
  const catchAll = manifest.headers.find((r) => r.source === '/:path*');
  const hashes = collectInlineHashes(APP);
  let covered = 0;
  for (const [route, list] of [...Object.entries(hashes.routes), ['(404)', hashes.notFound] as const]) {
    const csp = route === '(404)' ? cspOf('/:path*') : (cspOf(route) ?? cspOf('/:path*'));
    if (!csp) { errors.push(`${route}: no Content-Security-Policy header`); continue; }
    if (/unsafe-inline|unsafe-eval/.test(csp)) errors.push(`${route}: CSP allows unsafe-inline/unsafe-eval`);
    for (const h of list) if (csp.includes(`'sha256-${h}'`)) covered++; else errors.push(`${route}: inline script sha256-${h} is not covered by its CSP (it would be blocked)`);
    for (const h of hashes.styles) if (!csp.includes(`'sha256-${h}'`)) errors.push(`${route}: style attribute sha256-${h} not allowed by its CSP`);
  }
  for (const { key, value } of securityHeaders(env.isProduction)) {
    if (catchAll?.headers.find((h) => h.key === key)?.value !== value) errors.push(`header ${key}: expected "${value}" on every response`);
  }
  if (env.isProduction && catchAll?.headers.some((h) => h.key === 'X-Robots-Tag')) errors.push('X-Robots-Tag must not be sent in production');
  const expectedRedirects = legacyRedirects(pages).map((r) => `${r.source} → ${r.destination} 308`).sort();
  const servedRedirects = manifest.redirects.filter((r) => !r.internal).map((r) => `${r.source} → ${r.destination} ${r.statusCode}`).sort();
  if (JSON.stringify(expectedRedirects) !== JSON.stringify(servedRedirects)) errors.push(`redirects differ from the legacy table: expected ${expectedRedirects.length}, served ${servedRedirects.length}`);

  if (errors.length) {
    console.error(`✖ Build safeguards failed (SDMC_ENV=${env.env}${env.fixtures ? ', fixtures' : ''}) with ${errors.length} error(s):\n${errors.map((e) => `  • ${e}`).join('\n')}`);
    process.exit(1);
  }
  console.log(`✔ Build safeguards passed (SDMC_ENV=${env.env}${env.fixtures ? ', fixtures' : ''}): ${pages.length} published pages present; legal drafts ${legalPublished ? 'published (staging)' : '404 with no draft content in served files'}; fixtures ${env.fixtures ? `${fixtures.length} included (staging only)` : 'absent'}; browser bundles clean; CSP covers all ${covered} inline scripts on ${Object.keys(hashes.routes).length} routes + 404; security headers and ${servedRedirects.length} legacy redirects as specified`);
} catch (e) {
  console.error(e instanceof ContentValidationError ? `✖ ${e.message}` : `✖ ${(e as Error).message}`);
  process.exit(1);
}
