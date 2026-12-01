"""Capture an immutable pre-change image inventory, including template originals."""
import hashlib, json, pathlib, re
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/image-audit'
OUT.mkdir(parents=True, exist_ok=True)
if (OUT / 'existing-image-inventory.json').exists():
    raise SystemExit('Baseline inventory already exists; preserved without overwriting.')
sources = [p for folder in ['sdmc/src', 'sdmc/build', 'consenbuyerfile/consen'] for p in (ROOT / folder).rglob('*') if p.suffix.lower() in ['.html', '.css', '.js', '.mjs', '.json']]
texts = [(p.relative_to(ROOT).as_posix(), p.read_text(encoding='utf-8', errors='replace')) for p in sources]
inventory = []
for folder in ['sdmc/src', 'consenbuyerfile']:
    for p in sorted((ROOT / folder).rglob('*')):
        if p.suffix.lower() not in ['.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif', '.ico', '.avif']: continue
        rel = p.relative_to(ROOT).as_posix()
        if p.suffix.lower() == '.svg':
            text = p.read_text(encoding='utf-8', errors='replace')
            match = re.search(r'viewBox=[\"\']([^\"\']+)', text)
            dims = match.group(1).split()[-2:] if match else None
        else:
            try:
                with Image.open(p) as im: dims = list(im.size)
            except Exception: dims = None
        usages = [name for name, text in texts if p.name in text]
        protected = '/brand/' in rel or '/consultants/' in rel
        photo = p.name in ['hero-bg2.jpg', 'about-2.png', 'why-choose.png', 'faq-bg.jpg', 'braitcam.png']
        inventory.append(dict(path=rel, dimensions=dims, bytes=p.stat().st_size, sha256=hashlib.sha256(p.read_bytes()).hexdigest(), referencedIn=usages, usage='brand/profile: preserve; provenance unverified' if protected else 'template photo/background' if photo else 'existing graphic/image', recommendation='Preserve original; genuine client files pending where config says placeholder' if protected else 'Replace active template photography with locally generated illustrative photography' if photo else 'Retain suitable SVGs/decorations; do not introduce unused assets', priority='high' if photo and rel.startswith('sdmc') else 'preserve' if protected else 'low'))
groups = {}
for item in inventory: groups.setdefault(item['sha256'], []).append(item['path'])
duplicates = [paths for paths in groups.values() if len(paths) > 1]
(OUT / 'existing-image-inventory.json').write_text(json.dumps(dict(images=inventory, duplicates=duplicates, referenceMethod='Filename matches; CSS shared selectors and config usages require semantic review. Includes unused template originals.'), indent=2), encoding='utf-8')
lines = ['# Existing image audit — before implementation', '', 'Architecture: dependency-free Node.js static generator, escaped HTML partials, JSON content, Bootstrap CSS and vanilla JavaScript. No framework migration or dependency installation required.', '', 'Source: sdmc/src; generated output: sdmc/dist; original licensed template: consenbuyerfile. docs contains prior screenshots and test reports (evidence, not website assets). All source HTML/CSS/JS/JSON image references were scanned; complete machine-readable inventory and duplicate hashes are in existing-image-inventory.json.', '', '21 published pages: homepage, services, 11 service details, about, contact, consultation, industries, Knowledge Centre, privacy, terms, 404. Six category identifiers: tax, accounting, corporate, consulting, erp, training. Service identifiers and URLs remain fixed. Knowledge Centre contains zero approved articles; preserve its honest empty state.', '', 'Active photos: homepage hero-bg2.jpg, about-2.png (also About), why-choose.png (also About); shared breadcrumb braitcam.png and section background imagery. Service details currently repeat their category SVG rather than showing unique activities. Industry SVGs and Bootstrap icons are suitable and retained. No verified founder/client/team photographs exist; consultant initials SVG and temporary wordmarks must remain until real client assets arrive.', '', 'Brand: navy #12316B, deep navy #0B1F47, blue #1769C2, red #B82D32, muted gold #C6A15B. Preserve fonts Fira Sans / Rubik and all content. Generated images are illustrative activities, never verified SDMC people or premises.', '', 'Baseline risks: PNG template photos and decoration inflate image bytes; full-width background hero has no mobile art direction; repeated service media; portraits and logo are explicitly placeholders. Existing build validates broken CSS assets/internal links. Inventory lists every original with dimensions, bytes, references and recommendation.', '', f'Inventoried {len(inventory)} source/template images; {len(duplicates)} duplicate hash groups. Original files are preserved.', '']
for item in inventory:
    lines += [f"## {item['path']}", f"Dimensions: {item['dimensions']}; size: {item['bytes']} bytes; priority: {item['priority']}.", f"Usage/components: {', '.join(item['referencedIn']) or 'No filename reference found; unused or indirect template resource.'}", f"Recommendation: {item['recommendation']}", '']
(OUT / '01-existing-image-audit.md').write_text('\n'.join(lines), encoding='utf-8')
print(f'Audit saved: {len(inventory)} images, {len(duplicates)} duplicate groups')
