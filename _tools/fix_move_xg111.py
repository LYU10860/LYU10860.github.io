#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第六批：xg-111 归入 Wardrobes 分类（老板 2026-12-26 指定）
同时修正由此产生的计数，并补齐 collections 全模型页漏掉的 2 个产品（c3011 / xg-3016，分类页有、全模型页没有）。
在仓库根目录执行：python3 _tools/fix_move_xg111.py
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def rd(p):
    return (ROOT / p).read_text(encoding="utf-8")


def wr(p, s):
    (ROOT / p).write_text(s, encoding="utf-8")


def card_from(page, sku):
    """从某分类页取出一个产品卡片块"""
    h = rd(page)
    m = re.search(r'<a class="card"[^>]*href="\.\./products/' + re.escape(sku) + r'\.html">.*?</a>', h, re.S)
    if not m:
        raise SystemExit(f"卡片未找到: {sku} in {page}")
    return m.group(0)


def root_relative(card):
    """分类页卡片 -> 根目录页卡片（去 ../ 并加 data 属性）"""
    c = card.replace('href="../products/', 'href="products/').replace('srcset="../assets/', 'srcset="assets/') \
            .replace('src="../assets/', 'src="assets/')
    sku = re.search(r'href="products/([a-z0-9\-]+)\.html"', c).group(1)
    cat = {"c3011": "sideboard", "xg-3016": "sideboard", "xg-111": "wardrobe"}[sku]
    c = c.replace('<a class="card" href=', f'<a class="card" data-cat="{cat}" data-sku="{sku.upper()}" href=', 1)
    return c


