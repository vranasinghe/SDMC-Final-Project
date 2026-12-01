// npm run build — the DEPLOYMENT build: a static export in out/ (decision D-1 = B, owner, 2026-12-02)
// for Cloudflare Pages (host chosen in M10). `next.config.ts` sets `output: 'export'`; Next.js
// ignores redirects() and headers() there, so the route and header tables are written as host files:
//   out/_headers    shared security headers on `/*`, a hash-based CSP per page, immutable caching
//                   for hashed build files (Cloudflare joins repeated headers: see lib/hosting.ts)
//   out/_redirects  the legacy .html → route redirects (308)
//   out/404.html    its CSP as a <meta http-equiv> tag (unknown URLs only match `/*`)
//
// Production adds the static site's production CSS step (decision P-1 (a); port of
// sdmc/tools/optimise-css.py, scripts/lib/optimise-css.ts), which needs the rendered pages:
//   pass 1  export with the 11 separate stylesheets → serve out/ locally → test every selector of
//           the three inherited stylesheets on every published page → purged, bundled CSS
//   pass 2  export again with the ONE bundle linked (HTML and RSC payload agree) → write the bundle
//           to out/assets/css/site.min.css, drop the now unreferenced separate files.
// Staging: one pass, separate stylesheets, no sitemap (as the static staging build).
// Verify the result with `npm run check:build`.
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { CSS_BUNDLE, FONT_STYLESHEET, STYLESHEETS } from '../src/config/assets.ts';
import { EXPORT_DIR, collectInlineHashes, hostingConfig, loadSite, staticHostHeaders, staticHostRedirects, walk, withCspMeta } from './lib/hosting.ts';
import { TARGETS, bundle, collectSelectors, purgeSheet, stripComments } from './lib/optimise-css.ts';
import { usedSelectors } from './lib/purge-runner.ts';

const nextBin = path.join(process.cwd(), 'node_modules', 'next', 'dist', 'bin', 'next');
const { content, pages } = loadSite();
const isProduction = content.env.isProduction;
const published = new Set(pages.filter((p) => p.key !== '404.html').map((p) => (p.route === '/' ? 'index' : p.route.slice(1))));

function exportPass(label: string, extraEnv: Record<string, string> = {}): void {
  console.log(`\n▶ next build (static export${label})`);
  const r = spawnSync(process.execPath, [nextBin, 'build'], { stdio: 'inherit', env: { ...process.env, ...extraEnv }, shell: false });
  if (r.status !== 0) process.exit(r.status ?? 1);
}

/** Removes what must never be published from out/, then writes the host files and the 404 meta CSP. */
function finalise(): ReturnType<typeof hostingConfig> {
  if (!isProduction) fs.rmSync(path.join(EXPORT_DIR, 'sitemap.xml'), { force: true });
  // The 0-articles placeholder (src/app/articles/[slug]/page.tsx, finding B1) is never published.
  for (const f of walk(EXPORT_DIR).filter((x) => x.includes('__no-articles__'))) fs.rmSync(f, { force: true });
  for (const d of [path.join(EXPORT_DIR, 'articles', '__no-articles__'), path.join(EXPORT_DIR, 'articles')]) {
    if (fs.existsSync(d) && walk(d).length === 0) fs.rmSync(d, { recursive: true, force: true });
  }
  // Pages that render notFound() in this environment (legal drafts in production, finding B2) would
  // be served with status 200 by a static host: only published pages, the 404 document and assets stay.
  for (const f of walk(EXPORT_DIR).filter((x) => x.endsWith('.html'))) {
    const rel = path.relative(EXPORT_DIR, f).split(path.sep).join('/').replace(/\.html$/, '');
    if (published.has(rel) || rel === '404' || rel === '_not-found' || rel.startsWith('_next/') || rel.startsWith('assets/')) continue;
    for (const x of [f, f.replace(/\.html$/, '.txt'), f.replace(/\.html$/, '')]) fs.rmSync(x, { recursive: true, force: true });
    console.log(`  removed unpublished ${rel}`);
  }
  // Draft legal text must never be in a production export (same needles as check-build.ts).
  if (isProduction) {
    const legal = content.config.legal;
    const needles = [legal.notice, ...legal.privacy.sections.map((s) => s.guide), ...legal.terms.sections.map((s) => s.guide), 'Privacy Policy (Draft)', 'Terms of Use (Draft)'];
    const leaks = walk(EXPORT_DIR).filter((f) => /\.(html|txt|js|json)$/.test(f)).filter((f) => { const t = fs.readFileSync(f, 'utf8'); return needles.some((n) => t.includes(n)); });
    if (leaks.length) {
      console.error(`✖ draft legal content in the production export:\n  ${leaks.join('\n  ')}`);
      process.exit(1);
    }
  }
  const cfg = hostingConfig(content, pages, collectInlineHashes(EXPORT_DIR));
  for (const doc of ['404.html', '_not-found.html']) {
    const f = path.join(EXPORT_DIR, doc);
    if (fs.existsSync(f)) fs.writeFileSync(f, withCspMeta(fs.readFileSync(f, 'utf8'), cfg.notFoundCsp));
  }
  fs.writeFileSync(path.join(EXPORT_DIR, '_headers'), staticHostHeaders(cfg));
  fs.writeFileSync(path.join(EXPORT_DIR, '_redirects'), staticHostRedirects(cfg));
  return cfg;
}

