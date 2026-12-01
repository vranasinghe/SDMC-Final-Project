"""Shared helpers for SDMC Playwright tests."""

# Measures WCAG contrast of the first element matching each selector against its
# composited background colour (walks ancestors; flags background images).
CONTRAST_JS = r"""
(selectors) => {
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}; };
  const lum = ({r,g,b}) => { const f = v => { v/=255; return v<=0.03928? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b); };
  const blend = (top, bot) => ({ r: top.r*top.a + bot.r*(1-top.a), g: top.g*top.a + bot.g*(1-top.a), b: top.b*top.a + bot.b*(1-top.a), a: 1 });
  const bgOf = el => { const stack = []; let hasImage = false;
    for (let n = el; n; n = n.parentElement) { const cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') hasImage = true;
      const c = parse(cs.backgroundColor); if (c && c.a > 0) { stack.push(c); if (c.a >= 1) break; } }
    let bg = {r:255,g:255,b:255,a:1}; for (let i = stack.length-1; i>=0; i--) bg = blend(stack[i], bg); return {bg, hasImage}; };
  return selectors.map(sel => { const el = document.querySelector(sel); if (!el) return {sel, missing: true};
    const cs = getComputedStyle(el); let fg = parse(cs.color); const {bg, hasImage} = bgOf(el);
    const op = parseFloat(cs.opacity); if (fg.a < 1 || op < 1) fg = blend({...fg, a: fg.a*op}, bg);
    const L1 = lum(fg), L2 = lum(bg); const ratio = (Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const size = parseFloat(cs.fontSize), weight = parseInt(cs.fontWeight);
    const large = size >= 24 || (size >= 18.66 && weight >= 700);
    return {sel, ratio: Math.round(ratio*100)/100, need: large ? 3 : 4.5, hasImage, fg: cs.color}; });
}
"""
