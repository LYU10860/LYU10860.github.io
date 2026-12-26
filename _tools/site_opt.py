import re, os, glob, json
from PIL import Image

PAGES = ["index.html"] + sorted(f for f in glob.glob("*.html") if f != "index.html") + \
        sorted(glob.glob("collections/*.html")) + sorted(glob.glob("products/*.html"))

# ---------- 1. WebP ----------
made = 0; jpg_total = 0; webp_total = 0
for p in glob.glob("assets/products/*.jpg") + glob.glob("assets/factory/*.jpg") + glob.glob("assets/*.jpg"):
    im = Image.open(p).convert("RGB"); w, h = im.size
    im.save(p[:-4] + ".webp", "WEBP", quality=80, method=6); made += 1
    jpg_total += os.path.getsize(p); webp_total += os.path.getsize(p[:-4] + ".webp")
    if "products" in p:
        ww = min(400, w)
        (im.resize((ww, round(h * ww / w)), Image.LANCZOS) if ww != w else im).save(
            p[:-4] + "-400.webp", "WEBP", quality=80, method=6)
        made += 1

def dims(src):
    name = src.split("?")[0].split("/")[-1]
    for base in ("assets/products", "assets/factory", "assets"):
        f = os.path.join(base, name)
        if os.path.isfile(f):
            try:
                with Image.open(f) as im: return im.size
            except Exception: return None
    return None

TITLE_FIX = {
 "index.html":"Mu Lan Yun Furniture | Shoe Cabinet & Home Furniture Factory",
 "factory.html":"Factory Photos & Production Process | Mu Lan Yun",
 "products/c3011.html":"Glass-Door Sideboard with Fluted Drawers | Mu Lan Yun",
 "products/xg-3016.html":"Bronze-Frame Glass Sideboard, Oak Grain | Mu Lan Yun",
 "products/xg-102.html":"Sideboard with Open Hutch & Glass Doors | Mu Lan Yun",
 "products/xg-92.html":"Entryway Cabinet with Brass Handles, Cream | Mu Lan Yun",
 "products/xg-26526.html":"Four-Door Shoe Cabinet 1.6 m, Walnut | Mu Lan Yun",
 "products/xg-101.html":"Glass-Door Sideboard, Three Drawers, Walnut | Mu Lan Yun",
 "products/xg-20.html":"Glass-Door Display Sideboard, Light Oak | Mu Lan Yun",
 "products/dt-118.html":"Dressing Table 118, Wide Six-Drawer Base | Mu Lan Yun",
 "products/xg-26528.html":"Shoe Cabinet 1.6 m with Drawer Column | Mu Lan Yun",
 "products/yg-1604b.html":"Sliding Wardrobe with Side Cabinet & Mirror | Mu Lan Yun",
 "products/xg-111.html":"Living Room Wall Unit with Glass Display | Mu Lan Yun",
}
DESC_FIX = {
 "collections.html":"Five furniture collections made in our own workshop in Ganzhou, China: shoe cabinets, display sideboards, wardrobes, dressing tables, and desks for importers and project buyers.",
 "privacy.html":"How Mu Lan Yun Furniture collects and uses enquiry data, WhatsApp messages, catalog requests, and site analytics, and how you can ask us to delete your information.",
 "collections/desks-and-study.html":"Desks with hutches, drawer stacks and wall units for home offices and study corners, in walnut and soft grey finishes, made in our Ganzhou workshop.",
 "collections/dressing-tables.html":"Dressing tables with LED mirrors, side chests and drawer bases, in walnut and soft grey, produced in our own workshop in Ganzhou, China for wholesale buyers.",
 "products/dt-116.html":"A dressing table with an open cubby in the side unit, so a stool or a basket can slide in beside the drawer stack. Walnut and soft grey, factory direct from Ganzhou.",
}

ATTR = re.compile(r'([\w:-]+)(?:\s*=\s*"([^"]*)")?')
stats = dict(crumb=0, noscript=0, lazy=0, picture=0, dims=0, title=0)
problems = []

