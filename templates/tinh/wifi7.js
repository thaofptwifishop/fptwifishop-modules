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
  function loadSrc(st) {
    st.wards = [];
    st.regions = [];
    var src = document.querySelector('.lmt');
    if (!src) { return; }
    src.querySelectorAll('.lmt__group').forEach(function (li) {
      var c = li.getAttribute('data-code');
      li.textContent.split(';').forEach(function (w) { w = w.trim(); if (w) { st.wards.push([w, c]); } });
    });
    st.wards.sort(function (a, b) { return fold(a[0].replace(/^(Phường|Xã|Đặc khu) /, '')).localeCompare(fold(b[0].replace(/^(Phường|Xã|Đặc khu) /, ''))); });
    var seen = {};
    st.wards.forEach(function (w) { var k = slug(w[0]); seen[k] = (seen[k] || 0) + 1; w.push(seen[k] > 1 ? k + '-' + seen[k] : k); });
    src.querySelectorAll('.lmt__region').forEach(function (li) {
      st.regions.push({ codes: (li.getAttribute('data-code') || '').split(','), def: li.getAttribute('data-def') || '', name: li.getAttribute('data-value') || '' });
    });
  }
  function priceOf(el, code) {
    var v = null;
    el.querySelectorAll('.wf7__p').forEach(function (p) { if (p.getAttribute('data-code') === code) { v = parseInt(p.textContent, 10) || null; } });
    return v;
  }
  function resolve(el, st) {
    if (st.ext) { return { v: st.ext.g[el.getAttribute('data-code')] || null, wait: false }; }
    if (st.group) { return { v: priceOf(el, st.group), wait: false }; }
    var codes = st.reg >= 0 ? st.regions[st.reg].codes : [];
    var vals = codes.map(function (c) { return priceOf(el, c); }).filter(function (x) { return !!x; });
    if (!vals.length) { return { v: null, wait: false }; }
    var same = vals.every(function (x) { return x === vals[0]; });
    return same ? { v: vals[0], wait: false } : { v: null, wait: true };
  }
  function place(st) { return st.ext ? st.ext.place : st.ward ? st.prov + ' - ' + st.ward : (st.reg >= 0 ? st.prov + ' - khu vực ' + st.regions[st.reg].name : st.prov); }
  function render(root, st) {
    var wait = false;
    root.querySelectorAll('.wf7__card').forEach(function (card) {
      var r = resolve(card, st);
      if (r.wait) { wait = true; }
      var am = card.querySelector('.wf7__amount'), un = card.querySelector('.wf7__unit');
      if (am) {
        am.textContent = r.wait ? 'Chọn phường để xem giá' : (r.v ? money(r.v) : 'Gọi báo giá');
        am.classList.toggle('wf7__amount--js-wait', r.wait);
        am.classList.toggle('wf7__amount--js-call', !r.wait && !r.v);
      }
      if (un) { un.classList.toggle('wf7__unit--js-hide', !r.v); }
    });
    var nm = root.querySelector('.wf7__loc-name');
    if (nm && !st.ext && document.querySelector('.lmfgeo') && !document.querySelector('.lmt')) { nm.textContent = root.getAttribute('data-hint') || ''; return; }
    if (nm) { nm.textContent = place(st) + (wait ? ' (' + (root.getAttribute('data-hint') || 'chọn phường / xã để xem giá').toLowerCase() + ')' : ''); }
  }
  function setRegion(root, st, i) {
    if (i < 0 || !st.regions[i]) { return; }
    st.reg = i;
    st.ward = '';
    st.group = st.regions[i].def;
    render(root, st);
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
    var src = document.querySelector('.lmt'), geo = document.querySelector('.lmfgeo');
    if (!src && geo) { geo.classList.add('lmfgeo--open'); geo.scrollIntoView({ block: 'center', behavior: 'smooth' }); return; }
    if (!src) { return; }
    var name = st.reg >= 0 ? st.regions[st.reg].name : '';
    src.querySelectorAll('.lmt__region').forEach(function (r) { if (name && r.getAttribute('data-value') === name && !r.classList.contains('lmt__region--js-on')) { r.click(); } });
    var bar = src.querySelector('.lmt__bar'), dt = src.querySelector('.lmt__picker');
    if (dt) { dt.open = true; }
    if (bar) { bar.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
  }
  function checkForm(root, st, show) {
    var phone = root.querySelector('.wf7-phone'), btn = root.querySelector('.wf7__send'), box = root.querySelector('.wf7__sendbox'), err = root.querySelector('.wf7__err');
    if (!phone || !btn) { return; }
    var ok = isPhone(phone.value), lock = !ok && !isEdit(root);
    btn.classList.toggle('wf7__send--js-off', lock);
    if (box) { box.classList.toggle('wf7__sendbox--js-off', lock); }
    if (err) { err.classList.toggle('wf7__err--js-show', !ok && (show || (st.touched && phone.value !== ''))); }
  }
  function closePopup(root) {
    var p = root.querySelector('.wf7__popup');
    if (p) { p.classList.remove('wf7__popup--js-open'); }
    root.classList.remove('wf7--js-popup-open');
  }
  function openPopup(root, st, card) {
    var p = root.querySelector('.wf7__popup');
    if (!p || !card) { return false; }
    var nm = card.querySelector('.wf7__name'), r = resolve(card, st);
    var plan = (nm ? nm.textContent.replace(/\s+/g, ' ').trim() : 'Gói Wi-Fi 7') + (r.v ? ' - ' + money(r.v) + '/tháng' : '');
    var area = place(st);
    var g = p.querySelector('[data-formname="goicuoc"]'), t = p.querySelector('[data-formname="tinhthanh"]');
    if (g) { g.value = plan; }
    if (t) { t.value = area; }
    var pl = p.querySelector('.wf7__pplan'), ar = p.querySelector('.wf7__parea');
    if (pl) { pl.textContent = plan; }
    if (ar) { ar.textContent = 'Khu vực: ' + area; }
    p.classList.add('wf7__popup--js-open');
    root.classList.add('wf7--js-popup-open');
    checkForm(root, st, false);
    return true;
  }
  function init() {
    document.querySelectorAll('.wf7').forEach(function (root) {
      if (S.has(root)) { return; }
      var st = { touched: false, prov: root.getAttribute('data-value') || '', regions: [], wards: [], reg: -1, group: '', ward: '' };
      loadSrc(st);
      var onClick = function (e) {
        if (e.target.closest('.wf7__loc') || e.target.closest('.wf7__amount--js-wait')) { askWard(st); return; }
        if (e.target.closest('.wf7__overlay') || e.target.closest('.wf7__close')) { closePopup(root); return; }
        var b = e.target.closest('.wf7__btn');
        if (b && !isEdit(root) && openPopup(root, st, b.closest('.wf7__card'))) { e.preventDefault(); return; }
        var sb = e.target.closest('.wf7__sendbox');
        if (sb && !isEdit(root) && !isPhone((root.querySelector('.wf7-phone') || {}).value)) { st.touched = true; checkForm(root, st, true); }
      };
      var onInput = function (e) {
        var t = e.target;
        if (t.classList.contains('wf7-phone')) { var c = cleanPhone(t.value); if (c !== t.value) { t.value = c; } checkForm(root, st, false); }
      };
      var onBlur = function (e) { if (e.target.classList && e.target.classList.contains('wf7-phone')) { st.touched = true; checkForm(root, st, false); } };
      var onKey = function (e) {
        if (e.key === 'Escape') { closePopup(root); return; }
        if ((e.key === 'Enter' || e.key === ' ') && e.target.closest && e.target.closest('.wf7__loc') && root.contains(e.target)) { e.preventDefault(); askWard(st); }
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
      S.set(root, { onClick: onClick, onInput: onInput, onBlur: onBlur, onKey: onKey, onDoc: onDoc, st: st });
      closePopup(root);
      var q = '';
      try { q = new URLSearchParams(location.search).get('phuong') || ''; } catch (err) { q = ''; }
      if (!(q && pickWard(root, st, q))) {
        var ri = parseInt(root.getAttribute('data-region'), 10);
        if (st.regions[ri]) { setRegion(root, st, ri); } else { st.group = root.getAttribute('data-code') || ''; render(root, st); }
      }
      checkForm(root, st, false);
    });
  }
  function destroy() {
    document.querySelectorAll('.wf7').forEach(function (root) {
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
  function dat(g, where) {
    document.querySelectorAll('.wf7').forEach(function (root) {
      var h = S.get(root);
      if (!h || isEdit(root)) { return; }
      h.st.ext = { g: g || {}, place: where || h.st.prov };
      render(root, h.st);
    });
  }
  if (window.wifi7Tinh && window.wifi7Tinh.destroy) { window.wifi7Tinh.destroy(); }
  window.wifi7Tinh = { init: init, destroy: destroy, dat: dat };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
