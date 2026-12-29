(function () {
  if (window.gspdTim && window.gspdTim.destroy) { window.gspdTim.destroy(); }
  var luu = new WeakMap();
  var gon = function (s) {
    return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\u0111/g, 'd').replace(/[^a-z0-9]+/g, ' ').trim();
  };
  var chu = function (el) {
    if (!luu.has(el)) {
      luu.set(el, ' ' + gon(el.children.length ? Array.prototype.map.call(el.children, function (x) { return x.textContent; }).join(' ') : el.textContent) + ' ');
    }
    return luu.get(el);
  };
  var each = function (g, s, f) { Array.prototype.forEach.call(g.querySelectorAll(s), f); };
  var loc = function (goc, q) {
    var n = 0;
    q = gon(q);
    if (/\d$/.test(q)) { q += ' '; }
    var co = function (el) { return !!el && chu(el).indexOf(' ' + q) > -1; };
    each(goc, '.gspd__prov', function (p) {
      var ca = !q || co(p.querySelector('.gspd__pname')), t = 0;
      each(p, '.gspd__group', function (g) {
        var cu = ca || co(g.querySelector('.gspd__old')), k = 0;
        each(g, '.gspd__card', function (c) {
          var hop = cu || co(c);
          c.classList.toggle('gspd__card--js-off', !hop);
          k += hop ? 1 : 0;
        });
        g.classList.toggle('gspd__group--js-off', !k);
        t += k;
      });
      p.classList.toggle('gspd__prov--js-off', !t);
      p.open = !!q && t > 0;
      n += t;
    });
    each(goc, '.gspd__region', function (r) {
      r.classList.toggle('gspd__region--js-off', !r.querySelector('.gspd__prov:not(.gspd__prov--js-off)'));
    });
    var kq = goc.querySelector('.gspd__result');
    if (kq) { kq.textContent = !q ? '' : n ? 'Có ' + n + ' điểm phù hợp.' : 'Chưa thấy điểm nào. Bạn thử gõ tên tỉnh, hoặc tên phường, xã khác gần đó.'; }
  };
  var ed = function (el) { return /EditViewLight/i.test(location.href) || !!el.closest('.divWs1LightMainFrame'); };
  var go = function (e) {
    var o = e.target;
    if (!o.classList || !o.classList.contains('gspd__input') || ed(o)) { return; }
    loc(o.closest('.gspd'), o.value);
  };
  var mo = function () {
    var h = location.hash.slice(1);
    if (!h) { return; }
    each(document, '.gspd__prov', function (p) {
      if (p.getAttribute('id') === h && !ed(p)) { p.open = true; p.scrollIntoView(); }
    });
  };
  document.addEventListener('input', go);
  window.addEventListener('hashchange', mo);
  mo();
  window.gspdTim = { init: mo, destroy: function () { document.removeEventListener('input', go); window.removeEventListener('hashchange', mo); } };
})();
