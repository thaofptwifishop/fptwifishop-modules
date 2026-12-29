(function () {
  if (window.gspdTinh && window.gspdTinh.destroy) { window.gspdTinh.destroy(); }
  var each = function (g, s, f) { Array.prototype.forEach.call(g.querySelectorAll(s), f); };
  var ed = function (el) { return /EditViewLight/i.test(location.href) || !!el.closest('.divWs1LightMainFrame'); };
  var dong = function (g) { each(g, '.gspd__frame', function (f) { f.parentNode.removeChild(f); }); };
  var chon = function (goc, so) {
    dong(goc);
    each(goc, '.gspd__vung', function (b) {
      var bat = b.getAttribute('data-value') === so;
      b.classList.toggle('gspd__vung--js-on', bat);
      b.setAttribute('aria-pressed', bat ? 'true' : 'false');
    });
    each(goc, '.gspd__group', function (g) { g.classList.toggle('gspd__group--js-off', g.getAttribute('data-value') !== so); });
  };
  var init = function () {
    each(document, '.gspd--tinh', function (goc) {
      if (ed(goc)) { return; }
      each(goc, '.gspd__old', function (x) { x.classList.add('gspd__old--js-off'); });
      each(goc, '.gspd__group', function (g) {
        var m = g.querySelector('.gspd__more');
        if (!m) { return; }
        m.classList.add('gspd__more--js-on');
        each(g, '.gspd__card', function (c) { c.classList.toggle('gspd__card--js-off', Array.prototype.indexOf.call(c.parentNode.querySelectorAll('.gspd__card'), c) >= __HIEN__); });
      });
      if (goc.querySelector('.gspd__vung')) { chon(goc, goc.getAttribute('data-value')); }
    });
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
  init();
  window.gspdTinh = { init: init, destroy: function () { document.removeEventListener('click', bam); } };
})();
