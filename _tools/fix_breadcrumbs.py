#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第七批：统一分类名与面包屑（2026-12-26 老板确认）
1) 42 个产品页：面包屑统一 4 级 Home / Collections / <分类> / <型号>，标签统一 Title Case 复数，
   与分类页 H1 完全一致；See all 链接指向本分类页；Product.category 统一为同一串。
2) 全站页脚分类导航、collections 筛选 chip 标签同步。
在仓库根目录执行：python3 _tools/fix_breadcrumbs.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CATS = [
    ("shoe-cabinets", "Shoe Cabinets"),
    ("display-sideboards", "Display Sideboards"),
    ("wardrobes", "Wardrobes"),
    ("dressing-tables", "Dressing Tables"),
    ("desks-and-study", "Desks & Study"),
]
LABELS = {label for _, label in CATS}

# 旧写法 -> 统一写法（只改"标签位置"，不动正文散文）
FOOTER_FIX = [
    (">Shoe cabinets</a>", ">Shoe Cabinets</a>"),
    (">Display sideboards</a>", ">Display Sideboards</a>"),
    (">Dressing tables</a>", ">Dressing Tables</a>"),
    (">Desks &amp; study</a>", ">Desks &amp; Study</a>"),
]
CHIP_FIX = [
    ("Shoe cabinets <span>", "Shoe Cabinets <span>"),
    ("Sideboards &amp; storage <span>", "Display Sideboards <span>"),
    ("Dressing tables <span>", "Dressing Tables <span>"),
    ("Desks &amp; study <span>", "Desks &amp; Study <span>"),
]


def read(p):
    return p.read_text(encoding="utf-8")


def write(p, s):
    p.write_text(s, encoding="utf-8")


def cat_map():
    """产品 -> (slug, label)，以分类页卡片为唯一真相"""
    m = {}
    for slug, label in CATS:
        h = read(ROOT / "collections" / f"{slug}.html")
        for sku in re.findall(r'href="\.\./products/([a-z0-9\-]+)\.html"', h):
            if sku in m:
                raise SystemExit(f"产品重复挂在两个分类: {sku}")
            m[sku] = (slug, label)
    return m


def replace_json_array(h, marker, new_items_text):
    """把 marker 之后第一个 [ ... ] 换成 new_items_text（含中括号）"""
    i = h.find(marker)
    if i < 0:
        return h
    j = h.find("[", i)
    depth = 0
    for k in range(j, len(h)):
        if h[k] == "[":
            depth += 1
        elif h[k] == "]":
            depth -= 1
            if depth == 0:
                return h[:j] + new_items_text + h[k + 1:]
    raise SystemExit("括号不平衡")


def ld_items(label, slug, model, sku):
    items = [
        ("Home", "https://mulanyunfactory.com/"),
        ("Collections", "https://mulanyunfactory.com/collections.html"),
        (label, f"https://mulanyunfactory.com/collections/{slug}.html"),
        (model, f"https://mulanyunfactory.com/products/{sku}.html"),
    ]
    rows = []
    for n, (name, url) in enumerate(items, 1):
        rows.append('    {\n      "@type": "ListItem",\n'
                    f'      "position": {n},\n'
                    f'      "name": {json.dumps(name, ensure_ascii=False)},\n'
                    f'      "item": "{url}"\n'
                    "    }")
    return "[\n" + ",\n".join(rows) + "\n  ]"


def main():
    cmap = cat_map()
    problems = []
    all_html = [p for p in ROOT.rglob("*.html") if "admin" not in p.parts]

    for p in sorted((ROOT / "products").glob("*.html")):
        sku = p.stem
        if sku not in cmap:
            problems.append(f"{sku} 不在任何分类页卡片里")
            continue
        slug, label = cmap[sku]
        lab_amp = label.replace("&", "&amp;")
        h = read(p)

        mrow = re.search(r"<tr><th>Model</th><td>(.*?)</td></tr>", h, re.S)
        if not mrow:
            problems.append(f"{sku} 找不到 Model 行")
            continue
        model = re.sub(r"<[^>]+>", "", mrow.group(1)).strip()

        # 1) 面包屑 JSON-LD
        h = replace_json_array(h, '"@type": "BreadcrumbList"', ld_items(label, slug, model, sku))

        # 2) 可见面包屑
        crumb = (f'<div class="crumb"><a href="../index.html">Home</a> / '
                 f'<a href="../collections.html">Collections</a> / '
                 f'<a href="../collections/{slug}.html">{lab_amp}</a> / {model}</div>')
        h2 = re.sub(r'<div class="crumb">.*?</div>', crumb, h, count=1, flags=re.S)
        if h2 == h and crumb not in h:
            problems.append(f"{sku} 可见面包屑替换失败")
        h = h2

        # 3) See all
        seeall = f'<p><a href="../collections/{slug}.html">See all {lab_amp}</a></p>'
        h3 = re.sub(r'<p><a href="[^"]*">See all [^<]*</a></p>', seeall, h, count=1)
        if h3 == h and seeall not in h:
            problems.append(f"{sku} See all 未命中")
        h = h3

        # 4) Product.category
        h = re.sub(r'"category": "[^"]*"', f'"category": {json.dumps(label, ensure_ascii=False)}', h, count=1)
        write(p, h)

    # 5) 页脚 + chip
    for p in all_html:
        s = read(p)
        o = s
        for a, b in FOOTER_FIX + CHIP_FIX:
            s = s.replace(a, b)
        if s != o:
            write(p, s)

    # 6) 自检
    BAD = ['>shoe cabinets<', '>Shoe Cabinet<', '>Display Sideboard<', '>Display sideboards<',
           '>Dressing tables<', '>Desks &amp; study<', '>Shoe cabinets<', '>Sideboards &amp; storage<']
    for p in sorted((ROOT / "products").glob("*.html")):
        sku = p.stem
        slug, label = cmap[sku]
        h = read(p)
        crumb = re.search(r'class="crumb">(.*?)</div>', h, re.S)
        plain = re.sub(r"<[^>]+>", "", crumb.group(1)).replace("&amp;", "&") if crumb else ""
        segs = [x.strip() for x in plain.split(" / ")] if crumb else []
        if len(segs) != 4:
            problems.append(f"{sku} 面包屑层数 {len(segs)}: {segs}")
        elif segs[1] != "Collections" or segs[2] != label:
            problems.append(f"{sku} 面包屑标签不对: {segs}")
        m = re.search(r'"@type": "BreadcrumbList".*?\]', h, re.S)
        if not m:
            problems.append(f"{sku} 缺 BreadcrumbList")
        else:
            blk = "[" + m.group(0).split("[", 1)[1]
            try:
                arr = json.loads(blk)
            except Exception as e:
                problems.append(f"{sku} 面包屑 JSON 不可解析 {e}")
                arr = []
            names = [x.get("name") for x in arr]
            if names != ["Home", "Collections", label, cmap[sku] and re.sub(r"<[^>]+>", "", re.search(r"<tr><th>Model</th><td>(.*?)</td></tr>", h, re.S).group(1)).strip()]:
                problems.append(f"{sku} JSON-LD 面包屑不一致: {names}")
        cat = re.search(r'"category": "([^"]*)"', h)
        if not cat or cat.group(1) != label:
            problems.append(f"{sku} category={cat.group(1) if cat else None}")
        for b in BAD:
            if b in h:
                problems.append(f"{sku} 残留旧写法 {b}")

    for p in all_html:
        s = read(p)
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                json.loads(m.group(1))
            except Exception as e:
                problems.append(f"{p.relative_to(ROOT)} JSON-LD {e}")

    print("problems:", problems if problems else "none")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