/** Serves out/ with the static-host emulator while `fn` runs. */
async function withLocalHost<T>(port: number, fn: (base: string) => Promise<T>): Promise<T> {
  const server = spawn(process.execPath, [path.join(process.cwd(), 'scripts', 'serve-export.ts'), `--port=${port}`], { stdio: 'ignore', shell: false });
  const base = `http://127.0.0.1:${port}`;
  try {
    const deadline = Date.now() + 20_000;
    for (;;) {
      try { await fetch(`${base}/`, { signal: AbortSignal.timeout(1_000) }); break; } catch { /* not up yet */ }
      if (server.exitCode !== null || Date.now() > deadline) throw new Error('static-host emulator did not start');
      await new Promise((r) => setTimeout(r, 200));
    }
    return await fn(base);
  } finally {
    server.kill();
  }
}

exportPass(isProduction ? ', pass 1/2: separate stylesheets' : '');
let cfg = finalise();

if (isProduction) {
  const order = [FONT_STYLESHEET, ...STYLESHEETS].map((h) => h.slice(1)); // 'assets/css/fonts.css', …
  // Line endings normalised on read, as Python's text mode does in the original tool.
  const read = (rel: string) => fs.readFileSync(path.join(EXPORT_DIR, rel), 'utf8').replace(/\r\n?/g, '\n');
  const candidates = new Set<string>();
  for (const rel of TARGETS) collectSelectors(stripComments(read(rel)).css, candidates);
  const routes = [...[...published].sort().map((r) => (r === 'index' ? '/' : `/${r}`)), '/this-page-does-not-exist'];
  console.log(`\n▶ CSS optimisation: ${candidates.size} distinct normalised selectors × ${routes.length} pages`);
  const { matched, invalid } = await withLocalHost(8099, (base) => usedSelectors(base, routes, [...candidates].sort()));
  const keep = new Set([...matched, ...invalid]);
  console.log(`  matched ${matched.size}, unparseable (kept) ${invalid.size}, unused ${candidates.size - keep.size}`);
  const cssDir = path.join(EXPORT_DIR, 'assets', 'css');
  const ownCss = fs.readdirSync(cssDir).filter((f) => f.startsWith('sdmc-') || f.startsWith('animate')).map((f) => fs.readFileSync(path.join(cssDir, f), 'utf8')).join('');
  const purged = new Map<string, string>(TARGETS.map((rel) => [rel, purgeSheet(read(rel), keep, ownCss)]));
  for (const [rel, css] of purged) console.log(`  ${rel}: ${Math.floor(Buffer.byteLength(read(rel)) / 1024)} KB -> ${Math.floor(Buffer.byteLength(css) / 1024)} KB`);
  const css = bundle(order, read, purged);

  exportPass(', pass 2/2: one optimised stylesheet', { SDMC_CSS_BUNDLE: '1' });
  fs.writeFileSync(path.join(EXPORT_DIR, CSS_BUNDLE.slice(1)), css);
  for (const rel of order) fs.rmSync(path.join(EXPORT_DIR, rel), { force: true }); // bundled sources are no longer referenced
  for (const d of ['assets/vendor/bootstrap', 'assets/vendor']) {
    const p = path.join(EXPORT_DIR, d);
    if (fs.existsSync(p) && fs.readdirSync(p).length === 0) fs.rmdirSync(p);
  }
  const stale = walk(EXPORT_DIR).filter((f) => f.endsWith('.html') || f.endsWith('.txt')).filter((f) => order.some((rel) => fs.readFileSync(f, 'utf8').includes(`/${rel}`)));
  if (stale.length) {
    console.error(`✖ pages still reference a bundled stylesheet:\n  ${stale.slice(0, 5).join('\n  ')}`);
    process.exit(1);
  }
  console.log(`  bundled ${order.length} stylesheets -> ${CSS_BUNDLE} (${Math.floor(Buffer.byteLength(css) / 1024)} KB); pages load 1 stylesheet`);
  cfg = finalise();
}

console.log(`\n✔ static export in out/ (env: ${cfg.env}): _headers (${cfg.headers.length} rules), _redirects (${cfg.redirects.length} redirects), 404 CSP as meta tag`);
