// Shared by scripts/build.ts (the static export, decision D-1 = B) and scripts/check-build.ts.
// One route table + one header table, written as Cloudflare Pages host files (`_headers`,
// `_redirects`; host chosen in M10).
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
  /** `/*` (shared headers) first, then one CSP rule per page, then the cache rule. */
  readonly headers: HeaderRule[];
  /** The 404 document's CSP. Unknown URLs only match `/*`, so it is written into 404.html as a
   *  <meta http-equiv> tag instead of a header (see staticHostHeaders). */
  readonly notFoundCsp: string;
}

/** Hashed build files (`/_next/static/…` names change with their content) may be cached forever. */
export const IMMUTABLE_CACHE: HeaderRule = { source: '/_next/static/*', headers: [{ key: 'Cache-Control', value: 'public, max-age=31536000, immutable' }] };

export function hostingConfig(content: Content, pages: PageMeta[], hashes: InlineHashes): HostingConfig {
  return {
    env: content.env.env,
    redirects: legacyRedirects(pages),
    headers: [
      { source: '/*', headers: securityHeaders(content.env.isProduction) },
      ...Object.entries(hashes.routes)
        .sort(([a], [b]) => (a < b ? -1 : 1))
        .map(([route, h]) => ({ source: route, headers: [{ key: 'Content-Security-Policy', value: contentSecurityPolicy(h, hashes.styles) }] })),
      IMMUTABLE_CACHE,
    ],
    notFoundCsp: contentSecurityPolicy(hashes.notFound, hashes.styles, { meta: true }),
  };
}

/**
 * Cloudflare Pages `_headers`. IMPORTANT (M10, finding F-M10-1): when several rules match a path,
 * Pages applies all of them and JOINS repeated headers with a comma — it does not let a specific
 * rule override `/*`. Two Content-Security-Policy values would become two policies, both enforced.
 * So every header key appears in exactly one matching rule: shared headers on `/*` only, the CSP
 * only on the page rules (and as a meta tag in the 404 document). scripts/check-build.ts enforces it.
 */
export function staticHostHeaders(cfg: HostingConfig): string {
  return cfg.headers.map((r) => `${r.source}\n${r.headers.map((h) => `  ${h.key}: ${h.value}`).join('\n')}\n`).join('\n');
}

export function staticHostRedirects(cfg: HostingConfig): string {
  return `${cfg.redirects.map((r) => `${r.source} ${r.destination} 308`).join('\n')}\n`;
}

/** Puts the CSP meta tag first in <head> (before any script), for the 404 document. */
export function withCspMeta(html: string, csp: string): string {
  if (html.includes('http-equiv="Content-Security-Policy"')) throw new Error('404 document already has a CSP meta tag');
  const at = html.indexOf('<meta charSet="utf-8"/>');
  if (at < 0) throw new Error('404 document: <meta charSet="utf-8"/> not found');
  const end = at + '<meta charSet="utf-8"/>'.length;
  return `${html.slice(0, end)}<meta http-equiv="Content-Security-Policy" content="${csp.replace(/"/g, '&quot;')}"/>${html.slice(end)}`;
}

/** The CSP meta tag of a document, if any (entity-decoded). */
export function cspMeta(html: string): string | undefined {
  return html.match(/<meta http-equiv="Content-Security-Policy" content="([^"]*)"/)?.[1]?.replace(/&quot;/g, '"');
}
