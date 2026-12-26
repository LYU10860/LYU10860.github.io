#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第八批：6 个 SEO 落地页（其中 oem-odm.html 已在线上，此处新增 5 个）+ sitemap.html + 页脚内链 + LCP preload
老板 2026-12-26 授权执行（第三大点）。
在仓库根目录执行：python3 _tools/build_landing.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "oem-odm.html"
ORG = {
    "@type": "Organization",
    "name": "Mu Lan Yun Furniture",
    "legalName": "Ganzhou Tianzhilan Furniture Co., Ltd.",
    "alternateName": "赣州天之蓝家具有限公司",
    "url": "https://mulanyunfactory.com/",
    "telephone": "+86-189-7074-1194",
    "email": "lyu10860@gmail.com",
    "address": {"@type": "PostalAddress", "addressLocality": "Ganzhou",
                "addressRegion": "Jiangxi", "addressCountry": "CN"},
}

PAGES = {}

# ---------------------------------------------------------------- 1
PAGES["furniture-manufacturer-in-china"] = dict(
    title="Furniture Manufacturer in China | Mu Lan Yun Furniture",
    desc="Furniture manufacturer in Ganzhou, China, producing shoe cabinets, sideboards, wardrobes and dressing tables for importers and wholesalers. OEM and ODM orders accepted.",
    label="Furniture Manufacturer in China",
    kicker="FURNITURE MANUFACTURER · CHINA",
    h1="A furniture manufacturer in China, not a trading company.",
    lead="Mu Lan Yun Furniture produces shoe cabinets, display sideboards, wardrobes, dressing tables and home-office pieces in our own workshop in Ganzhou, Jiangxi. Buyers are importers, wholesalers and project suppliers who need the same specification held across repeat containers.",
    ogimg="assets/products/xg-3016.jpg",
    service="Furniture manufacturing",
    prose="""
      <h2>What we manufacture</h2>
      <ul>
        <li><strong>Shoe cabinets</strong> — 13 entryway models, from slim two-door units to 1.6 m four-door cabinets with flip-down or lift-top storage. <a href="collections/shoe-cabinets.html">See the shoe cabinet range</a></li>
        <li><strong>Display sideboards</strong> — 9 models with glass doors, fluted glass and metal framing, in oak grain, walnut and cream. <a href="collections/display-sideboards.html">See display sideboards</a></li>
        <li><strong>Wardrobes</strong> — 15 hinged, sliding and curved-front models, 1.2 m to 2.4 m, with side and top cabinets. <a href="collections/wardrobes.html">See wardrobes</a></li>
        <li><strong>Dressing tables</strong> — 4 models with LED mirrors, side chests and open cubby units. <a href="collections/dressing-tables.html">See dressing tables</a></li>
        <li><strong>Desks and study units</strong> — open-hutch desks and drawer pedestals. <a href="collections/desks-and-study.html">See desks &amp; study</a></li>
      </ul>
      <p>Forty-two models are published with photographs, dimensions and structure notes. Everything shown is made in the same workshop — not a catalogue assembled from other factories.</p>

      <h2>Factory or trading company?</h2>
      <p>Buyers ask this first, so here is the direct answer: we manufacture. Panels are cut and edged in our workshop, carcasses are assembled and drilled on CNC stations, and finishing runs on our own spray line before packing. The <a href="factory.html">factory page</a> shows the actual workstations: cutting, edge banding, drilling, inspection, packing and container loading.</p>
      <p>That matters for two reasons. When a repeat order comes, the same drawing, board and finish are reused instead of being re-sourced. And when something needs fixing — a panel, a hinge position, a finish batch — it happens inside the same building rather than through a third party.</p>

      <h2>Who we supply</h2>
      <p>Our buyer base is concentrated in the GCC — the UAE, Saudi Arabia, Qatar, Kuwait, Oman and the Kurdistan region of Iraq — and in Southeast Asia, particularly the Philippines, Malaysia and Vietnam. Most are importers and wholesalers holding stock for retailers, plus project suppliers fitting out apartments and hotels.</p>

      <h2>Board, finish and hardware</h2>
      <p>Standard production runs on <strong>E1 grade board</strong>. If your market requires E0 or CARB P2, say so at the quoting stage: it is confirmed in writing for that order, not applied across every order by default. Finishes include melamine paper, PET and lacquer in matte or gloss. Hardware is quoted per item, so you know which hinge, slide and handle you are paying for.</p>

      <h2>OEM and ODM work</h2>
      <p>Most export orders are built to a buyer's specification. Send a drawing, a target size, a reference photo or a sample: we come back with a written confirmation of the drawing, board grade, finish and packing before production starts. Private-label cartons and buyer-branded hardware are both workable. The process is described on the <a href="oem-odm.html">OEM &amp; ODM page</a>.</p>

      <h2>Packing, loading and terms</h2>
      <p>Furniture ships flat-packed in cartons with corner boards and edge protection. Mixed containers are accepted — several models, or several categories, in one 40HQ. Loading is photographed at our dock so you see the container before it leaves, and carton marks can carry your own reference codes. EXW, FOB and CIF are the usual bases; shipments leave through Shenzhen, Nansha or Xiamen depending on the carrier. Details are on the <a href="shipping.html">shipping page</a>.</p>

      <h2>Price</h2>
      <p>Every model is <strong>Price on request</strong> — quoted in writing against your specification, quantity and destination port. We do not publish list prices, because board grade, hardware and packing change the unit cost on the same model.</p>

      <h2>Next step</h2>
      <p>Send a drawing, a reference photo or a list of models you are sourcing, and you get a quotation with the specification written down.</p>
""",
)

