const OWNER = 'LYU10860';
const REPO = 'LYU10860.github.io';
const BRANCH = 'main';
const SITE = 'https://mulanyunfactory.com';
const ALLOWED = [/^products\//, /^assets\/products\//, /^collections\//, /^sitemap\.xml$/];

const COLLECTIONS = {
  'shoe-cabinets': { label: 'Shoe Cabinets', type: 'Shoe Cabinet' },
  'display-sideboards': { label: 'Display Sideboards', type: 'Sideboard' },
  'wardrobes': { label: 'Wardrobes', type: 'Wardrobe' },
  'dressing-tables': { label: 'Dressing Tables', type: 'Dressing Table' },
  'desks-and-study': { label: 'Desks & Study', type: 'Desk' }
};

let token = localStorage.getItem('mlf_pat') || '';
const el = (id) => document.getElementById(id);

/* ---------- base64 helpers ---------- */
function b64encodeUtf8(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = '';
  for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
  return btoa(bin);
}
function b64decodeUtf8(b64) {
  const bin = atob(b64.replace(/\s/g, ''));
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return new TextDecoder().decode(bytes);
}
function bytesToB64(u8) {
  let bin = '';
  for (let i = 0; i < u8.length; i++) bin += String.fromCharCode(u8[i]);
  return btoa(bin);
}

/* ---------- github api ---------- */
async function gh(path, opts = {}) {
  const res = await fetch('https://api.github.com' + path, Object.assign({
    headers: {
      'Authorization': 'Bearer ' + token,
      'Accept': 'application/vnd.github+json',
      'X-GitHub-Api-Version': '2022-11-28'
    }
  }, opts));
  return res;
}
async function getFile(path) {
  const res = await gh(`/repos/${OWNER}/${REPO}/contents/${path}?ref=${BRANCH}`);
  if (!res.ok) throw new Error(`读取失败 ${path}: ${res.status}`);
  const j = await res.json();
  return { text: b64decodeUtf8(j.content), sha: j.sha };
}
async function getSha(path) {
  try {
    const res = await gh(`/repos/${OWNER}/${REPO}/contents/${path}?ref=${BRANCH}`);
    if (res.ok) return (await res.json()).sha;
  } catch (e) { }
  return null;
}
function guard(path) {
  if (!ALLOWED.some((re) => re.test(path))) throw new Error('禁止写入该路径: ' + path);
}
async function putFile(path, content, message) {
  guard(path);
  const sha = await getSha(path);
  const body = { message, content, branch: BRANCH };
  if (sha) body.sha = sha;
  const res = await gh(`/repos/${OWNER}/${REPO}/contents/${path}`, {
    method: 'PUT', body: JSON.stringify(body)
  });
  if (!res.ok) {
    let msg = res.status;
    try { msg = (await res.json()).message; } catch (e) { }
    throw new Error(`写入失败 ${path}: ${msg}`);
  }
  return (await res.json()).commit.sha.slice(0, 7);
}
const putText = (path, text, msg) => putFile(path, b64encodeUtf8(text), msg);
const putBytes = (path, u8, msg) => putFile(path, bytesToB64(u8), msg);

/* ---------- status ---------- */
function status(msg, kind) {
  const box = el('status');
  box.className = 'status ' + (kind || '');
  box.textContent = msg;
  box.style.display = 'block';
}
function clearStatus() { el('status').style.display = 'none'; }

/* ---------- login ---------- */
async function checkToken() {
  if (!token) return status('还没有填写令牌。', 'warn');
  const res = await gh('/repos/' + OWNER + '/' + REPO);
  if (!res.ok) return status('令牌无效，或没有这个仓库的访问权限（HTTP ' + res.status + '）。', 'err');
  const j = await res.json();
  const perms = j.permissions || {};
  status(`已连接 ${j.full_name}（${perms.push ? '可写' : '只读'}）· 默认分支 ${j.default_branch}`, perms.push ? 'ok' : 'warn');
  el('loginBox').classList.add('done');
  el('app').style.display = 'block';
  loadProducts();
}

el('saveToken').onclick = () => {
  const v = el('tokenInput').value.trim();
  if (!v) return status('请粘贴令牌。', 'warn');
  token = v;
  localStorage.setItem('mlf_pat', v);
  el('tokenInput').value = '';
  checkToken();
};
el('forgetToken').onclick = () => {
  localStorage.removeItem('mlf_pat');
  token = '';
  el('app').style.display = 'none';
  el('loginBox').classList.remove('done');
  status('已从这台设备清除令牌。', 'warn');
};

/* ---------- 产品列表 ---------- */
async function loadProducts() {
  const res = await gh(`/repos/${OWNER}/${REPO}/git/trees/${BRANCH}?recursive=1`);
  if (!res.ok) return status('读取仓库目录失败（HTTP ' + res.status + '）。', 'err');
  const tree = (await res.json()).tree || [];
  const pages = tree.filter((t) => /^products\/[^/]+\.html$/.test(t.path)).map((t) => t.path.split('/')[1].replace('.html', ''));
  const rows = pages.map((slug) => `<tr>
      <td><img class="thumb" src="${SITE}/assets/products/${slug}.jpg?t=${Date.now()}" onerror="this.style.opacity=.25"></td>
      <td class="mono">${slug}</td>
      <td><span class="pending" data-slug="${slug}">读取中…</span></td>
      <td class="actions">
        <button class="mini" data-edit="${slug}">编辑</button>
        <a class="mini ghost" target="_blank" href="${SITE}/products/${slug}.html">查看</a>
      </td>
    </tr>`).join('');
  el('plist').innerHTML = `<table class="tbl"><thead><tr><th>图</th><th>文件名</th><th>标题</th><th></th></tr></thead><tbody>${rows}</tbody></table>`;
  el('count').textContent = pages.length + ' 个产品页';
  // 逐个读标题（并行但限流，先读前若干；其余懒加载）
  pages.forEach((slug) => fillTitle(slug));
  document.querySelectorAll('[data-edit]').forEach((b) => {
    b.onclick = () => openEditor(b.dataset.edit);
  });
}
async function fillTitle(slug, tries = 0) {
  const node = document.querySelector(`.pending[data-slug="${slug}"]`);
  if (!node) return;
  try {
    const res = await gh(`/repos/${OWNER}/${REPO}/contents/products/${slug}.html?ref=${BRANCH}`);
    if (!res.ok) throw new Error(res.status);
    const j = await res.json();
    const html = b64decodeUtf8(j.content);
    const h1 = (/<h1>([\s\S]*?)<\/h1>/.exec(html) || [, ''])[1].replace(/<[^>]+>/g, '');
    node.outerHTML = `<span class="ti" data-edit="${slug}">${h1 || '(无标题)'}</span>`;
    document.querySelectorAll('[data-edit="' + slug + '"]').forEach((n) => { n.onclick = () => openEditor(slug); });
  } catch (e) {
    if (tries < 2) return setTimeout(() => fillTitle(slug, tries + 1), 800);
    node.textContent = '读取失败，可点"编辑"重试';
  }
}

/* ---------- 页面解析 / 回写 ---------- */
function parsePage(html) {
  const h1 = (/<h1>([\s\S]*?)<\/h1>/.exec(html) || [, ''])[1];
  const sub = (/<p class="sub">([\s\S]*?)<\/p>/.exec(html) || [, ''])[1];
  const shotImg = (/<div class="shot"><img src="([^"]+)"/.exec(html) || [, ''])[1];
  const spec = {};
  for (const m of html.matchAll(/<tr><th>([^<]+)<\/th><td>([\s\S]*?)<\/td><\/tr>/g)) {
    spec[m[1].replace(/&amp;/g, '&').trim()] = m[2].replace(/<[^>]+>/g, '').trim();
  }
  const price = (spec['Price'] || '').match(/USD\s*([0-9.]+)/);
  return { h1, sub, shotImg, spec, price: price ? price[1] : '' };
}
function setSpecCell(html, key, value) {
  const esc = key.replace('&', '&amp;');
  const re = new RegExp('<tr><th>' + esc.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '</th><td>[\\s\\S]*?</td></tr>');
  return html.replace(re, `<tr><th>${esc}</th><td>${value}</td></tr>`);
}

