"""Generate SDMC placeholder assets that stand in for client photography (dev-time tool).

    python -I tools/make-placeholders.py

Writes (committed to src/assets/images/):
  consultants/<id>.svg        initials tile for each consultant in src/config/consultants.json (370x400)
  industries/<id>.svg         branded texture panel per segment in src/config/industries.json (371x330)
  brand/og-default.png        1200x630 social share image
These are deliberately abstract: no stock people, no invented offices. Replace with approved
photography by changing the config path; slot sizes match the template.
"""
import json, pathlib
from xml.sax.saxutils import escape as xml_escape
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = ROOT / "src" / "config"
OUT = ROOT / "src" / "assets" / "images"
NAVY, DEEP, BLUE, RED, GOLD, WHITE = "#12316B", "#0B1F47", "#1769C2", "#B82D32", "#C6A15B", "#FFFFFF"
FONT = "'Fira Sans','Segoe UI',Arial,sans-serif"

def hairlines(w, h, step=26, opacity=0.35, x_from=0):
    lines = []
    for x in range(-h, w + h, step):
        if x + h < x_from:
            continue
        lines.append(f'<line x1="{x}" y1="{h}" x2="{x + h}" y2="0"/>')
    return f'<g stroke="{NAVY}" stroke-width="1" opacity="{opacity}">{"".join(lines)}</g>'

def dots(x, y, cols, rows, gap, r=2, color=GOLD, opacity=0.85):
    return "".join(f'<circle cx="{x + i * gap}" cy="{y + j * gap}" r="{r}" fill="{color}" opacity="{opacity}"/>'
                   for i in range(cols) for j in range(rows))

def consultant_svg(c):
    w, h = 370, 400
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{xml_escape(c["name"])} — photograph pending (initials placeholder)</title>
  <!-- PLACEHOLDER: replace with a client-approved photograph via consultants.json "photo". Never use a stock photo for this person. -->
  <rect width="{w}" height="{h}" fill="{DEEP}"/>
  {hairlines(w, h, 26, 0.45)}
  {dots(28, 300, 6, 4, 14)}
  <rect x="{w - 120}" y="0" width="120" height="96" fill="{BLUE}" opacity="0.9"/>
  <circle cx="{w / 2}" cy="{h / 2 - 10}" r="92" fill="{NAVY}" stroke="{GOLD}" stroke-width="3"/>
  <text x="{w / 2}" y="{h / 2 + 18}" text-anchor="middle" font-family="{FONT}" font-size="78" font-weight="700" fill="{WHITE}" letter-spacing="2">{xml_escape(c["initials"])}</text>
  <rect x="0" y="{h - 8}" width="{w * 0.4:.0f}" height="8" fill="{GOLD}"/>
</svg>
'''

LAYOUTS = [  # varied accent placement so the six industry panels are distinguishable
    dict(block=(250, 0, 121, 90), dots=(26, 230)),
    dict(block=(0, 240, 120, 90), dots=(250, 30)),
    dict(block=(260, 230, 111, 100), dots=(30, 34)),
    dict(block=(0, 0, 130, 80), dots=(240, 220)),
    dict(block=(140, 0, 110, 70), dots=(30, 230)),
    dict(block=(250, 120, 121, 90), dots=(36, 40)),
]

def industry_svg(ind, i):
    w, h = 371, 330
    L = LAYOUTS[i % len(LAYOUTS)]
    bx, by, bw, bh = L["block"]
    dx, dy = L["dots"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{xml_escape(ind["title"])} (illustrative panel)</title>
  <!-- PLACEHOLDER panel for the industries card; swap for approved photography via industries.json. -->
  <rect width="{w}" height="{h}" fill="{DEEP}"/>
  {hairlines(w, h, 24, 0.5)}
  <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{BLUE}" opacity="0.92"/>
  {dots(dx, dy, 6, 5, 14)}
  <circle cx="{w / 2}" cy="{h / 2}" r="58" fill="none" stroke="{GOLD}" stroke-width="2" opacity="0.9"/>
  <rect x="0" y="{h - 6}" width="{w * 0.35:.0f}" height="6" fill="{GOLD}"/>
</svg>
'''


