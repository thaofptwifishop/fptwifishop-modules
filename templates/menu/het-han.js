(function () {
  var K = '{{HET_HAN}}';
  if (new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10) <= K.den) { return; }
  if (/EditViewLight/i.test(location.href)) { return; }
  try { if (window.top !== window && /EditViewLight/i.test(window.top.location.href)) { return; } } catch (err) { }
  if (window.kmHetHan) { return; }
  window.kmHetHan = 1;
  var st = document.createElement('style'), img = 'img[src*="' + K.anh + '"]';
  st.textContent = '.light-main section:has(.tbn__img[src*="' + K.anh + '"]),.w57-banner:has(' + img + '):not(:has(img:not([src*="' + K.anh + '"]))),.w16-bloglist__items:has(a[href$="/' + K.an_the + '"]){display:none}';
  document.head.appendChild(st);
  var T = K.trang[decodeURIComponent(location.pathname).replace(/^\/+|\/+$/g, '')];
  if (!T) { return; }
  var D = T.doi || [], BODY = '.w47-blogdetail__first__text', done = false;
  function text(s) { return s.replace(/\s+/g, ' ').trim(); }
  function meta(sel, v) { document.querySelectorAll(sel).forEach(function (m) { m.setAttribute('content', v); }); }
  function swap(root) {
    root.querySelectorAll('p,li,h2,h3,tr,.answer-box,.step-sub').forEach(function (e) {
      if (!root.contains(e)) { return; }
      var t = text(e.textContent), r = D.find(function (x) { return t.indexOf(x[0]) === 0; });
      if (!r) { return; }
      if (r[1]) { e.innerHTML = r[1]; return; }
      var p = e.parentElement;
      e.remove();
      if (/^[UO]L$/.test(p.tagName) && !p.children.length) { p.remove(); }
    });
  }
  function schema(from) {
    document.querySelectorAll('script[type="application/ld+json"]').forEach(function (s) {
      var o;
      try { o = JSON.parse(s.textContent); } catch (err) { return; }
      if (o['@type'] === 'FAQPage') {
        if (T.than) { s.remove(); return; }
        o.mainEntity = [].concat(o.mainEntity || []).filter(function (q) { return !D.some(function (x) { return !x[1] && text(q.name).indexOf(x[0]) === 0; }); });
      }
      s.textContent = JSON.stringify(o, function (k, v) {
        var r = typeof v === 'string' && from.find(function (x) { return x[0] && x[0] === text(v); });
        return r ? r[1] : v;
      });
    });
  }
  function run() {
    if (done) { return; }
    done = true;
    var h = document.querySelector('.w47-blogdetail__first__heading__title'), b = document.querySelector(BODY), d = document.querySelector('meta[name="description"]'), from = [];
    if (T.title) {
      from.push([text(document.title), T.title]);
      document.title = T.title;
      meta('meta[property="og:title"],meta[name="twitter:title"]', T.title);
      if (h) { h.textContent = T.title; }
    }
    if (T.desc) {
      if (d) { from.push([text(d.content), T.desc]); }
      meta('meta[name="description"],meta[property="og:description"],meta[name="twitter:description"]', T.desc);
    }
    if (T.than && b) { b.innerHTML = T.than; }
    swap(b || document.querySelector('.light-main') || document.body);
    schema(from);
  }
  // before the scripts that read the headings of the article
  var mo = new MutationObserver(function () {
    var b = document.querySelector(BODY), s = b && b.closest('section');
    if (s && s.nextElementSibling) { mo.disconnect(); run(); }
  });
  if (document.readyState === 'loading') {
    mo.observe(document.documentElement, { childList: true, subtree: true });
    document.addEventListener('DOMContentLoaded', function () { mo.disconnect(); run(); schema([]); });
  } else { run(); }
})();
