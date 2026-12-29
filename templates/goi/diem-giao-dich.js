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
  var bd = null, cho = null;
  var dong = function () {
    if (bd) { bd.remove(); bd = null; }
    each(document, '.gspd__frame', function (f) { f.parentNode.removeChild(f); });
  };
  var nap = function () {
    if (window.L && window.L.map) { return Promise.resolve(); }
    if (cho) { return cho; }
    var goc = 'https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.';
    var the = function (ten, k, ma) {
      return new Promise(function (ok, hong) {
        var el = document.createElement(ten);
        el.integrity = 'sha256-' + ma;
        el.crossOrigin = 'anonymous';
        el.onload = ok;
        el.onerror = function () { el.parentNode.removeChild(el); hong(); };
        if (ten === 'link') { el.rel = 'stylesheet'; el.href = goc + k; } else { el.src = goc + k; }
        document.head.appendChild(el);
      });
    };
    cho = Promise.all([the('link', 'css', 'p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY='), the('script', 'js', '20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=')]);
    cho.catch(function () { cho = null; });
    return cho;
  };
  var ve = function (m, q, ten) {
    var L = window.L, o = q.split(',').map(Number), cham = window.matchMedia('(pointer: coarse)').matches;
    m.textContent = '';
    bd = L.map(m, { scrollWheelZoom: false, dragging: !cham, zoomControl: false }).setView(o, 17);
    bd.attributionControl.setPrefix(false);
    L.control.zoom({ zoomInTitle: 'Ph\u00f3ng to', zoomOutTitle: 'Thu nh\u1ecf' }).addTo(bd);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 19, referrerPolicy: 'strict-origin-when-cross-origin', attribution: '\u00a9 <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener nofollow">OpenStreetMap</a>' }).addTo(bd);
    L.marker(o, { alt: ten, title: ten, keyboard: false, interactive: false, icon: L.divIcon({ className: 'gspd__pin', iconSize: [36, 46], iconAnchor: [18, 45], html: '<svg width="36" height="46" viewBox="0 0 36 46" aria-hidden="true"><path d="M18 1C8.6 1 1 8.5 1 17.8 1 30 18 45 18 45s17-15 17-27.2C35 8.5 27.4 1 18 1z" fill="#c2410c" stroke="#fff" stroke-width="2"/><circle cx="18" cy="18" r="6.5" fill="#fff"/></svg>' }) }).addTo(bd);
  };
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
    var ten = the.querySelector('.gspd__name').textContent, f = tao('li', 'gspd__frame'), h = tao('div', 'gspd__fhead'), m = tao('div', 'gspd__fmap', '\u0110ang t\u1ea3i b\u1ea3n \u0111\u1ed3\u2026');
    f.setAttribute('data-value', q);
    m.setAttribute('role', 'region');
    m.setAttribute('aria-label', 'B\u1ea3n \u0111\u1ed3 ' + ten);
    h.appendChild(tao('p', 'gspd__fname', ten));
    var x2 = tao('button', 'gspd__fclose', '\u0110\u00f3ng');
    x2.type = 'button';
    h.appendChild(x2);
    f.appendChild(h);
    f.appendChild(m);
    sau.parentNode.insertBefore(f, sau.nextSibling);
    nap().then(function () { if (m.isConnected) { ve(m, q, ten); } }).catch(function () { m.textContent = 'Ch\u01b0a t\u1ea3i \u0111\u01b0\u1ee3c b\u1ea3n \u0111\u1ed3. B\u1ea1n \u0111\u00f3ng khung r\u1ed3i b\u1ea5m l\u1ea1i gi\u00fap m\u00ecnh.'; });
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
