// HTTP security headers (docs/nextjs/SECURITY_MIGRATION.md §3–§4): ONE typed table, written in
// two formats by scripts/hosting.ts — next.config headers() for server hosting, a `_headers` host
// file for a static export (decision D-1). No imports, so the build scripts can use it directly.

export interface HttpHeader {
  readonly key: string;
  readonly value: string;
}

/**
 * Hash-based CSP (SECURITY_MIGRATION §3.3). No 'unsafe-inline', no 'unsafe-eval':
 *   script-src  'self' + the SHA-256 of every inline <script> Next.js writes into THIS page
 *               (RSC flight data and bootstrap; they change with every build, so the hashes are
 *               computed from the build output, see scripts/hosting.ts).
 *   style-src   'self' + 'unsafe-hashes' for the photograph focal-point style attributes
 *               (deviation B6, docs/nextjs/M2_REPORT.md); nothing else inline is allowed.
 * JSON-LD (`application/ld+json`) is data, never executed, and needs no hash.
 */
export function contentSecurityPolicy(scriptHashes: readonly string[], styleHashes: readonly string[], { meta = false }: { meta?: boolean } = {}): string {
  const q = (hashes: readonly string[]) => [...new Set(hashes)].sort().map((h) => `'sha256-${h}'`);
  // `frame-ancestors` only works as a header; in a <meta> CSP (the 404 document, M10) browsers ignore
  // it and log an error, so it is left out there. X-Frame-Options: DENY (on every response) still
  // forbids framing — the fallback SECURITY_MIGRATION §3.3 names for exactly this case.
  return [
    "default-src 'self'",
    ["script-src 'self'", ...q(scriptHashes)].join(' '),
    ["style-src 'self'", ...(styleHashes.length ? ["'unsafe-hashes'", ...q(styleHashes)] : [])].join(' '),
    "img-src 'self' data:",
    "font-src 'self'",
    "connect-src 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    ...(meta ? [] : ["frame-ancestors 'none'"]),
    'upgrade-insecure-requests',
  ].join('; ');
}

/**
 * Headers sent on every response (SECURITY_MIGRATION §4). `Permissions-Policy` omits
 * `interest-cohort`: browsers removed FLoC and now log an "unrecognized feature" console error for
 * it. HSTS has no `preload` until the client confirms every subdomain serves HTTPS. Staging adds
 * `X-Robots-Tag` on top of the noindex meta tag and robots.txt Disallow.
 */
export function securityHeaders(isProduction: boolean): HttpHeader[] {
  return [
    { key: 'Strict-Transport-Security', value: 'max-age=31536000; includeSubDomains' },
    { key: 'X-Content-Type-Options', value: 'nosniff' },
    { key: 'Referrer-Policy', value: 'strict-origin-when-cross-origin' },
    { key: 'Permissions-Policy', value: 'camera=(), microphone=(), geolocation=()' },
    { key: 'X-Frame-Options', value: 'DENY' },
    { key: 'Cross-Origin-Opener-Policy', value: 'same-origin' },
    ...(isProduction ? [] : [{ key: 'X-Robots-Tag', value: 'noindex, nofollow' }]),
  ];
}