/* ---------- 编辑器 ---------- */
let editing = null;
async function openEditor(slug) {
  clearStatus();
  el('editor').style.display = 'block';
  el('editorTitle').textContent = '编辑 ' + slug;
  el('editorBody').innerHTML = '<p class="muted">读取中…</p>';
  el('editor').dataset.slug = slug;
  try {
    const { text } = await getFile('products/' + slug + '.html');
    editing = { slug, html: text, data: parsePage(text) };
    const d = editing.data;
    el('editorBody').innerHTML = `
      <label>产品标题（H1）<input id="e_h1" value="${escAttr(d.h1)}"></label>
      <label>一句话简介（页面副标题）<textarea id="e_sub" rows="3">${escHtml(d.sub)}</textarea></label>
      <div class="row2">
        <label>型号<input id="e_model" value="${escAttr(d.spec['Model'] || '')}"></label>
        <label>价格 USD / 件<input id="e_price" value="${escAttr(d.price)}"></label>
      </div>
      <label>类型<input id="e_type" value="${escAttr(d.spec['Type'] || '')}"></label>
      <label>结构 / 布局<input id="e_layout" value="${escAttr(d.spec['Layout'] || '')}"></label>
      <label>饰面<input id="e_finish" value="${escAttr(d.spec['Finish'] || '')}"></label>
      <label>尺寸<input id="e_size" value="${escAttr(d.spec['Size'] || '')}"></label>
      <label>换主图（可选，JPG/PNG，自动压到 900 宽）<input id="e_img" type="file" accept="image/*"></label>
      <div class="btns">
        <button id="e_save" class="primary">保存并上线</button>
        <button id="e_cancel" class="ghost">取消</button>
      </div>`;
    el('e_cancel').onclick = closeEditor;
    el('e_save').onclick = saveEdit;
  } catch (e) {
    el('editorBody').innerHTML = '<p class="err">' + e.message + '</p>';
  }
}
function closeEditor() { el('editor').style.display = 'none'; editing = null; }

