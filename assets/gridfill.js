/* 分类页/产品页网格：末行有空位时补一块「询价」瓷砖，保证每一行铺满，不留空格 */
(function () {
  var WA = 'https://wa.me/8618970741194?text=Hello%2C%20I%20am%20looking%20for%20a%20model%20that%20is%20not%20on%20your%20site.%20Please%20quote%20it.';

  function colsOf(grid) {
    var t = getComputedStyle(grid).gridTemplateColumns;
    if (!t || t === 'none') return 1;
    return t.trim().split(/\s+/).length;
  }

  function fill(grid) {
    var olds = grid.querySelectorAll('.card-cta');
    for (var i = 0; i < olds.length; i++) olds[i].parentNode.removeChild(olds[i]);

    var cards = grid.querySelectorAll('.card');
    var n = cards.length;
    if (!n) return;

    var cols = colsOf(grid);
    var rem = n % cols;
    if (rem === 0) return;

    var tile = document.createElement('a');
    tile.className = 'card card-cta';
    tile.href = WA;
    tile.target = '_blank';
    tile.rel = 'noopener';
    tile.style.gridColumn = 'span ' + (cols - rem);
    tile.innerHTML =
      '<div class="ph ctabg"><span>100+ models in stock<br><em>not all listed online</em></span></div>' +
      '<div class="body">' +
      '<div class="sku">MADE TO YOUR SIZE</div>' +
      '<h3>Send the size you need</h3>' +
      '<p>Width, depth, height and finish. We quote from our own workshop in Ganzhou and confirm the drawing before production.</p>' +
      '<div class="more">Ask on WhatsApp</div>' +
      '</div>';
    grid.appendChild(tile);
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
  document.addEventListener('click', function (e) {
    if (e.target && e.target.closest && e.target.closest('.grid')) setTimeout(run, 0);
  }, true);
})();
