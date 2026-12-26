import re, os, glob
from PIL import Image

for p in glob.glob("assets/factory/*.jpg") + glob.glob("assets/*.jpg"):
    im = Image.open(p).convert("RGB"); w, h = im.size
    maxw = 1100
    base = im.resize((min(w, maxw), round(h * min(w, maxw) / w)), Image.LANCZOS) if w > maxw else im
    base.save(p[:-4] + ".webp", "WEBP", quality=75, method=6)
    bw, bh = base.size
    w700 = min(700, bw)
    base.resize((w700, round(bh * w700 / bw)), Image.LANCZOS).save(p[:-4] + "-700.webp", "WEBP", quality=75, method=6)

TITLE_FIX = {
 "about.html": "About Us | Mu Lan Yun, Furniture Factory in Ganzhou",
 "faq.html": "FAQ | MOQ, Samples, Lead Time & Payment | Mu Lan Yun",
 "shipping.html": "Shipping & Payment | How Orders Ship | Mu Lan Yun",
 "products/xg-9201.html": "Wood-Grain Shoe Cabinet with Drawer | Mu Lan Yun",
}
PAGES = ["index.html"] + sorted(f for f in glob.glob("*.html") if f != "index.html") + \
        sorted(glob.glob("collections/*.html")) + sorted(glob.glob("products/*.html"))
changed = 0
for f in PAGES:
    h = open(f, encoding="utf-8").read(); orig = h
    h = re.sub(r'sizes="100vw" srcset="([^"]+?)\.webp (\d+)w"',
               lambda m: f'sizes="(max-width:760px) 100vw, 1180px" srcset="{m.group(1)}-700.webp 700w, {m.group(1)}.webp 1100w"',
               h)
    if f in TITLE_FIX:
        new = TITLE_FIX[f]
        h = re.sub(r"<title>.*?</title>", f"<title>{new}</title>", h, count=1, flags=re.S)
        h = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1)+new+m.group(2), h, count=1)
    if h != orig:
        open(f, "w", encoding="utf-8").write(h); changed += 1
print("pages changed:", changed)
