"""Independent read-only document, URL and reflow probes; evidence files only."""
import json,pathlib,re,sys
from urllib.parse import urljoin,urlparse,unquote
from playwright.sync_api import sync_playwright
sys.dont_write_bytecode=True
OUT=pathlib.Path(__file__).resolve().parent
ROOT=OUT.parents[3]
DIST=ROOT/'sdmc/dist'
pages=sorted(p.relative_to(DIST).as_posix() for p in DIST.rglob('*.html'))
result={'pages':{},'urls':{},'blocked':[],'reflow':[],'screenshots':[]}
PROBE=r'''() => {
const all=[...document.querySelectorAll('*')], ids=all.filter(e=>e.id).map(e=>e.id);
const hs=[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(e=>({level:+e.tagName[1],text:e.textContent.trim()}));
return {title:document.title,lang:document.documentElement.lang,h1:hs.filter(h=>h.level===1).length,headings:hs,headingGaps:hs.filter((h,i)=>i&&h.level>hs[i-1].level+1),duplicateIds:[...new Set(ids.filter((id,i)=>ids.indexOf(id)!==i))],missingAlt:[...document.images].filter(i=>!i.hasAttribute('alt')).map(i=>i.src),emptyAlt:[...document.images].filter(i=>i.alt==='').map(i=>i.src),main:document.querySelectorAll('main').length,unnamedControls:[...document.querySelectorAll('button,input:not([type=hidden]),select,textarea')].filter(e=>!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.labels?.length&&!e.textContent.trim()).map(e=>e.outerHTML.slice(0,250)),forms:[...document.forms].map(f=>({id:f.id,action:f.getAttribute('action'),method:f.method})),refs:all.flatMap(e=>['href','src','poster','srcset','style'].filter(a=>e.hasAttribute(a)).map(a=>({tag:e.tagName,attr:a,value:e.getAttribute(a)}))),robots:document.querySelector('meta[name=robots]')?.content,scripts:[...document.scripts].filter(e=>e.src).map(e=>e.src),bodyOverflow:document.documentElement.scrollWidth-innerWidth};}'''
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge')
 ctx=b.new_context(viewport={'width':1440,'height':900})
 def route(r):
  if urlparse(r.request.url).hostname not in ('localhost','127.0.0.1') or r.request.method not in ('GET','HEAD'):
   result['blocked'].append(r.request.url);r.abort()
  else:r.continue_()
 ctx.route('**/*',route)
 page=ctx.new_page();errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 pending=set(); fragments=[]
 for rel in pages:
  url='http://localhost:8080/'+rel
  response=page.goto(url,wait_until='networkidle');data=page.evaluate(PROBE);data['status']=response.status
  for ref in data.pop('refs'):
   value=ref['value']
   refs=[v.strip().split()[0] for v in value.split(',')] if ref['attr']=='srcset' else (re.findall(r'url\([\'"]?([^\)\'" ]+)',value) if ref['attr']=='style' else [value])
   for v in refs:
    u=urljoin(url,v)
    if urlparse(u).hostname=='localhost':
     if urlparse(u).fragment:fragments.append({'from':rel,'url':u})
     pending.add(u.split('#')[0])
  result['pages'][rel]=data
 for css in DIST.rglob('*.css'):
  base='http://localhost:8080/'+css.relative_to(DIST).as_posix()
  for v in re.findall(r'url\([\'"]?([^\)\'" ]+)',css.read_text(encoding='utf-8')):
   u=urljoin(base,v)
   if urlparse(u).hostname=='localhost':pending.add(u.split('#')[0])
 for u in sorted(pending):
  try:
   r=ctx.request.get(u);result['urls'][u]={'status':r.status,'type':r.headers.get('content-type')}
  except Exception as e:result['urls'][u]={'error':str(e)}
 result['brokenFragments']=[]
 for f in fragments:
  parsed=urlparse(f['url']);target=DIST/unquote(parsed.path.lstrip('/') or 'index.html')
  if target.is_file() and target.suffix=='.html' and not re.search(r'\bid=[\'"]'+re.escape(unquote(parsed.fragment))+r'[\'"]',target.read_text(encoding='utf-8')):result['brokenFragments'].append(f)
 for rel in ['index.html','services.html','consultation.html','services/tax-advisory.html']:
  for w in [1440,375]:
   page.set_viewport_size({'width':w,'height':900 if w==1440 else 812});page.goto('http://localhost:8080/'+rel,wait_until='networkidle')
   path=OUT/(rel.replace('/','-')+f'-{w}.png');page.screenshot(path=str(path));result['screenshots'].append(path.name)
  page.set_viewport_size({'width':1440,'height':900});page.goto('http://localhost:8080/'+rel,wait_until='networkidle')
  page.evaluate("document.documentElement.style.zoom='2'")
  result['reflow'].append({'page':rel,'method':'CSS zoom 2 at 1440 viewport; browser zoom approximation','overflow':page.evaluate('document.documentElement.scrollWidth-innerWidth'),'h1':page.locator('h1').bounding_box()})
  path=OUT/(rel.replace('/','-')+'-zoom200.png');page.screenshot(path=str(path));result['screenshots'].append(path.name)
 for rel in ['404.html','audit-definitely-missing.html','services/does-not-exist/page.html']:
  r=page.goto('http://localhost:8080/'+rel,wait_until='networkidle');result.setdefault('errorPages',{})[rel]={'status':r.status,'title':page.title(),'h1':page.locator('h1').all_text_contents(),'font':page.evaluate('getComputedStyle(document.body).fontFamily')}
 result['pageErrors']=errors
 b.close()
(OUT/'extra-results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print('Saved independent probes',len(pages),'pages',len(pending),'local URLs',flush=True)
