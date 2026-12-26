(function () {
  var OFF = /^\/(thank-you|cam-on-ctv|cong-tac-vien|dang-ky-online|bao-gia-internet-fpt|mo-hinh-nha|cart|checkout|login|bang-gia-fpt)$/i;
  var ICON = {
    call: 'M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.24 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1.02z',
    zalo: 'M12 3C6.5 3 2 6.8 2 11.5c0 2.6 1.4 5 3.6 6.5L5 21l3.4-1.8c1.1.3 2.3.5 3.6.5 5.5 0 10-3.8 10-8.5S17.5 3 12 3zM8 10.3a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4zm4 0a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4zm4 0a1.2 1.2 0 1 1 0 2.4 1.2 1.2 0 0 1 0-2.4z',
    reg: 'M5 3h9l5 5v3.2l-7.4 7.4-.9 2.4H5a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zm8 1.6V9h4.4zM7 12v1.6h6V12zm0 3.2v1.6h4v-1.6zm13.6-2.6 1.8 1.8-6.4 6.4-2.6.8.8-2.6z',
    price: 'M12.6 2.6 21 3l.4 8.4-9.6 9.6a1.4 1.4 0 0 1-2 0L3 14.2a1.4 1.4 0 0 1 0-2zM16.6 5.8a1.6 1.6 0 1 0 0 3.2 1.6 1.6 0 0 0 0-3.2z',
    fix: 'M21.4 7.1 18 10.5l-3.6-.9-.9-3.6 3.4-3.4A6 6 0 0 0 9.2 10L2.9 16.3a2.2 2.2 0 0 0 0 3.1l1.7 1.7a2.2 2.2 0 0 0 3.1 0L14 14.8a6 6 0 0 0 7.4-7.7z'
  };
  function editing() {
    if (/EditViewLight/i.test(location.href)) { return true; }
    try { return window.top !== window && /EditViewLight/i.test(window.top.location.href); } catch (err) { return false; }
  }
  function item(kind, href, text, icon, blank) {
    return '<a class="mnt__baritem mnt__baritem--' + kind + '" href="' + href + '"' + (blank ? ' target="_blank" rel="noopener"' : '') + '><svg class="mnt__baricon" viewBox="0 0 24 24" aria-hidden="true"><path fill-rule="evenodd" d="' + ICON[icon] + '"></path></svg><span class="mnt__bartext">' + text + '</span></a>';
  }
  function third() {
    var side = document.querySelector('.tbs__sale .tbs__btn--solid');
    if (document.querySelector('.tgoi, .tch-form')) { return item('reg', '#dang-ky', 'Đăng ký', 'reg'); }
    if (side && /^\/cong-tac-vien/.test(side.getAttribute('href'))) { return item('reg', '/cong-tac-vien', 'Đăng ký', 'reg'); }
    return item('reg', side ? side.getAttribute('href') : '/lap-mang-fpt', 'Xem giá', 'price');
  }
  function init() {
    var root = document.querySelector('.mnt'), path = location.pathname.replace(/\/+$/, '');
    if (!root || editing() || OFF.test(path) || root.querySelector('.mnt__bar')) { return; }
    if (document.querySelector('[class*="-mbar"], .cop0-gcrbar')) { return; }
    var help = !!document.querySelector('.tbs--js-help'), nav = document.createElement('nav');
    nav.className = 'mnt__bar' + (help ? ' mnt__bar--two' : '');
    nav.setAttribute('aria-label', 'Liên hệ nhanh');
    nav.innerHTML = help
      ? item('call', 'tel:19006600', 'Báo hỏng 1900 6600', 'fix') + item('reg', 'tel:0933000870', 'Lắp mới 0933 000 870', 'call')
      : item('call', 'tel:0933000870', 'Gọi ngay', 'call') + item('zalo', 'https://zalo.me/0933000870', 'Zalo', 'zalo', true) + third();
    nav.addEventListener('click', function (e) {
      var a = e.target.closest('a[href="#dang-ky"]'), to = a && document.querySelector('.tgoi, .tch-form');
      if (to) { e.preventDefault(); to.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    });
    root.appendChild(nav);
  }
  function start() { window.setTimeout(init, 0); }
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', start); } else { start(); }
})();
