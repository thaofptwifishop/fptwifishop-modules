(function () {
  var S = new WeakMap();
  var REPO = 'thaofptwifishop/fptwifishop-modules';
  var SRC = ['https://cdn.jsdelivr.net/gh/' + REPO + '@main/data/tim-kiem.json', 'https://raw.githubusercontent.com/' + REPO + '/main/data/tim-kiem.json'];
  var GROUPS = [['g', 'Gói cước và dịch vụ'], ['k', 'Giá theo tỉnh thành'], ['s', 'Camera, modem'], ['h', 'Công cụ, thông tin'], ['b', 'Bài viết, hướng dẫn']];
  var FIRST = 6;
  var SAME = [[/\bwi fi\b/g, 'wifi'], [/\b(pass|password|mat ma)\b/g, 'mat khau'], [/\bti vi\b/g, 'tivi'], [/\b(cam) (an ninh|wifi)\b/g, 'camera $2'], [/\bfpt play box\b/g, 'box'], [/\b(tp ?hcm|hcmc|tp ho chi minh|thanh pho ho chi minh|tphcm)\b/g, 'ho chi minh']];
  var WORDS = /^(lap|dat|mang|wifi|internet|fpt|gia|bang|bao|goi|cuoc|dang|ky|tinh|thanh|pho|tp|quan|huyen|phuong|xa|o|tai|combo|truyen|hinh|camera)$/;
  var SOFT = { fpt: 1, telecom: 1, mang: 1, internet: 1, cho: 1, la: 1, gi: 1, cua: 1, va: 1, tai: 1, o: 1, thi: 1, bi: 1, nao: 1, the: 1, nhu: 1, co: 1, khong: 1, duoc: 1, cach: 1, lam: 1, sao: 1, toi: 1, minh: 1, nha: 1, muon: 1, can: 1, xem: 1, hoi: 1, ve: 1, den: 1, bao: 1, nhieu: 1, moi: 1, nhat: 1 };
  function editing() {
    if (/EditViewLight/i.test(location.href)) { return true; }
    try { return window.top !== window && /EditViewLight/i.test(window.top.location.href); } catch (err) { return false; }
  }
  function fold(s) { return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[đĐ]/g, 'd').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); }
  function key(w) { var m = w.normalize('NFD').match(/[\u0300-\u036f]/g) || []; return fold(w) + '|' + m.sort().join('') + (/đ/i.test(w) ? 'd' : ''); }
  function keys(s) { return (s.toLowerCase().match(/[^\s\u0000-\u002f:-@[-`{-~–—“”‘’…]+/g) || []).map(key); }
  function same(s) { return SAME.reduce(function (t, r) { return t.replace(r[0], r[1]); }, s); }
  function load() {
    function get(i) { return fetch(SRC[i] + '?d=' + new Date().toISOString().slice(0, 10)).then(function (r) { if (!r.ok) { throw r.status; } return r.json(); }).catch(function (e) { if (i + 1 < SRC.length) { return get(i + 1); } throw e; }); }
    return get(0).then(function (d) {
      return d.p.map(function (x) {
        var t = same(fold(x[1])), k = same((x[4] || '').replace(/,/g, ' '));
        return { url: x[0], name: x[1], des: x[2], group: x[3], t: ' ' + t + ' ', tw: t.split(' '), k: ' ' + k + ' ', kw: k ? k.split(' ') : [], d: ' ' + same(fold(x[2])) + ' ', u: ' ' + fold(x[0]) + ' ', acc: keys(x[1]), names: x[3] === 'k' ? (x[4] || '').split(',') : null, local: !!x[5] };
      });
    });
  }
  function has(list, w) { return list.some(function (x) { return x.indexOf(w) === 0; }); }
  function word(r, w, last, acc) {
    var s = ' ' + w + ' ', want = acc.filter(function (k) { return k.indexOf(w + '|') === 0 && k.length > w.length + 1; });
    if (r.t.indexOf(s) >= 0) { return want.length && !want.some(function (k) { return r.acc.indexOf(k) >= 0; }) ? 1 : 10; }
    if (r.k.indexOf(s) >= 0) { return 8; }
    if (last && w.length > 1 && has(r.tw, w)) { return 7; }
    if (last && w.length > 1 && has(r.kw, w)) { return 5; }
    if (r.u.indexOf(s) >= 0) { return 4; }
    if (r.d.indexOf(s) >= 0) { return 3; }
    return 0;
  }
  function place(names, q, ws) {
    var full = ' ' + q + ' ', best = 0, i = 0, tail;
    names.forEach(function (n) { if (n.length > 2 && full.indexOf(' ' + n + ' ') >= 0) { best = Math.max(best, 60 + n.length / 10); } });
    while (i < ws.length && WORDS.test(ws[i])) { i += 1; }
    tail = ws.slice(i).join(' ');
    return best || (tail.length > 2 && has(names, tail) ? 30 : 0);
  }
  function score(r, q, ws, acc) {
    if (r.names) { return place(r.names, q, ws); }
    var hard = ws.filter(function (w) { return !SOFT[w]; }), n = 0, miss = 0, i;
    ws.forEach(function (w, j) {
      var p = word(r, w, j === ws.length - 1, acc), soft = SOFT[w] && hard.length;
      if (p < 2 && !soft) { miss += 1; }
      n += soft ? p / 5 : p;
    });
    if (miss && (miss > 1 || hard.length < 3)) { return 0; }
    if (r.t.indexOf(' ' + q + ' ') >= 0) { n += 14 + Math.max(0, 3 - r.t.indexOf(' ' + q + ' ') / 10); } else if (r.k.indexOf(' ' + q + ' ') >= 0) { n += 12; } else {
      for (i = 0; i + 1 < ws.length; i += 1) { if (r.t.indexOf(' ' + ws[i] + ' ' + ws[i + 1] + ' ') >= 0) { n += 4; } else if (r.k.indexOf(' ' + ws[i] + ' ' + ws[i + 1] + ' ') >= 0) { n += 3; } }
    }
    if (r.group !== 'b') { n += 3; }
    return n - miss * 8 - (r.local ? 5 : 0) - r.tw.length / 20;
  }
  function find(rows, text) {
    var q = same(fold(text)), ws = q ? q.split(' ') : [], acc = keys(text);
    if (!ws.length) { return null; }
    var hit = rows.map(function (r) { return { r: r, n: score(r, q, ws, acc) }; }).filter(function (x) { return x.n > 2; });
    var top = hit.reduce(function (m, x) { return Math.max(m, x.n); }, 0);
    hit = hit.filter(function (x) { return x.n >= top * 0.42; }).sort(function (a, b) { return b.n - a.n; });
    return GROUPS.map(function (g, i) {
      var l = hit.filter(function (x) { return x.r.group === g[0]; });
      return { name: g[1], rows: l.map(function (x) { return x.r; }), best: l.length ? l[0].n : 0, i: i };
    }).filter(function (g) { return g.rows.length; }).sort(function (a, b) { return b.best - a.best || a.i - b.i; });
  }
  function el(tag, cls, text) { var e = document.createElement(tag); e.className = cls; if (text) { e.textContent = text; } return e; }
  function row(r) {
    var li = el('li', 'tks__item'), a = el('a', 'tks__link'), t = el('span', 'tks__text');
    a.href = r.url;
    t.appendChild(el('span', 'tks__name', r.name));
    if (r.des) { t.appendChild(el('span', 'tks__des', r.des)); }
    a.appendChild(t);
    a.insertAdjacentHTML('beforeend', '<svg class="tks__go" viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5.6 1.4-1.4 7.8 7.8-7.8 7.8L9 18.4l6.4-6.4z"></path></svg>');
    li.appendChild(a);
    return li;
  }
  function draw(root, res, text) {
    var out = root.querySelector('.tks__out'), n = res ? res.reduce(function (s, g) { return s + g.rows.length; }, 0) : 0;
    out.textContent = '';
    root.classList.toggle('tks--js-none', !!res && !n);
    root.querySelector('.tks__count').textContent = !res ? '' : n ? 'Có ' + n + ' kết quả cho “' + text + '”' : '';
    (res || []).forEach(function (g) {
      var box = el('div', 'tks__group'), ul = el('ul', 'tks__list'), more;
      box.appendChild(el('h2', 'tks__gname', g.name));
      g.rows.slice(0, FIRST).forEach(function (r) { ul.appendChild(row(r)); });
      box.appendChild(ul);
      if (g.rows.length > FIRST) {
        more = el('button', 'tks__more', 'Xem thêm ' + (g.rows.length - FIRST) + ' kết quả');
        more.type = 'button';
        more.addEventListener('click', function () { g.rows.slice(FIRST, 60).forEach(function (r) { ul.appendChild(row(r)); }); more.remove(); });
        box.appendChild(more);
      }
      out.appendChild(box);
    });
  }
  function init() {
    if (editing()) { return; }
    document.querySelectorAll('.tks').forEach(function (root) {
      if (S.has(root)) { return; }
      var input = root.querySelector('.tks__input'), rows = null, timer = 0, bad = false;
      function run(keep) {
        var text = input.value.replace(/\s+/g, ' ').trim();
        if (keep && window.history.replaceState) { window.history.replaceState(null, '', text ? '?q=' + encodeURIComponent(text) : location.pathname); }
        document.title = (text ? text + ' – ' : '') + 'Tìm kiếm | fptwifishop.vn';
        if (bad && text) { draw(root, [], text); return; }
        if (!rows) { root.querySelector('.tks__count').textContent = text ? 'Đang tìm…' : ''; return; }
        draw(root, find(rows, text), text);
      }
      var onInput = function () { window.clearTimeout(timer); timer = window.setTimeout(function () { run(true); }, 250); };
      var onKey = function (e) { if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); window.clearTimeout(timer); run(true); input.blur(); } };
      var onClick = function (e) {
        var c = e.target.closest('.tks__chip');
        if (c) { e.preventDefault(); input.value = c.getAttribute('data-value') || c.textContent.trim(); run(true); return; }
        if (e.target.closest('.tks__btn')) { run(true); if (!input.value.trim()) { input.focus(); } }
      };
      input.value = new URLSearchParams(location.search).get('q') || '';
      input.addEventListener('input', onInput);
      input.addEventListener('keydown', onKey);
      root.addEventListener('click', onClick);
      S.set(root, { input: input, a: onInput, k: onKey, c: onClick });
      run(false);
      load().then(function (l) { rows = l; run(false); }, function () { bad = true; run(false); });
      if (!input.value && window.matchMedia('(min-width:801px)').matches) { input.focus(); }
    });
  }
  function destroy() {
    document.querySelectorAll('.tks').forEach(function (root) {
      var h = S.get(root);
      if (!h) { return; }
      h.input.removeEventListener('input', h.a);
      h.input.removeEventListener('keydown', h.k);
      root.removeEventListener('click', h.c);
      S.delete(root);
    });
  }
  if (window.tksSearch && window.tksSearch.destroy) { window.tksSearch.destroy(); }
  window.tksSearch = { init: init, destroy: destroy, find: find, fold: fold };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
