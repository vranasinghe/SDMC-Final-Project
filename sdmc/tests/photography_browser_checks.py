"""Load all lazy photos, audit real network requests, capture fully populated pages.

Run from sdmc after build with the local preview on port 8080.
Reports actual encoded/decoded response sizes, not Lighthouse estimates.
"""
import argparse,json,pathlib,sys
from PIL import Image
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[2]
ap=argparse.ArgumentParser(); ap.add_argument('--base',default='http://localhost:8080'); ap.add_argument('--pages',nargs='*'); ap.add_argument('--out',default='docs/image-audit/browser-validation'); args=ap.parse_args()
OUT=ROOT/args.out; OUT.mkdir(parents=True,exist_ok=True)
pages=args.pages or [p.relative_to(ROOT/'sdmc/dist').as_posix() for p in sorted((ROOT/'sdmc/dist').rglob('*.html'))]
results={}; fails=[]
with sync_playwright() as p:
    try: browser=p.chromium.launch(channel='msedge')
    except Exception: browser=p.chromium.launch()
    for width in [375,1440]:
        for rel in pages:
            ctx=browser.new_context(viewport={'width':width,'height':900},device_scale_factor=1,reduced_motion='reduce')
            page=ctx.new_page(); requests=[]; errors=[]
            page.on('response',lambda r:requests.append({'url':r.url,'status':r.status}))
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(args.base.rstrip('/')+'/'+rel,wait_until='networkidle')
            first=page.evaluate('''() => { const es=[...performance.getEntriesByType('navigation'),...performance.getEntriesByType('resource')]; return {transferBytes:es.reduce((s,e)=>s+e.transferSize,0),encodedBodyBytes:es.reduce((s,e)=>s+e.encodedBodySize,0),decodedBodyBytes:es.reduce((s,e)=>s+e.decodedBodySize,0),imageTransferBytes:es.filter(e=>e.initiatorType==='img'||/\\.(webp|png|jpg)(\\?|$)/.test(e.name)).reduce((s,e)=>s+e.transferSize,0)} }''')
            # Scroll through the actual page so below-fold lazy images enter the load range.
            page.evaluate('''async () => { for(let y=0;y<document.documentElement.scrollHeight;y+=700){window.scrollTo(0,y); await new Promise(r=>setTimeout(r,40));} }''')
            page.wait_for_load_state('networkidle')
            page.evaluate('''async () => { const visible=[...document.images].filter(i=>i.getClientRects().length); for(const i of visible)i.loading='eager'; await Promise.all(visible.map(i=>Promise.race([i.decode().catch(()=>{}),new Promise(r=>setTimeout(r,5000))]))); await document.fonts.ready; window.scrollTo(0,0); }''')
            probes=page.evaluate('''() => ({ broken:[...document.images].filter(i=>i.getClientRects().length&&(!i.complete||!i.naturalWidth)).map(i=>i.currentSrc), missingAlt:[...document.images].filter(i=>!i.hasAttribute('alt')).map(i=>i.currentSrc), photos:[...document.querySelectorAll('.sdmc-photo img,.sdmc-hero-photo img')].map(i=>({src:i.currentSrc,fit:getComputedStyle(i).objectFit,alt:i.alt,position:getComputedStyle(i).objectPosition})), overflow:document.documentElement.scrollWidth>innerWidth, highPriority:document.querySelectorAll('img[fetchpriority="high"]').length })''')
            third=sorted({urlparse(r['url']).hostname for r in requests if urlparse(r['url']).hostname not in ['localhost','127.0.0.1']})
            key=f'{rel}@{width}'
            bad=[r for r in requests if r['status']>=400]
            if probes['broken'] or probes['missingAlt'] or probes['overflow'] or errors or bad or third: fails.append(key)
            if any(p['fit']!='cover' for p in probes['photos']): fails.append(key+': photo stretching risk')
            screenshot=OUT/f"{rel.replace('/','_').replace('.html','')}_{width}.jpg"
            page.screenshot(path=str(screenshot),type='jpeg',quality=78,full_page=True)
            # Chromium's full-page surface can include off-screen template decorations.
            # Keep the saved evidence at the requested viewport width.
            with Image.open(screenshot) as capture:
                if capture.width>width: capture.crop((0,0,width,capture.height)).save(screenshot,quality=85)
            results[key]=dict(firstViewport=first, probes=probes, javascriptErrors=errors, failedRequests=bad,thirdPartyHosts=third)
            ctx.close()
        print(f'{width}: {len(pages)} pages',flush=True)
    browser.close()
(OUT/'report.json').write_text(json.dumps(dict(method='Fresh browser context per page; DPR 1; resource timing wire transfer includes response headers; first viewport recorded before scrolling; screenshots after every lazy image decoded. Local unthrottled, not field data.',results=results,failures=fails),indent=2),encoding='utf-8')
print(f'{len(results)} page/viewport checks; {len(fails)} failures')
sys.exit(bool(fails))
