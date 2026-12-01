import crypto from 'node:crypto';
import { describe, expect, it } from 'vitest';
import { validateConfigObjects } from '../../src/config/load.ts';
import { allPages } from '../../src/config/pages.ts';
import { buildContent } from '../../src/config/repositories.ts';
import { contentSecurityPolicy, securityHeaders } from '../../src/lib/security/headers.ts';
import { IMMUTABLE_CACHE, cspMeta, hasInlineStyleElement, hostingConfig, inlineScriptHashes, staticHostHeaders, staticHostRedirects, styleAttributeHashes, withCspMeta } from '../../scripts/lib/hosting.ts';
import { production, rawConfig, staging } from '../helpers/config.ts';

const sha = (s: string) => crypto.createHash('sha256').update(s, 'utf8').digest('base64');

describe('contentSecurityPolicy (SECURITY_MIGRATION §3.3)', () => {
  const csp = contentSecurityPolicy(['b', 'a', 'a'], ['s']);
  it('hash-based scripts, deduplicated and sorted; style attributes via unsafe-hashes only', () => {
    expect(csp).toContain("script-src 'self' 'sha256-a' 'sha256-b';");
    expect(csp).toContain("style-src 'self' 'unsafe-hashes' 'sha256-s';");
  });
  it('never unsafe-inline or unsafe-eval; frame-ancestors none; objects off', () => {
    expect(csp).not.toMatch(/unsafe-inline|unsafe-eval/);
    for (const d of ["default-src 'self'", "frame-ancestors 'none'", "object-src 'none'", "base-uri 'self'", "form-action 'self'", "connect-src 'self'", "img-src 'self' data:", "font-src 'self'", 'upgrade-insecure-requests']) expect(csp).toContain(d);
  });
  it('without style attributes there is no unsafe-hashes', () => {
    expect(contentSecurityPolicy(['a'], [])).toContain("style-src 'self';");
  });
  it('the meta-tag variant leaves out frame-ancestors (header-only directive); nothing else changes', () => {
    const meta = contentSecurityPolicy(['a'], ['s'], { meta: true });
    expect(meta).not.toContain('frame-ancestors');
    expect(meta).toBe(contentSecurityPolicy(['a'], ['s']).replace(" frame-ancestors 'none';", ''));
  });
});

describe('securityHeaders (SECURITY_MIGRATION §4)', () => {
  it('the table; X-Robots-Tag on staging only; no interest-cohort', () => {
    const keys = securityHeaders(true).map((h) => h.key);
    expect(keys).toEqual(['Strict-Transport-Security', 'X-Content-Type-Options', 'Referrer-Policy', 'Permissions-Policy', 'X-Frame-Options', 'Cross-Origin-Opener-Policy']);
    expect(securityHeaders(false).find((h) => h.key === 'X-Robots-Tag')?.value).toBe('noindex, nofollow');
    expect(JSON.stringify(securityHeaders(true))).not.toContain('interest-cohort');
    expect(securityHeaders(true).find((h) => h.key === 'Strict-Transport-Security')?.value).not.toContain('preload');
  });
});

describe('hash extraction from build output', () => {
  const html = '<head><script src="/a.js" async=""></script><script id="_R_">self.x=1</script><script type="application/ld+json">{"a":1}</script></head>'
    + '<body><img style="object-position:50% 30%"><p style="a:&quot;b&quot;">x</p><script>self.__next_f.push([1,"style=\\"no\\""])</script></body>';
  it('inline scripts only (not src, not JSON-LD), hashed over their exact text', () => {
    expect(inlineScriptHashes(html)).toEqual([sha('self.x=1'), sha('self.__next_f.push([1,"style=\\"no\\""])')]);
  });
  it('style attribute values, entity-decoded, ignoring text inside scripts', () => {
    expect(styleAttributeHashes(html)).toEqual([sha('object-position:50% 30%'), sha('a:"b"')]);
  });
  it('detects <style> elements outside scripts', () => {
    expect(hasInlineStyleElement(html)).toBe(false);
    expect(hasInlineStyleElement('<style>a{}</style>')).toBe(true);
  });
});

describe('hostingConfig for Cloudflare Pages (F-M10-1: matching rules are joined, not overridden)', () => {
  const config = validateConfigObjects(rawConfig()).config;
  const prod = buildContent(config, production);
  const hashes = { routes: { '/': ['h1'], '/about': ['h2'] }, notFound: ['h404'], styles: ['s1'] };
  const cfg = hostingConfig(prod, allPages(prod), hashes);
  it('/* carries the shared headers only, never a CSP; each page rule carries only its own CSP', () => {
    expect(cfg.headers[0]?.source).toBe('/*');
    expect(cfg.headers[0]?.headers.map((h) => h.key)).not.toContain('Content-Security-Policy');
    const about = cfg.headers.find((r) => r.source === '/about');
    expect(about?.headers).toHaveLength(1);
    expect(about?.headers[0]?.value).toContain("'sha256-h2'");
    expect(about?.headers[0]?.value).not.toContain("'sha256-h404'");
  });
  it('no header key appears both on /* and on another rule', () => {
    const shared = new Set(cfg.headers[0]?.headers.map((h) => h.key));
    for (const r of cfg.headers.slice(1)) for (const h of r.headers) expect(shared.has(h.key), `${r.source} ${h.key}`).toBe(false);
  });
  it('the 404 CSP is returned separately (meta tag); hashed build files are cached immutably', () => {
    expect(cfg.notFoundCsp).toContain("'sha256-h404'");
    expect(cfg.headers.at(-1)).toEqual(IMMUTABLE_CACHE);
  });
  it('host files: _headers rules; _redirects lines are "from to 308"', () => {
    const h = staticHostHeaders(cfg);
    expect(h.startsWith('/*\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n')).toBe(true);
    expect(h).toContain("/about\n  Content-Security-Policy: default-src 'self'; script-src 'self' 'sha256-h2';");
    expect(h).toContain('/_next/static/*\n  Cache-Control: public, max-age=31536000, immutable\n');
    expect(staticHostRedirects(cfg).split('\n')).toContain('/about.html /about 308');
  });
  it('staging adds X-Robots-Tag to the /* rule', () => {
    const stg = buildContent(config, staging);
    expect(staticHostHeaders(hostingConfig(stg, allPages(stg), hashes))).toContain('  X-Robots-Tag: noindex, nofollow');
  });
});

describe('404 CSP meta tag', () => {
  const html = '<!DOCTYPE html><html><head><meta charSet="utf-8"/><script>x</script></head><body></body></html>';
  it('is inserted right after the charset, before any script, and reads back unchanged', () => {
    const out = withCspMeta(html, "default-src 'self'; a \"b\"");
    expect(out.indexOf('http-equiv')).toBeLessThan(out.indexOf('<script'));
    expect(cspMeta(out)).toBe("default-src 'self'; a \"b\"");
  });
  it('refuses a second tag or a document without the charset meta', () => {
    expect(() => withCspMeta(withCspMeta(html, 'a'), 'b')).toThrow(/already/);
    expect(() => withCspMeta('<html><head></head></html>', 'a')).toThrow(/charSet/);
  });
});
