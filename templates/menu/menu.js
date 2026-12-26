(function () {
  var S = new WeakMap();
  function isEdit(root) {
    if (/EditViewLight/i.test(location.href)) { return true; }
    try { if (window.top !== window && /EditViewLight/i.test(window.top.location.href)) { return true; } } catch (err) { }
    return !!root.closest('.divWs1LightMainFrame');
  }
  function setOpen(root, on) {
    root.classList.toggle('mnt--js-open', on);
    var b = root.querySelector('.mnt__burger');
    if (b) { b.setAttribute('aria-expanded', on ? 'true' : 'false'); }
  }
  function isMobile(root) {
    var b = root.querySelector('.mnt__burger');
    return !!b && window.getComputedStyle(b).display !== 'none';
  }
  function mark(root) {
    var path = location.pathname.replace(/\/+$/, '') || '/';
    root.querySelectorAll('.mnt__item').forEach(function (it) {
      it.classList.remove('mnt__item--js-on', 'mnt__item--js-open');
    });
    if (isEdit(root)) { return; }
    var hit = null;
    root.querySelectorAll('.mnt__item').forEach(function (it) {
      if (hit) { return; }
      it.querySelectorAll('a[href]').forEach(function (a) {
        if (!hit && a.getAttribute('href') === path) { hit = it; }
      });
    });
    if (hit) { hit.classList.add('mnt__item--js-on'); }
  }
  function find(root) {
    var i = root.querySelector('.mnt__input'), q = i ? i.value.replace(/\s+/g, ' ').trim() : '';
    if (!q) { if (i) { i.focus(); } return; }
    location.href = '/tim-kiem?q=' + encodeURIComponent(q);
  }
  function init() {
    document.querySelectorAll('.mnt').forEach(function (root) {
      if (S.has(root)) { return; }
      setOpen(root, false);
      mark(root);
      var onClick = function (e) {
        if (e.target.closest('.mnt__sbtn')) { find(root); return; }
        if (e.target.closest('.mnt__burger')) { setOpen(root, true); return; }
        if (e.target.closest('.mnt__close') || e.target.closest('.mnt__overlay')) { setOpen(root, false); return; }
        var link = e.target.closest('.mnt__link');
        if (link && isMobile(root)) {
          var it = link.closest('.mnt__item');
          if (it.classList.contains('mnt__item--has')) {
            e.preventDefault();
            it.classList.toggle('mnt__item--js-open');
          }
        }
      };
      var onKey = function (e) {
        if (e.key === 'Escape') { setOpen(root, false); }
        if (e.key === 'Enter' && !e.isComposing && e.target.closest && e.target.closest('.mnt__input') && root.contains(e.target)) { e.preventDefault(); find(root); }
      };
      root.addEventListener('click', onClick);
      document.addEventListener('keydown', onKey);
      S.set(root, { c: onClick, k: onKey });
    });
  }
  function destroy() {
    document.querySelectorAll('.mnt').forEach(function (root) {
      var h = S.get(root);
      if (!h) { return; }
      root.removeEventListener('click', h.c);
      document.removeEventListener('keydown', h.k);
      S.delete(root);
    });
  }
  if (window.mntMenu && window.mntMenu.destroy) { window.mntMenu.destroy(); }
  window.mntMenu = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
