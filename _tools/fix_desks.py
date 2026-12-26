#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给 desks-and-study 分类页补一段说明（避免 1 个型号的薄页面）"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
p = ROOT / "collections" / "desks-and-study.html"
h = p.read_text(encoding="utf-8")
NOTE = '''    <p class="note" style="margin-top:26px">This range is built as one-piece home-office furniture: a writing top, a locking centre drawer and a three-drawer stack, finished in the same board and finish system as the wardrobes and shoe cabinets, so an office and a bedroom can ship in one container. Other desk layouts &mdash; straight, L-shaped, with a hutch or a side return &mdash; are made to a buyer&rsquo;s request under OEM; send the drawing or a reference photo and the sizes come back confirmed in writing. Priced on request, per order.</p>
'''
anchor = "      </a>\n</div>\n  </div>\n</section>"
if "This range is built as one-piece home-office furniture" not in h:
    assert anchor in h, "锚点未命中"
    h = h.replace(anchor, "      </a>\n</div>\n" + NOTE + "  </div>\n</section>", 1)
    p.write_text(h, encoding="utf-8")
print("desks note:", "inserted" if "home-office furniture" in h else "missing")
