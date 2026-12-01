import crypto from 'node:crypto';
import { describe, expect, it } from 'vitest';
import { validateConfigObjects } from '../../src/config/load.ts';
import { allPages } from '../../src/config/pages.ts';
import { buildContent } from '../../src/config/repositories.ts';
import { contentSecurityPolicy, securityHeaders } from '../../src/lib/security/headers.ts';
import { effectiveCsp, hasInlineStyleElement, hostingConfig, inlineScriptHashes, staticHostHeaders, staticHostRedirects, styleAttributeHashes } from '../../scripts/lib/hosting.ts';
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

describe('hostingConfig: one table, two formats', () => {
  const config = validateConfigObjects(rawConfig()).config;
  const prod = buildContent(config, production);
  const hashes = { routes: { '/': ['h1'], '/about': ['h2'] }, notFound: ['h404'], styles: ['s1'] };
  const cfg = hostingConfig(prod, allPages(prod), hashes);
  it('catch-all first (base headers + 404 CSP), then per-route CSP', () => {
    expect(cfg.headers[0]?.source).toBe('/:path*');
    expect(effectiveCsp(cfg, '/about')).toContain("'sha256-h2'");
    expect(effectiveCsp(cfg, '/about')).not.toContain("'sha256-h404'");
    expect(effectiveCsp(cfg, '/unknown')).toContain("'sha256-h404'");
  });
  it('first server pass: no CSP yet, base headers only', () => {
    const first = hostingConfig(prod, allPages(prod), null);
    expect(first.csp).toBe(false);
    expect(JSON.stringify(first.headers)).not.toContain('Content-Security-Policy');
  });
  it('static host files: _headers uses /* for the catch-all; _redirects lines are "from to 308"', () => {
    const h = staticHostHeaders(cfg);
    expect(h.startsWith('/*\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n')).toBe(true);
    expect(h).toContain("/about\n  Content-Security-Policy: default-src 'self'; script-src 'self' 'sha256-h2';");
    expect(staticHostRedirects(cfg).split('\n')).toContain('/about.html /about 308');
  });
  it('staging adds X-Robots-Tag to the catch-all rule', () => {
    const stg = buildContent(config, staging);
    expect(staticHostHeaders(hostingConfig(stg, allPages(stg), hashes))).toContain('  X-Robots-Tag: noindex, nofollow');
  });
});
