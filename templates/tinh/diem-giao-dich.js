(function () {
  if (window.gspdTinh && window.gspdTinh.destroy) { window.gspdTinh.destroy(); }
  var goc0 = new WeakMap(), phuong = '', cu = '', mat = null, nho = window.matchMedia('(max-width:767px)');
  var each = function (g, s, f) { Array.prototype.forEach.call(g.querySelectorAll(s), f); };
  var ed = function (el) {
    if (/EditViewLight/i.test(location.href)) { return true; }
    try { if (window.top !== window && /EditViewLight/i.test(window.top.location.href)) { return true; } } catch (err) { }
    return !!el.closest('.divWs1LightMainFrame');
  };
  var tinh = function (f) { each(document, '.gspd--tinh', function (g) { if (!ed(g)) { f(g); } }); };
  var dong = function (g) { each(g, '.gspd__frame', function (f) { f.parentNode.removeChild(f); }); };
  var diem = function (c) {
    if (!phuong) { return 2; }
    return c.getAttribute('data-value') === phuong ? 0 : (c.getAttribute('data-code') || '').split('|').indexOf(phuong) >= 0 ? 1 : 2;
  };
  /* one group: offices of the picked ward first, then the same old district, then the usual order */
  var xep = function (g) {
    var ul = g.querySelector('.gspd__cards'), m = g.querySelector('.gspd__more'), ds = Array.prototype.slice.call(g.querySelectorAll('.gspd__card'));
    ds.forEach(function (c, i) { if (!goc0.has(c)) { goc0.set(c, i); } });
    ds.sort(function (a, b) { return diem(a) - diem(b) || goc0.get(a) - goc0.get(b); });
    var dung = ds.filter(function (c) { return diem(c) === 0; }).length, n = nho.matches ? (dung || __HIEN_DT__) : __HIEN__;
    ds.forEach(function (c, i) { ul.appendChild(c); c.classList.toggle('gspd__card--js-off', i >= n); });
    if (m) {
      m.textContent = 'Xem th\u00eam ' + (ds.length - n) + ' \u0111i\u1ec3m';
      m.classList.toggle('gspd__more--js-on', ds.length > n);
    }
  };
  var chon = function (goc, so) {
    dong(goc);
    each(goc, '.gspd__vung', function (b) {
      var bat = b.getAttribute('data-value') === so;
      b.classList.toggle('gspd__vung--js-on', bat);
      b.setAttribute('aria-pressed', bat ? 'true' : 'false');
    });
    each(goc, '.gspd__group', function (g) { g.classList.toggle('gspd__group--js-off', g.getAttribute('data-value') !== so); });
  };
  var ve = function () { tinh(function (goc) { dong(goc); each(goc, '.gspd__group', xep); }); };
  /* the price table (.lmt) above says which area and ward the customer is looking at */
  var theo = function () {
    var w = document.querySelector('.lmt__where-name');
    if (!w) { return; }
    var chu = w.textContent.trim(), vung = -1;
    each(document, '.lmt__region', function (r) { if (r.classList.contains('lmt__region--js-on')) { vung = Array.prototype.indexOf.call(r.parentNode.children, r); } });
    if (chu + vung === cu) { return; }
    cu = chu + vung;
    var m = chu.match(/ - ((?:Ph\u01b0\u1eddng|X\u00e3|\u0110\u1eb7c khu) .+)$/);
    phuong = m ? m[1] : '';
    ve();
    if (vung >= 0) { tinh(function (goc) { if (goc.querySelector('.gspd__vung')) { chon(goc, String(vung)); } }); }
  };
  var init = function () {
    tinh(function (goc) {
      each(goc, '.gspd__old', function (x) { x.classList.add('gspd__old--js-off'); });
      if (goc.querySelector('.gspd__vung')) { chon(goc, goc.getAttribute('data-value')); }
    });
    ve();
    cu = '';
    theo();
    var w = document.querySelector('.lmt__where-name');
    if (mat) { mat.disconnect(); mat = null; }
    if (w && !ed(w)) {
      mat = new MutationObserver(function () { setTimeout(theo, 0); });
      mat.observe(w, { childList: true, characterData: true, subtree: true });
    }
  };
  var bam = function (e) {
    var t = e.target;
    if (!t.closest || !t.closest('.gspd--tinh') || ed(t)) { return; }
    var v = t.closest('.gspd__vung'), m = t.closest('.gspd__more');
    if (v) { chon(v.closest('.gspd--tinh'), v.getAttribute('data-value')); }
    if (m) {
      each(m.closest('.gspd__group'), '.gspd__card', function (c) { c.classList.remove('gspd__card--js-off'); });
      m.classList.remove('gspd__more--js-on');
    }
  };
  document.addEventListener('click', bam);
  if (nho.addEventListener) { nho.addEventListener('change', ve); }
  init();
  window.gspdTinh = { init: init, destroy: function () {
    document.removeEventListener('click', bam);
    if (nho.removeEventListener) { nho.removeEventListener('change', ve); }
    if (mat) { mat.disconnect(); mat = null; }
  } };
})();