# ---------------------------------------------------------------- 2
PAGES["wholesale-furniture-supplier"] = dict(
    title="Wholesale Furniture Supplier China | Containers &amp; Mixed Loads | Mu Lan Yun",
    desc="Wholesale furniture from our own factory in Ganzhou, China: shoe cabinets, sideboards, wardrobes and dressing tables by the container or mixed load. Price on request, OEM accepted.",
    label="Wholesale Furniture Supplier",
    kicker="WHOLESALE SUPPLY",
    h1="Wholesale furniture, straight from the workshop that builds it.",
    lead="If you stock furniture for retailers or fit out projects, the two things that decide your margin are the factory price and whether the container is loaded the way you planned. We handle both from one building: our own production, our own packing, our own loading dock.",
    ogimg="assets/products/xg-9301.jpg",
    service="Wholesale furniture supply",
    prose="""
      <h2>What wholesale buyers get</h2>
      <ul>
        <li><strong>Factory pricing</strong> — Price on request, quoted in writing against model, quantity and destination port.</li>
        <li><strong>Container or mixed load</strong> — 20GP and 40HQ; several models or several categories in one container.</li>
        <li><strong>Model continuity</strong> — repeat orders reuse the same drawing, board and finish instead of being re-sourced.</li>
        <li><strong>Buyer marks</strong> — carton marks, barcodes and labels printed to your instruction where required.</li>
        <li><strong>OEM changes</strong> — width, board, finish and carton changed to your market, confirmed in writing before production.</li>
      </ul>

      <h2>The ranges you can stock</h2>
      <p>Five ranges, 42 published models: <a href="collections/shoe-cabinets.html">13 shoe cabinets</a>, <a href="collections/display-sideboards.html">9 display sideboards</a>, <a href="collections/wardrobes.html">15 wardrobes</a>, <a href="collections/dressing-tables.html">4 dressing tables</a> and <a href="collections/desks-and-study.html">1 desk model</a>. The full list with photographs is on the <a href="collections.html">collections page</a>.</p>

      <h2>How a wholesale order runs</h2>
      <p>Enquiry with model numbers and target market → written quotation → sample or pre-production piece where required → proforma invoice and deposit → production with progress photos → inspection, packing and carton marking → loading with photographs and carton counts → export documents. The <a href="shipping.html">shipping page</a> lists each step in detail.</p>

      <h2>Packing that survives a container</h2>
      <p>Cabinet volumes ship flat-packed: panels stacked in cartons with corner boards and edge protection, hardware bagged and labelled per carton so assembly at destination is not a guessing game. Packing is confirmed per order rather than assumed, because a slim entryway cabinet and a full-height wardrobe need different protection.</p>

      <h2>Terms and documents</h2>
      <p>EXW, FOB and CIF are the usual bases, fixed in the quotation. Shipments leave through a South China port — Shenzhen, Nansha or Xiamen depending on carrier and destination. Commercial invoice, packing list, bill of lading and certificate of origin are standard; market-specific documents are confirmed per destination, in the importer's name where the destination requires it.</p>

      <h2>Price and minimums</h2>
      <p>Every model is <strong>Price on request</strong>. Minimums are set per model and per mix — tell us the models and quantities you want to test and we confirm what is workable, usually as a trial mixed container rather than a single unit.</p>

      <h2>Start with one container</h2>
      <p>Send the models you want to stock and the container size you plan. You get a written quotation, packing detail and a loading plan for that mix.</p>
""",
)

