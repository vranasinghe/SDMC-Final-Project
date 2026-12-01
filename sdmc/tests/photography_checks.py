"""Validate actual WebP files, responsive sources, provenance and fixed service mapping."""
import hashlib, json, pathlib, re, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[2]
m = json.loads((ROOT/'docs/image-audit/04-asset-manifest.json').read_text(encoding='utf-8'))
assets = {a['assetId']: a for a in m['assets']}
dist = ROOT/'sdmc/dist'
fails=[]
count=0
originals=json.loads((ROOT/'docs/image-audit/existing-image-inventory.json').read_text(encoding='utf-8'))['images']
for original in originals:
    p=ROOT/original['path']
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=original['sha256']:
        fails.append(original['path']+': original asset changed or removed')
for a in assets.values():
    if not a['generationSource']: continue
    assert a['sourceType']=='AI-generated illustrative photograph'
    if not a['approvalStatus'].startswith('pending'): fails.append(a['assetId']+': client approval must not be invented')
    for d in a['derivatives']+([a['mobileCrop']] if a.get('mobileCrop') else []):
        p=dist/d['path']; count+=1
        if not p.exists(): fails.append(str(p)+': missing'); continue
        with Image.open(p) as im:
            if im.format!='WEBP' or list(im.size)!=[d['width'],d['height']]: fails.append(str(p)+': wrong format/dimensions')
        if p.stat().st_size!=d['bytes']: fails.append(str(p)+': size mismatch')
for p in dist.rglob('*.html'):
    text=p.read_text(encoding='utf-8')
    for srcset in re.findall(r'\bsrcset="([^"]+)"',text):
        for ref in srcset.split(','):
            target=(p.parent/ref.strip().split()[0]).resolve()
            if not target.is_relative_to(dist.resolve()) or not target.is_file(): fails.append(f'{p.name}: broken responsive source {ref}')
    for tag in re.findall(r'<img\b[^>]+>',text):
        if '/sdmc/' not in tag: continue
        if not all(re.search(fr'\b{k}="',tag) for k in ['width','height','alt','srcset','sizes']): fails.append(f'{p.name}: incomplete image markup')
        hero='fetchpriority="high"' in tag
        if hero and 'loading="lazy"' in tag: fails.append('Primary hero must not be lazy')
        if not hero and 'loading="lazy"' not in tag: fails.append(f'{p.name}: below-fold photo not lazy')
    if text.count('fetchpriority="high"') > (1 if p.name=='index.html' else 0): fails.append(f'{p.name}: excessive high-priority images')
cfg=json.loads((ROOT/'sdmc/src/config/services.json').read_text())
for s in cfg['services']:
    html=(dist/f'services/{s["slug"]}.html').read_text(encoding='utf-8')
    if f'service-{s["slug"]}-' not in html: fails.append(s['slug']+': wrong photo mapping')
consultants=json.loads((ROOT/'sdmc/src/config/consultants.json').read_text())
if any(c['photo'] and '/sdmc/' in c['photo'] for c in consultants['consultants']): fails.append('Generated named profile is prohibited')
print(json.dumps(dict(assets=len(assets), generated=sum(bool(a['generationSource']) for a in assets.values()), originalsPreserved=len(originals), derivativesChecked=count, failures=fails),indent=2))
sys.exit(bool(fails))
