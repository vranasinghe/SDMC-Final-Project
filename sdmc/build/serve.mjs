#!/usr/bin/env node
// Local preview server for sdmc/dist — built-in modules only. Not for production hosting.
//   node build/serve.mjs [--port=8080]
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const DIST = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'dist');
const portArg = process.argv.find((a) => a.startsWith('--port='));
const PORT = Number(portArg ? portArg.split('=')[1] : process.env.PORT || 8080);
const TYPES = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.webp': 'image/webp', '.avif': 'image/avif', '.ico': 'image/x-icon', '.woff': 'font/woff', '.woff2': 'font/woff2',
  '.xml': 'application/xml', '.txt': 'text/plain; charset=utf-8',
};

if (!fs.existsSync(DIST)) {
  console.error('dist/ not found — run "npm run build" first.');
  process.exit(1);
}

http.createServer((req, res) => {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.writeHead(405, { Allow: 'GET, HEAD' }).end('Method not allowed');
    return;
  }
  let urlPath;
  try { urlPath = decodeURIComponent(new URL(req.url, 'http://localhost').pathname); } catch { res.writeHead(400).end(); return; }
  if (urlPath.endsWith('/')) urlPath += 'index.html';
  const file = path.resolve(DIST, '.' + urlPath);
  if (!file.startsWith(DIST + path.sep)) { res.writeHead(403).end('Forbidden'); return; }
  const send = (status, f) => {
    res.writeHead(status, {
      'Content-Type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream',
      'Cache-Control': 'no-store',
      'X-Content-Type-Options': 'nosniff',
      'Referrer-Policy': 'strict-origin-when-cross-origin',
    });
    if (req.method === 'HEAD') res.end(); else fs.createReadStream(f).pipe(res);
  };
  fs.stat(file, (err, st) => {
    if (!err && st.isFile()) return send(200, file);
    const notFound = path.join(DIST, '404.html');
    if (fs.existsSync(notFound)) return send(404, notFound);
    res.writeHead(404).end('Not found');
  });
}).listen(PORT, '127.0.0.1', () => console.log(`SDMC preview: http://localhost:${PORT}/  (serving ${DIST})`));