for f in PAGES:
    h = open(f, encoding="utf-8").read(); orig = h
    pagedir = os.path.dirname(f)

    h = h.replace(" | Mu Lan Yun Furniture</title>", " | Mu Lan Yun</title>")
    h = re.sub(r'(<meta property="og:title" content="[^"]*?) \| Mu Lan Yun Furniture"', r'\1 | Mu Lan Yun"', h)

    if f in TITLE_FIX:
        new = TITLE_FIX[f]
        h = re.sub(r"<title>.*?</title>", f"<title>{new}</title>", h, count=1, flags=re.S)
        h = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1)+new+m.group(2), h, count=1)
        stats["title"] += 1
    if f in DESC_FIX:
        new = DESC_FIX[f]
        h = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1)+new+m.group(2), h, count=1)
        h = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1)+new+m.group(2), h, count=1)

    if f.startswith("products/"):
        cat = None
        for blk in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', h, re.S):
            if "BreadcrumbList" not in blk: continue
            try: d = json.loads(blk)
            except Exception: continue
            for it in d.get("itemListElement", []):
                m = re.search(r"/collections/([a-z\-]+)\.html", it.get("item", ""))
                if m: cat = m.group(1)
        if cat and 'href="../index.html#collection"' in h:
            h = h.replace('href="../index.html#collection"', f'href="../collections/{cat}.html"')
            stats["crumb"] += 1

    h2 = re.sub(r'<noscript>alt=""\s*(<img[^>]*?)/></noscript>',
                lambda m: '<noscript>' + m.group(1) + ' alt=""/></noscript>', h, flags=re.S)
    if h2 != h: stats["noscript"] += 1; h = h2

    counter = {"n": 0}
    def fix_img(m):
        raw = m.group(0)
        if 'height="1"' in raw or "facebook.com/tr" in raw: return raw
        inner = raw[4:].rstrip()
        inner = inner[:-1] if inner.endswith("/") else inner[:-1]
        inner = inner.strip()
        attrs = {}
        order = []
        for am in ATTR.finditer(inner):
            k = am.group(1); v = am.group(2)
            if k.lower() == "img": continue
            attrs[k] = v if v is not None else ""
            order.append(k)
        src = attrs.get("src")
        if not src: return raw
        counter["n"] += 1; pos = counter["n"]
        d = dims(src)

        def add(k, v):
            if k in attrs: return
            attrs[k] = v; order.append(k)

        if d:
            add("width", str(d[0])); add("height", str(d[1]))
            if "width" not in raw: stats["dims"] += 1
        add("decoding", "async")
        if pos == 1: add("fetchpriority", "high")
        elif "loading" not in attrs:
            add("loading", "lazy"); stats["lazy"] += 1

        out = "<img " + " ".join(f'{k}="{attrs[k]}"' for k in order) + ">"

        if ".jpg" not in src: return out
        webp = src.replace(".jpg", ".webp")
        if src.startswith("http") or src.startswith("/"):
            rel = webp.replace("https://mulanyunfactory.com/", "").lstrip("/")
        else:
            rel = os.path.normpath(os.path.join(pagedir, webp))
        if not os.path.exists(rel): return out

        if "/products/" in src:
            small = src.replace(".jpg", "-400.webp")
            sizes = "(max-width:700px) 92vw, 520px" if f.startswith("products/") else "(max-width:700px) 46vw, 300px"
            srcset = f"{small} 400w, {webp} {d[0] if d else 900}w"
        else:
            sizes = "100vw"
            srcset = f"{webp} {d[0] if d else 1200}w"
        stats["picture"] += 1
        return f'<picture><source type="image/webp" sizes="{sizes}" srcset="{srcset}">{out}</picture>'

    h = re.sub(r"<img\b[^>]*>", fix_img, h, flags=re.I)

    for t in re.findall(r"<img\b[^>]*>", h, re.I):
        if not re.match(r'^<img(\s+[\w:-]+="[^"]*")*\s*/?>$', t):
            problems.append((f, t[:160]))

    if h != orig: open(f, "w", encoding="utf-8").write(h)

css = open("assets/style.css", encoding="utf-8").read()
if "picture{display:contents}" not in css:
    css = css.replace("img{max-width:100%;display:block}",
                      "img{max-width:100%;display:block}\nimg[width][height]{height:auto}\npicture{display:contents}", 1)
    open("assets/style.css", "w", encoding="utf-8").write(css)

if not os.path.isfile("404.html"):
    open("404.html", "w", encoding="utf-8").write(open("_404_template.html", encoding="utf-8").read())

print("webp", made, "个；jpg", jpg_total//1024, "KB -> webp", webp_total//1024, "KB")
print(stats)
print("畸形标签", len(problems), problems[:5])
