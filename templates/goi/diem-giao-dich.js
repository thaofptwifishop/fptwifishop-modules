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
  var dong = function () { each(document, '.gspd__frame', function (f) { f.parentNode.removeChild(f); }); };
  var tao = function (ten, lop, chu_) {
    var el = document.createElement(ten);
    el.className = lop;
    if (chu_) { el.textContent = chu_; }
    return el;
  };
  var hien = function (b) {
    var the = b.closest('.gspd__card'), q = b.getAttribute('data-value'), cu = document.querySelector('.gspd__frame'), sau = the, x = the;
    var trung = cu && cu.getAttribute('data-value') === q;
    dong();
    if (trung) { return; }
    while (x) {
      if (x.offsetParent && x.offsetTop === the.offsetTop) { sau = x; }
      x = x.nextElementSibling;
    }
    var ten = the.querySelector('.gspd__name').textContent, f = tao('li', 'gspd__frame'), h = tao('div', 'gspd__fhead'), m = tao('iframe', 'gspd__fmap');
    f.setAttribute('data-value', q);
    m.title = 'B\u1ea3n \u0111\u1ed3 ' + ten;
    m.setAttribute('allowfullscreen', '');
    m.setAttribute('referrerpolicy', 'no-referrer-when-downgrade');
    m.src = 'https://www.google.com/maps/d/embed?mid=__BAN_DO__&hl=vi&ll=' + q + '&z=17&ehbc=C2410C&noprof=1';
    h.appendChild(tao('p', 'gspd__fname', ten));
    var x2 = tao('button', 'gspd__fclose', '\u0110\u00f3ng');
    x2.type = 'button';
    h.appendChild(x2);
    f.appendChild(h);
    if (/iPhone|iPad|iPod/.test(navigator.userAgent) && !/CriOS|EdgiOS/.test(navigator.userAgent)) {
      f.appendChild(tao('p', 'gspd__fnote', 'Safari tr\u00ean iPhone c\u00f3 th\u1ec3 kh\u00f4ng hi\u1ec7n b\u1ea3n \u0111\u1ed3. Anh/ch\u1ecb d\u00f9ng Chrome ho\u1eb7c tr\u00ecnh duy\u1ec7t kh\u00e1c \u0111\u1ec3 xem \u1ea1.'));
    }
    f.appendChild(m);
    sau.parentNode.insertBefore(f, sau.nextSibling);
    var r = f.getBoundingClientRect();
    if (r.bottom > window.innerHeight - 80 || r.top < 0) { window.scrollTo({ top: r.top + window.pageYOffset - 90, behavior: 'smooth' }); }
  };
  var bam = function (e) {
    var t = e.target;
    if (!t.closest || ed(t)) { return; }
    if (t.closest('.gspd__fclose')) { dong(); return; }
    if (t.closest('.gspd__map')) { hien(t.closest('.gspd__map')); }
  };
  var loc = function (goc, q) {
    var n = 0;
    dong();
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
  document.addEventListener('click', bam);
  window.addEventListener('hashchange', mo);
  mo();
  window.gspdTim = { init: mo, destroy: function () { dong(); document.removeEventListener('click', bam); document.removeEventListener('input', go); window.removeEventListener('hashchange', mo); } };
})();