def service_header_svg(cat, i):
    w, h = 770, 450
    L = LAYOUTS[i % len(LAYOUTS)]
    bx, by, bw, bh = L["block"]
    sx, sy = w / 371, h / 330
    dx, dy = L["dots"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">
  <title id="t">{xml_escape(cat["title"])} (illustrative header)</title>
  <!-- PLACEHOLDER header for service pages in this category; swap for approved photography via services.json categories[].image -->
  <rect width="{w}" height="{h}" fill="{DEEP}"/>
  {hairlines(w, h, 30, 0.5)}
  <rect x="{bx * sx:.0f}" y="{by * sy:.0f}" width="{bw * sx:.0f}" height="{bh * sy:.0f}" fill="{BLUE}" opacity="0.92"/>
  {dots(dx * sx, dy * sy, 8, 5, 18)}
  <circle cx="{w / 2}" cy="{h / 2}" r="96" fill="none" stroke="{GOLD}" stroke-width="2.5" opacity="0.9"/>
  <circle cx="{w / 2}" cy="{h / 2}" r="70" fill="{WHITE}"/>
  <rect x="0" y="{h - 8}" width="{w * 0.3:.0f}" height="8" fill="{GOLD}"/>
</svg>
'''

def og_image(site, contact):
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), DEEP)
    d = ImageDraw.Draw(im, "RGBA")
    for x in range(-H, W + H, 30):
        if x + H > 640:
            d.line([(x, H), (x + H, 0)], fill=(18, 49, 107, 160), width=1)
    d.rectangle([780, 0, W, 170], fill=(23, 105, 194, 235))
    for i in range(8):
        for j in range(5):
            cx, cy = 820 + i * 20, 430 + j * 20
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(198, 161, 91, 220))
    bold = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 30)
    big = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 66)
    reg = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 28)
    # monogram + name
    d.rectangle([80, 90, 160, 170], fill=WHITE)
    d.rectangle([80, 164, 160, 170], fill=GOLD)
    x = 120 - d.textlength("S&D", font=bold) / 2
    for t, c in (("S", NAVY), ("&", RED), ("D", NAVY)):
        d.text((x, 131), t, font=bold, fill=c, anchor="lm"); x += d.textlength(t, font=bold)
    d.text((182, 112), site["shortName"], font=bold, fill=WHITE, anchor="lm")
    d.text((182, 150), site["name"], font=reg, fill=(226, 232, 240), anchor="lm")
    d.text((80, 300), site["taglineLines"][0], font=big, fill=WHITE, anchor="ls")
    d.text((80, 384), site["taglineLines"][1], font=big, fill=GOLD, anchor="ls")
    d.rectangle([80, 412, 160, 416], fill=RED)
    d.text((80, 470), "Tax  ·  Accounting  ·  Business Advisory", font=reg, fill=WHITE, anchor="ls")
    d.text((80, 516), contact["address"]["short"], font=reg, fill=(226, 232, 240), anchor="ls")
    d.rectangle([0, H - 10, 420, H], fill=GOLD)
    return im

def main():
    site = json.loads((CFG / "site.json").read_text(encoding="utf-8"))
    contact = json.loads((CFG / "contact.json").read_text(encoding="utf-8"))
    for c in json.loads((CFG / "consultants.json").read_text(encoding="utf-8"))["consultants"]:
        p = OUT / "consultants" / f"{c['id']}.svg"; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(consultant_svg(c), encoding="utf-8"); print("wrote", p.relative_to(ROOT))
    for i, ind in enumerate(json.loads((CFG / "industries.json").read_text(encoding="utf-8"))["industries"]):
        p = OUT / "industries" / f"{ind['id']}.svg"; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(industry_svg(ind, i), encoding="utf-8"); print("wrote", p.relative_to(ROOT))
    for i, cat in enumerate(json.loads((CFG / "services.json").read_text(encoding="utf-8"))["categories"]):
        p = OUT / "services" / f"{cat['id']}.svg"; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(service_header_svg(cat, i), encoding="utf-8"); print("wrote", p.relative_to(ROOT))
    p = OUT / "brand" / "og-default.png"
    og_image(site, contact).save(p, optimize=True); print("wrote", p.relative_to(ROOT), p.stat().st_size // 1024, "KB")

main()
