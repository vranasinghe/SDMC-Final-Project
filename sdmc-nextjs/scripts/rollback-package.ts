// npm run rollback:package [-- --ref <git-ref>] — builds the ROLLBACK release: the original static
// site (sdmc/) in its production form, ready to upload to the same Cloudflare Pages project if the
// Next.js site has to be withdrawn (MIGRATION_PLAN §5 "Rollback procedure"; docs/nextjs/ROLLBACK_RUNBOOK.md).
//
//   1. a throwaway `git worktree` of <ref> (default HEAD) — sdmc/ itself is never touched;
//   2. `node build/build.mjs --env=production`, then the original CSS optimiser (its production step);
//   3. rollback-package/site/ = that dist/ + `_headers` with the shared security headers;
//   4. rollback-package/MANIFEST.txt: the source commit, the build time, and the SHA-256 of every file.
//
// No `_redirects`: on Cloudflare Pages the original pages are served at both /about.html and /about
// (Pages redirects the former to the latter), so the migrated site's URLs keep working without reverse
// redirects, which would loop there. No CSP: the original never ran under one (its photographs use
// inline style attributes), and a rollback must not introduce untested behaviour.
// Needs Python 3 with Playwright (the original optimiser). Output is git-ignored.
import { spawn, spawnSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { securityHeaders } from '../src/lib/security/headers.ts';

const args = process.argv.slice(2);
const refAt = args.indexOf('--ref');
const ref = refAt >= 0 ? (args[refAt + 1] ?? 'HEAD') : 'HEAD';
const repo = path.resolve(process.cwd(), '..');
const outDir = path.join(process.cwd(), 'rollback-package');
const python = process.platform === 'win32' ? 'python' : 'python3';

function run(cmd: string, a: string[], cwd: string): void {
  console.log(`▶ ${[cmd, ...a].join(' ')}`);
  const r = spawnSync(cmd, a, { cwd, stdio: 'inherit', shell: false });
  if (r.status !== 0) throw new Error(`${cmd} failed (${r.status})`);
}
const walk = (d: string): string[] => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]));

const commit = spawnSync('git', ['rev-parse', ref], { cwd: repo, encoding: 'utf8' }).stdout.trim();
if (!/^[0-9a-f]{40}$/.test(commit)) { console.error(`unknown git ref "${ref}"`); process.exit(2); }
const wt = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'sdmc-rollback-')), 'wt');
let ok = false;
try {
  run('git', ['worktree', 'add', '-q', '--detach', wt, commit], repo);
  const sdmc = path.join(wt, 'sdmc');
  run('node', ['build/build.mjs', '--env=production'], sdmc);
  const server = spawn('node', ['build/serve.mjs', '--port=8092'], { cwd: sdmc, stdio: 'ignore', shell: false });
  try {
    await new Promise((r) => setTimeout(r, 1500));
    run(python, ['-I', 'tools/optimise-css.py', '--base', 'http://127.0.0.1:8092'], sdmc);
  } finally { server.kill(); }

  fs.rmSync(outDir, { recursive: true, force: true });
  const site = path.join(outDir, 'site');
  fs.cpSync(path.join(sdmc, 'dist'), site, { recursive: true });
  fs.writeFileSync(path.join(site, '_headers'), `/*\n${securityHeaders(true).map((h) => `  ${h.key}: ${h.value}`).join('\n')}\n`);
  const files = walk(site).sort().map((f) => `${crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex')}  ${path.relative(site, f).split(path.sep).join('/')}`);
  fs.writeFileSync(path.join(outDir, 'MANIFEST.txt'), [
    'SDMC rollback package — the original static site (sdmc/), production build + CSS optimisation',
    `source commit: ${commit}`,
    `built: ${new Date().toISOString()}`,
    'upload: rollback-package/site/ to the Cloudflare Pages project (docs/nextjs/ROLLBACK_RUNBOOK.md)',
    '',
    ...files,
    '',
  ].join('\n'));
  console.log(`\n✔ rollback package: ${path.relative(process.cwd(), site)} (${files.length} files, commit ${commit.slice(0, 7)})`);
  ok = true;
} catch (e) {
  console.error(`✖ ${(e as Error).message}`);
} finally {
  spawnSync('git', ['worktree', 'remove', '--force', wt], { cwd: repo, stdio: 'ignore', shell: false });
  fs.rmSync(path.dirname(wt), { recursive: true, force: true });
}
process.exit(ok ? 0 : 1);
