"""One-off site optimisation: catalogue filter, form CTA, mobile WhatsApp fab."""
import re
import pathlib
import sys

WA = "8618970741194"
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

CSS_BLOCK = """

/* ---- catalogue filter + mobile whatsapp (v3) ---- */
.chips{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:0 0 22px}
.chip{border:1px solid #e0e6ee;background:#fff;color:#0d2340;padding:9px 16px;border-radius:40px;font:inherit;font-size:13.5px;font-weight:600;cursor:pointer}
.chip span{color:#6b7889;font-weight:500}
.chip:hover{border-color:#0d2340}
.chip.is-on{background:#0d2340;border-color:#0d2340;color:#fff}
.chip.is-on span{color:rgba(255,255,255,.72)}
.sorter{margin-left:auto;display:flex;align-items:center;gap:8px;font-size:13px;color:#6b7889}
.sorter select{padding:8px 10px;border:1px solid #e0e6ee;border-radius:3px;font:inherit;font-size:13px;color:#0d2340;background:#fff}
.gridcount{font-size:13px;color:#6b7889;margin:0 0 18px}
.card[hidden]{display:none}
.floatwa{position:fixed;right:18px;bottom:18px;z-index:60;width:56px;height:56px;border-radius:50%;background:#25D366;display:none;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(0,0,0,.22)}
.floatwa svg{width:30px;height:30px;fill:#fff}
@media(max-width:860px){.floatwa{display:flex}.sorter{margin-left:0;width:100%}}
"""

GRID_SECTION = """
<section>
  <div class="wrap">
    <div class="sec-head">
      <div><h2>All models</h2><p>Every model currently in production. Filter by range or sort by model.</p></div>
      <p>@@TOTAL@@ models</p>
    </div>
    <div class="chips" id="chips">
      <button class="chip is-on" data-cat="all">All <span>@@TOTAL@@</span></button>
      <button class="chip" data-cat="shoe">Shoe cabinets <span>@@SHOE@@</span></button>
      <button class="chip" data-cat="sideboard">Display sideboards <span>@@SIDE@@</span></button>
      <div class="sorter">
        <label for="sortSel">Sort</label>
        <select id="sortSel">
          <option value="az">Model A - Z</option>
          <option value="za">Model Z - A</option>
        </select>
      </div>
    </div>
    <p class="gridcount" id="gridcount">Showing @@TOTAL@@ of @@TOTAL@@</p>
    <div class="grid" id="allGrid">
@@GRID@@
    </div>
  </div>
</section>
<script>
(function(){
  var grid=document.getElementById('allGrid');
  if(!grid) return;
  var cards=[].slice.call(grid.children);
  var chips=[].slice.call(document.querySelectorAll('#chips .chip'));
  var cnt=document.getElementById('gridcount');
  var cur='all';
  function apply(){
    var shown=0;
    cards.forEach(function(c){
      var ok=(cur==='all'||c.getAttribute('data-cat')===cur);
      c.hidden=!ok;
      if(ok) shown++;
    });
    if(cnt) cnt.textContent='Showing '+shown+' of '+cards.length;
  }
  chips.forEach(function(b){
    b.addEventListener('click',function(){
      cur=b.getAttribute('data-cat');
      chips.forEach(function(x){x.classList.remove('is-on');});
      b.classList.add('is-on');
      apply();
    });
  });
  var sel=document.getElementById('sortSel');
  if(sel) sel.addEventListener('change',function(){
    var rev=sel.value==='za';
    cards.slice().sort(function(a,b){
      var x=a.getAttribute('data-sku')||'', y=b.getAttribute('data-sku')||'';
      return rev? y.localeCompare(x) : x.localeCompare(y);
    }).forEach(function(c){grid.appendChild(c);});
    apply();
  });
})();
</script>
"""

FAB = ('<a class="floatwa" href="https://wa.me/' + WA +
       '?text=Hello%20Mu%20Lan%20Yun%2C%20I%20would%20like%20a%20quotation." target="_blank" rel="noopener" aria-label="Chat on WhatsApp">'
       '<svg viewBox="0 0 24 24"><path d="M17.5 14.4c-.3-.2-1.7-.9-2-1-.3-.1-.5-.2-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6.1-.1.3-.4.5-.6.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5 0-.2-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.2 5 4.4 3 1.3 3 1 3.6.9.6-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3M12 2a10 10 0 0 0-8.6 15L2 22l5.1-1.3A10 10 0 1 0 12 2z"/></svg></a>')


def cat_of(slug):
    return "sideboard" if slug == "xg-20" else "shoe"


def main():
    css = ROOT / "assets" / "style.css"
    s = css.read_text(encoding="utf-8")
    if ".chips{" not in s:
        css.write_text(s + CSS_BLOCK, encoding="utf-8")
        print("css: appended")

    idx = (ROOT / "index.html").read_text(encoding="utf-8")
    cards = {}
    for m in re.finditer(r'<a class="card" href="products/([\w-]+)\.html">.*?</div>\s*</a>', idx, re.S):
        cards[m.group(1)] = m.group(0)
    print("cards found:", len(cards))

    blocks, n_shoe, n_side = [], 0, 0
    for slug, block in cards.items():
        c = cat_of(slug)
        if c == "sideboard":
            n_side += 1
        else:
            n_shoe += 1
        blocks.append(block.replace('class="card"',
                                    'class="card" data-cat="%s" data-sku="%s"' % (c, slug.upper()), 1))
    total = len(blocks)

    col = ROOT / "collections.html"
    cs = col.read_text(encoding="utf-8")
    if 'id="allGrid"' not in cs:
        section = (GRID_SECTION
                   .replace("@@GRID@@", "\n".join(blocks))
                   .replace("@@TOTAL@@", str(total))
                   .replace("@@SHOE@@", str(n_shoe))
                   .replace("@@SIDE@@", str(n_side)))
        col.write_text(cs.replace("</body>", section + "\n</body>", 1), encoding="utf-8")
        print("collections: grid added", total)

    prods = ROOT / "products"
    if prods.exists():
        for p in sorted(prods.glob("*.html")):
            s = p.read_text(encoding="utf-8")
            if "Use the enquiry form" in s:
                continue
            m = re.search(r"<tr><th>Model</th><td>([^<]+)</td></tr>", s)
            model = m.group(1).strip() if m else p.stem.upper()
            m2 = re.search(r'<a class="btn primary" href="https://wa\.me/[^"]+"[^>]*>Request spec sheet &amp; price</a>', s)
            if not m2:
                print("cta pattern miss:", p.name)
                continue
            add = (m2.group(0) + '\n      <a class="btn" href="../inquiry.html?model=' + model +
                   '" style="border:1px solid #e0e6ee;color:#0d2340;margin-left:10px">Use the enquiry form</a>')
            p.write_text(s.replace(m2.group(0), add, 1), encoding="utf-8")
            print("cta:", p.name, model)

    for path in sorted(ROOT.rglob("*.html")):
        rel = path.as_posix()
        if rel.startswith(".github"):
            continue
        s = path.read_text(encoding="utf-8")
        if "floatwa" in s:
            continue
        path.write_text(s.replace("</body>", FAB + "\n</body>", 1), encoding="utf-8")
        print("fab:", rel)


if __name__ == "__main__":
    main()