# ---------------------------------------------------------------- 3
PAGES["shoe-cabinet-manufacturer-in-china"] = dict(
    title="Shoe Cabinet Manufacturer in China | 13 Entryway Models | Mu Lan Yun",
    desc="Shoe cabinet manufacturer in Ganzhou, China: 13 entryway models from slim 350 mm bodies to 1.6 m four-door cabinets with flip-down and lift-top storage. Price on request, OEM sizes.",
    label="Shoe Cabinet Manufacturer in China",
    kicker="SHOE CABINETS",
    h1="Shoe cabinets built by the factory that makes them.",
    lead="Thirteen entryway models, from a slim 350 mm body for tight hallways to 1.6 m four-door cabinets with flip-down doors, lift-top compartments and glass display columns. Same workshop, same board specification, same packing standard across the range.",
    ogimg="assets/products/xg-9301.jpg",
    service="Shoe cabinet manufacturing",
    prose="""
      <h2>The range in short</h2>
      <ul>
        <li><strong>Flip-down and lift-top entryway units</strong> — two tip-over doors plus a lift-top compartment and an open shelf for daily shoes, around 1 m wide. <a href="products/xg-9301.html">Model 9301</a></li>
        <li><strong>Four-door 1.6 m cabinets</strong> — a shallow 350 mm body with four flush doors, a slim drawer column and an open plinth, in walnut and soft grey. <a href="products/xg-26526.html">Model 26526</a> · <a href="products/xg-26528.html">26528</a></li>
        <li><strong>Glass and display-front cabinets</strong> — entryway pieces that double as display for bags and decor. <a href="collections/shoe-cabinets.html">See all 13 models</a></li>
      </ul>

      <h2>Sizes and configurations</h2>
      <p>Widths run from compact two-door units to 1.6 m four-door cabinets; depths from a slim 350 mm hallway body to standard cabinet depth. Internal layout is the part buyers usually change: shelf count, a drawer column, a hanging section, an open niche. Tell us the hallway width you are selling into and we propose the configuration that fits it.</p>

      <h2>Board, finish and hardware</h2>
      <p>Standard production runs on <strong>E1 grade board</strong>, 18 mm multi-layer plywood carcass on the cabinet ranges. E0 or CARB P2 for markets that require it is confirmed in writing per order at the quoting stage. Finishes: walnut, oak grain, soft grey and cream in melamine paper, PET or lacquer, matte or gloss. Hinges, slides and handles are quoted per item.</p>

      <h2>Changes we make for buyers</h2>
      <p>Width and depth changes, shelf layout, a drawer column instead of a door, a different finish, a glass door swapped for a solid one, your own carton and label. Send a drawing, a reference photo or a competitor sample and we confirm what is buildable and what it costs. Process detail is on the <a href="oem-odm.html">OEM &amp; ODM page</a>.</p>

      <h2>Packing and mixed containers</h2>
      <p>Shoe cabinets ship flat-packed with corner boards and edge protection; hardware is bagged per carton. Because the cartons are compact, shoe cabinets mix well with wardrobes and sideboards in one 40HQ — a common way buyers test a new market without committing to a full container of one model.</p>

      <h2>Who buys them</h2>
      <p>Entryway and hallway furniture importers, wholesalers stocking retailers, and project suppliers fitting out apartments and hotel rooms in the GCC and Southeast Asia. If you sell into a market where hallway width is the constraint, the slim-body models are usually the entry point.</p>

      <h2>Price</h2>
      <p><strong>Price on request</strong> — quoted in writing per model, quantity and destination port. Board grade and packing change the unit cost on the same model, so a published list price would be misleading.</p>

      <h2>Next step</h2>
      <p>Send the models, the quantity and the hallway or cabinet width you need. You get a written quotation and packing detail for that mix.</p>
""",
)

