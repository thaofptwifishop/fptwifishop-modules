  var D = __DATA__;
  var PH = '__PHUONG__';
  var VIEW = __VIEW__;
  var files = {};
  function loadWards(slug) {
    if (files[slug]) { return files[slug]; }
    var u = ['https://cdn.jsdelivr.net/gh/' + PH + slug + '.json', 'https://raw.githubusercontent.com/' + PH.replace('@', '/') + slug + '.json'];
    files[slug] = (function next(i) {
      if (i >= u.length || !window.fetch) { files[slug] = null; return Promise.resolve(null); }
      return fetch(u[i]).then(function (r) { if (!r.ok) { throw 0; } return r.json(); }).catch(function () { return next(i + 1); });
    })(0);
    return files[slug];
  }
  function priceOf(st, code, g, codes) {
    var i = D.c.indexOf(code), G = D.g[st.slug], v = null;
    if (g) { return G[g] ? G[g][i] : null; }
    codes.forEach(function (c) { if (G[c] && G[c][i] !== null) { v = G[c][i]; } });
    return v;
  }
  function setUrl(st) {
    if (!window.history || !history.replaceState) { return; }
    var u = new URL(location.href), w = '';
    st.wards.forEach(function (x) { if (x[0] === st.ward) { w = x[2]; } });
    u.searchParams.set('tinh', st.slug);
    if (w) { u.searchParams.set('phuong', w); } else { u.searchParams.delete('phuong'); }
    history.replaceState(null, '', u.toString());
  }
  function setRegion(root, st, i) {
    if (i < 0) { return; }
    st.reg = i;
    st.ward = '';
    st.group = st.regions[i].def;
    render(root, st);
    var s = root.querySelector('.lmt__search--ward');
    if (s) { s.value = ''; }
    if (st.ready) { fillWards(root, st, ''); }
    setUrl(st);
  }
  function pickWard(root, st, name, push) {
    var hit = null;
    st.wards.forEach(function (w) { if (!hit && (w[0] === name || w[2] === name)) { hit = w; } });
    if (!hit) { return; }
    st.ward = hit[0];
    st.group = hit[1];
    st.regions.forEach(function (r, i) { if (r.codes.indexOf(hit[1]) >= 0) { st.reg = i; } });
    render(root, st);
    if (push) { setUrl(st); }
  }
  function useWards(st, f) {
    st.olds = {};
    st.wards = f.w.map(function (w) { return [w[0], w[1]]; });
    Object.keys(f.o).forEach(function (name) {
      st.olds[name] = f.o[name].split(';').map(function (part) {
        var i = part.indexOf('='), d = part.slice(0, i).trim(), nd = norm(d).split(' ');
        return part.slice(i + 1).split(',').map(function (x) { x = x.trim(); return { w: x, d: d, nd: nd, nw: norm(x + ' ' + d).split(' ') }; });
      }).reduce(function (a, b) { return a.concat(b); }, []);
    });
    var key = function (s) { return fold(s.replace(/^(Phường|Xã|Đặc khu) /, '')); }, seen = {};
    st.wards.sort(function (a, b) { return key(a[0]).localeCompare(key(b[0])); });
    st.wards.forEach(function (w) { var k = slug(w[0]); seen[k] = (seen[k] || 0) + 1; w[2] = seen[k] > 1 ? k + '-' + seen[k] : k; w[3] = norm(w[0]).split(' '); });
    st.ready = true;
  }
  function needWards(root, st) {
    var ul = root.querySelector('.lmt__wards--ward'), s = root.querySelector('.lmt__search--ward'), at = st.slug;
    if (st.ready) { fillWards(root, st, s ? s.value : ''); return Promise.resolve(true); }
    if (ul) { ul.innerHTML = '<li class="lmt__ward lmt__ward--none">Đang tải danh sách phường / xã...</li>'; }
    return loadWards(at).then(function (f) {
      if (st.slug !== at) { return false; }
      if (!f) { if (ul) { ul.innerHTML = NONE.replace('Không thấy phường / xã này.', 'Chưa tải được danh sách.'); } return false; }
      if (!st.ready) { useWards(st, f); }
      fillWards(root, st, s ? s.value : '');
      return true;
    });
  }
  function setProv(root, st, i) {
    var p = D.p[i];
    if (!p) { return; }
    st.slug = p[0];
    st.prov = p[1];
    st.def = p[2];
    st.ward = '';
    st.wards = [];
    st.olds = {};
    st.ready = false;
    var ul = root.querySelector('.lmt__regions');
    ul.innerHTML = p[4].map(function (r) { return '<li class="lmt__region" role="button" tabindex="0"><span class="lmt__region-text">' + esc(r[0]) + '</span></li>'; }).join('');
    ul.classList.toggle('display-none', !p[4].length);
    var el = ul.querySelectorAll('.lmt__region');
    st.regions = p[4].map(function (r, k) { return { el: el[k], name: r[1], codes: r[2], def: r[3] }; });
    st.reg = p[3];
    st.group = st.reg >= 0 ? st.regions[st.reg].def : st.def;
    var c = root.querySelector('.lmt__picker-cur--prov'), w = root.querySelector('.lmt__wards--ward'), s = root.querySelector('.lmt__search--ward');
    if (c) { c.textContent = st.prov; }
    if (w) { w.innerHTML = ''; }
    if (s) { s.value = ''; }
    render(root, st);
  }
  function fillProv(root, q) {
    var k = fold(q).trim(), ul = root.querySelector('.lmt__wards--prov');
    if (!ul) { return; }
    ul.innerHTML = D.p.map(function (p, i) {
      var old = p[4].map(function (r) { return r[1]; }).join(', ');
      var at = -1;
      if (k && fold(p[1]).indexOf(k) < 0) { p[4].forEach(function (r, n) { if (at < 0 && fold(r[1]).indexOf(k) >= 0) { at = n; } }); if (at < 0) { return ''; } }
      return '<li class="lmt__ward" data-code="' + i + '" data-def="' + at + '">' + esc(p[1]) + (old ? '<span class="lmt__ward-old">Gồm ' + esc(old) + '</span>' : '') + '</li>';
    }).join('') || '<li class="lmt__ward lmt__ward--none">Không thấy tỉnh / thành này.</li>';
  }
  function view(root) {
    if (isEdit(root)) { return; }
    var v = VIEW[location.pathname.replace(/^\/|\/$/g, '')];
    if (!v) { return; }
    root.querySelectorAll('.lmt__sec').forEach(function (s) {
      var i = v.indexOf(s.id.replace('lmt-', ''));
      s.classList.toggle('lmt__sec--js-off', i < 0);
      s.style.order = i < 0 ? 9 : i;
    });
    tabs(root);
  }
  function tabs(root) {
    root.querySelectorAll('.lmt__tab-link').forEach(function (a) {
      var s = root.querySelector(a.getAttribute('href'));
      a.classList.toggle('lmt__tab-link--js-on', !!s && !s.classList.contains('lmt__sec--js-off'));
    });
  }
  function shut(root, keep) {
    root.querySelectorAll('.lmt__picker').forEach(function (d) { if (d !== keep) { d.open = false; } });
  }
  function init() {
    document.querySelectorAll('.lmt').forEach(function (root) {
      if (S.has(root)) { return; }
      var st = { touched: false, ready: false, wards: [], olds: {}, regions: [], reg: -1, group: '', ward: '' };
      var wardBox = root.querySelector('.lmt__picker--ward');
      var onClick = function (e) {
        var t = e.target, rg = t.closest('.lmt__region');
        if (rg) { setRegion(root, st, st.regions.map(function (r) { return r.el; }).indexOf(rg)); shut(root); return; }
        if (t.closest('.lmt__price--js-wait')) { wardBox.open = true; root.querySelector('.lmt__bar').scrollIntoView({ block: 'center', behavior: 'smooth' }); return; }
        var w = t.closest('.lmt__ward');
        if (w && w.hasAttribute('data-code')) { setProv(root, st, +w.getAttribute('data-code')); setRegion(root, st, +w.getAttribute('data-def')); setUrl(st); shut(root); return; }
        if (w && w.getAttribute('data-value')) { pickWard(root, st, w.getAttribute('data-value'), true); shut(root); var s = root.querySelector('.lmt__search--ward'); if (s) { s.value = ''; } return; }
        if (t.closest('.lmt__overlay') || t.closest('.lmt__close')) { closePopup(root); return; }
        var tb = t.closest('.lmt__tab-link');
        if (tb && !isEdit(root)) { var sec = root.querySelector(tb.getAttribute('href')); if (sec) { e.preventDefault(); sec.classList.remove('lmt__sec--js-off'); tabs(root); sec.scrollIntoView({ block: 'start', behavior: 'smooth' }); } return; }
        var b = t.closest('.lmt__btn-reg');
        if (b && !isEdit(root) && openPopup(root, st, b.closest('.lmt__card'))) { e.preventDefault(); return; }
        var sb = t.closest('.lmt__sendbox');
        if (sb && !isEdit(root) && !isPhone((root.querySelector('.lmt-phone') || {}).value)) { st.touched = true; checkForm(root, st, true); }
      };
      var onInput = function (e) {
        var t = e.target;
        if (t.classList.contains('lmt__search--prov')) { fillProv(root, t.value); return; }
        if (t.classList.contains('lmt__search--ward')) { if (st.ready) { fillWards(root, st, t.value); } return; }
        if (t.classList.contains('lmt-phone')) { var c = cleanPhone(t.value); if (c !== t.value) { t.value = c; } checkForm(root, st, false); }
      };
      var onBlur = function (e) { if (e.target.classList && e.target.classList.contains('lmt-phone')) { st.touched = true; checkForm(root, st, false); } };
      var onKey = function (e) {
        if (e.key === 'Escape') { closePopup(root); shut(root); return; }
        if (!e.target.closest || !root.contains(e.target)) { return; }
        var rg = e.target.closest('.lmt__region');
        if ((e.key === 'Enter' || e.key === ' ') && rg) { e.preventDefault(); rg.click(); return; }
        if (e.key === 'Enter' && e.target.closest('.lmt__send') && e.target.closest('.lmt__send').classList.contains('lmt__send--js-off')) { e.preventDefault(); }
      };
      var onToggle = function (e) {
        var d = e.target;
        if (!d.classList || !d.classList.contains('lmt__picker')) { return; }
        d.classList.toggle('lmt__picker--js-open', d.open);
        if (!d.open) { return; }
        shut(root, d);
        if (d === wardBox) { needWards(root, st); } else { var s = root.querySelector('.lmt__search--prov'); if (s) { s.value = ''; } fillProv(root, ''); }
      };
      var onDoc = function (e) { if (!e.target.closest || !e.target.closest('.lmt__picker')) { shut(root); } };
      root.addEventListener('click', onClick);
      root.addEventListener('input', onInput);
      root.addEventListener('focusout', onBlur);
      root.addEventListener('toggle', onToggle, true);
      document.addEventListener('keydown', onKey);
      document.addEventListener('click', onDoc);
      S.set(root, { onClick: onClick, onInput: onInput, onBlur: onBlur, onKey: onKey, onToggle: onToggle, onDoc: onDoc });
      closePopup(root);
      shut(root);
      view(root);
      var q = new URLSearchParams(location.search), at = 0, want = q.get('tinh');
      D.p.forEach(function (p, i) { if (p[0] === (want || root.getAttribute('data-value'))) { at = i; } });
      setProv(root, st, at);
      if (want === st.slug && q.get('phuong')) { needWards(root, st).then(function (ok) { if (ok) { pickWard(root, st, q.get('phuong'), false); } }); }
    });
  }
  function destroy() {
    document.querySelectorAll('.lmt').forEach(function (root) {
      var h = S.get(root);
      if (!h) { return; }
      root.removeEventListener('click', h.onClick);
      root.removeEventListener('input', h.onInput);
      root.removeEventListener('focusout', h.onBlur);
      root.removeEventListener('toggle', h.onToggle, true);
      document.removeEventListener('keydown', h.onKey);
      document.removeEventListener('click', h.onDoc);
      S.delete(root);
    });
  }
  window.lmtPrice = { init: init, destroy: destroy };
  init();
})();
