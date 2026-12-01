import path from 'node:path';
import type { NextConfig } from 'next';

// Static export (decision D-1 = B, owner, 2026-12-02): `npm run build` (scripts/build.ts) writes
// plain files to out/ for Cloudflare Pages (M10). Next.js ignores redirects() and headers() in this
// mode, so the legacy redirects and the security headers are written as host files (`_headers`,
// `_redirects`) from the typed tables in src/lib/routing/redirects.ts and
// src/lib/security/headers.ts. The development server sends none of them.
const nextConfig: NextConfig = {
  output: 'export',
  reactStrictMode: true,
  poweredByHeader: false,
  // Content is read from ../sdmc/src/config (single source of truth, decision D-3), so the
  // repository root is the tracing/workspace root.
  outputFileTracingRoot: path.join(import.meta.dirname, '..'),
  turbopack: { root: path.join(import.meta.dirname, '..') },
};

export default nextConfig;