# ---------------------------------------------------------------- 4
PAGES["wardrobe-manufacturer-in-china"] = dict(
    title="Wardrobe Manufacturer in China | Hinged, Sliding &amp; Curved-Front | Mu Lan Yun",
    desc="Wardrobe manufacturer in Ganzhou, China: 15 hinged, sliding and curved-front models from 1.2 m to 2.4 m, with side and top cabinets. Price on request, OEM sizes and finishes.",
    label="Wardrobe Manufacturer in China",
    kicker="WARDROBES",
    h1="Wardrobes from 1.2 m to full-height walls.",
    lead="Fifteen wardrobe models: three-, four- and five-door hinged units, sliding-door wardrobes with side cabinets, seven-door full-height runs and a handle-free curved-front design. Built in the same workshop as the rest of our ranges, on the same board specification.",
    ogimg="assets/products/yg-km16.jpg",
    service="Wardrobe manufacturing",
    prose="""
      <h2>What the range covers</h2>
      <ul>
        <li><strong>Hinged wardrobes</strong> — three-door 1.2 m, four-door 1.6 m and five-door 2.0 m units, full height to 2.4 m, in the KM range. <a href="products/yg-km12.html">KM-12</a> · <a href="products/yg-km16.html">KM-16</a> · <a href="products/yg-km20.html">KM-20</a></li>
        <li><strong>Wardrobes with side units</strong> — a wardrobe plus drawer stack or open shelving in one run, so bags and folded stock sit outside the hanging space. <a href="products/xg-109.html">Model 109</a> · <a href="products/xg-110.html">110</a></li>
        <li><strong>Full-height multi-door runs</strong> — six- and seven-door wardrobes for wall-to-wall bedroom storage. <a href="products/xg-113.html">Model 113</a></li>
        <li><strong>Curved-front, handle-free</strong> — door edges curve back into the carcass, so the front carries no handles and no hard vertical lines. <a href="products/yg-arc.html">ARC-20</a></li>
      </ul>
      <p><a href="collections/wardrobes.html">See all 15 wardrobe models</a> with photographs and structure notes.</p>

      <h2>Dimensions buyers actually specify</h2>
      <p>Width 1.2 m to 2.4 m in standard steps, height to 2.4 m, depth quoted per model. Interiors are the usual point of customisation: hanging rail height, number of shelves, a drawer stack, a top box for seasonal storage. If your market sells by apartment bedroom size, tell us the widths you need and we confirm which are buildable without changing the carcass tooling.</p>

      <h2>Board and finish</h2>
      <p><strong>E1 grade board</strong> as standard, 18 mm multi-layer plywood carcass; E0 or CARB P2 confirmed in writing per order where the market requires it. Finishes include walnut, oak grain, cream and soft grey in melamine paper, PET or lacquer, matte or gloss. Door edges are banded, and handle-free designs use push-to-open or routed finger pulls.</p>

      <h2>OEM changes</h2>
      <p>Width and height changes, door count, interior layout, finish, hardware and carton marking. Send a drawing or a reference photo with the changes marked, and the drawing, board, finish and packing come back confirmed in writing before production. The full process is on the <a href="oem-odm.html">OEM &amp; ODM page</a>.</p>

      <h2>Packing and loading</h2>
      <p>Wardrobes ship flat-packed in cartons with corner boards and edge protection; long panels are packed with the door fronts protected separately. A 40HQ is the normal container for flat-packed cabinet volumes, and wardrobes mix with shoe cabinets and sideboards in the same load. Loading is photographed at our dock before the container leaves.</p>

      <h2>Price</h2>
      <p><strong>Price on request</strong> — quoted in writing against model, quantity, board grade and destination port. Trade terms are EXW, FOB or CIF, fixed in the quotation; shipments leave through Shenzhen, Nansha or Xiamen.</p>

      <h2>Next step</h2>
      <p>Send the widths and door counts you sell most, plus the finish direction. You get a written quotation, interior layout options and a loading plan.</p>
""",
)

