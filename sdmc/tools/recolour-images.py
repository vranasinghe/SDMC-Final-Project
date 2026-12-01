"""SDMC image tool — recolours Consen decorations and generates branded placeholder panels.

Dev-time tool (Python 3 + Pillow + numpy); NOT part of the Node build. Outputs are committed
to src/assets/images/ so the build stays dependency-free.

    python -I tools/recolour-images.py            # process everything in tools/image-plan.json
    python -I tools/recolour-images.py --only slider/shape2.png

Recolour model (shape-preserving):
  * ORANGE pixels (hue 0–40° or ≥340°, HLS saturation > ~0.3) take the target colour's hue and
    saturation; lightness is remapped so the template orange (L=0.5) lands on the target's
    lightness and lighter tints stay proportionally lighter. Alpha is untouched.
  * DARK pixels (max channel below ~0.28) are shifted by (navyDeep − templateDark), so the
    template's near-black #050A1C becomes SDMC deep navy while texture detail is preserved.
  Soft weights at each threshold avoid hard edges on anti-aliased pixels.
"""
import argparse, json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT.parent / "consenbuyerfile" / "consen" / "assets" / "images"
OUT = ROOT / "src" / "assets" / "images"
plan = json.loads((ROOT / "tools" / "image-plan.json").read_text(encoding="utf-8"))
PAL = plan["palette"]

def hex2rgb(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float64)

def rgb_to_hls(rgb):
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx, mn = rgb.max(-1), rgb.min(-1)
    l = (mx + mn) / 2
    d = mx - mn
    s = np.where(d == 0, 0, np.where(l < 0.5, d / np.maximum(mx + mn, 1e-9), d / np.maximum(2 - mx - mn, 1e-9)))
    dd = np.where(d == 0, 1, d)
    h = np.where(mx == r, ((g - b) / dd) % 6, np.where(mx == g, (b - r) / dd + 2, (r - g) / dd + 4)) * 60
    h = np.where(d == 0, 0, h)
    return h, l, s

def hls_to_rgb(h, l, s):
    c = (1 - np.abs(2 * l - 1)) * s
    hp = (h % 360) / 60
    x = c * (1 - np.abs(hp % 2 - 1))
    z = np.zeros_like(h)
    conds = [(hp < 1), (hp < 2), (hp < 3), (hp < 4), (hp < 5), (hp >= 5)]
    rgb_sets = [(c, x, z), (x, c, z), (z, c, x), (z, x, c), (x, z, c), (c, z, x)]
    r = np.select(conds, [s_[0] for s_ in rgb_sets]); g = np.select(conds, [s_[1] for s_ in rgb_sets]); b = np.select(conds, [s_[2] for s_ in rgb_sets])
    m = l - c / 2
    return np.stack([r + m, g + m, b + m], -1)

def recolour(img, orange_to=None, dark=False, flatten=None):
    arr = np.asarray(img.convert("RGBA")).astype(np.float64)
    rgb, alpha = arr[..., :3] / 255.0, arr[..., 3:]
    out = rgb.copy()
    h, l, s = rgb_to_hls(rgb)
    stats = {}
    if orange_to:
        th, tl, ts = rgb_to_hls(hex2rgb(PAL[orange_to])[None, None] / 255.0)
        th, tl, ts = th[0, 0], tl[0, 0], ts[0, 0]
        hue_ok = (h <= 40) | (h >= 340)
        w = np.clip((s - 0.25) / 0.15, 0, 1) * hue_ok * np.clip((l - 0.08) / 0.07, 0, 1) * np.clip((0.985 - l) / 0.02, 0, 1)
        if flatten:  # strict mode: only the solid template orange counts (photo pixels with warm hues do not)
            w = w * (s > 0.6) * (l > 0.3) * (l < 0.75)
        l_new = np.where(l <= 0.5, tl * (l / 0.5), tl + (l - 0.5) / 0.5 * (1 - tl))
        s_new = np.clip(ts * s, 0, 1)
        new = hls_to_rgb(np.full_like(h, th), l_new, s_new)
        out = out * (1 - w[..., None]) + new * w[..., None]
        stats["orange_px"] = int((w > 0.5).sum())
    if dark:
        shift = (hex2rgb(PAL["navyDeep"]) - hex2rgb(plan["templateDark"])) / 255.0
        v = rgb.max(-1)
        wd = np.clip((0.28 - v) / 0.10, 0, 1)
        if orange_to:
            wd = wd * (1 - w)  # never double-process
        out = out + shift[None, None] * wd[..., None]
        stats["dark_px"] = int((wd > 0.5).sum())
    if flatten:
        # pixels that are neither orange nor dark (e.g. demo photo fragments baked into a shape)
        # become a flat brand colour; alpha is preserved so the silhouette is unchanged
        keep = np.zeros(h.shape)
        if orange_to: keep = np.maximum(keep, w)
        if dark: keep = np.maximum(keep, wd)
        wf = (1 - keep) * (alpha[..., 0] > 0)
        fc = hex2rgb(PAL[flatten]) / 255.0
        out = out * (1 - wf[..., None]) + fc[None, None] * wf[..., None]
        stats["flattened_px"] = int((wf > 0.5).sum())
    out = np.clip(out * 255 + 0.5, 0, 255)
    res = np.concatenate([out, alpha], -1).astype(np.uint8)
    return Image.fromarray(res, "RGBA"), stats

