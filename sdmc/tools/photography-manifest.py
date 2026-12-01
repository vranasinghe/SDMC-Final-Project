"""Build the photography brief and exact repository integration map before generation."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / 'docs/image-audit'
if (OUT / '04-asset-manifest.json').exists():
    raise SystemExit('Manifest already exists; edit individual entries to preserve generation and approval records.')
style = ('Photorealistic commercial editorial corporate photography in a believable modest modern Colombo workplace. '
    'Sri Lankan South Asian adult professionals, natural facial features and skin texture, realistic proportions and anatomically correct hands. '
    'Tropical business attire, ivory and navy clothing, natural daylight, restrained saturation, consistent neutral colour grading, 35mm lens. '
    'No handshakes, luxury staging, logos, signage, readable text, private data, statistics, certificates, holograms, embedded headings or buttons. '
    'Fictional illustrative people and premises, never actual SDMC staff or clients. One distinct photograph, not a collage. ')
specs = [
('hero', 'hero-business-consultation', 'index.html', 'primary hero', 'Woman advisor and male entrepreneur reviewing records at a table. People and action within RIGHTMOST 40 percent, LEFT 60 percent quiet dark office wall for HTML copy.', 'Sri Lankan professionals reviewing financial records at a meeting table.', 'assets/images/slider/hero-bg2.jpg'),
('hero', 'hero-tax-advisory', 'index.html', 'future hero alternative', 'Tax consultant reviewing records with a local entrepreneur, subjects right and quiet space left.', 'Tax consultant and entrepreneur reviewing financial documents.', None),
('hero', 'hero-business-strategy', 'index.html', 'future hero alternative', 'Three executives discussing operations, subjects right and quiet space left.', 'Business executives discussing an operational plan.', None),
('home', 'about-consulting', 'index.html; about.html', 'about introduction', 'Experienced female consultant and male colleague aged 45 reviewing a binder and business records, seated in profile at a worktable, centred composition.', 'Two professionals reviewing business records together.', 'assets/images/about/about-2.png'),
('home', 'why-choose-sdmc', 'index.html', 'professional commitments', 'A Sri Lankan male financial professional age 50 with salt and pepper hair carefully reconciling statements beside a calculator, seated, slight three quarter view. Centre subject.', 'Financial professional checking statements against supporting records.', 'assets/images/resource/why-choose.png'),
('home', 'consultation-process', 'index.html; consultation.html', 'consultation process', 'A Sri Lankan woman consultant age 35 explaining a paper financial plan to a local woman business owner age 45 at a small meeting table, hands resting naturally. Centre both subjects.', 'Consultant explaining a financial plan to a business owner.', None),
('home', 'industries-businesses', 'index.html; industries.html', 'industries introduction', 'A male management consultant advising a woman owner at a modest Colombo SME wholesale office with blurred shelves and orderly boxes, checking an inventory sheet. Centre subjects.', 'Consultant and small business owner reviewing inventory records.', None),
('home', 'knowledge-centre-preview', 'index.html', 'future article preview', 'Female financial researcher reviewing reference books and laptop in a quiet office.', 'Financial researcher reviewing business references.', None),
('home', 'faq-consultant', 'index.html', 'FAQ illustration', 'Approachable Sri Lankan woman advisor in her 40s listening thoughtfully across a desk to an adult client visible in soft focus, candid conversational eye contact, medium shot centred.', 'Advisor listening to a question during a business discussion.', None),
('home', 'consultation-cta-background', 'shared CTA', 'consultation background', 'Empty modest modern meeting room in Colombo, oak table, six simple chairs, windows, tropical trees outside, minimal neutral decor. No people, signs or logos. Wide view.', '', None),
]
cats = [('tax','tax-compliance','Female advisor organising tax records with a male small business owner. Ledger and plain receipts, centre composition.'), ('accounting','accounting-auditing','Two Sri Lankan accountants, woman age 30 and man age 50, cross checking ledger documents with a calculator.'), ('corporate','corporate-payroll','Sri Lankan woman corporate administrator organising plain employee folders beside laptop in a bright practical office.'), ('consulting','business-financial','A Sri Lankan male advisor and two business owners reviewing a business plan around a small table, centre composition.'), ('erp','erp-project','Sri Lankan female systems consultant and male operations manager reviewing a laptop workflow diagram, screen angled away without legible UI.'), ('training','training-development','Sri Lankan facilitator leading a small practical employee workshop with three adult participants seated around a table, no readable whiteboard.')]
for ident, filename, activity in cats:
    specs.append(('categories', 'category-'+filename, 'index.html; services.html#'+ident, 'service category '+ident, activity, activity.split('.')[0]+'.', 'assets/images/services/'+ident+'.svg'))
services = {
'tax-advisory': 'Male tax advisor age 45 assisting a woman entrepreneur with orderly expense receipts at a small desk, morning window light.',
'auditing': 'Female auditor age 40 carefully cross checking paper evidence against a ledger with a calculator, a colleague observing, side view.',
'bookkeeping-accounting': 'Woman bookkeeper age 30 recording transactions in a ledger beside a realistic laptop and neatly sorted plain invoices, overhead three quarter view.',
'company-secretarial': 'Male company secretary age 50 and female director reviewing a plain company records binder and meeting notes, no seals or official documents.',
'payroll-epf-etf': 'Female payroll administrator age 35 verifying an anonymised payroll worksheet alongside a laptop and plain employee folders, no readable data.',
'business-consulting': 'Sri Lankan woman management consultant age 45 facilitating a business planning conversation with two male SME founders, grounded working expressions.',
'financial-restructuring': 'Two senior Sri Lankan financial advisors, a woman and man, reviewing operating expenses and laying out plain cost planning papers at a table, serious constructive mood.',
'investment-analysis': 'Sri Lankan female financial analyst studying printed comparative project budgets beside a calculator and laptop, no stock tickers, trading claims or returns.',
'erp-consulting': 'Sri Lankan male ERP consultant and female finance manager mapping an office workflow with simple sticky notes beside a laptop, no legible words or futuristic displays.',
'project-management': 'Sri Lankan woman project manager coordinating tasks with two colleagues around a project planning table with a simple paper schedule, no readable text.',
'employee-training': 'Sri Lankan male facilitator age 45 explaining spreadsheet skills on a laptop to three adult employees, practical small group training in a modest office.'}
cfg = json.loads((ROOT/'sdmc/src/config/services.json').read_text())
for slug, activity in services.items():
    sv = next(s for s in cfg['services'] if s['slug']==slug)
    specs.append(('services', 'service-'+slug, 'services/'+slug+'.html', 'service overview', activity, activity.split('.')[0]+'.', 'assets/images/services/'+sv['categoryId']+'.svg'))
for name, activity in [('about','A wide side view of two Sri Lankan advisors consulting over business folders near windows, faces on far right, left quiet office space.'), ('services','Wide office worktable with orderly ledger folders and a laptop, two Sri Lankan financial professionals working far right, left quiet space.'), ('contact','A welcoming empty neutral meeting area with two visitor chairs, unbranded, tropical daylight, no reception signage. Not actual company premises.'), ('knowledge-centre','A wide desk with reference books, notebook and laptop, a Sri Lankan researcher working on far right, left quiet space, no readable titles.')]:
    specs.append(('banners','banner-'+name, name+'.html', 'page heading banner', activity, '', 'assets/images/resource/braitcam.png'))
for topic, activity in [('tax','Tax specialist sorting receipts and consulting a reference volume.'),('accounting','Bookkeeper matching invoices to a ledger.'),('corporate','Company administrator reviewing meeting records.'),('payroll','Payroll specialist checking anonymous employee worksheets.'),('business','Consultant researching a practical business planning question.'),('erp','Systems analyst reviewing business workflow with a laptop.')]:
    specs.append(('knowledge','knowledge-'+topic,'knowledge-centre.html', 'future article thumbnail', activity, activity, None))
assets=[]
for folder, ident, pages, comp, activity, alt, original in specs:
    future = 'future' in comp
    aspect = 'Wide 16:9 landscape master, approximately 1920x1080.' if folder in ['hero','banners'] or ident.endswith('background') else 'Landscape 4:3 composition, approximately 1600x1200, subject safe margins for responsive crops.'
    assets.append(dict(assetId=ident, intendedPage=pages, intendedComponent=comp, originalPath=original, replacementPath=f'assets/images/sdmc/{folder}/{ident}.webp', generationPrompt=style+activity+' '+aspect, sourceType='AI-generated illustrative photograph' if not future else 'planned AI-generated illustrative photograph', licenseStatus='Generated with built-in ImageGen; no stock licence used; client editorial approval pending', approvalStatus='pending client review', dimensions=None, fileSize=None, alt=alt, focalPosition='75% 50%' if folder=='hero' else '50% 50%', implementationStatus='pending generation' if not future else 'prompt-ready; no live placement; retained existing layout', derivatives=[], generationSource=None))
(OUT/'04-asset-manifest.json').write_text(json.dumps(dict(version=1, assetRoot='sdmc/src', provenanceNote='Illustrative activities only, not verified SDMC people or premises. Original brand/profile assets preserved. No named Person image changes.', assets=assets),indent=2), encoding='utf-8')
lines=['# Individual image generation prompts','', 'Each entry maps to the real repository. Generate only assets with live placements; two alternate heroes and seven Knowledge Centre concepts remain pending until corresponding content exists. No unused images are generated.','']
for a in assets: lines += ['## '+a['assetId'], 'Placement: '+a['intendedPage']+' — '+a['intendedComponent'], 'Status: '+a['implementationStatus'], a['generationPrompt'], 'Alternative text: '+(a['alt'] or '(empty: decorative)'), '']
(OUT/'03-image-generation-prompts.md').write_text('\n'.join(lines),encoding='utf-8')
print(f'{len(assets)} briefs, {sum(a["implementationStatus"]=="pending generation" for a in assets)} live placements')