async function saveEdit() {
  if (!editing) return;
  const { slug, html } = editing;
  let out = html;
  const h1 = el('e_h1').value.trim();
  const sub = el('e_sub').value.trim();
  const model = el('e_model').value.trim();
  const price = el('e_price').value.trim();
  const cells = { Type: el('e_type').value.trim(), Layout: el('e_layout').value.trim(), Finish: el('e_finish').value.trim(), Size: el('e_size').value.trim() };

  const orig = editing.data;
  if (h1 && h1 !== orig.h1) out = out.replace(/<h1>[\s\S]*?<\/h1>/, '<h1>' + escHtml(h1) + '</h1>');
  if (sub && sub !== orig.sub) out = out.replace(/<p class="sub">[\s\S]*?<\/p>/, '<p class="sub">' + escHtml(sub) + '</p>');
  if (h1 && h1 !== orig.h1) out = out.replace(/<title>[\s\S]*?<\/title>/, '<title>' + escHtml(h1) + ' | Mu Lan Yun Furniture</title>');
  if (sub && sub !== orig.sub) out = out.replace(/<meta name="description" content="[^"]*">/, '<meta name="description" content="' + escAttr(sub) + '">');
  if (h1 && h1 !== orig.h1) out = out.replace(/<meta property="og:title" content="[^"]*">/, '<meta property="og:title" content="' + escAttr(h1) + ' | Mu Lan Yun Furniture">');
  if (sub && sub !== orig.sub) out = out.replace(/<meta property="og:description" content="[^"]*">/, '<meta property="og:description" content="' + escAttr(sub) + '">');
  if (model && model !== orig.spec['Model']) out = setSpecCell(out, 'Model', model);
  for (const k in cells) if (cells[k] && cells[k] !== orig.spec[k]) out = setSpecCell(out, k, escHtml(cells[k]));
  if (price) out = setSpecCell(out, 'Price', `<strong>USD ${price}</strong> / pc — indicative FOB unit price, confirmed on quotation`);

  // 同步 JSON-LD Product
  out = syncProductJson(out, { name: h1, desc: sub, model, price, cells });

  const files = [{ path: 'products/' + slug + '.html', content: out, text: true }];
  const imgFile = el('e_img').files[0];
  if (imgFile) {
    const processed = await shrinkImage(imgFile);
    files.push({ path: 'assets/products/' + slug + '.jpg', bytes: processed, text: false });
  }

  el('e_save').disabled = true;
  try {
    const shorts = [];
    for (const f of files) {
      if (f.text) shorts.push(await putText(f.path, f.content, `content: update ${slug} page`));
      else shorts.push(await putBytes(f.path, f.bytes, `content: replace photo for ${slug}`));
    }
    status(`已提交 ${shorts.join(' / ')}　·　Pages 约 30–60 秒后生效：${SITE}/products/${slug}.html`, 'ok');
    closeEditor();
    setTimeout(loadProducts, 1500);
  } catch (e) {
    status(e.message, 'err');
  } finally {
    el('e_save').disabled = false;
  }
}

