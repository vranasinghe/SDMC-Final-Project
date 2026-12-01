// Local STATIC-HOST EMULATOR for the static export (decision D-1; host Cloudflare Pages, M10). Test
// tooling only, never deployed. Serves out/ the way Cloudflare Pages does with our generated files:
//   • out/_redirects  exact-path 308 redirects (applied first)
//   • out/_headers    every matching rule applies; repeated headers are joined with ", " (Pages)
//   • `/about` → out/about.html, `/` → out/index.html, other files as they are
//   • anything else → out/404.html with status 404
//   • Brotli (q9) / gzip by Accept-Encoding, like sdmc/build/serve.mjs (the M0 baseline server)
//   • --https (M9): TLS with a throwaway self-signed certificate for 127.0.0.1, generated with
//     OpenSSL into the git-ignored .generated/tls/. The site is HTTPS-only in production and its CSP
//     carries `upgrade-insecure-requests`; WebKit applies that to 127.0.0.1 too (Chromium exempts
//     loopback), so cross-browser tests must run over HTTPS, as production does (finding F-M9-2).
//   node scripts/serve-export.ts [--port=8097] [--https]
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import https from 'node:https';
import path from 'node:path';
import zlib from 'node:zlib';

// --root=<dir>: serve another static folder the same way (M10: the rollback package).
const OUT = path.resolve(process.argv.find((a) => a.startsWith('--root='))?.slice('--root='.length) ?? path.join(process.cwd(), 'out'));
const PORT = Number(process.argv.find((a) => a.startsWith('--port='))?.split('=')[1] ?? 8097);
const TLS = process.argv.includes('--https');

/** Test-only certificate (never committed: .generated/ is git-ignored); regenerated when missing. */
function localCertificate(): { key: Buffer; cert: Buffer } {
  const dir = path.join(process.cwd(), '.generated', 'tls');
  const key = path.join(dir, 'localhost-test.key');
  const cert = path.join(dir, 'localhost-test.crt');
  if (!fs.existsSync(key) || !fs.existsSync(cert)) {
    fs.mkdirSync(dir, { recursive: true });
    const r = spawnSync('openssl', ['req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-sha256', '-days', '30', '-keyout', key, '-out', cert,
      '-subj', '/CN=127.0.0.1', '-addext', 'subjectAltName=IP:127.0.0.1,DNS:localhost'], { stdio: 'pipe', shell: false });
    if (r.status !== 0) {
      console.error(`--https needs OpenSSL on PATH to create a test certificate: ${r.error?.message ?? r.stderr.toString()}`);
      process.exit(1);
    }
  }
  return { key: fs.readFileSync(key), cert: fs.readFileSync(cert) };
}
const TYPES: Record<string, string> = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.ico': 'image/x-icon', '.woff2': 'font/woff2',
  '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8',
};
const COMPRESSIBLE = new Set(['.html', '.css', '.js', '.json', '.svg', '.xml', '.txt']);

if (!fs.existsSync(path.join(OUT, '_headers'))) {
  console.error(`${OUT}/_headers not found — run \`npm run build\` first.`);
  process.exit(1);
}

const redirectsFile = path.join(OUT, '_redirects'); // optional (the rollback package has none)
const redirects = new Map((fs.existsSync(redirectsFile) ? fs.readFileSync(redirectsFile, 'utf8') : '').split('\n').filter(Boolean).map((l) => {
  const [from = '', to = '', code = '308'] = l.split(/\s+/);
  return [from, { to, code: Number(code) }] as const;
}));
const headerRules: Array<{ source: string; headers: Array<[string, string]> }> = [];
for (const line of fs.readFileSync(path.join(OUT, '_headers'), 'utf8').split('\n')) {
  if (!line.trim()) continue;
  if (!line.startsWith(' ')) { headerRules.push({ source: line.trim(), headers: [] }); continue; }
  const i = line.indexOf(':');
  headerRules.at(-1)?.headers.push([line.slice(0, i).trim(), line.slice(i + 1).trim()]);
}
/** Cloudflare Pages matching: an exact path, or `/prefix/*` (a splat matches the rest of the path). */
const matches = (source: string, p: string) => (source.endsWith('/*') ? p.startsWith(source.slice(0, -1)) || p === source.slice(0, -2) : source === p);
/**
 * Cloudflare Pages semantics (M10, F-M10-1): EVERY matching rule applies, and a header set by several
 * of them is JOINED with ", " — a specific rule does not replace `/*`. (M8/M9 emulated "later wins",
 * which hid that two CSP rules would become two enforced policies on Pages.)
 */
function headersFor(p: string): Record<string, string> {
  const h: Record<string, string> = {};
  for (const rule of headerRules) if (matches(rule.source, p)) for (const [k, v] of rule.headers) h[k] = h[k] === undefined ? v : `${h[k]}, ${v}`;
  return h;
}

function resolveFile(p: string): string | null {
  const clean = path.normalize(decodeURIComponent(p)).replace(/^([/\\])+/, '');
  if (clean.startsWith('..') || /(^|[/\\])_(headers|redirects)$/.test(clean)) return null;
  for (const c of [clean === '' ? 'index.html' : clean, `${clean}.html`]) {
    const f = path.join(OUT, c);
    // Case-exact, like the Linux file systems of typical static hosts: on Windows `Tax-Advisory.html`
    // would otherwise open `tax-advisory.html` (found in M9, F-M9-1).
    if (f.startsWith(OUT) && fs.existsSync(f) && fs.statSync(f).isFile() && fs.realpathSync.native(f) === f) return f;
  }
  return null;
}

const handler: http.RequestListener = (req, res) => {
  const url = new URL(req.url ?? '/', 'http://localhost');
  const p = url.pathname;
  const r = redirects.get(p);
  if (r) { res.writeHead(r.code, { Location: r.to, ...headersFor(p) }).end(); return; }
  if (p !== '/' && p.endsWith('/')) { res.writeHead(308, { Location: p.slice(0, -1) + url.search }).end(); return; }
  const file = resolveFile(p);
  const isNotFoundDoc = file !== null && ['404.html', '_not-found.html'].includes(path.basename(file));
  const status = file && !isNotFoundDoc ? 200 : 404; // the 404 document is never a 200 page
  const target = file ?? path.join(OUT, '404.html');
  const ext = path.extname(target);
  let body = fs.readFileSync(target);
  // Headers come from the REQUESTED path (an unknown URL serving 404.html matches only `/*`).
  const fromRules = headersFor(p);
  const head: Record<string, string> = { 'Content-Type': TYPES[ext] ?? 'application/octet-stream', ...(fromRules['Cache-Control'] ? {} : { 'Cache-Control': 'no-store' }), ...fromRules };
  const ae = String(req.headers['accept-encoding'] ?? '');
  if (COMPRESSIBLE.has(ext)) {
    head.Vary = 'Accept-Encoding';
    if (/\bbr\b/.test(ae)) { body = zlib.brotliCompressSync(body, { params: { [zlib.constants.BROTLI_PARAM_QUALITY]: 9 } }); head['Content-Encoding'] = 'br'; }
    else if (/\bgzip\b/.test(ae)) { body = zlib.gzipSync(body, { level: 9 }); head['Content-Encoding'] = 'gzip'; }
  }
  head['Content-Length'] = String(body.length);
  res.writeHead(status, head).end(req.method === 'HEAD' ? undefined : body);
};

(TLS ? https.createServer(localCertificate(), handler) : http.createServer(handler))
  .listen(PORT, '127.0.0.1', () => console.log(`static-host emulator: ${TLS ? 'https' : 'http'}://127.0.0.1:${PORT}/ (out/)`));
