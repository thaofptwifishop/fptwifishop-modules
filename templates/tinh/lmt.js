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
    var plan = nm ? nm.textContent.trim() + (pr ? ' - ' + pr.textContent.trim() + '/tháng' : '') : '';
    var area = st.ward ? st.prov + ' - ' + st.ward : st.prov;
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
  function render(root, st) {
    var g = st.group;
    var where = root.querySelector('.lmt__where-name');
    if (where) { where.textContent = st.ward ? st.prov + ' - ' + st.ward : st.prov; }
    var cur = root.querySelector('.lmt__picker-cur');
    if (cur) { cur.textContent = st.ward || 'Chọn phường / xã của bạn'; }
    root.querySelectorAll('.lmt__card').forEach(function (card) {
      var v = null;
      card.querySelectorAll('.lmt__p').forEach(function (p) { var c = p.getAttribute('data-code'); if (c === 'all' || c === g) { v = p.textContent.trim(); } });
      card.classList.toggle('display-none', !v);
      if (!v) { return; }
      var pr = card.querySelector('.lmt__price');
      if (pr) { pr.textContent = money(v); }
    });
    root.querySelectorAll('.lmt__sec').forEach(function (sec) {
      sec.classList.toggle('display-none', !sec.querySelector('.lmt__card:not(.display-none)'));
    });
  }
  function fillWards(root, st, q) {
    var ul = root.querySelector('.lmt__wards');
    if (!ul) { return; }
    var k = fold(q).trim(), html = '', n = 0;
    st.wards.forEach(function (w) {
      if (n >= 200 || (k && fold(w[0]).indexOf(k) < 0)) { return; }
      n++;
      html += '<li class="lmt__ward" data-value="' + w[0].replace(/"/g, '') + '">' + w[0] + '</li>';
    });
    ul.innerHTML = html || '<li class="lmt__ward">Không thấy phường / xã này</li>';
  }
  function pick(root, st, name, push) {
    var hit = null;
    st.wards.forEach(function (w) { if (!hit && (w[0] === name || w[2] === name)) { hit = w; } });
    st.ward = hit ? hit[0] : '';
    st.group = hit ? hit[1] : st.def;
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
      st.wards.sort(function (a, b) { return fold(a[0].replace(/^(Phường|Xã|Đặc khu) /, '')).localeCompare(fold(b[0].replace(/^(Phường|Xã|Đặc khu) /, ''))); });
      var seen = {};
      st.wards.forEach(function (w) { var k = slug(w[0]); seen[k] = (seen[k] || 0) + 1; w.push(seen[k] > 1 ? k + '-' + seen[k] : k); });
      var dt = root.querySelector('.lmt__picker');
      if (dt) { dt.open = false; }
      var onClick = function (e) {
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
