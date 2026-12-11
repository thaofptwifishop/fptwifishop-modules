(function () {
  var S = new WeakMap();
  function fold(s) { return (s || '').toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function slug(s) { return fold(s).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function money(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + 'đ'; }
  function isEdit(root) {
    if (/EditViewLight/i.test(location.href)) { return true; }
    try { if (window.top !== window && /EditViewLight/i.test(window.top.location.href)) { return true; } } catch (err) { }
    return !!root.closest('.divWs1LightMainFrame');
  }
  function cleanPhone(v) { v = (v || '').replace(/[^\d+]/g, ''); var plus = v.charAt(0) === '+'; v = v.replace(/\+/g, ''); return (plus ? '+' : '') + v; }
  function isPhone(v) { var d = (v || '').replace(/\D/g, ''); if (d.length === 11 && d.indexOf('84') === 0) { d = '0' + d.slice(2); } return /^0[35789]\d{8}$/.test(d) || /^02\d{9}$/.test(d); }
  function loadWards(st) {
    st.wards = [];
    var src = document.querySelector('.lmt');
    if (!src) { return; }
    src.querySelectorAll('.lmt__group').forEach(function (li) {
      var c = li.getAttribute('data-code');
      li.textContent.split(';').forEach(function (w) { w = w.trim(); if (w) { st.wards.push([w, c]); } });
    });
    st.wards.sort(function (a, b) { return fold(a[0].replace(/^(Phường|Xã|Đặc khu) /, '')).localeCompare(fold(b[0].replace(/^(Phường|Xã|Đặc khu) /, ''))); });
    var seen = {};
    st.wards.forEach(function (w) { var k = slug(w[0]); seen[k] = (seen[k] || 0) + 1; w.push(seen[k] > 1 ? k + '-' + seen[k] : k); });
  }
  function priceOf(el, sel, code) {
    var v = null;
    el.querySelectorAll(sel).forEach(function (p) { if (p.getAttribute('data-code') === code) { v = parseInt(p.textContent, 10) || null; } });
    return v;
  }
  function resolve(el, sel, st) {
    if (st.group) { return { v: priceOf(el, sel, st.group), wait: false }; }
    var codes = st.reg >= 0 ? st.regions[st.reg].codes : [];
    var vals = codes.map(function (c) { return priceOf(el, sel, c); });
    var same = vals.every(function (x) { return x === vals[0]; });
    return same ? { v: vals.length ? vals[0] : null, wait: false } : { v: null, wait: true };
  }
  function place(st) { return st.ward ? st.prov + ' - ' + st.ward : (st.reg >= 0 ? st.prov + ' - khu vực ' + st.regions[st.reg].name : st.prov); }
  function render(root, st) {
    var first = null;
    root.querySelectorAll('.cam-price__card').forEach(function (card) {
      var r = resolve(card, '.cam-price__p', st);
      if (!first) { first = r; }
      var am = card.querySelector('.cam-price__amount'), un = card.querySelector('.cam-price__unit');
      if (am) {
        am.textContent = r.wait ? 'Chọn phường để xem giá' : (r.v ? money(r.v) : 'Gọi báo giá');
        am.classList.toggle('cam-price__amount--js-wait', r.wait);
        am.classList.toggle('cam-price__amount--js-call', !r.wait && !r.v);
      }
      if (un) { un.classList.toggle('cam-price__unit--js-hide', !r.v); }
    });
    var sky = resolve(root, '.cam-price__s', st);
    root.querySelectorAll('.cam-price__sky').forEach(function (s) { s.textContent = sky.v ? ' ' + money(sky.v) : ''; });
    root.querySelectorAll('.cam-price__from').forEach(function (s) { s.textContent = first && first.v ? ' (từ ' + money(first.v) + '/tháng)' : ''; });
    var where = root.querySelector('.cam-price__where-name');
    if (where) { where.textContent = place(st) + (first && first.wait ? ' (chọn phường / xã để xem giá)' : ''); }
    st.regions.forEach(function (r, i) { r.el.classList.toggle('cam-price__region--js-on', i === st.reg); r.el.setAttribute('aria-pressed', i === st.reg ? 'true' : 'false'); });
  }
  function setRegion(root, st, i, push) {
    if (i < 0) { return; }
    st.reg = i;
    st.ward = '';
    st.group = st.regions[i].def;
    render(root, st);
    if (push && window.history && history.replaceState) { var u = new URL(location.href); if (u.searchParams.has('phuong')) { u.searchParams.delete('phuong'); history.replaceState(null, '', u.toString()); } }
  }
  function pickWard(root, st, name) {
    var hit = null;
    st.wards.forEach(function (w) { if (!hit && (w[0] === name || w[2] === name)) { hit = w; } });
    if (!hit) { return false; }
    st.ward = hit[0];
    st.group = hit[1];
    st.regions.forEach(function (r, i) { if (r.codes.indexOf(hit[1]) >= 0) { st.reg = i; } });
    render(root, st);
    return true;
  }
  function askWard(st) {
    var src = document.querySelector('.lmt');
    if (!src) { return; }
    var name = st.reg >= 0 ? st.regions[st.reg].name : '';
    src.querySelectorAll('.lmt__region').forEach(function (r) { if (name && r.getAttribute('data-value') === name && !r.classList.contains('lmt__region--js-on')) { r.click(); } });
    var bar = src.querySelector('.lmt__bar'), dt = src.querySelector('.lmt__picker');
    if (dt) { dt.open = true; }
    if (bar) { bar.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
  }
  function checkForm(root, st, show) {
    var phone = root.querySelector('.cam-price-phone'), btn = root.querySelector('.cam-price__send'), box = root.querySelector('.cam-price__sendbox'), err = root.querySelector('.cam-price__err');
    if (!phone || !btn) { return; }
    var ok = isPhone(phone.value), lock = !ok && !isEdit(root);
    btn.classList.toggle('cam-price__send--js-off', lock);
    if (box) { box.classList.toggle('cam-price__sendbox--js-off', lock); }
    if (err) { err.classList.toggle('cam-price__err--js-show', !ok && (show || (st.touched && phone.value !== ''))); }
  }
  function closePopup(root) {
    var p = root.querySelector('.cam-price__popup');
    if (p) { p.classList.remove('cam-price__popup--js-open'); }
    root.classList.remove('cam-price--js-popup-open');
  }
  function openPopup(root, st, card) {
    var p = root.querySelector('.cam-price__popup');
    if (!p || !card) { return false; }
    var nm = card.querySelector('.cam-price__name'), r = resolve(card, '.cam-price__p', st);
    var plan = (nm ? nm.textContent.replace(/\s+/g, ' ').trim() : 'Sky An Tâm 7') + (r.v ? ' - ' + money(r.v) + '/tháng' : '');
    var area = place(st);
    var lg = document.querySelector('.lmfgeo__place'), la = card.querySelector('.cam-price__amount');
    if (lg && lg.textContent.trim()) { area = lg.textContent.trim(); plan = (nm ? nm.textContent.replace(/\s+/g, ' ').trim() : '') + (la && /\d/.test(la.textContent) ? ' - ' + la.textContent.trim() + '/tháng' : ''); }
    var g = p.querySelector('[data-formname="goicuoc"]'), t = p.querySelector('[data-formname="tinhthanh"]');
    if (g) { g.value = plan; }
    if (t) { t.value = area; }
    var pl = p.querySelector('.cam-price__pplan'), ar = p.querySelector('.cam-price__parea');
    if (pl) { pl.textContent = plan; }
    if (ar) { ar.textContent = 'Khu vực: ' + area; }
    p.classList.add('cam-price__popup--js-open');
    root.classList.add('cam-price--js-popup-open');
    checkForm(root, st, false);
    return true;
  }
  function init() {
    document.querySelectorAll('.cam-price').forEach(function (root) {
      if (S.has(root)) { return; }
      var st = { touched: false, prov: root.getAttribute('data-value') || '', regions: [], reg: -1, group: '', ward: '' };
      loadWards(st);
      root.querySelectorAll('.cam-price__region').forEach(function (li, i) {
        st.regions.push({ el: li, codes: (li.getAttribute('data-code') || '').split(','), def: li.getAttribute('data-def') || '', name: li.getAttribute('data-value') || '' });
        if (li.classList.contains('cam-price__region--js-on')) { st.reg = i; }
      });
      var onClick = function (e) {
        var rg = e.target.closest('.cam-price__region');
        if (rg) { setRegion(root, st, st.regions.map(function (r) { return r.el; }).indexOf(rg), true); return; }
        if (e.target.closest('.cam-price__amount--js-wait')) { askWard(st); return; }
        if (e.target.closest('.cam-price__overlay') || e.target.closest('.cam-price__close')) { closePopup(root); return; }
        var b = e.target.closest('.cam-price__btn');
        if (b && !isEdit(root) && openPopup(root, st, b.closest('.cam-price__card'))) { e.preventDefault(); return; }
        var sb = e.target.closest('.cam-price__sendbox');
        if (sb && !isEdit(root) && !isPhone((root.querySelector('.cam-price-phone') || {}).value)) { st.touched = true; checkForm(root, st, true); }
      };
      var onInput = function (e) {
        var t = e.target;
        if (t.classList.contains('cam-price-phone')) { var c = cleanPhone(t.value); if (c !== t.value) { t.value = c; } checkForm(root, st, false); }
      };
      var onBlur = function (e) { if (e.target.classList && e.target.classList.contains('cam-price-phone')) { st.touched = true; checkForm(root, st, false); } };
      var onKey = function (e) {
        if (e.key === 'Escape') { closePopup(root); return; }
        if ((e.key === 'Enter' || e.key === ' ') && e.target.closest && e.target.closest('.cam-price__region') && root.contains(e.target)) { e.preventDefault(); e.target.closest('.cam-price__region').click(); }
      };
      var onDoc = function (e) {
        if (!e.target.closest || root.contains(e.target)) { return; }
        var lw = e.target.closest('.lmt__ward');
        if (lw && lw.getAttribute('data-value')) { pickWard(root, st, lw.getAttribute('data-value')); return; }
        var lr = e.target.closest('.lmt__region');
        if (lr) { var name = lr.getAttribute('data-value'); st.regions.forEach(function (r, i) { if (r.name === name) { setRegion(root, st, i); } }); }
      };
      root.addEventListener('click', onClick);
      root.addEventListener('input', onInput);
      root.addEventListener('focusout', onBlur);
      document.addEventListener('keydown', onKey);
      document.addEventListener('click', onDoc);
      S.set(root, { onClick: onClick, onInput: onInput, onBlur: onBlur, onKey: onKey, onDoc: onDoc });
      closePopup(root);
      var q = '';
      try { q = new URLSearchParams(location.search).get('phuong') || ''; } catch (err) { q = ''; }
      if (!(q && pickWard(root, st, q))) { if (st.reg >= 0) { setRegion(root, st, st.reg); } else { st.group = root.getAttribute('data-code') || ''; render(root, st); } }
      checkForm(root, st, false);
    });
  }
  function destroy() {
    document.querySelectorAll('.cam-price').forEach(function (root) {
      var h = S.get(root);
      if (!h) { return; }
      root.removeEventListener('click', h.onClick);
      root.removeEventListener('input', h.onInput);
      root.removeEventListener('focusout', h.onBlur);
      document.removeEventListener('keydown', h.onKey);
      document.removeEventListener('click', h.onDoc);
      S.delete(root);
    });
  }
  if (window.camPriceTinh && window.camPriceTinh.destroy) { window.camPriceTinh.destroy(); }
  window.camPriceTinh = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
