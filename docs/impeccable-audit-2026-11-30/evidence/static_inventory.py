"""Read-only colour/font/image inventory. Writes diagnostics only under this directory."""
import collections,hashlib,json,pathlib,re,sys
import tinycss2
from PIL import Image
from fontTools.ttLib import TTFont
ROOT=pathlib.Path(__file__).resolve().parents[3]
OUT=pathlib.Path(__file__).resolve().parent
DIST=ROOT/'sdmc/dist'; SRC=ROOT/'sdmc/src'
def rel(p): return p.relative_to(ROOT).as_posix()
pages=list(DIST.rglob('*.html'))
active_css=set()
refs=collections.defaultdict(list)
for p in pages:
 text=p.read_text(encoding='utf-8')
 for value in re.findall(r'<link[^>]+rel="stylesheet"[^>]+href="([^"]+)"',text): active_css.add((p.parent/value).resolve())
 for value in re.findall(r'\b(?:src|href)="([^"]+)"',text):
  target=(p.parent/value.split('#')[0].split('?')[0]).resolve()
  if target.is_file(): refs[target].append(rel(p))
 for srcset in re.findall(r'\bsrcset="([^"]+)"',text):
  for value in srcset.split(','): refs[(p.parent/value.strip().split()[0]).resolve()].append(rel(p))
colours=[]; fonts=[]; cssmeta=[]
def rules(items,path,active,parent=''):
 for rule in items:
  if rule.type=='qualified-rule':
   selector=tinycss2.serialize(rule.prelude).strip()
   declarations=tinycss2.parse_declaration_list(rule.content,skip_comments=True,skip_whitespace=True)
  elif rule.type=='at-rule' and rule.content is not None:
   selector='@'+rule.at_keyword+' '+tinycss2.serialize(rule.prelude).strip()
   if rule.at_keyword.lower() in ['media','supports','layer','container']:
    rules(tinycss2.parse_rule_list(rule.content,skip_comments=True,skip_whitespace=True),path,active,selector); continue
   declarations=tinycss2.parse_declaration_list(rule.content,skip_comments=True,skip_whitespace=True)
  else: continue
  for d in declarations:
   if d.type!='declaration': continue
   value=tinycss2.serialize(d.value).strip()
   row=dict(file=rel(path),line=d.source_line,selector=selector,container=parent,property=d.name,value=value,important=d.important,linkedInCurrentBuild=active)
   if re.search(r'#[\da-f]{3,8}\b|rgba?\(|hsla?\(|\b(?:white|black|transparent|currentColor)\b|gradient\(',value,re.I): colours.append(row)
   if d.name in ['font-family','font','font-weight','font-size','line-height','font-display','src'] and (d.name!='src' or selector.startswith('@font-face')): fonts.append(row)
for p in sorted((SRC/'assets/css').glob('*.css')):
 active=(DIST/'assets/css'/p.name).resolve() in active_css
 text=p.read_text(encoding='utf-8'); rules(tinycss2.parse_stylesheet(text,skip_comments=True,skip_whitespace=True),p,active)
 cssmeta.append(dict(file=rel(p),bytes=p.stat().st_size,linkedInCurrentBuild=active))
for p in active_css:
 if not p.exists(): continue
 text=p.read_text(encoding='utf-8')
 for value in re.findall(r'url\(\s*[\"\']?([^\"\')]+)',text):
  if not value.startswith('data:'): refs[(p.parent/value.split('?')[0]).resolve()].append(rel(p))
images=[]; groups=collections.defaultdict(list)
manifest=json.loads((ROOT/'docs/image-audit/04-asset-manifest.json').read_text(encoding='utf-8'))
photo_index={d['path']:a for a in manifest['assets'] for d in a['derivatives']+([a['mobileCrop']] if a.get('mobileCrop') else [])}
for p in sorted((DIST/'assets/images').rglob('*')):
 if p.suffix.lower() not in ['.svg','.png','.jpg','.jpeg','.webp','.gif','.ico']: continue
 size=None
 try:
  with Image.open(p) as im: size=list(im.size)
 except Exception:
  m=re.search(r'viewBox=[\"\']([^\"\']+)',p.read_text(encoding='utf-8',errors='replace'))
  if m: size=m.group(1).split()[-2:]
 digest=hashlib.sha256(p.read_bytes()).hexdigest(); groups[digest].append(rel(p)); asset=photo_index.get(p.relative_to(DIST).as_posix())
 images.append(dict(path=rel(p),bytes=p.stat().st_size,dimensions=size,sha256=digest,referencedIn=sorted(set(refs[p.resolve()])),assetId=asset['assetId'] if asset else None,sourceType=asset['sourceType'] if asset else 'existing SVG or retained original; provenance requires original records',approvalStatus=asset['approvalStatus'] if asset else 'not asserted by audit'))
font_files=[]
for p in (SRC/'assets/fonts').glob('*.woff2'):
 f=TTFont(p); font_files.append(dict(path=rel(p),bytes=p.stat().st_size,family=f['name'].getDebugName(1),subfamily=f['name'].getDebugName(2),weight=f['OS/2'].usWeightClass if 'OS/2' in f else None,variableAxes=[dict(tag=a.axisTag,min=a.minValue,max=a.maxValue) for a in f['fvar'].axes] if 'fvar' in f else [])); f.close()
result=dict(method='Static declarations and references, not proof of rendered usage. Inactive letterhead.css is explicitly separated. Bootstrap vendor CSS excluded from source colour list; current bundled vendor still inventoried separately.',css=cssmeta,colourDeclarations=colours,fontDeclarations=fonts,fontFiles=font_files,images=images,imageDuplicates=[v for v in groups.values() if len(v)>1],imageTotals=dict(files=len(images),bytes=sum(i['bytes'] for i in images),directlyReferenced=sum(bool(i['referencedIn']) for i in images)),palette=json.loads((SRC/'config/brand.json').read_text())['colors'])
(OUT/'static-inventory.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(dict(sourceStylesheets=len(cssmeta),linkedSourceStylesheets=sum(c['linkedInCurrentBuild'] for c in cssmeta),colourDeclarations=len(colours),fontDeclarations=len(fonts),fontFiles=len(font_files),images=result['imageTotals'],duplicateGroups=len(result['imageDuplicates'])),indent=2))
