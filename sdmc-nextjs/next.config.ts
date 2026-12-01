import fs from 'node:fs';
import path from 'node:path';
import type { NextConfig } from 'next';
import { PHASE_DEVELOPMENT_SERVER, PHASE_PRODUCTION_BUILD } from 'next/constants';

// Redirects and security headers come from .generated/hosting.json, written by scripts/build.ts
// (server hosting) from the typed route and header tables (src/lib/routing/redirects.ts,
// src/lib/security/headers.ts) and the per-page CSP hashes of the build output. A static export
// (`npm run build:export`, SDMC_OUTPUT=export) writes the same tables as host files instead,
// because Next.js ignores redirects()/headers() there. Decision D-1 picks one of the two (M8).

interface HostingJson {
  redirects: Array<{ source: string; destination: string }>;
  headers: Array<{ source: string; headers: Array<{ key: string; value: string }> }>;
  csp: boolean;
}

const HOSTING = path.join(import.meta.dirname, '.generated', 'hosting.json');

export default function config(phase: string): NextConfig {
  const isExport = process.env.SDMC_OUTPUT === 'export';
  const base: NextConfig = {
    reactStrictMode: true,
    poweredByHeader: false,
    // Content is read from ../sdmc/src/config (single source of truth, decision D-3), so the
    // repository root is the tracing/workspace root.
    outputFileTracingRoot: path.join(import.meta.dirname, '..'),
    turbopack: { root: path.join(import.meta.dirname, '..') },
    // The same build ID in both passes of scripts/build.ts, so the inline scripts (and their CSP
    // hashes) are identical. Unset: Next.js generates a random one.
    generateBuildId: () => process.env.SDMC_BUILD_ID ?? null,
  };
  if (isExport) return { ...base, output: 'export' };

  if (!fs.existsSync(HOSTING)) {
    if (phase === PHASE_PRODUCTION_BUILD) throw new Error('.generated/hosting.json is missing — build with `npm run build` (scripts/build.ts), not `next build` directly.');
    return base;
  }
  const hosting = JSON.parse(fs.readFileSync(HOSTING, 'utf8')) as HostingJson;
  return {
    ...base,
    redirects: async () => hosting.redirects.map((r) => ({ ...r, permanent: true })),
    // The development server runs React in dev mode (eval, injected styles), which a production
    // CSP blocks by design, so `next dev` gets the other headers only.
    headers: async () =>
      phase === PHASE_DEVELOPMENT_SERVER
        ? hosting.headers.map((r) => ({ ...r, headers: r.headers.filter((h) => h.key !== 'Content-Security-Policy') })).filter((r) => r.headers.length > 0)
        : hosting.headers,
  };
}
