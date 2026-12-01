// npm run build — production build for SERVER hosting (option A of decision D-1), with the
// hash-based CSP (docs/nextjs/SECURITY_MIGRATION.md §3).
//
// Next.js writes inline <script>s into every page; their content depends on the build ID, so the
// CSP hashes can only be computed from a finished build, and next.config headers() is read when a
// build starts. Hence two passes with the SAME build ID:
//   1. write .generated/hosting.json (redirects + headers without CSP) → next build
//   2. hash every page's inline scripts and style attributes → hosting.json with per-route CSP
//   3. next build again (identical pages, now with the CSP headers in routes-manifest)
//   4. verify the final output against the headers: every inline script of every page must be
//      covered by that page's CSP, or the build fails (also re-checked by `npm run check:build`).
import { spawnSync } from 'node:child_process';
import crypto from 'node:crypto';
import path from 'node:path';
import { NEXT_APP, collectInlineHashes, effectiveCsp, hostingConfig, loadSite, writeHostingJson } from './lib/hosting.ts';

const nextBin = path.join(process.cwd(), 'node_modules', 'next', 'dist', 'bin', 'next');
const env: NodeJS.ProcessEnv = { ...process.env, SDMC_BUILD_ID: process.env.SDMC_BUILD_ID ?? `sdmc-${crypto.randomBytes(6).toString('hex')}` };
delete env.SDMC_OUTPUT; // never a static export here

function nextBuild(pass: number): void {
  console.log(`\n▶ next build (pass ${pass}/2, build ID ${env.SDMC_BUILD_ID})`);
  const r = spawnSync(process.execPath, [nextBin, 'build'], { stdio: 'inherit', env, shell: false });
  if (r.status !== 0) process.exit(r.status ?? 1);
}

const { content, pages } = loadSite();

writeHostingJson(hostingConfig(content, pages, null));
nextBuild(1);

const hashes = collectInlineHashes(NEXT_APP);
const cfg = hostingConfig(content, pages, hashes);
writeHostingJson(cfg);
nextBuild(2);

const final = collectInlineHashes(NEXT_APP);
const problems: string[] = [];
for (const [route, list] of [...Object.entries(final.routes), ['(404)', final.notFound] as const]) {
  const csp = route === '(404)' ? effectiveCsp(cfg, '/this-route-does-not-exist') : effectiveCsp(cfg, route);
  for (const h of list) if (!csp?.includes(`'sha256-${h}'`)) problems.push(`${route}: inline script sha256-${h} not covered by its CSP`);
}
for (const h of final.styles) if (!cfg.headers[0]?.headers.some((x) => x.value.includes(`'sha256-${h}'`))) problems.push(`style attribute sha256-${h} not covered`);
if (problems.length) {
  console.error(`\n✖ CSP verification failed — the second build differs from the first:\n  ${problems.join('\n  ')}`);
  process.exit(1);
}
console.log(`\n✔ CSP: ${Object.keys(final.routes).length} routes + 404, ${final.styles.length} style hashes, every inline script covered (env: ${cfg.env}, ${cfg.redirects.length} legacy redirects)`);
