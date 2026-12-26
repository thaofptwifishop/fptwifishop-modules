(function () {
  if (window.gskySo && window.gskySo.destroy) { window.gskySo.destroy(); }
  var pick = function (t, k, v) {
    var b = Array.prototype.filter.call(t.querySelectorAll('button'), function (x) { return x.getAttribute('data-' + k) === v; })[0];
    if (b) { b.click(); }
  };
  var go = function (e) {
    var b = e.target.closest && e.target.closest('.gskc__btn'), t = document.querySelector('.tgoi');
    if (!b || !t || !b.getAttribute('data-value') || /EditViewLight/i.test(location.href) || b.closest('.divWs1LightMainFrame')) { return; }
    e.preventDefault();/*DONG*/
    pick(t, 'dv', b.getAttribute('data-code'));
    pick(t, 'goi', b.getAttribute('data-value'));
    window.scrollTo({ top: t.getBoundingClientRect().top + window.pageYOffset - 70, behavior: 'smooth' });
  };
  var init = function () {
    var t = new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10), ed = /EditViewLight/i.test(location.href);
    try { ed = ed || /EditViewLight/i.test(window.top.location.href); } catch (e) { }
    document.querySelectorAll('.gskc__km').forEach(function (k) { k.classList.toggle('gskc__km--js-on', ed || (t >= '__TU__' && t <= '__DEN__')); });
  };
  init();
  document.addEventListener('click', go);
  window.gskySo = { init: init, destroy: function () { document.removeEventListener('click', go); } };
})();
