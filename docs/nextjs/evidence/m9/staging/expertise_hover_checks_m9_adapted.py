"""Check the three expertise image reveals without changing card size or navigation."""
import json,pathlib,sys
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[2]
OUT=ROOT/'docs/image-audit/expertise-hover'; OUT.mkdir(parents=True,exist_ok=True)
results=[]
with sync_playwright() as p:
    try: browser=p.chromium.launch(channel='msedge')
    except Exception: browser=p.chromium.launch()
    for width in [375,768,1024,1440]:
        ctx=browser.new_context(viewport={'width':width,'height':1000},reduced_motion='reduce')
        page=ctx.new_page(); page.goto('http://localhost:8080/',wait_until='networkidle')
        cards=page.locator('.sdmc-expertise-card')
        assert cards.count()==3
        page.mouse.move(0,0)
        for i,slug in enumerate(['tax-compliance','accounting-finance','business-corporate']):
            card=cards.nth(i); card.scroll_into_view_if_needed()
            img=card.locator('img'); img.evaluate("i=>{i.loading='eager'}"); img.evaluate('i=>i.decode()')
            page.mouse.move(0,0); page.evaluate('document.activeElement.blur()')
            base=card.bounding_box()
            assert card.locator('.sdmc-expertise-photo').evaluate('e=>getComputedStyle(e).opacity')=='0'
            card.hover()
            page.wait_for_timeout(50)  # Allow the reduced-motion style change to paint.
            assert card.locator('.sdmc-expertise-photo').evaluate('e=>getComputedStyle(e).opacity')=='1'
            assert card.locator('.feature-box-inner').evaluate('e=>getComputedStyle(e).opacity')=='1'
            assert card.locator('.feature-icon1').evaluate('e=>getComputedStyle(e).opacity')=='1'
            assert card.locator('.feature-icon1').evaluate("e=>getComputedStyle(e,'::after').opacity")=='1'
            assert card.locator('h3').evaluate('e=>getComputedStyle(e).color')=='rgb(255, 255, 255)'
            assert 'expertise-'+slug in img.get_attribute('src')
            assert img.evaluate('i=>i.complete&&i.naturalWidth>0')
            active=card.bounding_box()
            assert all(abs(base[k]-active[k])<1 for k in ['width','height'])
            card.screenshot(path=str(OUT/f'{slug}-{width}-hover.png'))
            page.mouse.move(0,0); page.keyboard.press('Tab'); card.focus()
            page.wait_for_timeout(50)
            assert card.locator('.sdmc-expertise-photo').evaluate('e=>getComputedStyle(e).opacity')=='1'
            assert card.evaluate('e=>e.matches(":focus-visible")')
            href=card.get_attribute('href')
            assert href==['/services#tax','/services#accounting','/services#consulting'][i]  # M9 adaptation: extensionless routes (D-5)
            results.append(dict(width=width,card=slug,photo=img.get_attribute('src'),href=href,hover=True,keyboard=True,stableDimensions=True))
        page.evaluate('document.activeElement.blur()'); page.mouse.move(0,0)
        assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
        ctx.close()
    # Also exercise normal-motion hover, independent of the reduced-motion captures.
    page=browser.new_page(viewport={'width':1440,'height':1000})
    page.goto('http://localhost:8080/',wait_until='networkidle')
    page.locator('.sdmc-expertise-card').first.hover(); page.wait_for_timeout(450)
    assert page.locator('.sdmc-expertise-photo').first.evaluate('e=>getComputedStyle(e).opacity')=='1'
    page.locator('.feature-area .row.feature-bg').screenshot(path=str(OUT/'desktop-three-cards.png'))
    browser.close()
(OUT/'report.json').write_text(json.dumps(dict(results=results,normalMotionHover=True,failures=[]),indent=2),encoding='utf-8')
print(f'{len(results)} hover/keyboard/size/mapping checks passed; normal motion passed')
