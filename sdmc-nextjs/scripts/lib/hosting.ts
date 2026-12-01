// Shared by scripts/build.ts (server hosting), scripts/build-export.ts (static export) and
// scripts/check-build.ts. One route table + one header table, two output formats (decision D-1,
// RISK_REGISTER R-15).
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { loadConfig, readFixtureArticles } from '../../src/config/load.ts';
import { allPages } from '../../src/config/pages.ts';
import type { PageMeta } from '../../src/config/pages.ts';
import { buildContent } from '../../src/config/repositories.ts';
import type { Content } from '../../src/config/repositories.ts';
import { parseEnv } from '../../src/lib/env.ts';
import { legacyRedirects } from '../../src/lib/routing/redirects.ts';
import type { LegacyRedirect } from '../../src/lib/routing/redirects.ts';
import { contentSecurityPolicy, securityHeaders } from '../../src/lib/security/headers.ts';
import type { HttpHeader } from '../../src/lib/security/headers.ts';

export const GENERATED = path.join(process.cwd(), '.generated');
export const HOSTING_JSON = path.join(GENERATED, 'hosting.json');
export const NEXT_APP = path.join(process.cwd(), '.next', 'server', 'app');
export const EXPORT_DIR = path.join(process.cwd(), 'out');

/** Content and pages for the current SDMC_ENV / SDMC_FIXTURES (same rule as the app). */
export function loadSite(): { content: Content; pages: PageMeta[] } {
  const env = parseEnv(process.env);
  const { config } = loadConfig();
  const content = buildContent(config, env, env.fixtures ? readFixtureArticles(undefined, config.articles.categories) : []);
  return { content, pages: allPages(content) };
}

export function walk(dir: string): string[] {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(dir, e.name)) : [path.join(dir, e.name)]));
}

const sha256 = (s: string) => crypto.createHash('sha256').update(s, 'utf8').digest('base64');
const unescapeAttr = (v: string) => v.replace(/&(quot|amp|lt|gt|#39|#x27);/g, (_, e: string) => ({ quot: '"', amp: '&', lt: '<', gt: '>', '#39': "'", '#x27': "'" })[e] ?? _);

/** Inline scripts (not `src`, not JSON-LD data blocks) of one HTML document, hashed. */
export function inlineScriptHashes(html: string): string[] {
  return [...html.matchAll(/<script(?![^>]*\bsrc=)([^>]*)>([\s\S]*?)<\/script>/g)]
    .filter((m) => !/type="application\/ld\+json"/.test(m[1] ?? ''))
    .map((m) => sha256(m[2] ?? ''));
}

/** `style` attribute values of one HTML document (scripts removed first), hashed. */
export function styleAttributeHashes(html: string): string[] {
  const markup = html.replace(/<script[\s\S]*?<\/script>/g, '');
  return [...markup.matchAll(/\sstyle="([^"]*)"/g)].map((m) => sha256(unescapeAttr(m[1] ?? '')));
}

export function hasInlineStyleElement(html: string): boolean {
  return /<style[\s>]/.test(html.replace(/<script[\s\S]*?<\/script>/g, ''));
}

export interface InlineHashes {
  /** route → script hashes of its prerendered document. */
  readonly routes: Record<string, string[]>;
  /** The custom 404 document, served for every unknown URL. */
  readonly notFound: string[];
  /** Every style attribute value on the site (the photograph focal points). */
  readonly styles: string[];
}

/**
 * Prerendered documents → routes. Next.js output (.next/server/app): `index.html` → `/`,
 * `about.html` → `/about`, `_not-found.html` → the 404 document. Static export (out/): the same,
 * with `404.html` as the 404 document. Next's built-in `_global-error` document (served only if
 * the server itself fails) is not part of the site and is skipped.
 */
export function collectInlineHashes(dir: string): InlineHashes {
  const routes: Record<string, string[]> = {};
  let notFound: string[] | null = null;
  const styles = new Set<string>();
  for (const file of walk(dir).filter((f) => f.endsWith('.html'))) {
    const rel = path.relative(dir, file).split(path.sep).join('/').replace(/\.html$/, '');
    if (rel === '_global-error' || rel.startsWith('_global-error/')) continue;
    const html = fs.readFileSync(file, 'utf8');
    for (const h of styleAttributeHashes(html)) styles.add(h);
    const hashes = inlineScriptHashes(html);
    if (rel === '_not-found' || rel === '404') notFound = [...new Set([...(notFound ?? []), ...hashes])];
    else routes[rel === 'index' ? '/' : `/${rel}`] = hashes;
  }
  if (!notFound) throw new Error(`${dir}: no 404 document found (_not-found.html / 404.html)`);
  return { routes, notFound, styles: [...styles].sort() };
}

export interface HeaderRule {
  readonly source: string;
  readonly headers: HttpHeader[];
}

export interface HostingConfig {
  readonly env: 'staging' | 'production';
  readonly redirects: LegacyRedirect[];
  /** Ordered: the catch-all first, then per-route CSP (a later rule overrides the same key). */
  readonly headers: HeaderRule[];
  /** False only for the first pass of a server build (hashes not known yet). */
  readonly csp: boolean;
}

export function hostingConfig(content: Content, pages: PageMeta[], hashes: InlineHashes | null): HostingConfig {
  const base = securityHeaders(content.env.isProduction);
  const headers: HeaderRule[] = hashes
    ? [
        { source: '/:path*', headers: [...base, { key: 'Content-Security-Policy', value: contentSecurityPolicy(hashes.notFound, hashes.styles) }] },
        ...Object.entries(hashes.routes)
          .sort(([a], [b]) => (a < b ? -1 : 1))
          .map(([route, h]) => ({ source: route, headers: [{ key: 'Content-Security-Policy', value: contentSecurityPolicy(h, hashes.styles) }] })),
      ]
    : [{ source: '/:path*', headers: base }];
  return { env: content.env.env, redirects: legacyRedirects(pages), headers, csp: hashes !== null };
}

export function writeHostingJson(cfg: HostingConfig): void {
  fs.mkdirSync(GENERATED, { recursive: true });
  fs.writeFileSync(HOSTING_JSON, `${JSON.stringify(cfg, null, 1)}\n`);
}

/**
 * Static-host formats shared by Netlify and Cloudflare Pages (`_headers`, `_redirects`). The
 * concrete host is chosen in M10; other hosts (Nginx, Apache, S3/CloudFront) get the same table in
 * their own syntax then. The catch-all rule is written as `/*`.
 */
export function staticHostHeaders(cfg: HostingConfig): string {
  return cfg.headers.map((r) => `${r.source === '/:path*' ? '/*' : r.source}\n${r.headers.map((h) => `  ${h.key}: ${h.value}`).join('\n')}\n`).join('\n');
}

export function staticHostRedirects(cfg: HostingConfig): string {
  return `${cfg.redirects.map((r) => `${r.source} ${r.destination} 308`).join('\n')}\n`;
}

/** Route → effective CSP under the ordered rules (exact route match overrides the catch-all). */
export function effectiveCsp(cfg: HostingConfig, route: string): string | undefined {
  const exact = cfg.headers.find((r) => r.source === route)?.headers.find((h) => h.key === 'Content-Security-Policy');
  return (exact ?? cfg.headers.find((r) => r.source === '/:path*')?.headers.find((h) => h.key === 'Content-Security-Policy'))?.value;
}
