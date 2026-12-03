"""Read-only QA runner: evidence outputs only, no external or non-GET traffic."""
import contextlib, json, os, pathlib, runpy, sys, traceback
sys.dont_write_bytecode = True
from playwright.sync_api import Browser, BrowserContext
ROOT = pathlib.Path(__file__).resolve().parents[4]
OUT = pathlib.Path(__file__).resolve().parent
os.chdir(ROOT / 'sdmc')
original = Browser.new_context
blocked=[]
def guarded(self,*args,**kwargs):
    ctx=original(self,*args,**kwargs)
    def route(r):
        from urllib.parse import urlparse
        req=r.request
        if urlparse(req.url).hostname not in ('localhost','127.0.0.1') or req.method not in ('GET','HEAD'):
            blocked.append({'url':req.url,'method':req.method}); r.abort()
        else: r.continue_()
    ctx.route('**/*',route)
    return ctx
Browser.new_context=guarded
summary=[]
for name in ['responsive','site','interaction','focus','motion','photography','asset']:
    sys.argv=[f'tests/{name}_checks.py']
    if name=='responsive': sys.argv += ['--widths','320,375,390,430,768,1024,1280,1440,1920','--out',str(OUT/'responsive')]
    with (OUT/f'{name}.stdout.txt').open('w',encoding='utf-8') as stdout, (OUT/f'{name}.stderr.txt').open('w',encoding='utf-8') as stderr:
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            try: runpy.run_path(sys.argv[0],run_name='__main__'); code=0
            except SystemExit as ex: code=ex.code or 0
            except Exception: traceback.print_exc(); code=99
    summary.append({'suite':name,'exit':code})
    (OUT/'suite-results.json').write_text(json.dumps({'results':summary,'blockedRequests':blocked},indent=2),encoding='utf-8')
    print(name,code,flush=True)
