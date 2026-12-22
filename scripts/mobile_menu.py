#!/usr/bin/env python3
"""Add a mobile side-menu (hamburger) with company/content links to every page."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_PATH = os.path.join(ROOT, "assets", "style.css")
MARK = "/* mobile drawer v1 */"

CSS = """
/* mobile drawer v1 */
.mburger{display:none;flex-direction:column;justify-content:center;gap:4px;width:34px;height:34px;cursor:pointer;margin-right:4px;flex:0 0 auto}
.mburger i{display:block;width:20px;height:2px;background:#fff;border-radius:1px}
.mcb{position:absolute;opacity:0;pointer-events:none;width:0;height:0}
.mdrawer{position:fixed;top:0;left:0;bottom:0;width:84vw;max-width:340px;background:#0f2440;color:#fff;z-index:90;display:flex;flex-direction:column;transform:translateX(-102%);transition:transform .26s ease;box-shadow:0 0 40px rgba(0,0,0,.35)}
.mcb:checked ~ .mdrawer{transform:translateX(0)}
.mscrim{position:fixed;top:0;left:0;right:0;bottom:0;background:rgba(6,14,24,.5);z-index:80;opacity:0;pointer-events:none;transition:opacity .26s ease}
.mcb:checked ~ .mscrim{opacity:1;pointer-events:auto}
.mdrawer-top{display:flex;align-items:center;justify-content:space-between;padding:16px 20px;border-bottom:1px solid rgba(255,255,255,.12);font-size:11px;letter-spacing:.14em;color:#c3cedd}
.mclose{width:34px;height:34px;display:flex;align-items:center;justify-content:center;font-size:22px;line-height:1;cursor:pointer;color:#fff;background:none}
.mdrawer nav{flex:1;overflow:auto;padding:6px 0}
.mdrawer ul{list-style:none;margin:0;padding:0}
.mdrawer li a{display:block;padding:15px 22px;color:#e8eef6;font-size:16px;border-bottom:1px solid rgba(255,255,255,.07)}
.mdrawer li a:active{background:rgba(255,255,255,.06)}
.mdrawer-foot{padding:16px 20px 24px;border-top:1px solid rgba(255,255,255,.12)}
.mdrawer-foot .mwa{display:block;text-align:center;background:var(--orange);color:#fff;padding:12px;border-radius:3px;font-weight:600;font-size:15px}
.mdrawer-foot p{margin:12px 0 0;font-size:12px;color:#8ea0b5;text-align:center}
@media(min-width:861px){.mburger,.mdrawer,.mscrim{display:none}}
@media(max-width:860px){
  .brand{font-size:11px;letter-spacing:.02em;gap:8px}
  .brand .mark{width:24px;height:24px;font-size:10px}
  .nav{gap:8px}
  .nav ul{display:none}
  .nav .cta{padding:8px 12px;font-size:13px}
  .mburger{display:flex}
}
"""

ITEMS = [
    ("Home", "index.html"),
    ("Company profile", "about.html"),
    ("Products", "collections.html"),
    ("Our culture", "about.html#culture"),
    ("Service &amp; support", "faq.html"),
    ("Contact us", "inquiry.html"),
]

BURGER = '<label class="mburger" for="mdrawer" aria-label="Open menu"><i></i><i></i><i></i></label>'

WA = "https://wa.me/8618970741194?text=Hello%20Mu%20Lan%20Yun%2C%20I%20am%20interested%20in%20your%20furniture."


def drawer(prefix):
    lis = "\n".join(
        '      <li><a href="%s%s">%s</a></li>' % (prefix, href, label)
        for label, href in ITEMS
    )
    return (
        '<input type="checkbox" id="mdrawer" class="mcb" aria-hidden="true">\n'
        '<label class="mscrim" for="mdrawer" aria-hidden="true"></label>\n'
        '<aside class="mdrawer" aria-label="Site menu">\n'
        '  <div class="mdrawer-top"><span>MU LAN YUN FURNITURE</span>'
        '<label class="mclose" for="mdrawer" aria-label="Close">\u00d7</label></div>\n'
        '  <nav><ul>\n%s\n  </ul></nav>\n'
        '  <div class="mdrawer-foot">\n'
        '    <a class="mwa" href="%s" target="_blank" rel="noopener">Chat on WhatsApp</a>\n'
        '    <p>Ganzhou, Jiangxi, China</p>\n'
        '  </div>\n'
        '</aside>\n' % (lis, WA)
    )


changed = []

css = open(CSS_PATH, encoding="utf-8").read()
if MARK not in css:
    open(CSS_PATH, "w", encoding="utf-8").write(css.rstrip() + "\n" + CSS)
    changed.append("assets/style.css")

for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in (".git", "scripts")]
    for fn in filenames:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(dirpath, fn)
        relp = os.path.relpath(p, ROOT).replace(os.sep, "/")
        prefix = "../" * relp.count("/")
        h = open(p, encoding="utf-8").read()
        orig = h

        if 'id="mdrawer"' not in h:
            h = h.replace('<div class="wrap nav">', '<div class="wrap nav">' + BURGER, 1)
            h = h.replace("</body>", drawer(prefix) + "</body>", 1)

        h = re.sub(r'\s*<li><a href="(?:\.\./)*index\.html#factory">Factory</a></li>', "", h)

        if relp == "about.html":
            h = h.replace('<h2>How we work with buyers</h2>', '<h2 id="culture">How we work with buyers</h2>')

        if h != orig:
            open(p, "w", encoding="utf-8").write(h)
            changed.append(relp)

print("changed:", changed)
