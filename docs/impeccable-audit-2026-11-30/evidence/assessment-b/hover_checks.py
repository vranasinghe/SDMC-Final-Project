import pathlib,json,sys
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
OUT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[3]/'sdmc/tests'))
from sdmc_testlib import CONTRAST_JS
data=[]
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge');ctx=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce')
 ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://localhost:8080/') and r.request.method in ('GET','HEAD') else r.abort())
 page=ctx.new_page()
 for rel,sels in {'index.html':['.sdmc-header-cta a','.sdmc-hero__actions .sdmc-btn','.sdmc-hero__actions .sdmc-btn--outline','.service-button a','.sdmc-cta a','footer a','.consen_menu .nav_scroll > li > a','.sdmc-back-to-top'],'services.html':['.sdmc-filter__btn','.sdmc-link-arrow'],'consultation.html':['[data-sdmc-submit]','.sdmc-acc-btn'],'404.html':['.sdmc-404__actions a']}.items():
  page.goto('http://localhost:8080/'+rel,wait_until='networkidle')
  for sel in sels:
   loc=page.locator(sel)
   for i in range(min(loc.count(),12)):
    e=loc.nth(i)
    if not e.is_visible():continue
    e.hover();page.wait_for_timeout(100)
    # Give this existing element a temporary identifier solely for the computed-style probe.
    e.evaluate("e=>e.setAttribute('data-audit-hover','true')")
    rows=page.evaluate(CONTRAST_JS,['[data-audit-hover=true]'])
    pseudo=e.evaluate("e=>{let a=e.closest('.dreamit-service-box');return a?{beforeBackground:getComputedStyle(a,'::before').backgroundColor,beforeOpacity:getComputedStyle(a,'::before').opacity,beforeWidth:getComputedStyle(a,'::before').width,beforeHeight:getComputedStyle(a,'::before').height}:null}")
    data.append({'page':rel,'selector':sel,'index':i,'text':e.inner_text()[:80],'contrast':rows[0],'pseudoOverlay':pseudo})
    if sel=='.service-button a' and i==0:page.screenshot(path=str(OUT/'home-service-hover.png'))
    e.evaluate("e=>e.removeAttribute('data-audit-hover')")
 b.close()
(OUT/'hover-results.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
print(len(data),'hover states sampled')
