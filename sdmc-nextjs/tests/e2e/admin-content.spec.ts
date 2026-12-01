import fs from 'node:fs';
import { expect, test } from '@playwright/test';
import type { Browser, Cookie, Page } from '@playwright/test';

// Services, Industries, Consultants, Knowledge Centre and FAQ management on the production build. These tests only
// create drafts (never publish), so the public pages that other specs check stay unchanged.

let ownerCache: { email: string; password: string } | undefined;
const owner = () => (ownerCache ??= JSON.parse(fs.readFileSync('.data/e2e-owner.json', 'utf8')) as { email: string; password: string });

// One sign-in per worker: the session cookie is reused, so parallel tests do not queue for
// password hashing (sign-in itself is covered by admin.spec.ts).
let sessionCookies: Cookie[] | undefined;

async function signInOnce(browser: Browser, baseURL: string | undefined, client: string) {
  if (sessionCookies) return;
  const context = await browser.newContext({ baseURL, ignoreHTTPSErrors: true, extraHTTPHeaders: { 'x-e2e-client': client } });
  const page = await context.newPage();
  await page.goto('/admin/login?next=%2Fadmin');
  await expect(page.getByRole('button', { name: 'Sign in', exact: true })).toBeEnabled();
  await page.getByLabel('E-mail address').fill(owner().email);
  await page.getByLabel('Password', { exact: true }).fill(owner().password);
  await page.getByRole('button', { name: 'Sign in' }).click();
  await expect(page).toHaveURL(/\/admin$/, { timeout: 30_000 });
  sessionCookies = await context.cookies();
  await context.close();
}

async function signInTo(page: Page, path: string) {
  await page.context().addCookies(sessionCookies ?? []);
  await page.goto(path);
  await expect(page).toHaveURL((url) => url.pathname === path);
}

function watchCsp(page: Page): string[] {
  const violations: string[] = [];
  page.on('console', (m) => { if (/Content Security Policy/i.test(m.text())) violations.push(m.text()); });
  return violations;
}

