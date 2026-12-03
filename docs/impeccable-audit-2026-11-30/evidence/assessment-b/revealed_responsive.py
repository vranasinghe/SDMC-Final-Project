"""Recheck all content after natural scroll reveal, at every requested width."""
import ast,json,pathlib,sys
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
OUT=pathlib.Path(__file__).resolve().parent;ROOT=OUT.parents[3];DIST=ROOT/'sdmc/dist'
tree=ast.parse((ROOT/'sdmc/tests/responsive_checks.py').read_text(encoding='utf-8'))
probe=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='PROBE' for t in n.targets))
rows={};failures=[]
with sync_playwright() as p:
 b=p.chromium.launch(channel='msedge');ctx=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce')
 ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://localhost:8080/') and r.request.method in ('GET','HEAD') else r.abort())
 page=ctx.new_page()
 for f in sorted(DIST.rglob('*.html')):
  rel=f.relative_to(DIST).as_posix();page.goto('http://localhost:8080/'+rel,wait_until='networkidle')
  # Reduced motion makes every scroll-reveal block visible without modifying source or DOM.
  for width in [320,375,390,430,768,1024,1280,1440,1920]:
   page.set_viewport_size({'width':width,'height':900});page.wait_for_timeout(40);r=page.evaluate(probe);rows[f'{rel}@{width}']=r
   for kind in ['overflow','clipped','overlap','targetsFail','textFail','images']:
    for value in r[kind]:failures.append({'page':rel,'width':width,'kind':kind,'detail':value})
 b.close()
(OUT/'revealed-responsive.json').write_text(json.dumps({'mode':'reduced motion: reveal blocks visible','cases':len(rows),'results':rows,'failures':failures},indent=2),encoding='utf-8')
print(len(rows),'revealed-content responsive cases;',len(failures),'failures')
