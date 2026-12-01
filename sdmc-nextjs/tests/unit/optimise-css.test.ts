import { describe, expect, it } from 'vitest';
import { bundle, collectSelectors, normalise, parseBlocks, purgeSheet, rebuild, safeMinify, splitSelectors, stripComments } from '../../scripts/lib/optimise-css.ts';

// Port of sdmc/tools/optimise-css.py (M8, decision P-1 (a)). The full output was also compared
// with the original tool's site.min.css on the production build: byte-identical once line endings
// are normalised (docs/nextjs/M8_REPORT.md §6.5). These tests pin the individual rules.

describe('normalise (selector as tested in the browser)', () => {
  it('strips pseudo-classes/elements (incl. :not(...)), attribute selectors and JS state classes', () => {
    expect(normalise('a.btn:hover')).toBe('a.btn');
    expect(normalise('.nav li:not(.x)::before')).toBe('.nav li');
    expect(normalise('button[aria-expanded=true] .icon')).toBe('button .icon');
    expect(normalise('.header.sticky .logo')).toBe('.header .logo');
    expect(normalise('.wow.animated')).toBe('.wow');
  });
  it('a safelisted class only matches as a whole class name', () => {
    expect(normalise('.showcase')).toBe('.showcase');
    expect(normalise('.show')).toBe('');
  });
  it('drops dangling combinators; pure pseudo/universal selectors are always kept ("")', () => {
    expect(normalise('ul > li:hover >')).toBe('ul > li');
    expect(normalise('::selection')).toBe('');
    expect(normalise('*')).toBe('');
  });
});

describe('parsing', () => {
  it('splitSelectors respects parentheses and brackets', () => {
    expect(splitSelectors('a, b:not(.x, .y), [data-a="1,2"]')).toEqual(['a', 'b:not(.x, .y)', '[data-a="1,2"]']);
  });
  it('parseBlocks keeps nested bodies and ignores braces inside strings', () => {
    expect(parseBlocks('a{x:1}@media (min-width:1px){b{y:2}}c{content:"}"}')).toEqual([['a', 'x:1'], ['@media (min-width:1px)', 'b{y:2}'], ['c', 'content:"}"']]);
  });
  it('stripComments keeps licence comments only', () => {
    expect(stripComments('/*! keep */a{}/* drop */')).toEqual({ css: 'a{}', licences: ['/*! keep */'] });
  });
  it('collectSelectors walks @media/@supports, skips other at-rules', () => {
    expect([...collectSelectors('a{}@media x{.b:hover{}}@font-face{src:x}@keyframes k{from{}}')].sort()).toEqual(['.b', 'a']);
  });
});

describe('rebuild / purge', () => {
  const css = '.used{color:red;}\n.unused{color:blue}@media (max-width:10px){.used .x:hover{a:b}.gone{c:d}}@keyframes spin{from{x:1}}@keyframes off{to{y:1}}@font-face{font-family: F ;}';
  it('keeps only rules whose normalised selector is used; empty @media disappear; @font-face kept', () => {
    const out = rebuild(css, new Set(['.used', '.used .x']), new Set(['spin']));
    expect(out).toBe('.used{color:red}@media (max-width:10px){.used .x:hover{a:b}}@keyframes spin{from{x:1}}@font-face{font-family:F}');
  });
  it('keyframes are kept when kept rules or SDMC\'s own CSS reference them', () => {
    expect(purgeSheet('.a{animation:spin 1s}@keyframes spin{from{x:1}}@keyframes fade{to{y:0}}', new Set(['.a']), '.own{animation-name:fade}'))
      .toBe('.a{animation:spin 1s}@keyframes spin{from{x:1}}@keyframes fade{to{y:0}}');
  });
});

describe('safeMinify and bundle', () => {
  it('keeps the descendant space before a colon (".x :focus")', () => {
    expect(safeMinify('.x :focus {  color : red ; }')).toBe('.x :focus{color :red}');
  });
  it('bundles in order with a header per file; purged targets as they are, others minified', () => {
    const files: Record<string, string> = { 'assets/css/a.css': 'a { x: 1; }', 'assets/vendor/v.css': 'raw' };
    expect(bundle(['assets/css/a.css', 'assets/vendor/v.css'], (r) => files[r] ?? '', new Map([['assets/vendor/v.css', 'v{y:2}']])))
      .toBe('/* ---- assets/css/a.css ---- */\na{x:1}\n/* ---- assets/vendor/v.css ---- */\nv{y:2}');
  });
  it('refuses a vendor file with url() (it would break when moved into assets/css)', () => {
    expect(() => bundle(['assets/vendor/v.css'], () => 'a{background:url(x.png)}', new Map())).toThrow(/url\(\)/);
  });
});
