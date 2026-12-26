/* 分类页/产品页网格：末行有空位时补「询价」瓷砖，保证每行铺满、不留空格 */
(function () {
  var WA = 'https://wa.me/8618970741194?text=Hello%2C%20I%20am%20looking%20for%20a%20model%20that%20is%20not%20on%20your%20site.%20Please%20quote%20it.';

  var TILES = [
    {
      href: WA,
      panel: '100+ models in stock<br><em>not all listed online</em>',
      sku: 'MADE TO YOUR SIZE',
      h3: 'Send the size you need',
      p: 'Width, depth, height and finish. We quote from our own workshop in Ganzhou and confirm the drawing before production.',
      more: 'Ask on WhatsApp'
    },
    {
      href: '../collections.html',
      panel: '10 ranges<br><em>205 models online</em>',
      alt: true,
      sku: 'THE WHOLE CATALOGUE',
      h3: 'See every range',
      p: 'Ten ranges — shoe cabinets, sideboards, wardrobes, dressing tables, desks, coffee and dining tables, accent chairs, TV stands and side tables.',
      more: 'All ranges'
    }
  ];

  function colsOf(grid) {
    var t = getComputedStyle(grid).gridTemplateColumns;
    if (!t || t === 'none') return 1;
    return t.trim().split(/\s+/).length;
  }

  function makeTile(cfg) {
    var a = document.createElement('a');
    a.className = 'card card-cta';
    a.href = cfg.href;
    if (cfg.href.indexOf('http') === 0) {
      a.target = '_blank';
      a.rel = 'noopener';
    }
    a.innerHTML =
      '<div class="ph ctabg' + (cfg.alt ? ' alt' : '') + '"><span>' + cfg.panel + '</span></div>' +
      '<div class="body">' +
      '<div class="sku">' + cfg.sku + '</div>' +
      '<h3>' + cfg.h3 + '</h3>' +
      '<p>' + cfg.p + '</p>' +
      '<div class="more">' + cfg.more + '</div>' +
      '</div>';
    return a;
  }

  function fill(grid) {
    var olds = grid.querySelectorAll('.card-cta');
    for (var i = 0; i < olds.length; i++) olds[i].parentNode.removeChild(olds[i]);

    var n = grid.querySelectorAll('.card').length;
    if (!n) return;
    var cols = colsOf(grid);
    var rem = n % cols;
    if (rem === 0) return;

    var need = cols - rem;
    for (var k = 0; k < need; k++) {
      grid.appendChild(makeTile(TILES[k % TILES.length]));
    }
  }

  function run() {
    var grids = document.querySelectorAll('.grid');
    for (var i = 0; i < grids.length; i++) fill(grids[i]);
  }

  var t;
  function schedule(ms) {
    clearTimeout(t);
    t = setTimeout(run, ms);
  }

  function boot() {
    run();
    setTimeout(run, 300);
    setTimeout(run, 1200);
    setTimeout(run, 2500);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
  window.addEventListener('load', boot);
  window.addEventListener('resize', function () { schedule(120); });
})();
