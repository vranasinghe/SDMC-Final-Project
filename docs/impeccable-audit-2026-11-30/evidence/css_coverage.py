"""Diagnostic CSS coverage; no build/source mutations. Not a safe-delete list."""
import json,pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[3]; OUT=pathlib.Path(__file__).resolve().parent
pages=[p.relative_to(ROOT/'sdmc/dist').as_posix() for p in sorted((ROOT/'sdmc/dist').rglob('*.html'))]
sheets={}; states=[]
with sync_playwright() as p:
    try: browser=p.chromium.launch(channel='msedge')
    except Exception: browser=p.chromium.launch()
    for width in [375,1440]:
        ctx=browser.new_context(viewport={'width':width,'height':900},reduced_motion='reduce')
        page=ctx.new_page(); cdp=ctx.new_cdp_session(page); cdp.send('DOM.enable'); cdp.send('CSS.enable')
        registry={}; cdp.on('CSS.styleSheetAdded',lambda e:registry.update({e['header']['styleSheetId']:e['header']}))
        cdp.send('CSS.startRuleUsageTracking')
        for route in pages:
            page.goto('http://localhost:8080/'+route,wait_until='networkidle')
            for header in list(registry.values()):
                url=header.get('sourceURL','')
                if '/assets/' not in url or not url.endswith('.css') or url in sheets: continue
                try: text=cdp.send('CSS.getStyleSheetText',{'styleSheetId':header['styleSheetId']})['text']
                except Exception: continue
                sheets[url]={'chars':len(text),'bytes':len(text.encode()),'used':set(),'seen':set()}
            page.evaluate('window.scrollTo(0,document.documentElement.scrollHeight)')
            page.evaluate('window.scrollTo(0,0)')
            for selector in ['.sdmc-expertise-card','.sdmc-service-card','.sdmc-acc-btn','.sdmc-filter__btn']:
                target=page.locator(selector).first
                if target.count() and target.is_visible():
                    try:
                        target.hover(timeout=1000)
                        if selector in ['.sdmc-acc-btn','.sdmc-filter__btn']: target.click(timeout=1000)
                    except Exception: pass
            toggle=page.locator('.sdmc-menu-toggle')
            if toggle.count() and toggle.is_visible(): toggle.click(); page.keyboard.press('Escape')
            coverage=cdp.send('CSS.takeCoverageDelta')['coverage']
            for item in coverage:
                url=registry.get(item['styleSheetId'],{}).get('sourceURL','')
                if url not in sheets: continue
                pair=(item['startOffset'],item['endOffset']); sheets[url]['seen'].add(pair)
                if item['used']: sheets[url]['used'].add(pair)
            states.append({'route':route,'width':width})
        cdp.send('CSS.stopRuleUsageTracking'); ctx.close()
        print(f'CSS coverage: {width}px, {len(pages)} pages',flush=True)
    browser.close()
rows=[]
for url,data in sheets.items():
    # Merge byte/character ranges to avoid double-counting nested-rule overlap.
    intervals=sorted(data['used']); merged=[]
    for lo,hi in intervals:
        if merged and lo<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],hi)
        else: merged.append([lo,hi])
    used=sum(hi-lo for lo,hi in merged)
    rows.append(dict(url=url,totalBytes=data['bytes'],totalCharacters=data['chars'],usedRuleCharacters=used,observedUsedFraction=round(used/max(1,data['chars']),4),seenRules=len(data['seen']),usedRules=len(data['used'])))
(OUT/'css-coverage.json').write_text(json.dumps(dict(method='Chrome CDP rule usage across all21 rendered routes,375/1440px,reduced motion,hover,FAQ,filter,mobile menu. Coverage is character ranges in rule bodies, not definitive unused-byte measurement; unvisited states and other widths can require uncovered CSS.',states=states,stylesheets=rows),indent=2),encoding='utf-8')
print('Coverage recorded for',len(rows),'stylesheets')
