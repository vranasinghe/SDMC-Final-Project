// Browser half of the CSS optimisation (port of the selector test in sdmc/tools/optimise-css.py):
// every candidate selector is tested with document.querySelector on every published page, in the
// installed Microsoft Edge (or Playwright's Chromium) at 1440 px, with JavaScript running (as the original did). Selectors the
// browser cannot parse are kept.
import { chromium } from '@playwright/test';

export async function usedSelectors(baseUrl: string, routes: readonly string[], selectors: readonly string[]): Promise<{ matched: Set<string>; invalid: Set<string> }> {
  const matched = new Set<string>();
  const invalid = new Set<string>();
  // Microsoft Edge where installed (as the original tool); otherwise Playwright's Chromium (CI on
  // Linux). document.querySelector matching does not depend on which Chromium build runs it.
  const browser = await chromium.launch({ channel: 'msedge' }).catch(() => chromium.launch());
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    for (const route of routes) {
      const res = await page.goto(baseUrl + route, { waitUntil: 'networkidle' });
      if (!res || (res.status() !== 200 && res.status() !== 404)) throw new Error(`CSS optimisation: ${route} answered ${res?.status()}`);
      const results = await page.evaluate((sels) => sels.map((s) => { try { return document.querySelector(s) ? 1 : 0; } catch { return 2; } }), [...selectors]);
      results.forEach((r, i) => {
        const s = selectors[i] ?? '';
        if (r === 1) matched.add(s);
        else if (r === 2) invalid.add(s);
      });
    }
  } finally {
    await browser.close();
  }
  return { matched, invalid };
}
