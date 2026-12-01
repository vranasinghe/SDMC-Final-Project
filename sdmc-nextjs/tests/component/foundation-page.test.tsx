import { render } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import Home from '@/app/page';

// The "/" route. M4 adaptation: this file tested the M1 placeholder (site name as H1 and the
// content counts); "/" now renders the shared shell with the migrated homepage, so it checks the
// route composition instead. The homepage content itself is covered by tests/component/home.test.tsx.
describe('"/" route', () => {
  it('renders the shell around the homepage: skip link first, one H1 (the hero), main#main with the page class', () => {
    const { container } = render(<Home />);
    expect(container.firstElementChild?.matches('a.sdmc-skip-link[href="#main"]')).toBe(true);
    expect(container.querySelectorAll('h1')).toHaveLength(1);
    expect(container.querySelector('h1')?.id).toBe('hero-title');
    const main = container.querySelector('main#main')!;
    expect(main.getAttribute('tabindex')).toBe('-1');
    expect(main.className).toBe('sdmc-home');
    expect(main.querySelector('section.breadcumb-area')).toBeNull();
    expect(container.querySelector('.consen_menu li.is-current a')?.getAttribute('aria-current')).toBe('page');
  });
});
