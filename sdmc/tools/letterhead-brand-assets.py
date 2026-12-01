"""Render native SVG brand variants to PNG; original client/source files stay intact.
Run after a build; requires the local preview and installed Playwright/Edge.
"""
import json,pathlib
from xml.sax.saxutils import escape
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'src/assets/images/brand'
cfg=json.loads((ROOT/'src/config/brand.json').read_text())
site=json.loads((ROOT/'src/config/site.json').read_text())
icon=(ROOT/'dist/assets/images/brand/sdmc-icon.svg').read_text(encoding='utf-8')
blue=cfg['colors']['navy']; cyan=cfg['colors']['cyan']; red=cfg['colors']['red']
og=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="{blue}"/>
<rect x="0" y="0" width="1200" height="10" fill="{cyan}"/>
<rect x="80" y="80" width="80" height="80" fill="white"/>
<text x="120" y="132" text-anchor="middle" font-family="Fira Sans,Arial,sans-serif" font-weight="700" font-size="28" fill="{blue}">S&amp;D</text>
<text x="184" y="115" font-family="Fira Sans,Arial,sans-serif" font-weight="700" font-size="32" fill="white">SDMC</text>
<text x="184" y="154" font-family="Rubik,Arial,sans-serif" font-size="28" fill="white">{escape(site['name'])}</text>
<text x="80" y="300" font-family="Fira Sans,Arial,sans-serif" font-weight="700" font-size="66" fill="white">{escape(site['taglineLines'][0])}</text>
<text x="80" y="382" font-family="Fira Sans,Arial,sans-serif" font-weight="700" font-size="66" fill="{cyan}">{escape(site['taglineLines'][1])}</text>
<rect x="80" y="414" width="100" height="5" fill="{red}"/>
<text x="80" y="480" font-family="Rubik,Arial,sans-serif" font-size="28" fill="white">Tax · Accounting · Business Advisory</text>
<rect x="0" y="620" width="1200" height="10" fill="{red}"/>
</svg>'''
(OUT/'letterhead-og.svg').write_text(og,encoding='utf-8')
with sync_playwright() as p:
    try: browser=p.chromium.launch(channel='msedge')
    except Exception: browser=p.chromium.launch()
    page=browser.new_page(viewport={'width':1200,'height':700},device_scale_factor=1)
    page.goto('http://localhost:8080/',wait_until='networkidle')
    for size,name in [(32,'letterhead-favicon.png'),(180,'letterhead-apple-touch-icon.png'),(512,'letterhead-icon-512.png'),(1200,'letterhead-og.png')]:
        h=630 if size==1200 else size
        page.evaluate('''({svg,w,h})=>{document.body.innerHTML=''; const el=document.createElement('div');el.id='brand-export';el.style.cssText=`position:absolute;left:0;top:0;width:${w}px;height:${h}px`;el.innerHTML=svg;el.firstElementChild.setAttribute('width',w);el.firstElementChild.setAttribute('height',h);document.body.append(el)}''',dict(svg=og if size==1200 else icon,w=size,h=h))
        page.evaluate('document.fonts.ready')
        page.locator('#brand-export').screenshot(path=str(OUT/name),omit_background=True)
        print('Rendered',name)
    browser.close()
