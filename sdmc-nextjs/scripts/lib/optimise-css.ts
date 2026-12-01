// Port of sdmc/tools/optimise-css.py (the static site's production CSS step), decision P-1 (a),
// M8. Same algorithm, same safelist, same output format:
//   1. purge the three large inherited stylesheets (Bootstrap 4.6, the refactored template base and
//      responsive CSS) down to the rules whose selector matches an element on ANY published page
//      (tested in a real browser, see purge-runner.ts). Before testing, pseudo-classes/elements,
//      attribute selectors and JS-added state classes (SAFELIST) are stripped, so interactive states
//      are kept whenever their base element exists. Unparseable selectors, @font-face and
//      referenced @keyframes are kept; licence comments are kept;
//   2. minify the other (SDMC's own) stylesheets safely;
//   3. concatenate everything, in the page's stylesheet order, into ONE assets/css/site.min.css.
// The functions below are pure (unit-tested); the browser part lives in purge-runner.ts.

export const TARGETS = ['assets/vendor/bootstrap/bootstrap.min.css', 'assets/css/consen-base.css', 'assets/css/consen-responsive.css'] as const;
export const SAFELIST = ['sticky', 'is-visible', 'animated', 'sdmc-reveal-pending', 'sdmc-menu-open', 'is-highlighted',
  'sdmc-field--invalid', 'active', 'show', 'current', 'current_menu_item', 'is-current', 'loaded'] as const;

const escapeRe = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const SAFE_RE = new RegExp(`\\.(?:${SAFELIST.map(escapeRe).join('|')})(?![\\w-])`, 'g');

/** Removes comments; returns the CSS and the kept licence comments (`/*! … *\/`). */
export function stripComments(css: string): { css: string; licences: string[] } {
  const licences: string[] = [];
  const out = css.replace(/\/\*[\s\S]*?\*\//g, (m) => { if (m.startsWith('/*!')) licences.push(m); return ''; });
  return { css: out, licences };
}

/** Top-level blocks as [prelude, raw body] (bodies may contain nested blocks). */
export function parseBlocks(css: string): Array<[string, string]> {
  const out: Array<[string, string]> = [];
  let i = 0;
  const n = css.length;
  while (i < n) {
    const j = css.indexOf('{', i);
    if (j < 0) break;
    const prelude = css.slice(i, j).trim();
    let depth = 1;
    let k = j + 1;
    let q: string | null = null;
    while (k < n && depth) {
      const c = css[k];
      if (q) { if (c === q && css[k - 1] !== '\\') q = null; }
      else if (c === '"' || c === "'") q = c;
      else if (c === '{') depth++;
      else if (c === '}') depth--;
      k++;
    }
    out.push([prelude, css.slice(j + 1, k - 1)]);
    i = k;
  }
  return out;
}

export function splitSelectors(prelude: string): string[] {
  const parts: string[] = [];
  let depth = 0;
  let cur = '';
  for (const c of prelude) {
    if (c === '(' || c === '[') depth++;
    else if (c === ')' || c === ']') depth--;
    if (c === ',' && depth === 0) { parts.push(cur.trim()); cur = ''; } else cur += c;
  }
  if (cur.trim()) parts.push(cur.trim());
  return parts;
}

/** The selector as tested in the browser ('' = always kept). */
export function normalise(sel: string): string {
  let s = sel.replace(/::?[\w-]+(\((?:[^()]|\([^()]*\))*\))?/g, '');
  s = s.replace(/\[[^\]]*\]/g, '');
  s = s.replace(SAFE_RE, '');
  s = s.replace(/\s*([>+~])\s*(?=[>+~]|$)/g, ' ');
  s = s.replace(/^\s*[>+~]\s*/, '').trim();
  s = s.replace(/\s+/g, ' ');
  return s && !/^[>+~\s*]*$/.test(s) ? s : '';
}

/** Every normalised selector of a stylesheet (inside @media/@supports too). */
export function collectSelectors(css: string, acc: Set<string> = new Set()): Set<string> {
  for (const [prelude, body] of parseBlocks(css)) {
    if (prelude.startsWith('@media') || prelude.startsWith('@supports')) collectSelectors(body, acc);
    else if (prelude.startsWith('@')) continue;
    else for (const sel of splitSelectors(prelude)) { const ns = normalise(sel); if (ns) acc.add(ns); }
  }
  return acc;
}

const ws = (s: string) => s.replace(/\s+/g, ' ');
function minifyBody(body: string): string {
  return ws(body).trim().replace(/\s*([{};:,])\s*/g, '$1').replace(/;+$/, '');
}

/** The stylesheet with only the kept rules, minified. */
export function rebuild(css: string, keep: ReadonlySet<string>, usedKeyframes: ReadonlySet<string>): string {
  const out: string[] = [];
  for (const [prelude, body] of parseBlocks(css)) {
    if (prelude.startsWith('@media') || prelude.startsWith('@supports')) {
      const inner = rebuild(body, keep, usedKeyframes);
      if (inner) out.push(`${ws(prelude)}{${inner}}`);
    } else if (/^@(-webkit-)?keyframes/.test(prelude)) {
      const name = prelude.split(/\s+/).at(-1) ?? '';
      if (usedKeyframes.has(name)) out.push(`${ws(prelude)}{${ws(body).trim()}}`);
    } else if (prelude.startsWith('@font-face')) {
      out.push(`@font-face{${minifyBody(body)}}`);
    } else if (prelude.startsWith('@')) {
      out.push(`${ws(prelude)}{${body.trim()}}`);
    } else {
      const sels = splitSelectors(prelude).filter((s) => !normalise(s) || keep.has(normalise(s)));
      if (sels.length) out.push(`${sels.map(ws).join(',')}{${minifyBody(body)}}`);
    }
  }
  return out.join('');
}

/** One purged target sheet, with the keyframes its kept rules (or SDMC's own CSS) reference. */
export function purgeSheet(raw: string, keep: ReadonlySet<string>, ownCss: string): string {
  const { css, licences } = stripComments(raw);
  const first = rebuild(css, keep, new Set());
  const refs = new Set([...(first + ownCss).matchAll(/animation(?:-name)?\s*:\s*([\w-]+)/g)].map((m) => m[1] ?? ''));
  return licences.join('\n') + (licences.length ? '\n' : '') + rebuild(css, keep, refs);
}

/** Minifier for SDMC's own stylesheets: never touches the space before ':' (`.x :focus`). */
export function safeMinify(css: string): string {
  const licences = css.match(/\/\*![\s\S]*?\*\//g) ?? [];
  const out = css
    .replace(/\/\*[\s\S]*?\*\//g, '')
    .replace(/\s+/g, ' ')
    .replace(/\s*([{};,])\s*/g, '$1')
    .replace(/:\s+/g, ':')
    .replaceAll(';}', '}');
  return licences.join('\n') + (licences.length ? '\n' : '') + out.trim();
}

/** The bundle: every stylesheet in page order, targets purged, the rest safely minified. */
export function bundle(order: readonly string[], read: (rel: string) => string, purged: ReadonlyMap<string, string>): string {
  return order.map((rel) => {
    const text = purged.get(rel) ?? read(rel);
    if (rel.startsWith('assets/vendor/') && /url\(/.test(text)) throw new Error(`cannot bundle ${rel}: it contains url() references relative to its own folder`);
    return `/* ---- ${rel} ---- */\n${purged.has(rel) ? text : safeMinify(text)}`;
  }).join('\n');
}
