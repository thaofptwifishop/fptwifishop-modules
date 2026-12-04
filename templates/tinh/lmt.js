(function () {
  var S = new WeakMap();
  function fold(s) { return (s || '').toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[̀-ͯ]/g, ''); }
  function slug(s) { return fold(s).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function money(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + 'đ'; }
  function openPopup(note) {
    var popup = document.querySelector('.w76-ctaregister-2-cop0');
    if (!popup) { return false; }
    var main = document.querySelector('.light-main');
    popup.classList.remove('ws1PopUpSet');
    popup.classList.add('ws1PopUpApply');
    setTimeout(function () {
      var group = popup.querySelector('.w76-ctaregister-2__group');
      if (group && !group.querySelector('.ws1PopupClose')) { var c = document.createElement('div'); c.className = 'ws1PopupClose'; c.innerHTML = '<i class="fas fa-times-circle"></i>'; group.appendChild(c); }
      if (main && !main.querySelector('.ws1MainBackGround')) { var bg = document.createElement('div'); bg.className = 'ws1MainBackGround'; main.appendChild(bg); }
    }, 10);
    var box = popup.querySelector('[data-formname="noidung"]');
    if (box && !box.value) { box.value = note; }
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
      var btn = card.querySelector('.lmt__btn-reg');
      var nm = card.querySelector('.lmt__name');
      if (btn && nm) { btn.setAttribute('data-note', 'Đăng ký gói ' + nm.textContent.trim() + ' - ' + money(v) + '/tháng (' + (st.ward || st.prov) + ')'); }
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
      var st = { prov: root.getAttribute('data-value') || '', def: root.getAttribute('data-code') || '', wards: [], group: '', ward: '' };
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
        var b = e.target.closest('.lmt__btn-reg');
        if (b && !document.body.classList.contains('ws1EditViewSite') && openPopup(b.getAttribute('data-note') || 'Đăng ký tư vấn gói cước')) { e.preventDefault(); }
      };
      var onInput = function (e) { if (e.target.classList.contains('lmt__search')) { fillWards(root, st, e.target.value); } };
      var onToggle = function () { var ul = root.querySelector('.lmt__wards'); var s = root.querySelector('.lmt__search'); if (dt && dt.open && ul && !ul.children.length) { fillWards(root, st, s ? s.value : ''); } };
      root.addEventListener('click', onClick);
      root.addEventListener('input', onInput);
      if (dt) { dt.addEventListener('toggle', onToggle); }
      S.set(root, { onClick: onClick, onInput: onInput, onToggle: onToggle, dt: dt });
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
      if (h.dt) { h.dt.removeEventListener('toggle', h.onToggle); }
      S.delete(root);
    });
  }
  window.lmtPrice = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
