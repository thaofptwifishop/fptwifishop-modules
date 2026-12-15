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
  function checkForm(root, st, show) {
    var phone = root.querySelector('.lmt-phone'), btn = root.querySelector('.lmt__send'), box = root.querySelector('.lmt__sendbox'), err = root.querySelector('.lmt__err');
    if (!phone || !btn) { return; }
    var ok = isPhone(phone.value), lock = !ok && !isEdit(root);
    btn.classList.toggle('lmt__send--js-off', lock);
    if (box) { box.classList.toggle('lmt__sendbox--js-off', lock); }
    if (err) { err.classList.toggle('lmt__err--js-show', !ok && (show || (st.touched && phone.value !== ''))); }
  }
  function closePopup(root) {
    var p = root.querySelector('.lmt__popup');
    if (p) { p.classList.remove('lmt__popup--js-open'); }
    root.classList.remove('lmt--js-popup-open');
  }
  function openPopup(root, st, card) {
    var p = root.querySelector('.lmt__popup');
    if (!p) { return false; }
    var nm = card ? card.querySelector('.lmt__name') : null, pr = card ? card.querySelector('.lmt__price') : null;
    var plan = nm ? nm.textContent.trim() + (pr && !card.classList.contains('lmt__card--js-wait') && !card.classList.contains('lmt__card--js-call') ? ' - ' + pr.textContent.trim() + '/tháng' : '') : '';
    var area = place(st);
    var g = p.querySelector('[data-formname="goicuoc"]'), t = p.querySelector('[data-formname="tinhthanh"]');
    if (g) { g.value = plan || g.defaultValue; }
    if (t) { t.value = area; }
    var pl = p.querySelector('.lmt__pplan'), ar = p.querySelector('.lmt__parea');
    if (pl) { pl.textContent = plan; }
    if (ar) { ar.textContent = 'Khu vực: ' + area; }
    p.classList.add('lmt__popup--js-open');
    root.classList.add('lmt--js-popup-open');
    checkForm(root, st, false);
    return true;
  }
  function place(st) { return st.ward ? st.prov + ' - ' + st.ward : (st.reg >= 0 ? st.prov + ' - khu vực ' + st.regions[st.reg].name : st.prov); }
  function render(root, st) {
    var g = st.group, wait = !g && st.reg >= 0, codes = wait ? st.regions[st.reg].codes : [];
    var where = root.querySelector('.lmt__where-name');
    if (where) { where.textContent = place(st) + (wait ? ' (chọn phường / xã để xem giá)' : ''); }
    st.regions.forEach(function (r, i) { r.el.classList.toggle('lmt__region--js-on', i === st.reg); r.el.setAttribute('aria-pressed', i === st.reg ? 'true' : 'false'); });
    var cur = root.querySelector('.lmt__picker-cur');
    if (cur) { cur.textContent = st.ward || 'Chọn phường / xã của bạn'; }
    root.querySelectorAll('.lmt__card').forEach(function (card) {
      var v = null;
      card.querySelectorAll('.lmt__p').forEach(function (p) { var c = p.getAttribute('data-code'); if (c === 'all' || c === g || (wait && codes.indexOf(c) >= 0)) { v = p.textContent.trim(); } });
      card.classList.toggle('display-none', !v);
      card.classList.toggle('lmt__card--js-wait', !!v && wait);
      if (!v) { return; }
      var pr = card.querySelector('.lmt__price');
      var call = !wait && v === '0';
      card.classList.toggle('lmt__card--js-call', call);
      if (pr) { pr.textContent = wait ? 'Chọn phường để xem giá' : call ? 'Gọi báo giá' : money(v); pr.classList.toggle('lmt__price--js-wait', wait); }
    });
    root.querySelectorAll('.lmt__sec').forEach(function (sec) {
      sec.classList.toggle('display-none', !sec.querySelector('.lmt__card:not(.display-none)'));
    });
    if (window.fptKM) { window.fptKM.run(g || st.def); }
  }
  var TYPE = { phuong: 'p', p: 'p', f: 'p', quan: 'q', q: 'q', huyen: 'h', h: 'h', xa: 'x', x: 'x', 'thi tran': 'tt', tt: 'tt', 'thi xa': 'tx', tx: 'tx', 'thanh pho': 'tp', tp: 'tp', 'dac khu': 'dk', dk: 'dk' };
  var GLUE = /(^| )(thi tran|thi xa|thanh pho|dac khu|phuong|quan|huyen|xa|tt|tx|tp|dk|p|q|h|x|f) ?0*(\d+)(?= |$)/g;
  var DROP = /(^| )(thi tran|thi xa|thanh pho|dac khu|phuong|quan|huyen|xa|tt|tx|tp|dk|p|q|h|x|f)(?= |$)/g;
  var MULTI = /(^| )(thi tran|thi xa|thanh pho|dac khu)(?= )/g;
  function norm(s) { return (' ' + fold(s).replace(/[^a-z0-9]+/g, ' ') + ' ').replace(GLUE, function (m, a, k, n) { return a + TYPE[k] + n; }).replace(MULTI, function (m, a, k) { return a + TYPE[k]; }).replace(/\s+/g, ' ').trim(); }
  function terms(q) { var s = ' ' + norm(q) + ' '; s = s.replace(DROP, ' ').replace(DROP, ' '); return s.trim() ? s.trim().split(' ') : []; }
  function hit(tk, words, ph) {
    if (ph && (' ' + words.join(' ')).indexOf(' ' + tk.join(' ')) < 0) { return false; }
    return tk.every(function (t) {
      if (/^[a-z]+\d+$/.test(t)) { return words.indexOf(t) >= 0; }
      if (/^\d+$/.test(t)) { return words.some(function (w) { return w === t || /^[a-z]+\d+$/.test(w) && w.replace(/^[a-z]+/, '') === t; }); }
      return words.some(function (w) { return w.indexOf(t) === 0; });
    });
  }
  function short(s) { return s.replace(/^Thành phố /, 'TP. ').replace(/^Thị xã /, 'TX. ').replace(/^Thị trấn /, 'TT. ').replace(/^Quận /, 'Q. ').replace(/^Huyện /, 'H. ').replace(/^Phường /, 'P. ').replace(/^Xã /, 'X. '); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }
  var NONE = '<li class="lmt__ward lmt__ward--none">Không thấy phường / xã này. <a class="lmt__ward-link" href="tel:0933000870">Gọi</a> hoặc <a class="lmt__ward-link" href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener">nhắn Zalo 0933 000 870</a> để hỏi giá khu vực của bạn.</li>';
  function fillWards(root, st, q) {
    var ul = root.querySelector('.lmt__wards');
    if (!ul) { return; }
    var tk = terms(q), scope = !tk.length && st.reg >= 0 ? st.regions[st.reg].codes : null, html = listWards(st, tk, true, scope);
    if (!html && tk.length) { html = listWards(st, tk, false, null); }
    ul.innerHTML = html || NONE;
  }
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
        note = '<span class="lmt__ward-old">Trước đây: ' + esc(dOnly || !o.w ? 'thuộc ' + short(o.d) : short(o.w) + ', ' + short(o.d)) + '</span>';
      }
      n++;
      var li = '<li class="lmt__ward" data-value="' + esc(w[0]) + '">' + esc(w[0]) + note + '</li>';
      if (note) { rest += li; } else { top += li; }
    });
    return top + rest;
  }
  function setRegion(root, st, i) {
    if (i < 0) { return; }
    st.reg = i;
    st.ward = '';
    st.group = st.regions[i].def;
    render(root, st);
    var s = root.querySelector('.lmt__search');
    if (s) { s.value = ''; }
    fillWards(root, st, '');
    if (window.history && history.replaceState) { var u = new URL(location.href); if (u.searchParams.has('phuong')) { u.searchParams.delete('phuong'); history.replaceState(null, '', u.toString()); } }
  }
  function pick(root, st, name, push) {
    var hit = null;
    st.wards.forEach(function (w) { if (!hit && (w[0] === name || w[2] === name)) { hit = w; } });
    st.ward = hit ? hit[0] : '';
    if (hit) { st.regions.forEach(function (r, i) { if (r.codes.indexOf(hit[1]) >= 0) { st.reg = i; } }); }
    st.group = hit ? hit[1] : (st.reg >= 0 ? st.regions[st.reg].def : st.def);
    render(root, st);
    if (push && window.history && history.replaceState) {
      var u = new URL(location.href);
      if (st.ward) { u.searchParams.set('phuong', hit[2]); } else { u.searchParams.delete('phuong'); }
      history.replaceState(null, '', u.toString());
    }
  }
  function init() {
    document.querySelectorAll('.lmt').forEach(function (root) {
      if (S.has(root)) { return; }
      var st = { touched: false, prov: root.getAttribute('data-value') || '', def: root.getAttribute('data-code') || '', wards: [], group: '', ward: '' };
      root.querySelectorAll('.lmt__group').forEach(function (li) {
        var c = li.getAttribute('data-code');
        li.textContent.split(';').forEach(function (w) { w = w.trim(); if (w) { st.wards.push([w, c]); } });
      });
      st.regions = [];
      st.reg = -1;
      root.querySelectorAll('.lmt__region').forEach(function (li, i) {
        st.regions.push({ el: li, codes: (li.getAttribute('data-code') || '').split(','), def: li.getAttribute('data-def') || '', name: li.getAttribute('data-value') || '' });
        if (li.classList.contains('lmt__region--js-on')) { st.reg = i; }
      });
      st.olds = {};
      root.querySelectorAll('.lmt__old').forEach(function (li) {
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
      var dt = root.querySelector('.lmt__picker');
      if (dt) { dt.open = false; }
      var onClick = function (e) {
        var rg = e.target.closest('.lmt__region');
        if (rg) { setRegion(root, st, st.regions.map(function (r) { return r.el; }).indexOf(rg)); if (dt) { dt.open = false; } return; }
        if (e.target.closest('.lmt__price--js-wait') && dt) { dt.open = true; fillWards(root, st, ''); var bar = root.querySelector('.lmt__bar'); if (bar) { bar.scrollIntoView({ block: 'center', behavior: 'smooth' }); } return; }
        var w = e.target.closest('.lmt__ward');
        if (w && w.getAttribute('data-value')) { pick(root, st, w.getAttribute('data-value'), true); if (dt) { dt.open = false; } var s = root.querySelector('.lmt__search'); if (s) { s.value = ''; } fillWards(root, st, ''); return; }
        if (e.target.closest('.lmt__overlay') || e.target.closest('.lmt__close')) { closePopup(root); return; }
        var b = e.target.closest('.lmt__btn-reg');
        if (b && !isEdit(root) && openPopup(root, st, b.closest('.lmt__card'))) { e.preventDefault(); return; }
        var sb = e.target.closest('.lmt__sendbox');
        if (sb && !isEdit(root) && !isPhone((root.querySelector('.lmt-phone') || {}).value)) { st.touched = true; checkForm(root, st, true); }
      };
      var onInput = function (e) {
        var t = e.target;
        if (t.classList.contains('lmt__search')) { fillWards(root, st, t.value); return; }
        if (t.classList.contains('lmt-phone')) { var c = cleanPhone(t.value); if (c !== t.value) { t.value = c; } checkForm(root, st, false); }
      };
      var onBlur = function (e) { if (e.target.classList && e.target.classList.contains('lmt-phone')) { st.touched = true; checkForm(root, st, false); } };
      var onKey = function (e) {
        if (e.key === 'Escape') { closePopup(root); return; }
        if ((e.key === 'Enter' || e.key === ' ') && e.target.closest && e.target.closest('.lmt__region') && root.contains(e.target)) { e.preventDefault(); e.target.closest('.lmt__region').click(); return; }
        if (e.key === 'Enter' && e.target.closest && e.target.closest('.lmt__send') && e.target.classList.contains('lmt__send--js-off')) { e.preventDefault(); }
      };
      var onToggle = function () { var ul = root.querySelector('.lmt__wards'); var s = root.querySelector('.lmt__search'); if (dt && dt.open && ul && !ul.children.length) { fillWards(root, st, s ? s.value : ''); } };
      root.addEventListener('click', onClick);
      root.addEventListener('input', onInput);
      root.addEventListener('focusout', onBlur);
      document.addEventListener('keydown', onKey);
      if (dt) { dt.addEventListener('toggle', onToggle); }
      S.set(root, { onClick: onClick, onInput: onInput, onBlur: onBlur, onKey: onKey, onToggle: onToggle, dt: dt });
      closePopup(root);
      var q = '';
      try { q = new URLSearchParams(location.search).get('phuong') || ''; } catch (err) { q = ''; }
      pick(root, st, q, false);
    });
  }
  function destroy() {
    document.querySelectorAll('.lmt').forEach(function (root) {
      var h = S.get(root);
      if (!h) { return; }
      root.removeEventListener('click', h.onClick);
      root.removeEventListener('input', h.onInput);
      root.removeEventListener('focusout', h.onBlur);
      document.removeEventListener('keydown', h.onKey);
      if (h.dt) { h.dt.removeEventListener('toggle', h.onToggle); }
      S.delete(root);
    });
  }
  window.lmtPrice = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