test.describe('content management', () => {
  // Own rate-limit bucket: the sign-in lock-out tests in admin.spec.ts fill the shared one.
  test.beforeAll(async ({ browser }, info) => { await signInOnce(browser, info.project.use.baseURL, `content-worker-${info.workerIndex}`); });
  test.beforeEach(async ({ page }, info) => { await page.setExtraHTTPHeaders({ 'x-e2e-client': `content-${info.testId}` }); });

  test('the service list opens an editor showing what the website shows', async ({ page }) => {
    const csp = watchCsp(page);
    await signInTo(page, '/admin/services');
    await expect(page.getByRole('heading', { level: 1, name: 'Services' })).toBeVisible();
    const first = page.getByRole('table').getByRole('link').first();
    const title = (await first.textContent())!.trim();
    await first.click();
    await expect(page.getByRole('heading', { level: 1, name: title })).toBeVisible();
    const panel = page.getByRole('complementary', { name: 'Publication' });
    await expect(panel.getByText('All changes saved.')).toBeVisible();
    await expect(panel.getByRole('button', { name: 'Save draft' })).toBeDisabled();
    // Editing marks the form as unsaved and enables Save.
    await page.getByLabel('Short description').fill('Edited in a test, never saved.');
    await expect(panel.getByText('You have unsaved changes.')).toBeVisible();
    await expect(panel.getByRole('button', { name: 'Save draft' })).toBeEnabled();
    expect(csp).toEqual([]);
  });

  test('an industry is created as a draft, and publication explains what is missing', async ({ page }, info) => {
    await signInTo(page, '/admin/industries/new');
    const name = `Test sector ${info.project.name} ${Date.now()}`;
    await page.getByLabel('Industry name').fill(name);
    await page.getByRole('button', { name: 'From title' }).click();
    await page.getByLabel('Short description').fill('A short test description.');
    await page.getByRole('button', { name: 'Save draft' }).click();

    await expect(page).toHaveURL(/\/admin\/industries\/[^/]+\?created=1$/);
    await expect(page.getByRole('status').filter({ hasText: 'Industry created' })).toBeVisible();
    const panel = page.getByRole('complementary', { name: 'Publication' });
    await expect(panel.getByText('Draft', { exact: true })).toBeVisible();

    // No detailed description and no related service: the server refuses and names both fields.
    await panel.getByRole('button', { name: 'Publish' }).click();
    const alert = page.locator('#editor-notice');
    await expect(alert).toContainText('Not published');
    await expect(alert.getByRole('link', { name: /Detailed description/ })).toBeVisible();
    await expect(alert.getByRole('link', { name: /Related services/ })).toBeVisible();
    await expect(panel.getByText('Draft', { exact: true })).toBeVisible();

    // Archive (two-step confirmation), then it leaves the default list.
    await panel.getByRole('button', { name: 'Archive…' }).click();
    await panel.getByRole('group', { name: 'Confirm archive' }).getByRole('button', { name: 'Archive' }).click();
    await expect(page.locator('#editor-notice')).toContainText('Archived');
    await page.goto('/admin/industries');
    await expect(page.getByRole('link', { name })).toHaveCount(0);
    await page.goto('/admin/industries?status=ARCHIVED');
    await expect(page.getByRole('link', { name })).toBeVisible();
  });

  test('a consultant draft keeps the verification warning and the internal note private', async ({ page }, info) => {
    await signInTo(page, '/admin/consultants/new');
    await expect(page.getByText('List only qualifications, memberships and experience that have been verified')).toBeVisible();
    const name = `Test Person ${info.project.name}`;
    await page.getByLabel('Name', { exact: true }).fill(name);
    await page.getByRole('button', { name: 'From title' }).click();
    await page.getByLabel('Designation').fill('Test designation');
    await page.getByRole('textbox', { name: /^Internal note/ }).fill('internal-only-marker');
    await page.getByRole('button', { name: 'Save draft' }).click();
    await expect(page).toHaveURL(/\/admin\/consultants\/[^/]+\?created=1$/);
    await expect(page.getByRole('textbox', { name: /^Internal note/ })).toHaveValue('internal-only-marker');

    const about = await page.request.get('/about');
    expect(await about.text()).not.toContain('internal-only-marker');
    expect(await about.text()).not.toContain(name);
  });

  test('service categories list and editor', async ({ page }) => {
    await signInTo(page, '/admin/services/categories');
    await expect(page.getByRole('link', { name: 'Categories' })).toHaveAttribute('aria-current', 'page');
    await page.getByRole('table').getByRole('link').first().click();
    await expect(page.getByRole('heading', { name: 'Delete this category' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Save changes' })).toBeDisabled();
  });

  test('an article draft is saved with body blocks, and publication needs review and approval', async ({ page }, info) => {
    await signInTo(page, '/admin/knowledge-centre/new');
    const title = `Test article ${info.project.name} ${Date.now()}`;
    await page.getByLabel('Title', { exact: true }).fill(title);
    await page.getByRole('button', { name: 'From title' }).click();
    await page.getByLabel('Category').selectOption({ index: 1 });
    await page.getByLabel('Excerpt').fill('A short test excerpt.');
    await page.getByRole('button', { name: 'Add heading' }).click();
    await expect(page.getByLabel('Block 1 heading text')).toBeFocused();
    await page.keyboard.type('A test heading');
    await page.getByRole('button', { name: 'Add paragraph' }).click();
    await page.getByLabel('Block 2 paragraph text').fill('Unsafe [link](javascript:alert(1)) text.');
    await page.getByRole('button', { name: 'Save draft' }).click();

    // The server rejects the unsafe link and names the block.
    const alert = page.locator('#editor-notice');
    await expect(alert).toContainText('Article body, item 2');
    await page.getByLabel('Block 2 paragraph text').fill('Safe [link](/services) text.');
    await page.getByRole('button', { name: 'Save draft' }).click();
    await expect(page).toHaveURL(/\/admin\/knowledge-centre\/[^/]+\?created=1$/);

    const panel = page.getByRole('complementary', { name: 'Publication' });
    await panel.getByRole('button', { name: 'Publish' }).click();
    await expect(alert).toContainText('Not published');
    await expect(alert.getByRole('link', { name: /Professional reviewer/ })).toBeVisible();
    await expect(alert.getByRole('link', { name: /Published date: Published date is required/ })).toBeVisible();
    await expect(alert.getByRole('link', { name: /Professional approval/ })).toBeVisible();
    await expect(panel.getByText('Draft', { exact: true })).toBeVisible();
    expect((await page.request.get('/knowledge-centre')).status()).toBe(200);
    expect(await (await page.request.get('/knowledge-centre')).text()).not.toContain(title);

    await panel.getByRole('button', { name: 'Archive…' }).click();
    await panel.getByRole('group', { name: 'Confirm archive' }).getByRole('button', { name: 'Archive' }).click();
    await expect(alert).toContainText('Archived');
  });

  test('article categories list and a category in use cannot be deleted', async ({ page }) => {
    await signInTo(page, '/admin/knowledge-centre/categories');
    await expect(page.getByRole('link', { name: 'Categories' })).toHaveAttribute('aria-current', 'page');
    await expect(page.getByRole('heading', { level: 1, name: 'Knowledge Centre' })).toBeVisible();
    await page.getByRole('table').getByRole('link').first().click();
    await expect(page.getByRole('heading', { name: 'Delete this category' })).toBeVisible();
    await expect(page.getByRole('button', { name: 'Save changes' })).toBeDisabled();
  });

  test('an FAQ is created as a draft for a service page and stays off the website', async ({ page }, info) => {
    await signInTo(page, '/admin/faqs');
    await expect(page.getByRole('heading', { level: 2, name: /General \(homepage\)/ })).toBeVisible();
    await page.goto('/admin/faqs/new');
    const question = `Test question ${info.project.name} ${Date.now()}?`;
    await page.getByRole('textbox', { name: 'Question', exact: true }).fill(question);
    await page.getByRole('textbox', { name: 'Answer', exact: true }).fill('Call {{ contact.unknown }} for help.');
    await page.getByLabel('Shown on').selectOption({ index: 1 });
    await page.getByRole('button', { name: 'Save draft' }).click();
    // Unknown placeholders are refused.
    await expect(page.locator('#editor-notice')).toContainText('unknown {{ placeholder }}');
    await page.getByRole('textbox', { name: 'Answer', exact: true }).fill('Call {{ contact.telephone.display }} for help.');
    await page.getByRole('button', { name: 'Save draft' }).click();
    await expect(page).toHaveURL(/\/admin\/faqs\/[^/]+\?created=1$/);
    expect(await (await page.request.get('/')).text()).not.toContain(question);
    const panel = page.getByRole('complementary', { name: 'Publication' });
    await panel.getByRole('button', { name: 'Archive…' }).click();
    await panel.getByRole('group', { name: 'Confirm archive' }).getByRole('button', { name: 'Archive' }).click();
    await expect(page.locator('#editor-notice')).toContainText('Archived');
  });
});