function syncProductJson(html, { name, desc, model, price, cells }) {
  const blocks = [];
  html.replace(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g, (m, body, off) => { blocks.push({ full: m, body, off }); return m; });
  const out = [];
  for (const b of blocks) {
    let data;
    try { data = JSON.parse(b.body); } catch (e) { continue; }
    if (data['@type'] !== 'Product') continue;
    if (name) data.name = name;
    if (desc) data.description = desc;
    if (price) data.offers = Object.assign({}, data.offers, { price: price.indexOf('.') > -1 ? price : price + '.00' });
    if (model) data.sku = model;
    if (Array.isArray(data.additionalProperty)) {
      for (const p of data.additionalProperty) {
        if (p.name === 'Model' && model) p.value = model;
        for (const k in cells) if (p.name === k && cells[k]) p.value = cells[k];
      }
    }
    out.push({ full: b.full, text: '<script type="application/ld+json">\n' + JSON.stringify(data, null, 2) + '\n</script>' });
  }
  for (const o of out) html = html.replace(o.full, () => o.text);
  return html;
}

/* ---------- 图片压缩 ---------- */
function shrinkImage(file, maxW = 900, quality = 0.82) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => {
      const scale = Math.min(1, maxW / img.width);
      const w = Math.round(img.width * scale), h = Math.round(img.height * scale);
      const cv = document.createElement('canvas');
      cv.width = w; cv.height = h;
      const ctx = cv.getContext('2d');
      ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, w, h);
      ctx.drawImage(img, 0, 0, w, h);
      cv.toBlob((blob) => {
        blob.arrayBuffer().then((buf) => {
          const u8 = new Uint8Array(buf);
          if (u8.length > 320 * 1024) return shrinkImage(file, Math.max(600, w - 100), 0.72).then(resolve, reject);
          const blob2 = new Blob([u8], { type: 'image/jpeg' });
          resolve(new Uint8Array(buf));
        }, reject);
      }, 'image/jpeg', quality);
    };
    img.onerror = () => reject(new Error('这张图片读不出来，换一张试试。'));
    img.src = URL.createObjectURL(file);
  });
}

