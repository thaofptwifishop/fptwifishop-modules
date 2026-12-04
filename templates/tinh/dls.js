(function () {
  var S = new WeakMap();
  var TYPE = { phuong: 'p', p: 'p', f: 'p', quan: 'q', q: 'q', huyen: 'h', h: 'h', xa: 'x', x: 'x', 'thi tran': 'tt', tt: 'tt', 'thi xa': 'tx', tx: 'tx', 'thanh pho': 'tp', tp: 'tp', 'dac khu': 'dk', dk: 'dk' };
  var GLUE = /(^| )(thi tran|thi xa|thanh pho|dac khu|phuong|quan|huyen|xa|tt|tx|tp|dk|p|q|h|x|f) ?0*(\d+)(?= |$)/g;
  var DROP = /(^| )(thi tran|thi xa|thanh pho|dac khu|phuong|quan|huyen|xa|tt|tx|tp|dk|p|q|h|x|f)(?= |$)/g;
  var MULTI = /(^| )(thi tran|thi xa|thanh pho|dac khu)(?= )/g;
  var NONE = '<li class="form-cop7__ward form-cop7__ward--none">Không thấy phường / xã này. <a class="form-cop7__ward-link" href="tel:0933000870">Gọi</a> hoặc <a class="form-cop7__ward-link" href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener">nhắn Zalo 0933 000 870</a>.</li>';
  function fold(s) { return (s || '').toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function slug(s) { return fold(s).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function norm(s) { return (' ' + fold(s).replace(/[^a-z0-9]+/g, ' ') + ' ').replace(GLUE, function (m, a, k, n) { return a + TYPE[k] + n; }).replace(MULTI, function (m, a, k) { return a + TYPE[k]; }).replace(/\s+/g, ' ').trim(); }
  function terms(q) { var s = ' ' + norm(q) + ' '; s = s.replace(DROP, ' ').replace(DROP, ' '); return s.trim() ? s.trim().split(' ') : []; }
  function hit(tk, words, ph) {
    if (ph && (' ' + words.join(' ')).indexOf(' ' + tk.join(' ')) < 0) { return false; }
    return tk.every(function (t) {
      if (/^[a-z]+\d+$/.test(t)) { return words.indexOf(t) >= 0; }
      if (/^\d+$/.test(t)) { return words.some(function (w) { return /^[a-z]+\d+$/.test(w) && w.replace(/^[a-z]+/, '') === t; }); }
      return words.some(function (w) { return w.indexOf(t) === 0; });
    });
  }
  function short(s) { return s.replace(/^Thành phố /, 'TP. ').replace(/^Thị xã /, 'TX. ').replace(/^Thị trấn /, 'TT. ').replace(/^Quận /, 'Q. ').replace(/^Huyện /, 'H. ').replace(/^Phường /, 'P. ').replace(/^Xã /, 'X. '); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }
  function isEdit(root) {
    if (/EditViewLight/i.test(location.href)) { return true; }
    try { if (window.top !== window && /EditViewLight/i.test(window.top.location.href)) { return true; } } catch (err) { }
    return !!root.closest('.divWs1LightMainFrame');
  }
  function cleanPhone(v) { v = (v || '').replace(/[^\d+]/g, ''); var plus = v.charAt(0) === '+'; v = v.replace(/\+/g, ''); return (plus ? '+' : '') + v; }
  function isPhone(v) { var d = (v || '').replace(/\D/g, ''); if (d.length === 11 && d.indexOf('84') === 0) { d = '0' + d.slice(2); } return /^0[35789]\d{8}$/.test(d) || /^02\d{9}$/.test(d); }
  function loadData(root, st) {
    var src = document.querySelector('.lmt');
    st.prov = root.getAttribute('data-value') || (src ? src.getAttribute('data-value') : '') || '';
    st.wards = [];
    st.olds = {};
    st.regions = [];
    root.querySelectorAll('.form-cop7__region').forEach(function (li) {
      st.regions.push({ el: li, codes: (li.getAttribute('data-code') || '').split(','), name: li.getAttribute('data-value') || '', label: li.textContent.trim() });
    });
    if (!src) { return; }
    src.querySelectorAll('.lmt__group').forEach(function (li) {
      var c = li.getAttribute('data-code');
      li.textContent.split(';').forEach(function (w) { w = w.trim(); if (w) { st.wards.push([w, c]); } });
    });
    src.querySelectorAll('.lmt__old').forEach(function (li) {
      var list = [];
      li.textContent.split(';').forEach(function (part) {
        var i = part.indexOf('='), d = part.slice(0, i).trim(), ws = part.slice(i + 1).split(',');
        if (!d) { return; }
        var nd = norm(d).split(' ');
        ws.forEach(function (x) { x = x.trim(); list.push({ w: x, d: d, nd: nd, nw: norm(x + ' ' + d).split(' ') }); });
      });
      st.olds[li.getAttribute('data-value')] = list;
    });
    st.wards.sort(function (a, b) { return fold(a[0].replace(/^(Phường|Xã|Đặc khu) /, '')).localeCompare(fold(b[0].replace(/^(Phường|Xã|Đặc khu) /, ''))); });
    var seen = {};
    st.wards.forEach(function (w) { var k = slug(w[0]); seen[k] = (seen[k] || 0) + 1; w.push(seen[k] > 1 ? k + '-' + seen[k] : k); });
    st.wards.forEach(function (w) { w[3] = norm(w[0]).split(' '); });
  }
  function regionOf(st, code) { var r = -1; st.regions.forEach(function (x, i) { if (x.codes.indexOf(code) >= 0) { r = i; } }); return r; }
  function listWards(st, tk, ph, scope) {
    var top = '', rest = '', n = 0;
    st.wards.forEach(function (w) {
      if (n >= 200 || (scope && scope.indexOf(w[1]) < 0)) { return; }
      var note = '';
      if (tk.length && !hit(tk, w[3], ph)) {
        var o = null, dOnly = false;
        (st.olds[w[0]] || []).some(function (e) {
          if (hit(tk, e.nd, ph)) { o = e; dOnly = true; return true; }
          if (!o && e.w && hit(tk, e.nw, ph)) { o = e; }
          return false;
        });
        if (!o) { return; }
        note = '<span class="form-cop7__ward-old">Trước đây: ' + esc(dOnly || !o.w ? 'thuộc ' + short(o.d) : short(o.w) + ', ' + short(o.d)) + '</span>';
      }
      n++;
      var li = '<li class="form-cop7__ward" data-value="' + esc(w[0]) + '">' + esc(w[0]) + note + '</li>';
      if (note) { rest += li; } else { top += li; }
    });
    return top + rest;
  }
  function fillWards(root, st, q) {
    var ul = root.querySelector('.form-cop7__wards');
    if (!ul) { return; }
    if (!st.wards.length) { ul.innerHTML = ''; return; }
    var tk = terms(q), scope = !tk.length && st.reg >= 0 ? st.regions[st.reg].codes : null, html = listWards(st, tk, true, scope);
    if (!html && tk.length) { html = listWards(st, tk, false, null); }
    ul.innerHTML = html || NONE;
  }
  function update(root, st) {
    var area = st.ward ? st.prov + ' - ' + st.ward : (st.reg >= 0 ? st.prov + ' - khu vực ' + st.regions[st.reg].name : (st.free ? st.prov + ' - ' + st.free : st.prov));
    var t = root.querySelector('[data-formname="tinhthanh"]');
    if (t) { t.value = area; }
    var shown = st.ward || (st.reg >= 0 ? st.regions[st.reg].label : st.free);
    var pv = root.querySelector('.form-cop7__pickval');
    if (pv) { pv.textContent = shown; }
    var pick = root.querySelector('.form-cop7__pick');
    var ctrl = pick ? pick.querySelector('.form-cop7__control') : null;
    if (ctrl) { ctrl.classList.toggle('form-cop7__control--js-on', !!shown); ctrl.classList.toggle('form-cop7__control--js-ok', !!st.ward); }
    st.regions.forEach(function (r, i) { r.el.classList.toggle('form-cop7__region--js-on', i === st.reg); });
  }
  function pickWard(root, st, name) {
    var hitW = null;
    st.wards.forEach(function (w) { if (!hitW && (w[0] === name || w[2] === name)) { hitW = w; } });
    if (!hitW) { return false; }
    st.ward = hitW[0];
    st.free = '';
    st.reg = regionOf(st, hitW[1]);
    update(root, st);
    return true;
  }
  function checkForm(root, st, show) {
    var phone = root.querySelector('.form-cop7-phone'), btn = root.querySelector('.form-cop7__submit'), box = root.querySelector('.form-cop7__sendbox');
    if (!phone || !btn) { return; }
    var ok = isPhone(phone.value), lock = !ok && !isEdit(root);
    btn.classList.toggle('form-cop7__submit--js-off', lock);
    if (box) { box.classList.toggle('form-cop7__sendbox--js-off', lock); }
    var ctrl = phone.closest('.form-cop7__control'), field = phone.closest('.form-cop7__field');
    var msg = field ? field.querySelector('.form-cop7__msg') : null;
    if (ctrl) { ctrl.classList.toggle('form-cop7__control--js-ok', ok); ctrl.classList.toggle('form-cop7__control--js-on', phone.value !== '' || document.activeElement === phone); }
    if (msg) { msg.classList.toggle('form-cop7__msg--js-show', !ok && (show || (st.touched && phone.value !== ''))); }
  }
  function init() {
    document.querySelectorAll('.form-cop7').forEach(function (root) {
      if (S.has(root)) { return; }
      var st = { touched: false, own: false, reg: -1, ward: '', free: '' };
      loadData(root, st);
      var dt = root.querySelector('.form-cop7__pick');
      if (dt) { dt.open = false; }
      var search = root.querySelector('.form-cop7__search');
      var onClick = function (e) {
        var rg = e.target.closest('.form-cop7__region');
        if (rg && root.contains(rg)) { st.reg = st.regions.map(function (r) { return r.el; }).indexOf(rg); st.ward = ''; st.free = ''; st.own = true; update(root, st); if (search) { search.value = ''; } fillWards(root, st, ''); return; }
        var w = e.target.closest('.form-cop7__ward');
        if (w && w.getAttribute('data-value')) { st.own = true; pickWard(root, st, w.getAttribute('data-value')); if (dt) { dt.open = false; } if (search) { search.value = ''; } return; }
        if (e.target.closest('.form-cop7__sendbox') && !isEdit(root) && !isPhone((root.querySelector('.form-cop7-phone') || {}).value)) { st.touched = true; checkForm(root, st, true); }
      };
      var onInput = function (e) {
        var t = e.target;
        if (t.classList.contains('form-cop7__search')) {
          fillWards(root, st, t.value);
          if (!st.wards.length) { st.free = t.value.trim(); st.own = true; update(root, st); }
          return;
        }
        if (t.classList.contains('form-cop7-phone')) { var c = cleanPhone(t.value); if (c !== t.value) { t.value = c; } checkForm(root, st, false); }
      };
      var onFocus = function (e) { if (e.target.classList && e.target.classList.contains('form-cop7-phone')) { checkForm(root, st, false); } };
      var onBlur = function (e) { if (e.target.classList && e.target.classList.contains('form-cop7-phone')) { st.touched = true; setTimeout(function () { checkForm(root, st, false); }, 0); } };
      var onToggle = function () { if (dt && dt.open) { fillWards(root, st, search ? search.value : ''); } };
      var onDoc = function (e) {
        if (dt && dt.open && !dt.contains(e.target)) { dt.open = false; }
        if (st.own || root.contains(e.target)) { return; }
        var lw = e.target.closest('.lmt__ward');
        if (lw && lw.getAttribute('data-value')) { pickWard(root, st, lw.getAttribute('data-value')); return; }
        var lr = e.target.closest('.lmt__region');
        if (lr) { var name = lr.getAttribute('data-value'); st.ward = ''; st.reg = -1; st.regions.forEach(function (r, i) { if (r.name === name) { st.reg = i; } }); update(root, st); }
      };
      var onKey = function (e) { if (e.key === 'Escape' && dt && dt.open) { dt.open = false; } };
      root.addEventListener('click', onClick);
      root.addEventListener('input', onInput);
      root.addEventListener('focusin', onFocus);
      root.addEventListener('focusout', onBlur);
      document.addEventListener('click', onDoc);
      document.addEventListener('keydown', onKey);
      if (dt) { dt.addEventListener('toggle', onToggle); }
      S.set(root, { onClick: onClick, onInput: onInput, onFocus: onFocus, onBlur: onBlur, onDoc: onDoc, onKey: onKey, onToggle: onToggle, dt: dt });
      var q = '';
      try { q = new URLSearchParams(location.search).get('phuong') || ''; } catch (err) { q = ''; }
      if (!(q && pickWard(root, st, q))) { update(root, st); }
      checkForm(root, st, false);
    });
  }
  function destroy() {
    document.querySelectorAll('.form-cop7').forEach(function (root) {
      var h = S.get(root);
      if (!h) { return; }
      root.removeEventListener('click', h.onClick);
      root.removeEventListener('input', h.onInput);
      root.removeEventListener('focusin', h.onFocus);
      root.removeEventListener('focusout', h.onBlur);
      document.removeEventListener('click', h.onDoc);
      document.removeEventListener('keydown', h.onKey);
      if (h.dt) { h.dt.removeEventListener('toggle', h.onToggle); }
      S.delete(root);
    });
  }
  window.formCop7Tinh = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
