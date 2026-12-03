"""Run cached Lighthouse 12.6.0 against three existing local routes. No npm install/build."""
import datetime,json,os,pathlib,subprocess,sys
OUT=pathlib.Path(__file__).resolve().parent/'lighthouse'; OUT.mkdir(exist_ok=True)
CLI=pathlib.Path.home()/'AppData/Local/npm-cache/_npx/325431a8ccff5984/node_modules/lighthouse/cli/index.js'
EDGE=pathlib.Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
env=dict(os.environ,CHROME_PATH=str(EDGE),PATH=str(pathlib.Path(os.environ.get('SystemRoot',r'C:\Windows'))/'System32')+os.pathsep+os.environ.get('PATH',''))
rows=[]
for route in ['index.html','services/tax-advisory.html','contact.html']:
    for preset in ['mobile','desktop']:
        name=route.replace('/','_').replace('.html','')+'-'+preset
        output=OUT/(name+'.json'); log=OUT/(name+'.log')
        cmd=['node',str(CLI),'http://localhost:8080/'+route,'--quiet','--chrome-flags=--headless=new --no-first-run --no-default-browser-check','--only-categories=performance,accessibility,best-practices,seo','--output=json','--output-path='+str(output),'--max-wait-for-load=45000']
        if preset=='desktop': cmd.append('--preset=desktop')
        row=dict(route=route,preset=preset,command=cmd,startedAtUTC=datetime.datetime.now(datetime.timezone.utc).isoformat())
        with log.open('w',encoding='utf-8') as stream:
            proc=subprocess.Popen(cmd,env=env,stdout=stream,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
            try: row['exitCode']=proc.wait(timeout=90)
            except subprocess.TimeoutExpired:
                row['timeout']=True
                subprocess.run([str(pathlib.Path(env.get('SystemRoot',r'C:\Windows'))/'System32/taskkill.exe'),'/T','/F','/PID',str(proc.pid)],stdout=stream,stderr=stream)
        if output.exists():
            try:
                data=json.loads(output.read_text(encoding='utf-8')); row['version']=data.get('lighthouseVersion'); row['runtimeError']=data.get('runtimeError'); row['userAgent']=data.get('userAgent'); row['environment']=data.get('configSettings')
                row['scores']={k:round(v['score']*100) if v.get('score') is not None else None for k,v in data.get('categories',{}).items()}
                metrics=['first-contentful-paint','largest-contentful-paint','cumulative-layout-shift','total-blocking-time','speed-index','total-byte-weight']
                row['metrics']={k:{'value':data['audits'][k].get('numericValue'),'display':data['audits'][k].get('displayValue')} for k in metrics if k in data.get('audits',{})}
                row['nonPassingAudits']=[{'id':k,'title':v.get('title'),'score':v.get('score'),'display':v.get('displayValue')} for k,v in data.get('audits',{}).items() if v.get('score') is not None and v['score']<1]
            except Exception as e: row['parseError']=str(e)
        else: row['missingReport']=True
        rows.append(row); print(json.dumps({k:row[k] for k in ['route','preset','exitCode','scores','metrics','timeout','runtimeError','missingReport'] if k in row}),flush=True)
(OUT/'summary.json').write_text(json.dumps(dict(method='Cached Lighthouse12.6.0; installed Edge; mobile default simulated throttling and desktop preset. Localhost staging build, not field data; no source changes or production deployment.',runs=rows),indent=2),encoding='utf-8')
