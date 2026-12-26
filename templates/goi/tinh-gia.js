(function () {
  if (window.tgoiTinh && window.tgoiTinh.destroy) { window.tgoiTinh.destroy(); }
  var D = __DATA__;
  var PH = '__PHUONG__';
  var S = new WeakMap();
  var files = {};
  var TEN = { sau: 'Trả sau', t3: 'Trả trước 3 tháng', t6: 'Trả trước 6 tháng', t12: 'Trả trước 12 tháng' };
__CHUNG__
__DKO__
  function payOf(ma) { return / F[123]( |$)/.test(ma) ? ['t3', 't6', 't12'] : (/BIZ|LUX/i.test(ma) ? ['sau', 't6', 't12'] : ['sau', 't3', 't6', 't12']); }
  function more(st) {
    var p = prov(st), o = [['tinh', p[0]], ['vung', st.ws || st.r < 1 && p[4] < 1 ? '' : st.r], ['phuong', st.ws], ['goi', slug(st.ma)], ['tra', st.pay]];
    return '/dang-ky-online?' + o.filter(function (x) { return x[1] !== ''; }).map(function (x) { return x[0] + '=' + encodeURIComponent(x[1]); }).join('&');
  }
  function render(root, st) {
    fix(st);
    var p = prov(st), g = find(st.ma), v = price(st, g), hint = q(root, '.tgoi__hint'), o = quote(st, g, v);
    q(root, '.tgoi-cur-prov').textContent = p[1];
    q(root, '.tgoi-cur-ward').textContent = st.ward || 'Chọn phường / xã';
    html(q(root, '.tgoi__regions'), opts(p[3].map(function (r, i) { return [String(i), esc(r[0])]; }), 'tgoi__opt', 'vung', String(st.r)));
    show(q(root, '.tgoi__regions'), p[3].length > 1);
    hint.textContent = !st.g ? 'Khu vực này có nhiều mức giá. Bạn chọn phường / xã để xem đúng giá.' : 'Đây là giá phổ biến của khu vực. Bạn chọn phường / xã để xem đúng giá.';
    show(hint, !st.ward && (codesOf(st).length > 1 || !st.g));
/*DONG_VE*/    html(q(root, '.tgoi-svc-list'), opts(['net', 'tv', 'tri'].filter(function (s) { return D.dv[s] && sold(st, st.d, s).length; }).map(function (s) { return [s, D.dv[s]]; }), 'tgoi__opt', 'dv', st.s));
    html(q(root, '.tgoi-ver-list'), opts(sold(st, st.d, st.s).map(function (x) {
      return [x.ma, '<span class="tgoi__ver-name">' + esc(x.v) + '</span><span class="tgoi__ver-fit">' + esc(x.w) + '</span><span class="tgoi__ver-fit">' + esc(x.h) + '</span><span class="tgoi__ver-price">' + label(price(st, x)) + '</span>'];
    }), 'tgoi__ver', 'goi', st.ma));
    html(q(root, '.tgoi-pay-list'), opts(payOf(st.ma).map(function (k) { return [k, TEN[k]]; }), 'tgoi__opt', 'tra', st.pay));
    q(root, '.tgoi__name').textContent = 'Gói ' + g.ten;
    q(root, '.tgoi__place').textContent = place(st);
    html(q(root, '.tgoi__rows'), o.rows);
    if (!isEdit(root)) { q(root, '.tgoi__detail-link').setAttribute('href', more(st)); }
    st.sum = D.src + ' | ' + g.ten + ' | ' + o.sum;
    form(root, st);
  }
  function form(root, st) {
    var n = q(root, '.tgoi-name'), t = q(root, '.tgoi-phone'), ed = isEdit(root), okN = n.value.trim().length > 1, okT = isPhone(t.value);
    q(root, '.tgoi-sum').value = st.sum;
    q(root, '.tgoi-area').value = place(st);
    q(root, '.tgoi__send').classList.toggle('tgoi__send--js-off', !ed && !(okN && okT));
    q(n.parentNode, '.tgoi__err').classList.toggle('tgoi__err--js-show', !ed && !okN && !!st.tn);
    q(t.parentNode, '.tgoi__err').classList.toggle('tgoi__err--js-show', !ed && !okT && !!st.tt);
  }
  function start(root) {
    if (S.has(root)) { return; }
    var a0 = parse(today()), st = { d: D.dong[0].id, s: 'net', ma: '', pay: 'sau', date: iso(new Date(a0.getFullYear(), a0.getMonth(), a0.getDate() + 1)), wards: null };
    shut(root);
    setProv(root, st, 0, -1);
    var click = function (e) {
      var t = e.target, b = t.closest('button'), w = t.closest('.tgoi__ward');
      if (b && root.contains(b)) {
        var k = [/*DONG_K*/'vung', 'dv', 'goi', 'tra'].filter(function (n) { return b.hasAttribute('data-' + n); })[0], v = k && b.getAttribute('data-' + k), c = b.className.split(' ')[0];
        if (!k) { return; }
        if (k === 'vung') { setRegion(st, +v); }/*DONG_BAM*/ else if (k === 'dv') { st.s = v; } else if (k === 'goi') { st.ma = v; } else { st.pay = v; }
        render(root, st);
        root.querySelectorAll('.' + c).forEach(function (x) { if (x.getAttribute('data-' + k) === v) { x.focus({ preventScroll: true }); } });
        return;
      }
      if (w && w.hasAttribute('data-tinh')) { setProv(root, st, +w.getAttribute('data-tinh'), +w.getAttribute('data-vung')); }
      else if (w && w.getAttribute('data-value')) { setWard(st, w.getAttribute('data-value')); }
      else {
        if (t.closest('.tgoi__sendbox') && !isEdit(root)) {
          st.tn = st.tt = 1; form(root, st);
          if (q(root, '.tgoi__send').classList.contains('tgoi__send--js-off')) { q(root, q(root, '.tgoi-name').value.trim().length > 1 ? '.tgoi-phone' : '.tgoi-name').focus(); }
        }
        return;
      }
      q(root, '.tgoi-search-prov').value = ''; q(root, '.tgoi-search-ward').value = '';
      shut(root); render(root, st);
    };
    var input = function (e) {
      var c = e.target.classList;
      if (c.contains('tgoi-search-prov')) { fillProv(root); }
      else if (c.contains('tgoi-search-ward')) { if (st.wards) { fillWards(root, st); } }
      else if (c.contains('tgoi__input')) {
        if (c.contains('tgoi-phone')) { var v = cleanPhone(e.target.value); if (v !== e.target.value) { e.target.value = v; } }
        form(root, st);
      }
    };
    var blur = function (e) {
      if (!e.target.value) { return; }
      if (e.target.classList.contains('tgoi-name')) { st.tn = 1; form(root, st); }
      if (e.target.classList.contains('tgoi-phone')) { st.tt = 1; form(root, st); }
    };
    var toggle = function (e) {
      var d = e.target;
      if (!d.open || !d.classList.contains('tgoi__picker')) { return; }
      shut(root, d);
      if (d.classList.contains('tgoi__picker--prov')) { fillProv(root); } else { needWards(root, st); }
    };
    var doc = function (e) { if (!e.target.closest || !e.target.closest('.tgoi__picker')) { shut(root); } };
    var key = function (e) { if (e.key === 'Escape') { shut(root); } };
    var on = [[root, 'click', click], [root, 'input', input], [root, 'focusout', blur], [root, 'toggle', toggle, true], [document, 'click', doc], [document, 'keydown', key]];
    on.forEach(function (x) { x[0].addEventListener(x[1], x[2], !!x[3]); });
    S.set(root, function () { on.forEach(function (x) { x[0].removeEventListener(x[1], x[2], !!x[3]); }); });
    render(root, st);
  }
  function init() { document.querySelectorAll('.tgoi').forEach(start); }
  function destroy() { document.querySelectorAll('.tgoi').forEach(function (r) { if (S.has(r)) { S.get(r)(); S.delete(r); } }); }
  window.tgoiTinh = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
