"""M0 baseline inventory of a built SDMC static site (read-only).

    python -I inventory.py <dist-dir> <out.json>

Records, per HTML page: title, meta description, canonical, robots, Open Graph / Twitter tags,
JSON-LD types, H1, stylesheet order, scripts, preloads and every <img>/<source> with its declared
and intrinsic dimensions. Also records robots.txt and sitemap.xml. Writes nothing into <dist-dir>.
"""
import json, pathlib, re, sys
from html.parser import HTMLParser
from PIL import Image

dist = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2])


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta, self.links, self.scripts, self.imgs, self.sources = {}, [], [], [], []
        self.title, self.h1, self.jsonld = "", [], []
        self._in = None
        self._buf = ""
        self.html_lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.html_lang = a.get("lang")
        elif tag == "meta":
            k = a.get("name") or a.get("property")
            if k:
                self.meta[k] = a.get("content")
        elif tag == "link":
            self.links.append({k: a.get(k) for k in ("rel", "href", "as", "type", "media", "fetchpriority") if a.get(k) is not None})
        elif tag == "script":
            if a.get("type") == "application/ld+json":
                self._in, self._buf = "jsonld", ""
            else:
                self.scripts.append({k: a.get(k) for k in ("src", "defer", "async", "type") if k in a})
        elif tag == "img":
            self.imgs.append({k: a.get(k) for k in ("src", "srcset", "sizes", "width", "height", "alt", "loading", "decoding", "fetchpriority", "class") if k in a})
        elif tag == "source":
            self.sources.append({k: a.get(k) for k in ("srcset", "type", "media", "sizes", "width", "height") if k in a})
        elif tag == "title":
            self._in, self._buf = "title", ""
        elif tag == "h1":
            self._in, self._buf = "h1", ""

    def handle_endtag(self, tag):
        if self._in == "title" and tag == "title":
            self.title = self._buf.strip(); self._in = None
        elif self._in == "h1" and tag == "h1":
            self.h1.append(" ".join(self._buf.split())); self._in = None
        elif self._in == "jsonld" and tag == "script":
            self.jsonld.append(self._buf); self._in = None

    def handle_data(self, d):
        if self._in:
            self._buf += d


def ld_types(raw):
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        return [f"INVALID JSON: {e}"]
    items = data.get("@graph", [data]) if isinstance(data, dict) else data
    return [i.get("@type") for i in items if isinstance(i, dict)]


def intrinsic(page_path, src):
    if not src or src.startswith(("http:", "https:", "data:")):
        return None
    f = (page_path.parent / src.split("?")[0]).resolve()
    if not f.exists():
        f = (dist / src.lstrip("/")).resolve()
    if not f.exists():
        return "MISSING"
    if f.suffix.lower() == ".svg":
        return "svg"
    with Image.open(f) as im:
        return [im.width, im.height, f.stat().st_size]


pages = []
for f in sorted(dist.rglob("*.html")):
    p = Page(); p.feed(f.read_text(encoding="utf-8"))
    rel = f.relative_to(dist).as_posix()
    imgs = [dict(i, intrinsic=intrinsic(f, i.get("src"))) for i in p.imgs]
    pages.append({
        "path": rel,
        "lang": p.html_lang,
        "title": p.title,
        "description": p.meta.get("description"),
        "robots": p.meta.get("robots"),
        "canonical": next((l["href"] for l in p.links if l.get("rel") == "canonical"), None),
        "og": {k: v for k, v in p.meta.items() if k.startswith("og:")},
        "twitter": {k: v for k, v in p.meta.items() if k.startswith("twitter:")},
        "jsonld_types": [ld_types(j) for j in p.jsonld],
        "h1": p.h1,
        "stylesheets": [l["href"] for l in p.links if l.get("rel") == "stylesheet"],
        "preloads": [l for l in p.links if l.get("rel") == "preload"],
        "icons": [l for l in p.links if l.get("rel") in ("icon", "apple-touch-icon")],
        "scripts": p.scripts,
        "images": imgs,
        "picture_sources": len(p.sources),
    })

robots = (dist / "robots.txt").read_text(encoding="utf-8") if (dist / "robots.txt").exists() else None
sm = dist / "sitemap.xml"
sitemap = re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8")) if sm.exists() else None

out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"dist": dist.name, "page_count": len(pages), "robots_txt": robots,
                           "sitemap": sitemap, "pages": pages}, indent=1, ensure_ascii=False), encoding="utf-8")
missing = [(p["path"], i["src"]) for p in pages for i in p["images"] if i["intrinsic"] == "MISSING"]
print(f"{len(pages)} pages, {sum(len(p['images']) for p in pages)} <img>, sitemap={len(sitemap) if sitemap else None}, missing images={len(missing)}")
