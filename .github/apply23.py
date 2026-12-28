import os, re, glob, sys

root = sys.argv[1] if len(sys.argv) > 1 else '.'
log = []

# 1) collections/tv-stands.html: card + ItemList item 22 + count text
p = os.path.join(root, 'collections', 'tv-stands.html')
h = open(p, encoding='utf-8').read()
if 'products/yc10-tv.html' in h:
    log.append('collection: already has yc10-tv, skip')
else:
    card = (
        '<a class="card" href="../products/yc10-tv.html">\n'
        '        <div class="ph"><picture><source type="image/webp" sizes="(max-width:700px) 46vw, 300px" '
        'srcset="../assets/products/yc10-tv-400.webp 400w, ../assets/products/yc10-tv.webp 900w">'
        '<img src="../assets/products/yc10-tv-400.webp" alt="YC10-TV TV Stand" loading="lazy" width="900" height="900" decoding="async"></picture></div>\n'
        '        <div class="body">\n'
        '          <div class="sku">MODEL YC10-TV &middot; TV Stand</div>\n'
        '          <h3>YC10-TV TV Stand</h3>\n'
        '          <p>Low media console for TV and storage. Board grade, finish and dimensions are confirmed in the written quotation.</p>\n'
        '          <div class="more">Request price</div>\n'
        '        </div>\n'
        '      </a>\n'
    )
    anchor = '<a class="card" href="../products/tv-10.html">'
    i = h.find(anchor)
    if i < 0:
        raise SystemExit('collection: anchor tv-10 card not found')
    j = h.find('</a>', i) + len('</a>')
    j = h.find('\n', j) + 1
    h = h[:j] + card + h[j:]

    k = h.find('"@type": "ItemList"')
    if k < 0:
        raise SystemExit('collection: ItemList not found')
    end = h.find('\n  ]', k)
    add = (',\n    {\n      "@type": "ListItem",\n      "position": 22,\n'
           '      "name": "YC10-TV TV Stand",\n'
           '      "url": "https://mulanyunfactory.com/products/yc10-tv.html"\n    }')
    h = h[:end] + add + h[end:]
    h = re.sub(r'"numberOfItems":\s*21\b', '"numberOfItems": 22', h, count=1)

    a = h.count('sold alone or as coffee-table sets. 21 models')
    h = h.replace('sold alone or as coffee-table sets. 21 models',
                  'sold alone or as coffee-table sets. 22 models')
    b = h.count('TV Stands &amp; Consoles</b><i>21 models</i>')
    h = h.replace('TV Stands &amp; Consoles</b><i>21 models</i>',
                  'TV Stands &amp; Consoles</b><i>22 models</i>')
    c = h.count('<h2>21 models</h2>')
    h = h.replace('<h2>21 models</h2>', '<h2>22 models</h2>')
    open(p, 'w', encoding='utf-8', newline='').write(h)
    log.append('collection: card + ItemList#22 + numberOfItems 22 (meta %d, teaser %d, h2 %d)' % (a, b, c))

# 2) sitemap
sp = os.path.join(root, 'sitemap.xml')
s = open(sp, encoding='utf-8').read()
if 'products/yc10-tv.html' in s:
    log.append('sitemap: already present, skip')
else:
    m = re.search(r'^.*<loc>https://mulanyunfactory\.com/products/yc10\.html</loc>.*$', s, re.M)
    if not m:
        raise SystemExit('sitemap: yc10 line not found')
    line = ('<url><loc>https://mulanyunfactory.com/products/yc10-tv.html</loc><lastmod>2026-12-28</lastmod>'
            '<changefreq>monthly</changefreq><priority>0.7</priority>'
            '<image:image><image:loc>https://mulanyunfactory.com/assets/products/yc10-tv.jpg</image:loc>'
            '<image:title>YC10-TV TV Stand</image:title></image:image></url>')
    s = s[:m.end()] + '\n' + line + s[m.end():]
    open(sp, 'w', encoding='utf-8', newline='').write(s)
    log.append('sitemap: inserted, product urls now %d' % len(re.findall(r'<loc>https://mulanyunfactory\.com/products/', s)))

# 3) site-wide model count 205 -> 206
n_files = n_hits = 0
for f in glob.glob(os.path.join(root, '**', '*.html'), recursive=True):
    t = open(f, encoding='utf-8').read()
    if '205 models' in t:
        cnt = t.count('205 models')
        open(f, 'w', encoding='utf-8', newline='').write(t.replace('205 models', '206 models'))
        n_files += 1
        n_hits += cnt
log.append('count: 205 models -> 206 in %d files / %d occurrences' % (n_files, n_hits))

print('\n'.join(log))