# ------------------------------------------------------------------ branded placeholder panels
def panel(w, h, variant):
    navy_deep, navy, blue, gold = (tuple(int(x) for x in hex2rgb(PAL[k])) for k in ("navyDeep", "navy", "blue", "gold"))
    im = Image.new("RGBA", (w, h), navy_deep + (255,))
    over = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    step = max(28, w // 48)
    # diagonal hairlines (Consen-style texture), restricted per variant
    x0 = int(w * 0.48) if variant == "hero" else 0
    alpha = 70 if variant == "hero" else 38
    for x in range(-h, w + h, step):
        d.line([(x, h), (x + h, 0)], fill=navy + (alpha,), width=1)
    if variant == "hero":
        # keep the left (text) side clean
        clean = Image.new("RGBA", (x0, h), navy_deep + (255,))
        over.paste(clean, (0, 0))
        d = ImageDraw.Draw(over)
        # large ring, partly off-canvas, top-right
        r = int(h * 0.55)
        d.ellipse([w - r * 1.2, -r * 0.6, w - r * 1.2 + 2 * r, -r * 0.6 + 2 * r], outline=blue + (150,), width=3)
        # blue block echoing the template's image frame
        d.rectangle([int(w * 0.62), int(h * 0.24), int(w * 0.86), int(h * 0.80)], outline=blue + (190,), width=4)
        d.rectangle([int(w * 0.64), int(h * 0.27), int(w * 0.88), int(h * 0.84)], fill=navy + (230,))
    if variant in ("card", "hero"):
        # gold dot grid cluster
        gx, gy = (int(w * 0.07), int(h * 0.70)) if variant == "card" else (int(w * 0.56), int(h * 0.12))
        gap = max(12, w // 40) if variant == "card" else 18
        for i in range(7):
            for j in range(5):
                cx, cy = gx + i * gap, gy + j * gap
                d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=gold + (200,))
    if variant == "card":
        d.rectangle([int(w * 0.62), 0, w, int(h * 0.32)], fill=blue + (235,))
        d.rectangle([0, h - 6, int(w * 0.35), h], fill=gold + (255,))
    im.alpha_composite(over)
    return im

def save(img, rel, quantize=True):
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.suffix.lower() in (".jpg", ".jpeg"):
        img.convert("RGB").save(path, quality=84, optimize=True, progressive=True)
    else:
        img.save(path, optimize=True)
        full = path.stat().st_size
        if not quantize:
            return full
        # try a 256-colour palette (keeps alpha); keep it only if it is smaller
        q = img.convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
        tmp = path.with_suffix(".q.png"); q.save(tmp, optimize=True)
        if tmp.stat().st_size < full * 0.9:
            tmp.replace(path)
        else:
            tmp.unlink()
    return path.stat().st_size

ap = argparse.ArgumentParser()
ap.add_argument("--only")
args = ap.parse_args()

total = 0
for item in plan["recolour"]:
    if args.only and item["src"] != args.only:
        continue
    src = TPL / item["src"]
    if not src.exists():
        print("MISSING", item["src"]); sys.exit(1)
    img, stats = recolour(Image.open(src), item.get("orange"), item.get("dark", False), item.get("flatten"))
    rel = item.get("rename", item["src"])
    size = save(img, rel, item.get("quantize", True)); total += size
    print(f"recolour {item['src']:32} -> {rel:32} {stats} {size // 1024}KB")
for p in plan["panels"]:
    if args.only and p["out"] != args.only:
        continue
    size = save(panel(*p["size"], p["variant"]), p["out"]); total += size
    print(f"panel    {p['out']:32} {p['size']} {p['variant']} {size // 1024}KB")
print(f"total {total // 1024}KB")