def main():
    # ---------- 1. products/xg-111.html ----------
    h = rd("products/xg-111.html")
    pairs = [
        ('"category": "Desk / Cabinet"', '"category": "Wardrobe / Cabinet"'),
        ('"value": "Desk / Cabinet, floor standing"', '"value": "Wardrobe / Cabinet, floor standing"'),
        ('<tr><th>Type</th><td>Desk / Cabinet, floor standing</td></tr>',
         '<tr><th>Type</th><td>Wardrobe / Cabinet, floor standing</td></tr>'),
        ('"name": "Desks & Study",\n      "item": "https://mulanyunfactory.com/collections/desks-and-study.html"',
         '"name": "Wardrobes",\n      "item": "https://mulanyunfactory.com/collections/wardrobes.html"'),
        ('<a href="../collections/desks-and-study.html">Desks &amp; Study</a>',
         '<a href="../collections/wardrobes.html">Wardrobes</a>'),
        ('<p><a href="../collections/desks-and-study.html">See all Desks &amp; Study</a></p>',
         '<p><a href="../collections/wardrobes.html">See all Wardrobes</a></p>'),
    ]
    for old, new in pairs:
        if old in h:
            h = h.replace(old, new)
        elif new not in h:
            raise SystemExit(f"xg-111 锚点未命中: {old[:60]}")
    wr("products/xg-111.html", h)

    # ---------- 2. 全站 SKU 文案 Desk / Cabinet -> Wardrobe / Cabinet ----------
    for p in ["collections.html", "collections/desks-and-study.html", "products/xg-105.html", "products/xg-111.html"]:
        s = rd(p)
        s2 = s.replace("MODEL MY-111 &middot; Desk / Cabinet", "MODEL MY-111 &middot; Wardrobe / Cabinet")
        if s2 != s:
            wr(p, s2)

    # ---------- 3. 衣柜页：卡片 + 计数 + ItemList ----------
    w = rd("collections/wardrobes.html")
    if 'href="../products/xg-111.html"' not in w:
        card = card_from("collections/desks-and-study.html", "xg-111")
        # 插到 grid 收尾前（yg-arc 卡片之后）
        anchor = re.search(r'(<a class="card" href="\.\./products/yg-arc\.html">.*?</a>\s*)</div>', w, re.S)
        if not anchor:
            raise SystemExit("衣柜页 grid 收尾锚点未命中")
        w = w[:anchor.end(1)] + card + "\n" + w[anchor.end(1):]
    w = w.replace("<h2>14 models</h2>", "<h2>15 models</h2>")
    if '"position": 15' not in w:
        w = re.sub(r'(\{\s*"@type": "ListItem",\s*"position": 14,[^}]*\})',
                   r'\1,\n    {\n      "@type": "ListItem",\n      "position": 15,\n'
                   '      "url": "https://mulanyunfactory.com/products/xg-111.html",\n'
                   '      "name": "Living Room Wall Unit with Glass Display Column"\n    }', w, count=1)
    wr("collections/wardrobes.html", w)

    # ---------- 4. 书桌页：删卡片 + 计数 + ItemList ----------
    d = rd("collections/desks-and-study.html")
    d = re.sub(r'<a class="card" href="\.\./products/xg-111\.html">.*?</a>\s*', "", d, count=1, flags=re.S)
    d = d.replace("<h2>2 models</h2>", "<h2>1 model</h2>")
    d = re.sub(r',\s*\{\s*"@type": "ListItem",\s*"position": 2,\s*"url": "https://mulanyunfactory\.com/products/xg-111\.html",\s*"name": "Living Room Wall Unit with Glass Display Column"\s*\}', "", d, count=1)
    wr("collections/desks-and-study.html", d)

    # ---------- 5. collections.html：范围卡计数、筛选 chip、全模型计数、xg-111 归类、补 2 个漏卡 ----------
    c = rd("collections.html")
    c = c.replace('<div class="sku">8 models</div>', '<div class="sku">9 models</div>')
    c = c.replace('<div class="sku">14 models</div>', '<div class="sku">15 models</div>')
    c = c.replace('<div class="sku">2 models</div>', '<div class="sku">1 model</div>')
    c = c.replace('<button class="chip is-on" data-cat="all">All <span>40</span></button>',
                  '<button class="chip is-on" data-cat="all">All <span>42</span></button>')
    c = c.replace('<button class="chip" data-cat="sideboard">Sideboards &amp; storage <span>7</span></button>',
                  '<button class="chip" data-cat="sideboard">Sideboards &amp; storage <span>9</span></button>')
    c = c.replace('<button class="chip" data-cat="wardrobe">Wardrobes <span>14</span></button>',
                  '<button class="chip" data-cat="wardrobe">Wardrobes <span>15</span></button>')
    c = c.replace('<button class="chip" data-cat="study">Desks &amp; study <span>2</span></button>',
                  '<button class="chip" data-cat="study">Desks &amp; study <span>1</span></button>')
    c = c.replace('<p>41 models</p>', '<p>42 models</p>')
    c = c.replace('<a class="card" data-cat="study" data-sku="XG-111"',
                  '<a class="card" data-cat="wardrobe" data-sku="XG-111"')
    # 补 c3011 / xg-3016（插在 XG-20 卡片前，边柜成组）
    for sku in ["c3011", "xg-3016"]:
        if f'href="products/{sku}.html"' not in c:
            card = root_relative(card_from("collections/display-sideboards.html", sku))
            m = re.search(r'<a class="card" data-cat="sideboard" data-sku="XG-20" href="products/xg-20\.html">', c)
            if not m:
                raise SystemExit("collections 插入锚点未命中")
            c = c[:m.start()] + card + "\n" + c[m.start():]
    wr("collections.html", c)

    # ---------- 6. 自检 ----------
    problems = []
    for f, exp in [("collections/shoe-cabinets.html", 13), ("collections/display-sideboards.html", 9),
                   ("collections/wardrobes.html", 15), ("collections/dressing-tables.html", 4),
                   ("collections/desks-and-study.html", 1)]:
        s = rd(f)
        n = len(re.findall(r'class="card"', s))
        m = re.search(r'<h2>(\d+) models?</h2>', s)
        if n != exp or not m or int(m.group(1)) != exp:
            problems.append(f"{f}: 卡片 {n} / 标题 {m.group(1) if m else '?'} / 期望 {exp}")
    c = rd("collections.html")
    listed = set(re.findall(r'href="products/([a-z0-9\-]+)\.html"', c))
    allp = {p.stem for p in (ROOT / "products").glob("*.html")}
    if listed != allp:
        problems.append(f"collections 列出 {len(listed)} / 仓库 {len(allp)}，差集 {sorted(allp-listed)}")
    cats = {}
    for m in re.finditer(r'data-cat="([a-z]+)"', c):
        cats[m.group(1)] = cats.get(m.group(1), 0) + 1
    for p in sorted(ROOT.rglob("*.html")):
        if "admin" in p.parts:
            continue
        s = p.read_text(encoding="utf-8")
        for mm in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            import json
            try:
                json.loads(mm.group(1))
            except Exception as e:
                problems.append(f"{p}: JSON-LD {e}")
    print("data-cat 计数（含 chip 自身）:", cats)
    print("problems:", problems if problems else "none")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
