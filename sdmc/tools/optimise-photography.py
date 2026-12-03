"""Import one ImageGen output, retaining provenance and building useful WebP sizes.

python tools/optimise-photography.py <asset-id> <generated-source.png>
"""
import argparse, hashlib, json, pathlib
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'docs/image-audit/04-asset-manifest.json'
CONFIG = ROOT / 'sdmc/src/config/photography.json'
ap = argparse.ArgumentParser()
ap.add_argument('asset_id'); ap.add_argument('source')
args = ap.parse_args()
m = json.loads(MANIFEST.read_text(encoding='utf-8'))
a = next(a for a in m['assets'] if a['assetId'] == args.asset_id)
source = pathlib.Path(args.source)
im = ImageOps.exif_transpose(Image.open(source)).convert('RGB')
a['generationSource'] = dict(path=str(source), sha256=hashlib.sha256(source.read_bytes()).hexdigest(), dimensions=list(im.size))
folder = a['replacementPath'].split('/')[-2]
ratio = (16, 9) if folder == 'hero' else (3, 1) if folder == 'banners' or args.asset_id.endswith('background') else (4, 5) if folder == 'expertise' else (4, 3)
width = min(1920 if folder in ['hero', 'banners'] else 1600, im.width, int(im.height * ratio[0] / ratio[1]))
width -= width % ratio[0]
height = width * ratio[1] // ratio[0]
master = ImageOps.fit(im, (width, height), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
dest = ROOT / 'sdmc/src' / a['replacementPath']
dest.parent.mkdir(parents=True, exist_ok=True)

def save(image, path):
    image.save(path, 'WEBP', quality=83, method=6)
    return dict(path=path.relative_to(ROOT/'sdmc/src').as_posix(), width=image.width, height=image.height, bytes=path.stat().st_size)

main = save(master, dest)
widths = [480, 768] if folder in ['categories','expertise'] else [480, 768, 1200] if folder in ['services','home'] and not args.asset_id.endswith('background') else [768,1200,1600]
variants=[]
for w in widths:
    if w >= width: continue
    image = master.resize((w, round(w*height/width)), Image.Resampling.LANCZOS)
    variants.append(save(image, dest.with_name(dest.stem+f'-{w}.webp')))
variants.append(main)
a['derivatives'] = variants
if folder == 'hero':
    # Art direction: retain both faces on the right rather than squeezing the whole landscape.
    mobile = ImageOps.fit(im, (768,576), Image.Resampling.LANCZOS, centering=(1,0.60))
    a['mobileCrop'] = save(mobile, dest.with_name(dest.stem+'-mobile.webp'))
a['dimensions']=[width,height]; a['fileSize']=main['bytes']
a['implementationStatus']='generated; integrated locally for client review'
MANIFEST.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
config=json.loads(CONFIG.read_text(encoding='utf-8')) if CONFIG.exists() else dict(assets={})
fallback = next((v for v in variants if v['width']==768),main)
config['assets'][args.asset_id]=dict(id=args.asset_id, src=fallback['path'], width=width, height=height, alt=a['alt'], focal=a['focalPosition'], sources=variants, sizes='(min-width: 1200px) 560px, (min-width: 992px) 45vw, 100vw', mobile=a.get('mobileCrop'), decorative=not bool(a['alt']))
CONFIG.write_text(json.dumps(config,indent=2)+'\n',encoding='utf-8')
print(f'{args.asset_id}: {width}x{height}, {main["bytes"]} bytes, {len(variants)} widths')