# ---------------------------------------------------------------- 5
PAGES["furniture-factory-in-ganzhou"] = dict(
    title="Furniture Factory in Ganzhou, Jiangxi | Mu Lan Yun Furniture",
    desc="Our furniture factory in Ganzhou, Jiangxi, China: panel cutting, edge banding, CNC drilling, assembly, spray line, inspection, packing and container loading on one site.",
    label="Furniture Factory in Ganzhou",
    kicker="FACTORY · GANZHOU, JIANGXI",
    h1="One site, from panel to loaded container.",
    lead="Our workshop is in Ganzhou, Jiangxi, in southern China. Cutting, edge banding, drilling, assembly, finishing, inspection, packing and loading happen in the same building — which is why a repeat order can reuse the same drawing and finish instead of being re-sourced.",
    ogimg="assets/products/yg-km16.jpg",
    service="Furniture manufacturing in Ganzhou",
    prose="""
      <h2>Where we are</h2>
      <p>Ganzhou, Jiangxi Province, southern China. Containers are loaded at our own dock and trucked to a South China port — Shenzhen, Nansha or Xiamen, depending on carrier and destination. That routing is what makes both GCC and Southeast Asian lanes practical from an inland factory.</p>

      <h2>What runs in the workshop</h2>
      <ul>
        <li><strong>Panel cutting and edge banding</strong> — carcass and door panels cut to the drawing, edges banded before assembly.</li>
        <li><strong>CNC drilling</strong> — hinge, slide and dowel positions drilled on station, so hardware lines up across a run.</li>
        <li><strong>Assembly</strong> — carcasses squared and fitted, doors and drawers hung and adjusted.</li>
        <li><strong>Finishing</strong> — spray line for lacquer finishes; melamine and PET surfaces are pressed before cutting.</li>
        <li><strong>Inspection</strong> — pieces laid out and checked after finishing, before packing.</li>
        <li><strong>Packing and loading</strong> — flat-packed cartons with corner boards, marked to the buyer's instruction, loaded and photographed at the dock.</li>
      </ul>
      <p>The <a href="factory.html">factory page</a> shows the workstations in sequence.</p>

      <h2>Why the site matters to a buyer</h2>
      <p>Three practical consequences. Repeat orders hold their specification, because the drawing and board are the same. Problems are fixed inside the building — a panel, a hinge position, a finish batch — rather than negotiated with a third party. And loading is photographed before the container is sealed, so what you agreed is what leaves.</p>

      <h2>Visiting</h2>
      <p>Buyers are welcome to visit by appointment: see the line running, check a finish against your sample, and go through packing details on the floor. If a visit is not practical before a first order, we send workstation and loading photographs for the specific models you are quoting.</p>

      <h2>What we make here</h2>
      <p><a href="collections/shoe-cabinets.html">Shoe cabinets</a>, <a href="collections/display-sideboards.html">display sideboards</a>, <a href="collections/wardrobes.html">wardrobes</a>, <a href="collections/dressing-tables.html">dressing tables</a> and <a href="collections/desks-and-study.html">desks</a> — 42 published models in total, plus OEM work built to a buyer's drawing.</p>

      <h2>Who we build for</h2>
      <p>Importers, wholesalers and project suppliers in the GCC and Southeast Asia, plus buyers in other markets who need a factory that can hold a specification across repeat containers. Board is E1 grade as standard, with E0 or CARB P2 confirmed in writing per order where required.</p>

      <h2>Next step</h2>
      <p>Send the models you are sourcing, or a drawing for OEM work. You get a written quotation, packing detail and, where relevant, an invitation to visit.</p>
""",
)

