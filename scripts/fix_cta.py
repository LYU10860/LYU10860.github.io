"""Add secondary enquiry-form CTA on product pages (robust matcher) + debug log."""
import re
import pathlib

ROOT = pathlib.Path(".")
out = []

for p in sorted((ROOT / "products").glob("*.html")):
    s = p.read_text(encoding="utf-8")
    if "Use the enquiry form" in s:
        out.append("%s: already" % p.name)
        continue
    m = re.search(r"<tr><th>Model</th><td>([^<]+)</td></tr>", s)
    model = m.group(1).strip() if m else p.stem.upper().replace("XG", "XG")
    m2 = re.search(r'<a[^>]*>[^<]*Request spec sheet[^<]*</a>', s)
    if not m2:
        out.append("%s: NO MATCH (text present=%s)" % (p.name, "Request spec sheet" in s))
        continue
    add = (m2.group(0) +
           '\n      <a class="btn" href="../inquiry.html?model=' + model +
           '" style="border:1px solid #e0e6ee;color:#0d2340;margin-left:10px">Use the enquiry form</a>')
    p.write_text(s.replace(m2.group(0), add, 1), encoding="utf-8")
    out.append("%s: ok %s" % (p.name, model))

(ROOT / "cta-debug.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