/* ---------- 新建产品 ---------- */
el('createForm').onsubmit = async (ev) => {
  ev.preventDefault();
  clearStatus();
  const cat = el('n_cat').value;
  const meta = COLLECTIONS[cat];
  const model = el('n_model').value.trim();
  const slug = (el('n_slug').value.trim() || guessSlug(cat, model)).toLowerCase();
  const name = el('n_name').value.trim();
  const desc = el('n_desc').value.trim();
  const type = el('n_type').value.trim() || (meta.type + ', floor standing');
  const layout = el('n_layout').value.trim() || 'Confirm layout with our sales team';
  const finish = el('n_finish').value.trim() || 'Finish confirmed on quotation';
  const size = el('n_size').value.trim() || 'Customisable. Confirm target width / depth / height with our sales team.';
  const price = el('n_price').value.trim() || '100';
  const feats = el('n_feats').value.split('\n').map((s) => s.trim()).filter(Boolean);
  const imgFile = el('n_img').files[0];

  if (!model || !name || !desc) return status('型号、标题、简介三项是必填的。', 'warn');
  if (!imgFile) return status('请选择一张产品图。', 'warn');
  if (!/^[a-z0-9-]{2,40}$/.test(slug)) return status('文件名只能用字母、数字和连字符。', 'warn');

  const pages = document.querySelectorAll('.pending, .ti');
  for (const n of pages) {
    const s = n.dataset.slug;
    if (s === slug) return status('这个文件名已经存在，换一个。', 'warn');
  }

  const tpl = el('pageTpl').innerHTML;
  const site = `${SITE}/products/${slug}.html`;
  const imgUrl = `${SITE}/assets/products/${slug}.jpg`;
  const sizeJson = size.replace(/×/g, 'x');

  const crumb = `<a href="../index.html">Home</a> / <a href="../collections.html">Collections</a> / <a href="../collections/${cat}.html">${meta.label}</a> / ${escHtml(model)}`;
  const specRows = [
    ['Model', model], ['Type', type], ['Layout', layout], ['Finish', finish],
    ['Panel', 'E1 grade board as standard; E0 on request, confirmed on quotation'],
    ['Size', size],
    ['MOQ &amp; packing', 'Mixed container accepted. Packing confirmed per order.'],
    ['Price', `<strong>USD ${price}</strong> / pc — indicative FOB unit price, confirmed on quotation`]
  ].map(([k, v]) => `<tr><th>${k}</th><td>${v}</td></tr>`).join('\n        ');

  const productJson = {
    '@context': 'https://schema.org', '@type': 'Product', name, sku: model, image: imgUrl, description: desc,
    brand: { '@type': 'Brand', name: 'Mu Lan Yun Furniture' }, category: meta.label,
    manufacturer: { '@type': 'Organization', name: 'Mu Lan Yun Furniture' },
    offers: { '@type': 'Offer', priceCurrency: 'USD', price: price.indexOf('.') > -1 ? price : price + '.00', availability: 'https://schema.org/OrderAddress', seller: { '@type': 'Organization', name: 'Mu Lan Yun Furniture' }, url: site },
    url: site, itemCondition: 'https://schema.org/NewCondition',
    additionalProperty: [
      { '@type': 'PropertyValue', name: 'Model', value: model },
      { '@type': 'PropertyValue', name: 'Type', value: type },
      { '@type': 'PropertyValue', name: 'Layout', value: layout },
      { '@type': 'PropertyValue', name: 'Finish', value: finish },
      { '@type': 'PropertyValue', name: 'Panel', value: 'E1 grade board as standard; E0 on request, confirmed on quotation' },
      { '@type': 'PropertyValue', name: 'Size', value: sizeJson },
      { '@type': 'PropertyValue', name: 'MOQ & packing', value: 'Mixed container accepted. Packing confirmed per order' }
    ]
  };
  const crumbJson = {
    '@context': 'https://schema.org', '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'Home', item: SITE + '/' },
      { '@type': 'ListItem', position: 2, name: meta.label, item: `${SITE}/collections/${cat}.html` },
      { '@type': 'ListItem', position: 3, name: model, item: site }
    ]
  };

  el('buildBtn').disabled = true;
  status('正在准备文件…');
  try {
    const { text: colHtml } = await getFile('collections/' + cat + '.html');
    const { text: smXml } = await getFile('sitemap.xml');

    const related = relatedCards(colHtml, 3);
    const page = tpl
      .replaceAll('__SITE__', site)
      .replaceAll('__IMGURL__', imgUrl)
      .replaceAll('__H1__', escHtml(name))
      .replaceAll('__DESC__', escHtml(desc))
      .replaceAll('__SKU__', model)
      .replaceAll('__CATKEY__', cat)
      .replaceAll('__CATLABEL__', meta.label)
      .replaceAll('__CRUMB__', crumb)
      .replaceAll('__SPEC__', specRows)
      .replaceAll('__FEATS__', feats.length ? feats.map((f) => '<li>' + escHtml(f) + '</li>').join('\n        ') : '<li>Confirm build details with our sales team.</li>')
      .replaceAll('__RELATED__', related)
      .replaceAll('__JSON_PRODUCT__', JSON.stringify(productJson, null, 2))
      .replaceAll('__JSON_CRUMB__', JSON.stringify(crumbJson, null, 2));

    const card = `\n      <a class="card" href="../products/${slug}.html">
        <div class="ph"><img src="../assets/products/${slug}.jpg" alt="${escAttr(name)}" loading="lazy"></div>
        <div class="body">
          <div class="sku">MODEL ${model} &middot; ${meta.type}</div>
          <h3>${escHtml(name)}</h3>
          <p>${escHtml(desc)}</p>
          <div class="more">View details</div>
        </div>
      </a>`;
    const colNew = insertIntoGrid(colHtml, card);

    const smEntry = `  <url><loc>${site}</loc><lastmod>${today()}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority><image:image><image:loc>${imgUrl}</image:loc><image:title>${escHtml(name)}</image:title></image:image></url>\n`;
    const smNew = smXml.includes(`products/${slug}.html`) ? smXml : smXml.replace('</urlset>', smEntry + '</urlset>');

    {
      const bytes = await shrinkImage(imgFile);
      status('正在上传图片与页面…');
      const sha1 = await putBytes('assets/products/' + slug + '.jpg', bytes, `content: photo for ${slug}`);
      const sha2 = await putText('products/' + slug + '.html', page, `content: add product page ${slug}`);
      const sha3 = await putText('collections/' + cat + '.html', colNew, `content: add ${slug} card to ${cat}`);
      const sha4 = await putText('sitemap.xml', smNew, `seo: add ${slug} to sitemap`);
      status(`已上线 ${slug}　·　提交 ${[sha1, sha2, sha3, sha4].join(' / ')}　·　约 30–60 秒后可见：${site}`, 'ok');
      el('createForm').reset();
      setTimeout(loadProducts, 1500);
    }
  } catch (e) {
    status(e.message, 'err');
  } finally {
    el('buildBtn').disabled = false;
  }
};