# ---------------------------------------------------------------- 组装
def build_page(slug, d):
    """用 oem-odm.html 作外壳，替换 head 元信息、结构化数据、phero、正文、band"""
    h = BASE.read_text(encoding="utf-8")
    url = f"https://mulanyunfactory.com/{slug}.html"

    h = re.sub(r"<title>.*?</title>", f"<title>{d['title']}</title>", h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content=".*?">',
               f'<meta name="description" content="{d["desc"]}">', h, count=1, flags=re.S)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', h, count=1)

    # 第一段 JSON-LD（原 Service）→ Organization + 本页 Service
    org = json.dumps(ORG, ensure_ascii=False, indent=2)
    svc = json.dumps({
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": d["service"],
        "name": d["label"],
        "url": url,
        "description": d["desc"],
        "provider": ORG,
        "areaServed": ["AE", "SA", "QA", "KW", "OM", "PH", "MY", "VN"],
        "availableChannel": {"@type": "ServiceChannel", "serviceUrl": "https://mulanyunfactory.com/inquiry.html",
                             "availableLanguage": ["en", "zh"]},
    }, ensure_ascii=False, indent=2)
    blocks = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', h, re.S))
    assert len(blocks) >= 2, "模板结构化数据块数量异常"
    # 第 1 块 → Organization + Service（两个 script）
    h = (h[:blocks[0].start()]
         + '<script type="application/ld+json">\n' + svc + '\n</script>\n'
         + h[blocks[0].end():])
    # 重新定位第 2 块 → BreadcrumbList
    blocks = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', h, re.S))
    crumb_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://mulanyunfactory.com/"},
            {"@type": "ListItem", "position": 2, "name": d["label"], "item": url},
        ],
    }, ensure_ascii=False, indent=2)
    h = (h[:blocks[1].start()] + '<script type="application/ld+json">\n' + crumb_ld + '\n</script>'
         + h[blocks[1].end():])

    # OG
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{d["title"]}">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d["desc"]}">', h, count=1)
    h = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="https://mulanyunfactory.com/{d["ogimg"]}">', h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', h, count=1)

    # phero
    phero = re.search(r'<div class="phero">.*?</div>\s*</div>', h, re.S)
    new_phero = (f'<div class="phero">\n  <div class="wrap">\n'
                 f'    <div class="kicker">{d["kicker"]}</div>\n'
                 f'    <h1>{d["h1"]}</h1>\n    <p>{d["lead"]}</p>\n  </div>\n</div>')
    h = h[:phero.start()] + new_phero + h[phero.end():]

    # crumb + 正文：从 crumb 到该 section 结束
    start = h.find('<div class="crumb">')
    end = h.find("</section>", start)
    body = (f'<div class="crumb"><a href="index.html">Home</a> / {d["label"]}</div>\n\n'
            f'    <div class="prose">{d["prose"]}    </div>\n  </div>\n')
    h = h[:start] + body + h[end:]

    # band 文案（只换标题与说明，按钮沿用模板）
    bi = h.find('<div class="band">')
    bj = h.find('<footer', bi)
    band_html = h[bi:bj]
    band_html = re.sub(r'<h2>.*?</h2>', '<h2>Send your model list to quote</h2>', band_html, count=1, flags=re.S)
    band_html = re.sub(r'<p>.*?</p>',
                       '<p>Models, quantities and destination port — you get a written quotation, packing detail and a loading plan.</p>',
                       band_html, count=1, flags=re.S)
    h = h[:bi] + band_html + h[bj:]
    return h


def make_sitemap_html(pages):
    h = BASE.read_text(encoding="utf-8")
    rows = []
    for path, title, prio in pages:
        rows.append(f'      <li><a href="{path}">{title}</a></li>')
    # 从仓库实际文件重建清单
    return rows


