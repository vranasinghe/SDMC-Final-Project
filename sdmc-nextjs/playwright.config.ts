import { defineConfig } from '@playwright/test';
import { ORIGIN } from './tests/e2e/global-setup.ts';

// Runs against the static export (out/, decision D-1) behind the local static-host emulator,
// started by tests/e2e/global-setup.ts on a dedicated port, so it never collides with the static
// site's preview server (8080) or a developer's `next dev` (3000). Requires `npm run build:export`
// first (E2E_TARGET=server: `next start` on `npm run build`).
// Projects (M9, decision D-7): `edge` uses the installed Microsoft Edge (the default, no download);
// `firefox` and `webkit` use Playwright's own browsers (`npx playwright install firefox webkit`).
export default defineConfig({
  testDir: 'tests/e2e',
  globalSetup: './tests/e2e/global-setup.ts',
  timeout: 30_000,
  globalTimeout: 10 * 60_000,
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI ? [['list'], ['html', { open: 'never' }]] : 'list',
  use: {
    baseURL: ORIGIN,
    ignoreHTTPSErrors: true, // the export is served over HTTPS with a throwaway local test certificate
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
  },
  projects: [
    { name: 'edge', use: { browserName: 'chromium', channel: 'msedge' } },
    { name: 'firefox', use: { browserName: 'firefox' } },
    { name: 'webkit', use: { browserName: 'webkit' } },
  ],
});