function relatedCards(colHtml, n) {
  const cards = [];
  const re = /<a class="card" href="\.\.\/products\/([^"]+)\.html">([\s\S]*?)<\/a>/g;
  let m;
  while ((m = re.exec(colHtml)) && cards.length < n) {
    const inner = m[2]
      .replace(/src="\s*https:\/\/media\.doubao\.com[^"]*"/g, 'src="../assets/products/' + m[1] + '.jpg"');
    cards.push('<a class="card" href="' + m[1] + '.html">' + inner + '</a>');
  }
  return cards.join('\n      ');
}
function insertIntoGrid(html, card) {
  const start = html.indexOf('<div class="grid">');
  if (start < 0) throw new Error('分类页里没找到产品网格，页面结构可能改了，请联系维护。');
  let depth = 0, end = -1;
  const tagRe = /<div|<\/div>/g;
  tagRe.lastIndex = start;
  let t;
  while ((t = tagRe.exec(html))) {
    if (t[0] === '<div') depth++;
    else {
      depth--;
      if (depth === 0) { end = t.index; break; }
    }
  }
  if (end < 0) throw new Error('产品网格的结束标签没找到。');
  return html.slice(0, end) + card + '\n    ' + html.slice(end);
}
function guessSlug(cat, model) {
  const prefix = { 'shoe-cabinets': 'xg-', 'display-sideboards': 'xg-', 'wardrobes': 'yg-', 'dressing-tables': 'dt-', 'desks-and-study': 'dk-' }[cat] || 'xg-';
  return prefix + model.toLowerCase().replace(/[^a-z0-9]+/g, '-');
}
function today() {
  const d = new Date();
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
}
function escHtml(s) { return (s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
function escAttr(s) { return escHtml(s).replace(/"/g, '&quot;'); }

/* ---------- boot ---------- */
el('n_cat').innerHTML = Object.keys(COLLECTIONS).map((k) => `<option value="${k}">${COLLECTIONS[k].label}</option>`).join('');
el('n_model').addEventListener('input', () => {
  if (!el('n_slug').dataset.manual) el('n_slug').value = guessSlug(el('n_cat').value, el('n_model').value.trim());
});
el('n_slug').addEventListener('input', () => { el('n_slug').dataset.manual = '1'; });
el('n_cat').addEventListener('change', () => { el('n_slug').dataset.manual = ''; el('n_slug').value = guessSlug(el('n_cat').value, el('n_model').value.trim()); });
document.querySelectorAll('.tab').forEach((t) => {
  t.onclick = () => {
    document.querySelectorAll('.tab').forEach((x) => x.classList.remove('on'));
    t.classList.add('on');
    ['panel-list', 'panel-new', 'panel-help'].forEach((id) => { el(id).style.display = 'none'; });
    el('panel-' + t.dataset.panel).style.display = 'block';
  };
});
if (token) { el('tokenInput').placeholder = '已保存令牌（留空并点"连接"沿用）'; checkToken(); }