def main():
    created = []
    for slug, d in PAGES.items():
        p = ROOT / f"{slug}.html"
        html = build_page(slug, d)
        p.write_text(html, encoding="utf-8")
        created.append(slug)

    # ---------- sitemap.html ----------
    groups = [
        ("Main pages", [("index.html", "Home"), ("collections.html", "All ranges"), ("about.html", "Company profile"),
                        ("factory.html", "Factory &amp; process"), ("oem-odm.html", "OEM &amp; ODM"),
                        ("faq.html", "FAQ"), ("inquiry.html", "Send an enquiry"), ("shipping.html", "Shipping &amp; payment"),
                        ("privacy.html", "Privacy policy")]),
        ("Ranges", [(f"collections/{s}.html", n) for s, n in [
            ("shoe-cabinets", "Shoe Cabinets"), ("display-sideboards", "Display Sideboards"),
            ("wardrobes", "Wardrobes"), ("dressing-tables", "Dressing Tables"), ("desks-and-study", "Desks &amp; Study")]]),
        ("Sourcing guides", [(f"{s}.html", d["label"]) for s, d in PAGES.items()]),
        ("Models", [(f"products/{p.name[:-5]}.html", p.name[:-5].upper()) for p in
                    sorted((ROOT / "products").glob("*.html"))]),
    ]
    lis = []
    for gname, items in groups:
        lis.append(f'      <h2>{gname}</h2>\n      <ul>')
        for href, title in items:
            lis.append(f'        <li><a href="{href}">{title}</a></li>')
        lis.append('      </ul>')
    prose = "\n".join(lis) + ('\n      <p>The XML version used by search engines is '
                              '<a href="sitemap.xml">sitemap.xml</a>; robots and indexers read that one.</p>')
    d = dict(title="Sitemap | Mu Lan Yun Furniture",
             desc="Every page on mulanyunfactory.com: main pages, furniture ranges, sourcing guides and the full model list.",
             label="Sitemap", kicker="SITEMAP",
             h1="Every page on this site.",
             lead="Main pages, the five furniture ranges, sourcing guides and all published models. If you are looking for a specific model, the ranges page filters by range and model code.",
             ogimg="assets/products/xg-9301.jpg", service="Furniture manufacturing",
             prose=prose + "\n")
    (ROOT / "sitemap.html").write_text(build_page("sitemap", d).replace(
        '<div class="crumb"><a href="index.html">Home</a> / Sitemap</div>',
        '<div class="crumb"><a href="index.html">Home</a> / Sitemap</div>'), encoding="utf-8")

    # ---------- 页脚：加 Sourcing guides 列 + Sitemap 链到 sitemap.html ----------
    guide_links = "".join(
        f'      <a href="{{p}}{s}.html">{d["label"]}</a>\n' for s, d in PAGES.items())
    all_pages = [p for p in ROOT.rglob("*.html") if "admin" not in p.parts]
    for p in all_pages:
        s = p.read_text(encoding="utf-8")
        o = s
        depth = len(p.relative_to(ROOT).parts) - 1
        pre = "../" * depth
        col = ('    <div class="fcol">\n      <div class="fh">Sourcing guides</div>\n'
               + guide_links.replace("{p}", pre) + '    </div>\n')
        if "Sourcing guides</div>" not in s and '<div class="copy">' in s:
            s = s.replace('    <div class="copy">', col + '    <div class="copy">', 1)
        s = s.replace(f'<a href="{pre}sitemap.xml">Sitemap</a>', f'<a href="{pre}sitemap.html">Sitemap</a>')
        if s != o:
            p.write_text(s, encoding="utf-8")

    # ---------- sitemap.xml 追加 ----------
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    add = []
    for slug in list(PAGES) + ["sitemap"]:
        loc = f"https://mulanyunfactory.com/{slug}.html"
        if loc not in sm:
            add.append(f'  <url><loc>{loc}</loc><lastmod>2026-12-26</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>')
    if add:
        sm = sm.replace("</urlset>", "\n".join(add) + "\n</urlset>")
        (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")

    # ---------- 首页 / collections LCP preload ----------
    for f in ["index.html", "collections.html"]:
        p = ROOT / f
        s = p.read_text(encoding="utf-8")
        if 'rel="preload" as="image"' in s:
            continue
        m = re.search(r'<img src="(?:https://mulanyunfactory\.com/)?(assets/products/[^"]+)"[^>]*>', s)
        src = m.group(1)
        sm2 = re.search(r'srcset="([^"]+)"', s[max(0, m.start() - 600):m.end()])
        srcset = sm2.group(1).replace("https://mulanyunfactory.com/", "") if sm2 else ""
        sizes = re.search(r'sizes="([^"]+)"', s[max(0, m.start() - 600):m.end()])
        pre = f'<link rel="preload" as="image" href="{src}"'
        if srcset:
            pre += f' imagesrcset="{srcset}"'
        if sizes:
            pre += f' imagesizes="{sizes.group(1)}"'
        pre += '>'
        s = s.replace('<link rel="stylesheet" href="assets/style.css">',
                      '<link rel="stylesheet" href="assets/style.css">\n' + pre, 1)
        p.write_text(s, encoding="utf-8")

    # ---------- 自检 ----------
    problems = []
    for slug in list(PAGES) + ["sitemap"]:
        p = ROOT / f"{slug}.html"
        s = p.read_text(encoding="utf-8")
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                json.loads(m.group(1))
            except Exception as e:
                problems.append(f"{slug}: JSON-LD {e}")
        for bad in ["USD 100", "price\": \"100", "ISO 9001", "CE certified", "since 19", "since 20"]:
            if bad in s:
                problems.append(f"{slug}: 含禁用表述 {bad}")
        if '<h1>' not in s:
            problems.append(f"{slug}: 缺 h1")
        if s.count('class="fcol"') < 4:
            problems.append(f"{slug}: 页脚列数 {s.count('class=\"fcol\"')}")
    smx = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    print("sitemap.xml url 数:", smx.count("<url>"))
    print("problems:", problems if problems else "none")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
