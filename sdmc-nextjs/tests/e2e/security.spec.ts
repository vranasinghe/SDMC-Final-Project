import { expect, test } from '@playwright/test';
import type { Page } from '@playwright/test';
import { loadSite } from '../../scripts/lib/hosting.ts';
import { securityHeaders } from '../../src/lib/security/headers.ts';

// M8 (TEST_MATRIX N25/N26, SECURITY_MIGRATION §3.4): security headers and the hash-based CSP on
// the production server output. Every other e2e spec runs under these headers too, so all the
// interaction tests double as "hydration works under the CSP".
const { content, pages } = loadSite();
const routes = pages.filter((p) => p.key !== '404.html').map((p) => p.route);
const NOT_FOUND = '/this-page-does-not-exist-m8';

/** Collects CSP violations from the page and CSP-related console messages. */
async function cspProbe(page: Page) {
  const console: string[] = [];
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') console.push(m.text()); });
  page.on('pageerror', (e) => console.push(`pageerror: ${e.message}`));
  await page.addInitScript(() => {
    const w = window as unknown as { __csp: string[] };
    w.__csp = [];
    document.addEventListener('securitypolicyviolation', (e) => w.__csp.push(`${e.violatedDirective} ${e.blockedURI} ${e.sample}`));
  });
  return { console, violations: () => page.evaluate(() => (window as unknown as { __csp: string[] }).__csp) };
}

test('every route and the 404: the header table, a hash-based CSP, no X-Powered-By', async ({ request }) => {
  for (const route of [...routes, NOT_FOUND]) {
    const res = await request.get(route);
    const h = res.headers();
    for (const { key, value } of securityHeaders(content.env.isProduction)) expect(h[key.toLowerCase()], `${route} ${key}`).toBe(value);
    if (content.env.isProduction) expect(h['x-robots-tag'], route).toBeUndefined();
    const csp = h['content-security-policy'] ?? '';
    expect(csp, route).toMatch(/^default-src 'self'; script-src 'self'( 'sha256-[A-Za-z0-9+/=]{44}')+; style-src 'self' 'unsafe-hashes'( 'sha256-[A-Za-z0-9+/=]{44}')+; img-src 'self' data:; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests$/);
    expect(csp, route).not.toMatch(/unsafe-inline|unsafe-eval/);
    expect(h['x-powered-by'], route).toBeUndefined();
    expect(h['set-cookie'], route).toBeUndefined();
  }
});

for (const route of [...routes, NOT_FOUND]) {
  test(`${route}: zero CSP violations and a clean console with the CSP enforced`, async ({ page }) => {
    const probe = await cspProbe(page);
    await page.goto(route);
    await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 700) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 30)); } });
    await page.waitForLoadState('networkidle');
    // React hydrated (the Next.js runtime ran): its scripts were allowed.
    expect(await page.evaluate(() => typeof (window as unknown as { next?: { version?: string } }).next?.version)).toBe('string');
    expect(await probe.violations()).toEqual([]);
    // On the 404 route Chromium logs the document's own 404 status (the expected response); WebKit
    // does not (M9). Nothing else may appear on any route.
    const expected404 = 'Failed to load resource: the server responded with a status of 404 (Not Found)';
    expect(probe.console.filter((m) => !(route === NOT_FOUND && m === expected404))).toEqual([]);
  });
}

test('negative: an injected inline script and an unlisted style attribute are blocked', async ({ page }) => {
  const probe = await cspProbe(page);
  await page.goto('/');
  await page.evaluate(() => {
    const s = document.createElement('script');
    s.textContent = 'window.__injected = true';
    document.body.append(s);
    const d = document.createElement('div');
    d.innerHTML = '<p id="csp-style-probe" style="color: rgb(255, 0, 0)">x</p>';
    document.body.append(d);
  });
  expect(await page.evaluate(() => (window as unknown as { __injected?: boolean }).__injected)).toBeUndefined();
  expect(await page.evaluate(() => getComputedStyle(document.getElementById('csp-style-probe')!).color)).not.toBe('rgb(255, 0, 0)');
  const v = await probe.violations();
  expect(v.some((x) => x.startsWith('script-src'))).toBe(true);
  expect(v.some((x) => x.startsWith('style-src'))).toBe(true);
});

test('photographs keep their focal positions under the CSP (allowed style-attribute hashes)', async ({ page }) => {
  await page.goto('/');
  const positions = await page.$$eval('img[style*="object-position"]', (els) => els.map((e) => [e.getAttribute('style'), getComputedStyle(e).objectPosition]));
  expect(positions.length).toBeGreaterThan(0);
  for (const [style, computed] of positions) expect(computed, style ?? '').toBe(style?.replace('object-position:', '').trim());
});
