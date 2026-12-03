"""Recompress SDMC raster images — dev-time tool (Pillow).

    python -I tools/compress-images.py            # report only
    python -I tools/compress-images.py --apply    # write optimised files

Sources:
  * template images copied via build/asset-manifest.json are re-encoded INTO src/assets/images/
    (same relative path) and removed from the manifest, so the template folder stays untouched;
  * images already in src/assets/images/ are re-encoded in place.
Rules: JPEG -> max 1920 px wide, quality 72 (backgrounds behind heavy overlays: quality 60),
progressive, metadata stripped; PNG -> optimise, palette-quantise when >= 10% smaller and the
image has no smooth gradients flagged in KEEP_RGB. A file is only replaced when it gets smaller.
"""
import argparse, io, json, pathlib, sys
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
TPL = ROOT.parent / "consenbuyerfile" / "consen"
SRC_IMG = ROOT / "src" / "assets" / "images"
MANIFEST = ROOT / "build" / "asset-manifest.json"
HEAVY_OVERLAY = {"resource/footer-bg.jpg"}          # shown under a ~90% navy wash
KEEP_RGB = {"resource/work-process-bg.png", "about/ceo-bg.png", "resource/blog-bg.png", "resource/why-choose-bg.png"}  # subtle textures

ap = argparse.ArgumentParser()
ap.add_argument("--apply", action="store_true")
args = ap.parse_args()

def encode(img, rel):
    buf = io.BytesIO()
    if rel.lower().endswith((".jpg", ".jpeg")):
        img = img.convert("RGB")
        if img.width > 1920:
            img = img.resize((1920, round(img.height * 1920 / img.width)), Image.LANCZOS)
        img.save(buf, "JPEG", quality=60 if rel in HEAVY_OVERLAY else 72, optimize=True, progressive=True)
    else:
        img.save(buf, "PNG", optimize=True)
        if rel not in KEEP_RGB and img.mode in ("RGBA", "RGB", "P", "LA", "L"):
            q = img.convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
            qb = io.BytesIO(); q.save(qb, "PNG", optimize=True)
            if qb.tell() < buf.tell() * 0.9:
                buf = qb
    return buf.getvalue()

manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
jobs = []
for e in manifest["images"]["files"]:
    rel = e["to"].replace("assets/images/", "")
    jobs.append((TPL / e["from"], rel, True))
for f in SRC_IMG.rglob("*"):
    if f.suffix.lower() in (".png", ".jpg", ".jpeg"):
        jobs.append((f, f.relative_to(SRC_IMG).as_posix(), False))

before = after = 0
moved = []
for path, rel, from_template in jobs:
    data = path.read_bytes()
    new = encode(Image.open(io.BytesIO(data)), rel)
    keep = new if len(new) < len(data) else data
    before += len(data); after += len(keep)
    if len(data) - len(keep) > 2048:
        print(f"{rel:40} {len(data) // 1024:>5} KB -> {len(keep) // 1024:>5} KB{'  (from template)' if from_template else ''}")
    if args.apply and (from_template or keep is new):
        dest = SRC_IMG / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(keep)
        if from_template:
            moved.append(rel)
print(f"total {before // 1024} KB -> {after // 1024} KB ({100 - after * 100 // max(before, 1)}% smaller)")
if args.apply and moved:
    manifest["images"]["files"] = [e for e in manifest["images"]["files"] if e["to"].replace("assets/images/", "") not in moved]
    manifest["images"]["_comment"] += " Optimised copies now live in src/assets/images (tools/compress-images.py)."
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"moved {len(moved)} template images into src/assets/images and out of the manifest")
