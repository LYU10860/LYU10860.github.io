#!/usr/bin/env python3
"""Set panel grade wording on the site: E1 is the standard build, E0 on request.

Idempotent: running twice changes nothing the second time.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FAQ_NEW = (
    "E1 is our standard production grade — the boards we build with by default are "
    "E1 formaldehyde class. If your market or your customer asks for E0 (or CARB P2 "
    "for North America), raise it at quotation stage: we confirm the grade in writing "
    "for that order, because panel supply and price differ by grade."
)

SHIP_NEW = (
    '<li><strong>All GCC markets</strong> — standard production is E1 grade board. '
    'If your customs or your customer requires E0, say so at quotation stage: the panel '
    'grade and its source are fixed in the spec sheet before production, because supply '
    'and price differ by grade.</li>'
)

PANEL_CELL = (
    "<tr><th>Panel</th><td>E1 grade board as standard; E0 on request, "
    "confirmed on quotation</td></tr>"
)

changed = []
skipped = []


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def fix_faq():
    path = os.path.join(ROOT, "faq.html")
    if not os.path.exists(path):
        return
    html = read(path)
    anchor = "<h3>Can you supply E1 or E0 board?</h3>"
    if FAQ_NEW[:60] in html:
        skipped.append("faq.html")
        return
    i = html.find(anchor)
    if i == -1:
        skipped.append("faq.html (anchor missing)")
        return
    start = html.find("<p>", i)
    end = html.find("</p>", start)
    if start == -1 or end == -1:
        skipped.append("faq.html (paragraph missing)")
        return
    html = html[:start] + "<p>" + FAQ_NEW + html[end:]
    write(path, html)
    changed.append("faq.html")


def fix_shipping():
    path = os.path.join(ROOT, "shipping.html")
    if not os.path.exists(path):
        return
    html = read(path)
    if "standard production is E1 grade board" in html:
        skipped.append("shipping.html")
        return
    pattern = re.compile(r"<li><strong>All GCC markets</strong>.*?</li>", re.S)
    if not pattern.search(html):
        skipped.append("shipping.html (bullet missing)")
        return
    html = pattern.sub(lambda m: SHIP_NEW, html, count=1)
    write(path, html)
    changed.append("shipping.html")


def fix_products():
    for path in sorted(glob.glob(os.path.join(ROOT, "products", "*.html"))):
        html = read(path)
        name = os.path.relpath(path, ROOT)
        if "<th>Panel</th>" in html:
            skipped.append(name)
            continue
        lines = html.split("\n")
        out = []
        done = False
        for line in lines:
            out.append(line)
            if not done and "<th>Finish</th>" in line:
                indent = line[: len(line) - len(line.lstrip())]
                out.append(indent + PANEL_CELL)
                done = True
        if not done:
            skipped.append(name + " (finish row missing)")
            continue
        write(path, "\n".join(out))
        changed.append(name)


def main():
    fix_faq()
    fix_shipping()
    fix_products()
    print("changed:", len(changed))
    for c in changed:
        print("  +", c)
    if skipped:
        print("skipped:", len(skipped))
        for s in skipped:
            print("  -", s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
