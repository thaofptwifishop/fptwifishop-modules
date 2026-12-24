(function () {
  if (window.gskyDau && window.gskyDau.destroy) { window.gskyDau.destroy(); }
  var go = function (e) {
    var b = e.target.closest && e.target.closest('.gsky-go'), t = document.querySelector('.tgoi');
    if (!b || !t || /EditViewLight/i.test(location.href) || b.closest('.divWs1LightMainFrame')) { return; }
    e.preventDefault();
    window.scrollTo({ top: t.getBoundingClientRect().top + window.pageYOffset - 70, behavior: 'smooth' });
  };
  document.addEventListener('click', go);
  window.gskyDau = { init: function () { }, destroy: function () { document.removeEventListener('click', go); } };
})();
