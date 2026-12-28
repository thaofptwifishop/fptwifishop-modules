(function () {
  if (window.dkoTinh && window.dkoTinh.destroy) { window.dkoTinh.destroy(); }
  var D = __DATA__;
  var PH = '__PHUONG__';
  var QR = '__QR__';
  var S = new WeakMap();
  var files = {};
  var ready = new WeakMap();
  var SHOT = ['https://cdn.jsdelivr.net/npm/html2canvas@1.4.1/dist/html2canvas.min.js', 'https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js'];
  var TEN = { sau: 'Trả sau', t3: 'Trả trước 3 tháng', t6: 'Trả trước 6 tháng', t12: 'Trả trước 12 tháng' };
__CHUNG__
  function q(r, s) { return r.querySelector(s); }
  function fmt(v) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + 'đ'; }
  function two(n) { return (n < 10 ? '0' : '') + n; }
  function dmy(d) { return two(d.getDate()) + '/' + two(d.getMonth() + 1) + '/' + d.getFullYear(); }
  function iso(d) { return d.getFullYear() + '-' + two(d.getMonth() + 1) + '-' + two(d.getDate()); }
  function today() { return new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10); }
  function parse(s) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null; }
  function html(el, h) { if (el && el.innerHTML !== h) { el.innerHTML = h; } }
  function show(el, on) { if (el) { el.classList.toggle('dko__off--js', !on); } }
  function find(ma) { return D.goi.filter(function (g) { return g.ma === ma; })[0]; }
  function dong(id) { return D.dong.filter(function (d) { return d.id === id; })[0]; }
  function prov(st) { return D.p[st.p]; }
  function codesOf(st) { var r = prov(st)[3][st.r]; return r ? r[2] : Object.keys(D.g[prov(st)[0]]); }
  function price(st, g) {
    var G = D.g[prov(st)[0]], i = D.goi.indexOf(g);
    if (st.g) { return G[st.g][i]; }
    var vs = codesOf(st).map(function (c) { return G[c][i]; }).filter(function (v) { return v !== null; });
    if (!vs.length) { return null; }
    return vs.every(function (v) { return v === vs[0]; }) ? vs[0] : -1;
  }
  function sold(st, d, s) { return D.goi.filter(function (g) { return g.d === d && (!s || g.s === s) && price(st, g) !== null; }); }
  function payOf(ma) { return / F[123]( |$)/.test(ma) ? ['t3', 't6', 't12'] : (/BIZ|LUX/i.test(ma) ? ['sau', 't6', 't12'] : ['sau', 't3', 't6', 't12']); }
  function camOf(st, g) { return st.pay === 't12' && !!g.cam; }
  function promo(st, g) {
    var t = today(), k = D.km;
    if (!k || !st.g || st.pay === 't12' || t < k.tu || t > k.den || st.date > k.den) { return null; }
    var l = k.nhom[st.g] || k.nhom[st.g.replace(/[A-Z]$/, '')];
    return l && l.indexOf(g.ma) >= 0 ? k : null;
  }
  function kmMonths(k, on) {
    var e = parse(k.den), l = [], d = new Date(on.getFullYear(), on.getMonth(), 1);
    while (d <= e && l.length < k.th) { l.push(d.getMonth() + 1); d = new Date(d.getFullYear(), d.getMonth() + 1, 1); }
    return l;
  }
  function offOf(v, k, on, m) {
    var last = new Date(on.getFullYear(), on.getMonth() + 1, 0).getDate(), n = last - on.getDate() + 1, c = Math.min(kmMonths(k, on).length, m), one = Math.round(v * k.pt / 10000) * 100;
    return c ? Math.round(one * n / last / 100) * 100 + one * (c - 1) : 0;
  }
  function kmDays(k, on) {
    var n = new Date(on.getFullYear(), on.getMonth() + 1, 0).getDate() - on.getDate() + 1;
    return kmMonths(k, on).map(function (x, i) { return 'tháng ' + x + (i || on.getDate() === 1 ? '' : ' (' + n + ' ngày)'); }).join(', ');
  }
  function label(v) { return v === -1 ? 'Chọn phường / xã' : (v ? fmt(v) + '/tháng' : 'Gọi báo giá'); }
  function fix(st) {
    var l = sold(st, st.d);
    if (!l.length) { st.d = 'sky'; l = sold(st, 'sky'); }
    if (!l.some(function (g) { return g.s === st.s; })) { st.s = l[0].s; }
    l = l.filter(function (g) { return g.s === st.s; });
    if (!l.some(function (g) { return g.ma === st.ma; })) { st.ma = l[0].ma; }
    if (payOf(st.ma).indexOf(st.pay) < 0) { st.pay = payOf(st.ma)[0]; }
  }
  function row(k, v, c) { return '<li class="dko__row' + (c ? ' dko__row--' + c : '') + '"><span class="dko__key">' + k + '</span><span class="dko__val">' + v + '</span></li>'; }
  function step(w, t) { return '<li class="dko__step"><span class="dko__when">' + w + '</span>' + t + '</li>'; }
  function quote(st, g, v) {
    var d = dong(g.d), phi = d.phi || D.phi, km = promo(st, g), k = st.nokm ? null : km, on = parse(st.date), rows = '', steps = '', total, sum, ml = k ? kmMonths(k, on) : [], mt = 'tháng ' + ml.join(', ');
    if (!(v > 0)) {
      var tx = v === -1 ? 'Chọn phường / xã để xem giá' : 'Gọi báo giá';
      return { rows: row('Cước hằng tháng', tx) + row('Phí hoà mạng (đóng 1 lần)', fmt(phi)), steps: '', sum: tx };
    }
    rows = row('Cước hằng tháng', fmt(v));
    if (st.pay === 'sau') {
      var cut = k ? Math.round(v * (100 - k.pt) / 10000) * 100 : v;
      if (k) { rows += row('Ưu đãi ' + k.ma + ': giảm ' + k.pt + '% cước ' + mt, 'còn ' + fmt(cut), 'good'); }
      rows += row('Phí hoà mạng (đóng 1 lần)', fmt(phi)) + row('Đặt cọc', 'Không có');
      total = phi;
      rows += row('Đóng khi lắp xong', fmt(total), 'total') + row('Nếu thanh toán online, giảm ' + fmt(D.online), 'còn ' + fmt(total - D.online), 'good');
      var last = new Date(on.getFullYear(), on.getMonth() + 1, 0), n = last.getDate() - on.getDate() + 1;
      var due = new Date(on.getFullYear(), on.getMonth() + 1, 12), first = Math.round(cut * n / last.getDate() / 1000) * 1000;
      var mon = function (i) { return new Date(on.getFullYear(), on.getMonth() + i, 1); }, pays = [['Ngày lắp xong (' + dmy(on) + ')', 'Phí hoà mạng, đóng 1 lần. Chưa đóng cước.', fmt(phi)], ['Trước ngày ' + dmy(due), 'Cước tháng ' + (on.getMonth() + 1) + ', tính ' + n + ' ngày dùng từ ' + dmy(on) + ' đến ' + dmy(last) + ' (' + fmt(cut) + ' ÷ ' + last.getDate() + ' ngày × ' + n + ' ngày)' + (k ? '. Đã giảm ' + k.pt + '%' : ''), 'khoảng ' + fmt(first)]];
      for (var i = 1; i < Math.max(ml.length, 1) + 1; i += 1) {
        var lo = i < ml.length;
        pays.push(['Trước ngày ' + dmy(new Date(on.getFullYear(), on.getMonth() + i + 1, 12)), 'Cước tháng ' + (mon(i).getMonth() + 1) + (lo ? '. Đã giảm ' + k.pt + '%' : (k ? '. Giá gốc, hết giảm' : '')), fmt(lo ? cut : v)]);
      }
      pays.push(['Các tháng sau', 'Đóng trước ngày 12 hằng tháng', fmt(v) + '/tháng']);
      steps = step('Ngày lắp xong (' + dmy(on) + ')', 'Đóng phí hoà mạng ' + fmt(phi) + ', chưa đóng cước.')
        + step('Trước ngày ' + dmy(due), 'Đóng cước tháng đầu khoảng <strong>' + fmt(first) + '</strong>, tính ' + n + ' ngày dùng từ ' + dmy(on) + ' đến ' + dmy(last) + '.')
        + ml.slice(1).map(function (x, i) { return step('Trước ngày ' + dmy(new Date(on.getFullYear(), on.getMonth() + 2 + i, 12)), 'Đóng cước tháng ' + x + ' là ' + fmt(cut) + ' (đã giảm ' + k.pt + '%).'); }).join('')
        + step('Trước ngày 12 hằng tháng', k ? 'Từ cước tháng ' + (ml[ml.length - 1] % 12 + 1) + ' trở đi, đóng ' + fmt(v) + '/tháng.' : 'Các tháng tiếp theo đóng cước ' + fmt(v) + '/tháng.');
    } else {
      var m = +st.pay.slice(1), gift = m === 12, off = k ? offOf(v, k, on, m) : 0;
      if (k) { mt = kmDays(k, on); }
      total = phi + v * m - off;
      var pays = [['Ngày lắp xong (' + dmy(on) + ')', 'Phí hoà mạng ' + fmt(phi) + ' + ' + m + ' tháng cước (' + fmt(v) + ' × ' + m + ' = ' + fmt(v * m) + ')' + (k ? ' − ưu đãi ' + fmt(off) : ''), fmt(total)], [(gift ? 13 : m) + ' tháng tiếp theo', gift ? 'Gồm 12 tháng đã trả trước và 1 tháng được tặng' : 'Đã trả trước, không phải đóng cước hằng tháng', '0đ'], ['Hết thời gian trả trước', 'Đóng trước ngày 12 hằng tháng', fmt(v) + '/tháng']];
      rows += row('Cước ' + m + ' tháng', fmt(v * m)) + (k ? row('Ưu đãi ' + k.ma + ': giảm ' + k.pt + '% cước ' + mt, '-' + fmt(off), 'good') : '') + row('Phí hoà mạng (đóng 1 lần)', fmt(phi));
      if (gift) { rows += row('Tặng thêm 1 tháng cước', 'dùng 13 tháng', 'good'); }
      if (st.cam && camOf(st, g)) { rows += row('Tặng Camera AI (Play 4 hoặc IQ4S) + Cloud 12 tháng', 'Miễn phí', 'good'); }
      rows += row('Đóng khi lắp xong', fmt(total), 'total');
      steps = step('Ngày lắp xong (' + dmy(on) + ')', 'Đóng ' + fmt(total) + ', gồm phí hoà mạng và ' + m + ' tháng cước' + (k ? ' (đã giảm ' + k.pt + '% cước ' + mt + ')' : '') + '.')
        + step((gift ? 13 : m) + ' tháng tiếp theo', 'Không phải đóng cước hằng tháng.')
        + step('Hết thời gian trả trước', 'Đóng cước ' + fmt(v) + '/tháng, trước ngày 12 hằng tháng.');
    }
    sum = fmt(v) + '/tháng | ' + TEN[st.pay] + ' | Đóng khi lắp xong: ' + fmt(total) + (k ? ' | ' + k.ma + ' giảm ' + k.pt + '% cước ' + mt : (km ? ' | Không áp dụng ' + km.ma : '')) + (st.cam && camOf(st, g) ? ' | Nhận camera tặng' : '');
    return { rows: rows, steps: steps, sum: sum, pays: pays, k: k, mt: mt, total: total };
  }
  function deal(st, max) {
    var vc = st.gk === 'voucher', on = !!st.gk && !!(st.gv || st.gt), v = on ? (vc ? Math.min(st.gv, max) : st.gv) : 0;
    var nd = st.gt.replace(vc ? /^voucher(\s+fpt)?[\s:-]*/i : /^ưu đãi riêng[\s:-]*/i, ''), name = (vc ? 'Voucher FPT' : 'Ưu đãi riêng') + (nd ? ': ' + nd : ''), gift = on && !v ? row(esc(name), 'Tặng', 'good') : '', o = { max: max, due: vc ? max - v : max, cut: vc ? v : 0, back: vc ? 0 : v, over: on && vc && st.gv > max, row: '', after: '', step: '', fact: '', sum: '' };
    if (!on) { return o; }
    if (vc) {
      o.row = v ? row(esc(name), '-' + fmt(v), 'good') : gift;
      o.fact = v ? 'Voucher FPT đã trừ sẵn trên phiếu.' : '';
    } else {
      o.after = v ? row(esc(name), 'nhận lại ' + fmt(v), 'good') + (v <= max ? row('Thực trả sau khi nhận lại', fmt(max - v), 'good') : '') : gift;
      o.step = v ? step('Sau khi lắp xong', 'Tư vấn viên chuyển khoản lại <strong>' + fmt(v) + '</strong>.') : '';
      o.fact = 'Ưu đãi riêng là quà của tư vấn viên 0933 000 870, không phải khuyến mãi của FPT.';
    }
    o.sum = ' | ' + name + (v ? (vc ? ' -' : ', nhân viên chuyển khoản lại ') + fmt(v) : '');
    return o;
  }
  function addBack(pays, gf) { return pays && gf && gf.back ? [pays[0], ['Sau khi lắp xong', 'Tư vấn viên chuyển khoản lại cho anh/chị', 'nhận lại ' + fmt(gf.back)]].concat(pays.slice(1)) : pays; }
  /* quote() is shared with the package pages; what only this page has (paid online, gift typed by staff) is taken off here */
  function bill(st, g, v) {
    var o = quote(st, g, v);
    if (!o.pays) { return o; }
    var sau = st.pay === 'sau', net = sau && st.on ? D.online : 0, gf = deal(st, o.total - net), t = gf.due, p = o.pays[0], i = o.steps.indexOf('</li>') + 5, one = o.steps.slice(0, i);
    var less = (net ? ' − giảm thanh toán online ' + fmt(net) : '') + (gf.cut ? ' − voucher FPT ' + fmt(gf.cut) : '');
    o.rows = o.rows.slice(0, o.rows.indexOf('<li class="dko__row dko__row--total">')) + (net ? row('Giảm khi thanh toán online', '-' + fmt(net), 'good') : '') + gf.row + row('Đóng khi lắp xong', fmt(t), 'total') + gf.after;
    if (less) {
      o.pays[0] = [p[0], sau ? 'Phí hoà mạng ' + fmt(o.total) + less + '. Chưa đóng cước.' : p[1] + less, fmt(t)];
      one = step(p[0], sau ? 'Đóng phí hoà mạng ' + fmt(o.total) + ', trừ ưu đãi ' + fmt(o.total - t) + ' còn <strong>' + fmt(t) + '</strong>, chưa đóng cước.' : 'Đóng <strong>' + fmt(t) + '</strong>, gồm phí hoà mạng và ' + st.pay.slice(1) + ' tháng cước' + (o.k ? ' (đã giảm ' + o.k.pt + '% cước ' + o.mt + ')' : '') + ', đã trừ voucher FPT ' + fmt(gf.cut) + '.');
    }
    o.steps = one + gf.step + o.steps.slice(i);
    o.sum += (sau ? ' | Thanh toán online: ' + (net ? 'Có, giảm ' + fmt(net) : 'Không') : '') + (less ? ' | Còn đóng khi lắp xong: ' + fmt(t) : '') + gf.sum;
    o.total = t; o.gf = gf;
    return o;
  }
  function place(st) { var p = prov(st), r = p[3][st.r]; return p[1] + (st.ward ? ' - ' + st.ward : (r ? ' - khu vực ' + r[1] : '')); }
  function link(root, st, full) {
    var u = new URL(location.href), cm = st.d === 'cam', same = full !== false || !(st.own || st.kc), o = { tinh: prov(st)[0], vung: st.ws || st.r < 1 && prov(st)[4] < 1 ? '' : String(st.r), phuong: st.ws, goi: cm ? 'camera' : slug(st.ma), tra: cm ? '' : st.pay, km: !cm && st.nokm && promo(st, find(st.ma)) ? '0' : '', cam: !cm && st.cam && camOf(st, find(st.ma)) ? '1' : '',
      p4: cm ? String(st.n[0]) : '', iq4s: cm ? String(st.n[1]) : '', cloud: cm ? st.cl : '', day: cm && st.wire ? String(st.wire) : '', mang: cm && st.use === 'chua' ? 'chua' : '', ngay: full === undefined ? '' : st.date, xem: full ? 'chi-tiet' : '', online: same && !cm && st.on && st.pay === 'sau' ? '1' : '', loai: same && (st.gt || st.gv) ? st.gk : '', rieng: same && st.gk ? st.gt : '', giam: same && st.gk && st.gv ? String(st.gv) : '' };
    Object.keys(o).forEach(function (k) { if (o[k]) { u.searchParams.set(k, o[k]); } else { u.searchParams.delete(k); } });
    if (full !== undefined) { u.hash = ''; }
    return u.toString();
  }
  function gifts(st, g) {
    var l = g.tb.map(function (t) { var x = D.tb[t]; return { n: x[0], d: x[1], i: x[3], u: x[4] }; });
    if (st.cam && camOf(st, g)) {
      ['PLAY4', 'IQ4S'].forEach(function (t, i) { var x = D.tb[t]; l.push({ n: (i ? 'Hoặc ' : 'Tặng ') + x[0], d: x[1] + ', kèm Cloud 12 tháng. Chọn 1 trong 2 camera', i: x[3], u: x[4], g: 1 }); });
    }
    return l;
  }
  function who(st) {
    var o = st.own;
    return '<ul class="dko__who" data-hj-suppress data-clarity-mask="True">' + [['Khách hàng', o.name], ['Số hợp đồng', o.code], ['Số điện thoại đăng ký', o.phone], ['Ngày lắp xong', dmy(parse(st.date))]].map(function (x) { return '<li class="dko__who-item">' + x[0] + '<span class="dko__who-val">' + esc(x[1]) + '</span></li>'; }).join('') + '</ul>';
  }
  function care(st) {
    return '<h3 class="dko__h">Cần hỗ trợ, nhắn ngay Zalo</h3><div class="dko__care"><figure class="dko__qr"><img class="dko__qr-img" src="' + QR + '" alt="Mã QR Zalo 0933 000 870" width="222" height="222"></figure><div class="dko__care-text"><span class="dko__care-main">Bảo trì, sửa chữa, chuyển địa điểm: Zalo 0933 000 870</span>Quét mã QR để mở Zalo. Đổi gói, hoá đơn, đổi mật khẩu Wi-Fi cũng nhắn được. Gửi kèm số hợp đồng <strong data-hj-suppress data-clarity-mask="True">' + esc(st.own.code) + '</strong> và việc cần hỗ trợ.<br>Ngoài giờ hoặc cần gấp: tổng đài 1900 6600, bấm phím 2 (24/7).</div></div>';
  }
  function ownFacts(st) {
    return ['Tải app Hi FPT, đăng nhập bằng số điện thoại đăng ký để đóng cước, xem hợp đồng và báo hỏng.',
      'Mất mạng: thử tắt nguồn modem, đợi 1 phút rồi bật lại trước khi báo.',
      'Chuyển nhà: nhắn Zalo 0933 000 870 trước vài ngày để được xếp lịch.',
      'Giữ kỹ số hợp đồng. Không gửi số hợp đồng kèm ảnh CCCD cho người lạ.'];
  }
  function ownBig(st, v, o) {
    if (st.pay === 'sau') { return ['Cước hằng tháng', fmt(v), (o.k ? 'Cước ' + o.mt + ' còn ' + fmt(Math.round(v * (100 - o.k.pt) / 10000) * 100) + '<br>' : '') + 'Đóng trước ngày 12 hằng tháng']; }
    var m = +st.pay.slice(1);
    return ['Đã trả trước', m + ' tháng', (m === 12 ? 'Tặng thêm 1 tháng<br>' : '') + 'Dùng đến hết ngày ' + dmy(prepaid(st, v).end)];
  }
  function prepaid(st, v) {
    var m = +st.pay.slice(1), d = parse(st.date), n = d.getMonth() + (m === 12 ? 13 : m);
    var end = new Date(d.getFullYear(), n, Math.min(d.getDate(), new Date(d.getFullYear(), n + 1, 0).getDate()));
    var next = new Date(end.getFullYear(), end.getMonth(), end.getDate() + 1), last = new Date(next.getFullYear(), next.getMonth() + 1, 0), days = last.getDate() - next.getDate() + 1;
    return { end: end, next: next, last: last, due: new Date(next.getFullYear(), next.getMonth() + 1, 12), first: Math.round(v * days / last.getDate() / 1000) * 1000, full: days === last.getDate() };
  }
  function ownPays(st, v, o) {
    if (st.pay === 'sau') { return o.pays; }
    var x = prepaid(st, v), m = +st.pay.slice(1);
    return [o.pays[0], ['Từ ' + dmy(parse(st.date)) + ' đến hết ' + dmy(x.end), m === 12 ? 'Gồm 12 tháng đã trả trước và 1 tháng được tặng' : 'Đã trả trước ' + m + ' tháng, không phải đóng cước', '0đ'],
      ['Cách 1: đóng trả trước tiếp', 'Tính nối tiếp từ ngày ' + dmy(x.next) + ', chọn lại số tháng muốn trả trước', fmt(v) + ' × số tháng'],
      ['Cách 2: chuyển sang đóng hằng tháng', 'Kỳ đầu đóng trước ngày ' + dmy(x.due) + ' cho cước tháng ' + (x.next.getMonth() + 1) + (x.full ? '' : ', tính từ ' + dmy(x.next) + ' đến ' + dmy(x.last)) + '. Các tháng sau ' + fmt(v) + '/tháng, đóng trước ngày 12', (x.full ? '' : 'khoảng ') + fmt(x.first)]];
  }
  function refer() {
    return '<div class="dko__refer"><span class="dko__refer-main">Giới thiệu bạn bè lắp mạng FPT, tặng ngay anh/chị 1 tháng cước</span>Tính theo gói cước cao hơn giữa anh/chị và người được giới thiệu, tối đa 500.000đ.<br>Bạn bè, người thân lắp mới xong là nhận quà: chuyển khoản, tiền mặt hoặc đóng cước thay.<span class="dko__refer-note">Quà cảm ơn riêng từ tư vấn viên 0933 000 870, không phải chương trình khuyến mãi của FPT.</span></div>';
  }
  function ownPlan(root, st) {
    if (st.d === 'cam') { var m = camModel(st); return { ok: true, name: m.n + ' Camera FPT (' + m.list + ')', t: 'Đóng khi lắp xong ' + fmt(m.total) + ', ' + m.cl.ten + ' ' + fmt(m.cl.v) + '/tháng' }; }
    var g = find(st.ma), v = price(st, g);
    return { ok: v > 0 && !(!st.ward && (!st.g || codesOf(st).length > 1)), name: 'Gói ' + g.ten, t: (v > 0 ? fmt(v) + '/tháng, ' : '') + TEN[st.pay].toLowerCase(), none: v === 0 || v === null };
  }
  function ownText(root, st) {
    var p = ownPlan(root, st), o = st.own, cam = st.d === 'cam', sau = cam || st.pay === 'sau', g = find(st.ma), v = cam ? 0 : price(st, g), pays = cam ? [] : ownPays(st, v, quote(st, g, v)).slice(1), gf = (cam ? camModel(st) : bill(st, g, v)).gf || {}, nd = st.gt ? ' (' + st.gt + ')' : '';
    return ['Chào anh/chị ' + o.name + ', em gửi anh/chị thông tin gói cước FPT đã lắp:', '- Số hợp đồng: ' + o.code, '- ' + p.name, '- ' + p.t.charAt(0).toUpperCase() + p.t.slice(1), '- Ngày lắp xong: ' + dmy(parse(st.date))].concat(
      gf.cut ? ['- Voucher FPT đã trừ trên phiếu: ' + fmt(gf.cut) + nd] : gf.back ? ['- Ưu đãi riêng: em chuyển khoản lại anh/chị ' + fmt(gf.back) + nd] : [],
      sau ? '- Đóng cước trước ngày 12 hằng tháng, trên app Hi FPT (đăng nhập bằng số ' + o.phone + ')' : '- Lịch đóng cước:', pays.map(function (x) { return '  + ' + x[0] + (sau ? ': ' + x[2] : ' (' + x[2] + '): ' + x[1]); }), [
      'Cần bảo trì, sửa chữa, chuyển địa điểm, anh/chị nhắn ngay Zalo 0933 000 870 kèm số hợp đồng.', 'QUÀ GIỚI THIỆU: bạn bè, người thân của anh/chị lắp mới xong, em tặng ngay anh/chị 1 tháng cước, tính theo gói cao hơn trong 2 gói, tối đa 500.000đ (chuyển khoản, tiền mặt hoặc đóng cước thay). Quà em tặng riêng, không phải chương trình của FPT. Cảm ơn anh/chị!']).join('\n');
  }
  function cleanDeal(s) { return String(s || '').replace(/https?:\/\/\S*|www\.\S*/gi, '').replace(/(?:\d[ .-]?){9,}/g, '').replace(/[<>|]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 60); }
  function mine(on) {
    try {
      if (on === undefined) { return localStorage.getItem('dkoRieng') === '1'; }
      if (on) { localStorage.setItem('dkoRieng', '1'); } else { localStorage.removeItem('dkoRieng'); }
    } catch (e) { }
    return !!on;
  }
  function fillDeal(root, st) { q(root, '.dko-deal-text').value = st.gt; q(root, '.dko-deal-money').value = st.gv ? fmt(st.gv).slice(0, -1) : ''; }
  function dealBox(root, st, gf) {
    var vc = st.gk === 'voucher';
    show(q(root, '.dko-deal'), st.me);
    html(q(root, '.dko-deal-list'), st.me ? opts([['khong', 'Không có'], ['voucher', 'Voucher FPT'], ['ck', 'Nhân viên chuyển khoản']], 'dko__opt', 'loai', st.gk || 'khong') : '');
    show(q(root, '.dko-deal-in'), !!st.gk);
    q(root, '.dko-deal-text').placeholder = vc ? 'Tên voucher' : 'Nội dung ưu đãi';
    q(root, '.dko-deal-btn').textContent = st.me ? 'Ẩn ô nhập ưu đãi' : 'Nhân viên nhập ưu đãi';
    q(root, '.dko-deal-note').textContent = st.gx ? 'Đã bỏ link hoặc dãy số dài trong nội dung, vì chữ này nằm trên link gửi khách.' : gf && gf.over ? 'Khách chỉ đóng ' + fmt(gf.max) + ' khi lắp xong nên voucher chỉ trừ tối đa ' + fmt(gf.max) + '.' : (st.gt && !st.gv ? 'Chưa có số tiền thì ghi là quà tặng.' : 'Gõ 100 là 100.000đ. ' + (vc ? 'Phiếu trừ sẵn, khách đóng ít lại khi lắp xong.' : 'Khách đóng đủ theo phiếu, bạn chuyển khoản lại sau khi lắp xong.'));
  }
  function feeOf(v) { var n = +String(v).replace(/\D/g, ''); return n && n < 10000 ? n * 1000 : n; }
  function oldText(o) {
    return ['Chào anh/chị ' + o.name + ', em gửi anh/chị thông tin hợp đồng mạng FPT:', '- Số hợp đồng: ' + o.code, '- Số điện thoại: ' + o.phone].concat(o.fee ? ['- Tiền cước hằng tháng: ' + fmt(o.fee)] : [], o.due ? ['- Thanh toán: ' + o.due] : [],
      ['Cần bảo trì, sửa chữa anh/chị nhắn thẳng Zalo 0933 000 870 kèm số hợp đồng. Khi gấp gọi 1900 6600, bấm phím 2.', 'QUÀ GIỚI THIỆU: bạn bè, người thân của anh/chị lắp mới xong, em tặng ngay anh/chị 1 tháng cước sử dụng, tính theo gói cao hơn trong 2 gói, tối đa 500.000đ (chuyển khoản, tiền mặt hoặc đóng cước thay). Quà em tặng riêng, không phải chương trình của FPT. Cảm ơn anh/chị!']).join('\n');
  }
  function oldCard(root, st) {
    var o = st.kc, box = q(root, '.dko__detail'), r = function (k, v) { return '<p class="dko__mini-row"><span class="dko__mini-key">' + k + '</span><span class="dko__mini-val">' + v + '</span></p>'; };
    show(q(root, '.dko__tabs'), false); show(q(root, '.dko__main'), false); show(q(root, '.dko__desc'), false); show(q(root, '.dko-deal-btn'), false); show(box, true);
    q(root, '.dko__title').textContent = 'Thông tin khách cũ';
    document.title = 'Thông tin khách cũ';
    html(box, '<div class="dko__acts dko__acts--own"><button type="button" class="dko__act dko__act--save dko__act--mini">Lưu ảnh gửi khách</button><button type="button" class="dko__act dko-own-copy">Copy tin nhắn</button><button type="button" class="dko__act dko-own-edit">Sửa thông tin</button><button type="button" class="dko__act dko-old-new">Làm khách khác</button><a class="dko__act" href="' + esc(link(root, st, false)) + '">Về trang chính</a></div><p class="dko__msg" role="status"></p>'
      + '<div class="dko__mini dko__mini--view" data-hj-suppress data-clarity-mask="True"><p class="dko__mini-hi">Khách hàng</p><p class="dko__mini-plan">' + esc(o.name) + '</p>'
      + '<div class="dko__mini-box">' + r('Số hợp đồng', esc(o.code)) + r('Số điện thoại', esc(o.phone)) + (o.fee ? r('Cước hằng tháng', fmt(o.fee)) : '') + (o.due ? '<p class="dko__mini-due">Thanh toán: ' + esc(o.due.charAt(0).toLowerCase() + o.due.slice(1)) + '</p>' : '') + '</div>'
      + '<div class="dko__mini-call"><figure class="dko__mini-qr"><img class="dko__qr-img" src="' + QR + '" alt="Mã QR Zalo 0933 000 870"></figure><div class="dko__mini-text">Mạng hư, cần hỗ trợ<br>nhắn thẳng Zalo<span class="dko__mini-tel">0933 000 870</span><span class="dko__mini-more">Khi gấp gọi 1900 6600, bấm phím 2</span></div></div>'
      + '<p class="dko__mini-gift">Giới thiệu bạn bè, người thân lắp mạng<br>tặng anh/chị 1 tháng cước sử dụng<span class="dko__mini-sub">Tính theo gói cao hơn trong 2 gói, tối đa 500.000đ</span><span class="dko__mini-note">Tặng khi bạn bè lắp mới xong. Quà riêng của tư vấn viên, không phải của FPT</span></p></div>');
    q(box, '.dko__mini').style.zoom = Math.min(0.6, box.clientWidth / q(box, '.dko__mini').offsetWidth);
  }
  function popOld(root, on) {
    root.querySelectorAll('.dko-f-old').forEach(function (x) { show(x, on); });
    show(q(root, '.dko-f-new'), !on); show(q(root, '.dko__pop-plan'), !on);
    q(root, '.dko__pop-title').textContent = on ? 'Khách cũ đã hỗ trợ' : 'Khách đã kéo xong';
  }
  function popOpen(root, st, old) {
    st.old = old; popOld(root, old);
    if (old) {
      q(root, '.dko__pop-go').textContent = 'Tiếp tục';
      root.querySelectorAll('.dko__pop .dko__err').forEach(function (x) { x.classList.remove('dko__err--js-show'); });
      q(root, '.dko__pop').classList.add('dko__pop--js-open'); root.classList.add('dko--js-pop');
      q(root, '.dko-own-name').focus();
      return;
    }
    var p = ownPlan(root, st), pop = q(root, '.dko__pop'), dt = q(root, '.dko-own-date');
    html(q(root, '.dko__pop-plan'), '<strong>' + esc(p.name) + '</strong><br>' + esc(p.t) + '<br>' + esc(place(st)) + '<br>' + (p.ok ? 'Sai gói hoặc khu vực thì đóng lại, chọn đúng trên trang trước.' : (p.none ? 'Gói này chưa có giá ở khu vực đang chọn. Đóng lại, chọn gói khác.' : 'Chưa chọn phường / xã của khách nên chưa chắc đúng giá.')));
    dt.value = !st.own && st.date === st.d1 ? today() : st.date;
    q(root, '.dko__pop-go').textContent = p.ok ? 'Tiếp tục' : 'Chọn lại trên trang';
    pop.querySelectorAll('.dko__err').forEach(function (x) { x.classList.remove('dko__err--js-show'); });
    pop.classList.add('dko__pop--js-open'); root.classList.add('dko--js-pop');
    if (p.ok) { q(root, '.dko-own-name').focus(); }
  }
  function popShut(root) { q(root, '.dko__pop').classList.remove('dko__pop--js-open'); root.classList.remove('dko--js-pop'); }
  function popGo(root, st) {
    if (!st.old && !ownPlan(root, st).ok) {
      popShut(root);
      if (st.full || st.own || st.kc) { location.href = link(root, st, false); return; }
      q(root, '.dko__pickers').scrollIntoView({ block: 'center' });
      return;
    }
    var f = ['name', 'code', 'phone', 'date'].map(function (k) { return q(root, '.dko-own-' + k); });
    var name = f[0].value.replace(/\s+/g, ' ').trim(), code = f[1].value.replace(/\s+/g, '').toUpperCase(), d = parse(f[3].value), far = d ? Math.abs(d - parse(today())) / 86400000 : 999;
    var bad = [name.length < 2, !/^(?=.*\d)[A-Z0-9\/-]{5,20}$/.test(code), !isPhone(f[2].value), !st.old && far > 90], fi = q(root, '.dko-old-fee'), fee = feeOf(fi.value), first;
    if (st.old) { f.push(fi); bad.push(!!fi.value.trim() && (fee < 10000 || fee > 100000000)); }
    first = bad.indexOf(true);
    f.forEach(function (x, i) { q(x.parentNode, '.dko__err').classList.toggle('dko__err--js-show', bad[i]); });
    if (first >= 0) { f[first].focus(); return; }
    if (st.old) {
      st.own = null; st.kc = { name: name, code: code, phone: f[2].value, fee: fee, due: q(root, '.dko-old-due').value.replace(/\s+/g, ' ').trim() };
      popShut(root); oldCard(root, st); root.scrollIntoView({ block: 'start' });
      return;
    }
    st.kc = null;
    st.own = { name: name, code: code, phone: f[2].value };
    st.date = iso(d); q(root, '.dko-day').value = st.date;
    popShut(root); render(root, st); root.scrollIntoView({ block: 'start' });
  }
  function ownCopy(root, st) {
    var t = st.kc ? oldText(st.kc) : ownText(root, st), say = function (ok) { q(root, '.dko__msg').textContent = ok ? 'Đã copy tin nhắn, dán vào Zalo gửi khách.' : 'Máy này không cho copy tự động.'; };
    if (!navigator.clipboard) { say(false); return; }
    navigator.clipboard.writeText(t).then(function () { say(true); }, function () { say(false); });
  }
  function miniPays(st, v, o) {
    if (st.pay !== 'sau') { return [['Đã trả trước đến hết ngày', dmy(prepaid(st, v).end)], ['Cước hằng tháng', fmt(v)]]; }
    var l = o.pays.slice(1);
    l.splice(l.length - 2, 1);
    return l.map(function (x, i) { return [i === l.length - 1 ? 'Các tháng sau' : x[0], x[2].replace('/tháng', '')]; });
  }
  function mini(st, m) {
    var o = st.own, pre = st.d !== 'cam' && st.pay !== 'sau';
    return '<div class="dko__mini dko__off--js" data-hj-suppress data-clarity-mask="True"><p class="dko__mini-hi">Khách hàng: <strong>' + esc(o.name) + '</strong></p><p class="dko__mini-plan">' + esc(m.name) + '</p><p class="dko__mini-code">Số hợp đồng: <strong>' + esc(o.code) + '</strong></p>'
      + '<div class="dko__mini-box"><p class="dko__mini-h">Tiền cước cần đóng</p>' + (pre ? '' : '<p class="dko__mini-due">Đóng trước ngày 12 hằng tháng</p>') + m.mini.map(function (x) { return '<p class="dko__mini-row"><span class="dko__mini-key">' + x[0] + '</span><span class="dko__mini-val">' + x[1] + '</span></p>'; }).join('') + (pre ? '<p class="dko__mini-due">Hết hạn trả trước: đóng trước ngày 12 hằng tháng</p><p class="dko__mini-tip">Muốn trả trước tiếp, anh/chị nhắn Zalo để được hỗ trợ.</p>' : '') + '</div>'
      + '<div class="dko__mini-call"><figure class="dko__mini-qr"><img class="dko__qr-img" src="' + QR + '" alt="Mã QR Zalo 0933 000 870"></figure><div class="dko__mini-text">Mạng hư, cần hỗ trợ<br>gọi hoặc nhắn Zalo<span class="dko__mini-tel">0933 000 870</span></div></div>'
      + '<p class="dko__mini-gift">Giới thiệu bạn bè lắp mạng FPT<br>tặng anh/chị 1 tháng cước<span class="dko__mini-sub">Tính theo gói cao hơn trong 2 gói, tối đa 500.000đ</span><span class="dko__mini-note">Tặng khi bạn bè lắp mới xong. Quà riêng của tư vấn viên, không phải của FPT</span></p></div>';
  }
  function sheet(root, st, m) {
    var own = st.own, box = q(root, '.dko__detail'), li = function (t) { return '<li class="dko__fact"><span class="dko__tick">✓</span><span class="dko__fact-text">' + t + '</span></li>'; };
    show(q(root, '.dko__tabs'), false); show(q(root, '.dko__main'), false); show(q(root, '.dko__desc'), false); show(q(root, '.dko-deal-btn'), false); show(box, true);
    q(root, '.dko__title').textContent = own ? 'Thông tin gói cước đã đăng ký' : m.title;
    document.title = own ? 'Thông tin gói cước ' + m.name : 'Chi tiết chi phí ' + m.name + ' FPT';
    html(box, '<div class="dko__acts' + (own ? ' dko__acts--own' : '') + '" data-html2canvas-ignore><button type="button" class="dko__act dko__act--save">Lưu thành ảnh gửi khách</button><button type="button" class="dko__act dko__act--two">Lưu 2 ảnh dễ đọc</button>' + (own ? '<button type="button" class="dko__act dko__act--mini">Lưu ảnh rút gọn</button><button type="button" class="dko__act dko-own-copy">Copy tin nhắn</button><button type="button" class="dko__act dko-own-edit">Sửa thông tin</button>' : '') + '<a class="dko__act" href="' + esc(link(root, st, false)) + '">' + (own ? 'Làm khách khác' : 'Đăng ký hoặc đổi gói') + '</a></div><p class="dko__msg" role="status" data-html2canvas-ignore></p>'
      + '<div class="dko__sheet">' + (own ? refer() : '') + '<div class="dko__hero">' + (m.img ? '<figure class="dko__hero-pic"><img class="dko__hero-img" src="' + m.img + '" alt="' + esc(m.name) + ' FPT"></figure>' : '')
      + '<div class="dko__hero-info"><h2 class="dko__name">' + esc(m.name) + '</h2>' + m.lines.map(function (t) { return '<p class="dko__place">' + esc(t) + '</p>'; }).join('') + '</div>'
      + (m.pays ? '<div class="dko__big"><span class="dko__big-key">' + (own ? m.own[0] : 'Đóng khi lắp xong') + '</span><span class="dko__big-val">' + (own ? m.own[1] : fmt(m.total)) + '</span><span class="dko__big-sub">' + (own ? m.own[2] : m.sub) + '</span></div>' : '') + '</div>'
      + (own ? who(st) : '')
      + '<h3 class="dko__h dko__h--gift">' + (own ? 'Thiết bị và quyền lợi của anh/chị' : 'Khách hàng nhận được gì?') + '</h3><ul class="dko__gifts">' + m.gifts.map(function (x) {
        return '<li class="dko__gift' + (x.g ? ' dko__gift--free' : '') + '">' + (x.i ? '<figure class="dko__gift-pic"><img class="dko__gift-img" src="' + x.i + '" alt="' + esc(x.n) + '"></figure>' : '') + '<span class="dko__gift-name">' + esc(x.n) + '</span><span class="dko__gift-desc">' + esc(x.d) + '</span>' + (x.u ? '<a class="dko__gift-link" href="' + x.u + '" target="_blank" rel="noopener" data-html2canvas-ignore>Xem chi tiết</a>' : '') + '</li>';
      }).join('') + '<li class="dko__gift dko__gift--free"><span class="dko__gift-name">' + m.perkName + '</span><ul class="dko__perks">' + m.perks.map(function (t) { return '<li class="dko__perk">✓ ' + t + '</li>'; }).join('') + '</ul></li></ul>'
      + '<div class="dko__cols"><div class="dko__col"><h3 class="dko__h">Chi phí</h3><ul class="dko__rows">' + m.rows + '</ul></div>'
      + (m.pays ? '<div class="dko__col"><h3 class="dko__h">Lịch đóng tiền</h3><ul class="dko__rows">' + m.pays.map(function (p) { return '<li class="dko__pay"><span class="dko__pay-text"><span class="dko__when">' + p[0] + '</span>' + p[1] + '</span><span class="dko__val">' + p[2] + '</span></li>'; }).join('') + '</ul></div>' : '') + '</div>'
      + (own ? '<div class="dko__cols"><div class="dko__col">' + care(st) + '</div><div class="dko__col">' : '') + '<h3 class="dko__h">Điều cần biết</h3><ul class="dko__facts">' + (own ? ownFacts(st).concat(m.keep || []) : m.facts).map(li).join('')
      + '</ul>' + (own ? '</div></div>' : '') + '<p class="dko__foot">' + (own ? 'Cảm ơn anh/chị đã dùng mạng FPT. Hỗ trợ' : 'Tư vấn, đăng ký') + ': 0933 000 870 (gọi / Zalo) · fptwifishop.vn · Ngày ' + dmy(parse(today())) + '</p></div>'
      + (own ? mini(st, m) : '') + '<div class="dko__links" data-html2canvas-ignore><a class="dko__link" href="tel:0933000870">Gọi 0933 000 870</a><a class="dko__link dko__link--zalo" href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener">Nhắn Zalo</a></div>');
  }
  function detail(root, st, g, v, o) {
    var k = o.k, d = dong(g.d), some = function (l) { return l.filter(Boolean); };
    sheet(root, st, {
      title: 'Chi tiết chi phí lắp mạng FPT', name: g.ten, img: g.img, total: o.total, sub: 'Cước ' + fmt(v) + '/tháng' + (o.gf && o.gf.back ? '<br>Được chuyển khoản lại ' + fmt(o.gf.back) : ''), rows: o.rows, pays: addBack(st.own ? ownPays(st, v, o) : o.pays, o.gf), gifts: gifts(st, g), perkName: 'Ưu đãi, miễn phí',
      lines: [d.ten + ' ' + d.tag + ' · ' + g.h, place(st), TEN[st.pay] + (st.own ? '' : ', dự kiến lắp xong ' + dmy(parse(st.date)))], own: st.own ? ownBig(st, v, o) : null, mini: st.own ? miniPays(st, v, o) : null,
      keep: some([k && 'Ưu đãi giảm ' + k.pt + '% chỉ áp dụng cho cước ' + o.mt + ', sau đó cước về giá gốc ' + fmt(v) + '/tháng.', o.gf && o.gf.fact, 'Thiết bị Wi-Fi do FPT cho mượn, hư do lỗi thiết bị thì báo để được đổi, trả lại khi ngừng dùng.']),
      perks: some([k && 'Giảm ' + k.pt + '% cước ' + o.mt, st.pay === 't12' && 'Tặng 1 tháng cước', 'Miễn phí công lắp', 'Miễn phí 10m dây LAN đầu', st.pay === 'sau' && 'Không cần đặt cọc']),
      facts: some([
        k && 'Ưu đãi giảm ' + k.pt + '% chỉ áp dụng cho cước ' + o.mt + ', sau đó cước về giá gốc ' + fmt(v) + '/tháng.', o.gf && o.gf.fact,
        'Phí hoà mạng chỉ đóng 1 lần, không hoàn lại. <a class="dko__dev-link" href="/phi-lap-dat-mang-fpt" target="_blank" rel="noopener" data-html2canvas-ignore>Xem chi tiết</a>',
        'Thiết bị Wi-Fi do FPT cho mượn, được đổi trong quá trình sử dụng và trả lại khi ngừng dùng.',
        'Khi đăng ký cần CCCD của người đứng tên hợp đồng, địa chỉ trên CCCD cũ hay mới đều được.',
        'Giá đã gồm VAT, áp dụng theo khu vực và chương trình tại thời điểm đăng ký. Hình thiết bị là hình minh hoạ.'])
    });
  }
  function wireOf(v) { return Math.min(Math.max(parseInt(v, 10) || 0, 0), 500); }
  function camModel(st) {
    var C = D.cam, n = st.n[0] + st.n[1], sale = n >= 3 ? 3 * C.gia - C.gia3 : 0, wire = st.wire * C.gia_day, gf = deal(st, n * C.gia - sale + wire), total = gf.due, free = n * C.day, on = parse(st.date);
    var bill = new Date(on.getFullYear(), on.getMonth() + 1, 2), due = new Date(on.getFullYear(), on.getMonth() + 1, 12), max = n > 1;
    var clouds = C.cloud.map(function (c) { return { id: c[0], ten: 'Gói ' + c[1] + (max ? ' Max' : ''), v: c[max ? 3 : 2], one: c[2] * n }; });
    var cl = clouds.filter(function (c) { return c.id === st.cl; })[0], use = C.loai.map(function (x, i) { return { t: D.tb[x[0]], ten: x[2], n: st.n[i] }; }).filter(function (x) { return x.n; });
    var list = use.map(function (x) { return x.n + ' ' + x.ten; }).join(' + ');
    var rows = use.map(function (x) { return row(x.n + ' ' + x.ten + ' × ' + fmt(C.gia), fmt(x.n * C.gia)); }).join('')
      + (sale ? row('Ưu đãi mua 3 camera', '-' + fmt(sale), 'good') : '') + row('Phí lắp đặt', 'Miễn phí', 'good') + row(free + 'm dây LAN (' + C.day + 'm mỗi camera)', 'Miễn phí', 'good')
      + (wire ? row('Dây LAN mua thêm ' + st.wire + 'm × ' + fmt(C.gia_day), fmt(wire)) : '') + gf.row + row('Đóng khi lắp xong', fmt(total), 'total') + gf.after
      + row(cl.ten + ', lưu video ' + cl.id + ' ngày', fmt(cl.v) + '/tháng')
      + (st.use === 'chua' ? row('Cước và phí hoà mạng Internet', 'Tính riêng') : '');
    var pays = [['Ngày lắp xong (' + dmy(on) + ')', 'Tiền ' + n + ' camera' + (wire ? ' và ' + st.wire + 'm dây LAN mua thêm' : '') + (gf.cut ? ', đã trừ voucher FPT ' + fmt(gf.cut) : '') + '. Chưa đóng cước Cloud.', fmt(total)],
      ['Trước ngày 12 hằng tháng', 'Cước Cloud trả sau, gộp chung vào cước Internet hằng tháng.', fmt(cl.v) + '/tháng'],
      ['Nếu Internet đã trả trước, còn hạn', 'Cước Cloud đóng theo từng tháng. Kỳ đầu ra hoá đơn ngày ' + dmy(bill) + ', đóng trước ngày ' + dmy(due) + '.', fmt(cl.v) + '/tháng']];
    return { n: n, total: total, clouds: clouds, cl: cl, max: max, list: list, rows: rows, pays: pays, use: use, free: free, gf: gf };
  }
  function camSheet(root, st, m) {
    sheet(root, st, {
      title: 'Chi tiết chi phí camera FPT', name: m.n + ' Camera', img: '', total: m.total, sub: 'Cloud ' + fmt(m.cl.v) + '/tháng' + (m.gf.back ? '<br>Được chuyển khoản lại ' + fmt(m.gf.back) : ''), rows: m.rows, pays: addBack(m.pays, m.gf), perkName: 'Quyền lợi',
      lines: [m.list, place(st)].concat(st.own ? [] : ['Dự kiến lắp xong ' + dmy(parse(st.date))]), own: ['Cước Cloud', fmt(m.cl.v), 'Đóng trước ngày 12 hằng tháng'], mini: [['Cước Cloud hằng tháng', fmt(m.cl.v)]], keep: (m.gf.fact ? [m.gf.fact] : []).concat('Camera bảo hành 24 tháng, chỉ lưu đoạn video có chuyển động.'),
      gifts: m.use.map(function (x) { return { n: x.n + ' ' + x.ten, d: x.t[1], i: x.t[3], u: x.t[4] }; }).concat([{ n: m.cl.ten, d: 'Lưu video ' + m.cl.id + ' ngày trên Cloud FPT' + (m.max ? ', dùng chung cho tất cả camera' : ''), i: '', u: '/goi-an-tam-fpt-camera' }]),
      perks: ['Miễn phí lắp đặt', 'Miễn phí ' + m.free + 'm dây LAN', 'Bảo hành 24 tháng', 'Xem bằng app FPT Life'],
      facts: (m.gf.fact ? [m.gf.fact] : []).concat([
        st.use === 'chua' ? 'Giá này áp dụng khi đăng ký mạng FPT kèm camera. Cước và phí hoà mạng Internet tính riêng theo gói mạng.' : 'Giá này dành cho khách đang dùng mạng FPT.',
        'Camera chỉ lưu đoạn video có chuyển động.',
        'Hết 24 tháng bảo hành, khách mua camera mới theo chính sách chăm sóc khách hàng tại thời điểm đó, thường rẻ hơn mua mới.',
        'Mỗi camera được miễn phí ' + D.cam.day + 'm dây LAN. Mua thêm ' + fmt(D.cam.gia_day) + '/mét.',
        'Giá đã gồm VAT, áp dụng tại thời điểm đăng ký. Nhân viên FPT gọi lại xác nhận trước khi lắp.'])
    });
  }
  function mode(root, cam) {
    ['.dko-net', '.dko-wifi-note', '.dko-net-note'].forEach(function (c) { show(q(root, c), !cam); });
    show(q(root, '.dko-camera'), cam); show(q(root, '.dko-cam-note'), cam);
  }
  function renderCam(root, st) {
    var C = D.cam, m = camModel(st), pic = q(root, '.dko__img'), img = m.use[0].t[3];
    show(q(root, '.dko__hint'), false);
    html(q(root, '.dko-use-list'), opts([['co', 'Đang dùng mạng FPT'], ['chua', 'Chưa dùng mạng FPT']], 'dko__opt', 'mang', st.use));
    show(q(root, '.dko__ask'), st.use === 'chua');
    html(q(root, '.dko-qty-list'), C.loai.map(function (x, i) {
      var b = function (d, t, off) { return '<button type="button" class="dko__step-btn" data-sl="' + i + d + '" aria-label="' + (d === '+' ? 'Thêm ' : 'Bớt ') + x[2] + '"' + (off ? ' disabled' : '') + '>' + t + '</button>'; };
      return '<div class="dko__qty"><span class="dko__qty-text"><span class="dko__ver-name">' + x[2] + '</span>' + x[3] + '</span>' + b('-', '−', !st.n[i] || m.n < 2) + '<span class="dko__qty-num">' + st.n[i] + '</span>' + b('+', '+', m.n >= C.max) + '</div>';
    }).join(''));
    var wi = q(root, '.dko-wire');
    if (wi !== document.activeElement) { wi.value = st.wire; }
    q(root, '.dko-wire-note').textContent = 'Đã miễn phí ' + m.free + 'm (' + C.day + 'm mỗi camera). Mua thêm ' + fmt(C.gia_day) + '/mét, chưa cần thì để 0.';
    html(q(root, '.dko-cloud-list'), opts(m.clouds.map(function (c) {
      return [c.id, '<span class="dko__ver-name">' + c.ten + '</span><span class="dko__ver-fit">Lưu ' + c.id + ' ngày' + (m.max ? ', chung cho ' + m.n + ' camera' : '') + '</span><span class="dko__ver-price">' + fmt(c.v) + '/tháng</span>'];
    }), 'dko__ver', 'cloud', st.cl));
    q(root, '.dko__name').textContent = m.n + ' Camera FPT';
    q(root, '.dko__place').textContent = m.list + '. ' + place(st);
    show(q(root, '.dko__pic'), true);
    if (pic.getAttribute('src') !== img) { pic.setAttribute('src', img); }
    pic.setAttribute('alt', m.use[0].ten + ' FPT');
    html(q(root, '.dko__rows'), m.rows);
    html(q(root, '.dko__steps'), m.pays.map(function (p, i) { return step(p[0], i ? p[1] + ' ' + p[2] + '.' : 'Đóng ' + p[2] + '. Chưa đóng cước Cloud.') + (i ? '' : m.gf.step); }).join(''));
    show(q(root, '.dko-when'), true); show(q(root, '.dko__more'), true);
    if (!isEdit(root)) { q(root, '.dko__more').setAttribute('href', link(root, st, true)); }
    html(q(root, '.dko__devs'), m.use.map(function (x) { return [x.n + ' ' + x.ten, x.t[1], x.t[4]]; }).concat([[m.cl.ten, 'Lưu video ' + m.cl.id + ' ngày', '/goi-an-tam-fpt-camera']]).map(function (x) {
      return '<li class="dko__dev"><span class="dko__dev-name">' + esc(x[0]) + '</span><a class="dko__dev-link" href="' + x[2] + '">' + esc(x[1]) + '</a></li>';
    }).join(''));
    st.sum = 'Đăng ký online | Camera: ' + m.list + ' | ' + m.cl.ten + ' ' + fmt(m.cl.v) + '/tháng' + (st.wire ? ' | Dây LAN mua thêm ' + st.wire + 'm' : '') + ' | Đóng khi lắp xong: ' + fmt(m.total) + m.gf.sum + ' | ' + (st.use === 'chua' ? 'CHƯA dùng mạng FPT, cần tư vấn gói mạng' : 'Đang dùng mạng FPT') + ' | Ngày dự kiến lắp: ' + dmy(parse(st.date));
    dealBox(root, st, m.gf);
    form(root, st);
    if (st.full || st.own) { camSheet(root, st, m); }
  }
  function loadShot(i) {
    if (window.html2canvas) { return Promise.resolve(window.html2canvas); }
    if (i >= SHOT.length) { return Promise.reject(new Error('lib')); }
    return new Promise(function (ok, no) {
      var s = document.createElement('script');
      s.src = SHOT[i]; s.onload = ok; s.onerror = function () { s.remove(); no(); };
      document.head.appendChild(s);
    }).then(function () { return window.html2canvas; }, function () { return loadShot(i + 1); });
  }
  function split(el, part, cam) {
    var all = function (s) { return [].slice.call(el.querySelectorAll(s)); }, cut = function (l) { l.forEach(function (x) { x.remove(); }); }, perk = function (x) { return !!x.querySelector('.dko__perks'); }, sale = function (x) { return /^✓(Ưu đãi giảm|Ưu đãi riêng|Voucher FPT)/.test(x.textContent); };
    var cols = all('.dko__cols'), facts = all('.dko__fact'), foot = el.querySelector('.dko__foot'), hs = cols[1].querySelectorAll('.dko__h');
    if (part === 1) {
      cut(all('.dko__refer, .dko__h--gift, .dko__gifts'));
      facts = facts.filter(sale);
      if (facts.length) { var ul = el.querySelector('.dko__facts').cloneNode(false); facts.forEach(function (x) { ul.appendChild(x); }); el.insertBefore(ul, foot); }
      cols[1].remove();
      return;
    }
    el.querySelector('.dko__name').textContent = 'Bảo trì, bảo hành thiết bị';
    cut(all('.dko__hero-pic, .dko__big, .dko__place')); cut(all('.dko__who-item').slice(2)); cut(all('.dko__gift').filter(perk)); cut(facts.filter(sale));
    cols[0].remove();
    el.querySelector('.dko__h--gift').textContent = 'Thiết bị của anh/chị';
    hs[1].textContent = 'Bảo hành và lưu ý';
    var list = el.querySelector('.dko__facts'), add = function (s) { var li = list.lastElementChild.cloneNode(true); li.querySelector('.dko__fact-text').textContent = s; list.insertBefore(li, list.firstChild); };
    all('.dko__fact').forEach(function (x) { if (/^✓(Thiết bị Wi-Fi do FPT|Camera bảo hành|Chuyển nhà)/.test(x.textContent)) { x.remove(); } });
    if (/Camera/.test(el.querySelector('.dko__gifts').textContent)) { add('Camera lỗi phần cứng được đổi 1 đổi 1 trong 24 tháng, khi còn duy trì Gói An Tâm.'); }
    if (!cam) { add('Bảo trì tại nhà không thu phí. Thiết bị Wi-Fi do FPT cho mượn, lỗi được đổi miễn phí, trả lại khi ngừng dùng.'); }
    el.insertBefore(cols[1], el.querySelector('.dko__h--gift'));
    el.insertBefore(cols[1].querySelectorAll('.dko__col')[1], foot);
    el.insertBefore(el.querySelector('.dko__refer'), foot);
  }
  function splitNew(el, part, cam) {
    var all = function (s) { return [].slice.call(el.querySelectorAll(s)); }, cut = function (l) { l.forEach(function (x) { x.remove(); }); }, list = el.querySelector('.dko__facts'), head = list.previousElementSibling;
    var sale = function (x) { return /^✓(Ưu đãi giảm|Ưu đãi riêng|Voucher FPT)/.test(x.textContent); }, add = function (s) { var li = list.lastElementChild.cloneNode(true); li.querySelector('.dko__fact-text').textContent = s; list.insertBefore(li, list.firstChild); };
    el.classList.add('dko__sheet--js-wide');
    if (part === 1) {
      var g = all('.dko__gift'), n = g.length > 5 ? Math.ceil(g.length / 2) : g.length;
      g.forEach(function (x) { x.style.width = 'calc(' + (100 / n).toFixed(3) + '% - 1.2rem)'; });
      head.remove(); cut(all('.dko__fact').filter(function (x) { return !sale(x); }));
      return;
    }
    var name = el.querySelector('.dko__name'), plan = el.querySelector('.dko__place');
    plan.textContent = name.textContent + ' · ' + plan.textContent; name.textContent = 'Bảo hành và điều cần biết';
    if (/Camera/.test(el.querySelector('.dko__gifts').textContent)) { add('Camera lỗi phần cứng được đổi 1 đổi 1 trong 24 tháng, khi còn duy trì Gói An Tâm.'); }
    if (!cam) { add('Bảo trì tại nhà không thu phí. Thiết bị Wi-Fi do FPT cho mượn, lỗi được đổi miễn phí, trả lại khi ngừng dùng.'); }
    head.remove(); cut(all('.dko__hero-pic, .dko__big, .dko__cols, .dko__h--gift, .dko__gifts')); cut(all('.dko__fact').filter(function (x) { return sale(x) || /^✓Thiết bị Wi-Fi do FPT/.test(x.textContent); }));
  }
  function shot(root, own, small, part, cam) {
    var sheet = q(root, small ? '.dko__mini' : '.dko__sheet');
    return loadShot(0).then(function (h2c) {
      return h2c(sheet, {
        scale: 2, backgroundColor: '#ffffff', logging: false, useCORS: true, windowWidth: !own === !part ? 800 : 1200, scrollX: 0, scrollY: 0,
        ignoreElements: function (e) { return e.tagName === 'IFRAME' || e.tagName === 'VIDEO' || (e.tagName === 'SECTION' && !e.contains(sheet)); },
        onclone: function (doc, el) {
          if (small) { el.classList.remove('dko__off--js'); el.style.zoom = ''; return; }
          if (part && !own) { splitNew(el, part, cam); return; }
          if (part) { split(el, part, cam); el.classList.add('dko__sheet--js-two'); }
          var c = el.querySelectorAll('.dko__col'), g = el.querySelectorAll('.dko__gift'), nar = !own || part;
          el.classList.add(nar ? 'dko__sheet--js-shot' : 'dko__sheet--js-own');
          if (nar) {
            var last = g.length - (g.length && g[g.length - 1].querySelector('.dko__perks') ? 2 : 1);
            g.forEach(function (x, i) {
              if (x.querySelector('.dko__gift-pic')) { x.classList.add('dko__gift--js-pic'); }
              if (x.querySelector('.dko__perks') || (i === last && i % 2 === 0)) { x.classList.add('dko__gift--js-wide'); }
            });
            return;
          }
          if (c.length === 4) { [0, 1].forEach(function (i) { while (c[i + 2].firstChild) { c[i].appendChild(c[i + 2].firstChild); } }); }
          g.forEach(function (x) { x.style.width = 'calc(' + (100 / g.length).toFixed(3) + '% - 1.2rem)'; });
          var ul = el.querySelector('.dko__facts'), l2 = ul.cloneNode(false), low = function (x) { return x.lastElementChild.getBoundingClientRect().bottom; };
          l2.style.marginTop = '1rem'; c[0].appendChild(l2);
          while (ul.children.length > 2 && low(c[1]) - low(c[0]) > ul.lastElementChild.offsetHeight) { l2.insertBefore(ul.lastElementChild, l2.firstChild); }
        }
      });
    }).then(function (c) { return new Promise(function (ok, no) { c.toBlob(function (b) { if (b) { ok(b); } else { no(new Error('blob')); } }, 'image/jpeg', 0.93); }); });
  }
  function shareShot(l, b, say) {
    return navigator.share({ files: l }).then(function () { say('Đã xong.'); }, function (e) {
      if (e && e.name === 'AbortError') { say(''); return; }
      b.textContent = 'Bấm lần nữa để lưu ảnh'; say('Ảnh đã sẵn sàng, anh/chị bấm lại nút để lưu hoặc gửi.');
    });
  }
  function saveShot(root, st, b) {
    var say = function (t) { q(root, '.dko__msg').textContent = t; }, small = b.classList.contains('dko__act--mini'), two = b.classList.contains('dko__act--two'), name = two ? 'Lưu 2 ảnh dễ đọc' : small && !st.kc ? 'Lưu ảnh rút gọn' : 'Lưu thành ảnh gửi khách', ua = navigator.userAgent;
    var ios = /iPhone|iPad|iPod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1), had = ready.get(b), cam = st.d === 'cam';
    b.textContent = name;
    if (had) { shareShot(had, b, say); return; }
    b.disabled = true; b.textContent = 'Đang tạo ảnh...'; say('');
    var one = function (p) { return shot(root, !!st.own, small, p, cam); };
    (two ? one(1).then(function (x) { return one(2).then(function (y) { return [x, y]; }); }) : one(0).then(function (x) { return [x]; })).then(function (l) {
      var base = st.kc ? 'khach-cu-' + slug(st.kc.code) : st.own ? 'goi-cuoc-' + slug(st.own.code) + (small ? '-rut-gon' : '') : 'chi-phi-' + (cam ? 'camera' : slug(st.ma)) + '-' + (st.ws || prov(st)[0]), f = null, urls;
      var names = two ? (st.own ? [base + '-1-cuoc.jpg', base + '-2-bao-tri.jpg'] : [base + '-1-chi-phi.jpg', base + '-2-luu-y.jpg']) : [base + '.jpg'];
      b.textContent = name;
      if (ios) {
        try { f = l.map(function (x, i) { return new File([x], names[i], { type: x.type }); }); if (!navigator.canShare || !navigator.canShare({ files: f })) { f = null; } } catch (e) { f = null; }
        if (f) { ready.set(b, f); return shareShot(f, b, say); }
      }
      urls = l.map(function (x) { return URL.createObjectURL(x); });
      if (ios || /Zalo|FBAN|FBAV|FB_IAB|Instagram/i.test(ua)) {
        say('Nhấn giữ vào ' + (two ? 'từng ảnh' : 'ảnh') + ' bên dưới để lưu.');
        urls.forEach(function (u) { var i = document.createElement('img'); i.className = 'dko__shot'; i.alt = 'Ảnh chi tiết gói cước'; i.src = u; q(root, '.dko__msg').appendChild(i); });
        return null;
      }
      urls.forEach(function (u, i) {
        setTimeout(function () { var a = document.createElement('a'); a.href = u; a.download = names[i]; document.body.appendChild(a); a.click(); a.remove(); }, i * 600);
        setTimeout(function () { URL.revokeObjectURL(u); }, 60000);
      });
      say('Đã lưu ' + (two ? '2 ảnh ' : 'ảnh ') + names.join(' và ') + ' vào mục Tải về.');
      return null;
    }).catch(function () { b.textContent = name; say('Chưa tạo được ảnh. Anh/chị kiểm tra mạng rồi bấm lại.'); }).then(function () { b.disabled = false; });
  }
  function devs(g) {
    return g.tb.map(function (t) {
      var x = D.tb[t];
      return '<li class="dko__dev"><span class="dko__dev-name">' + esc(x[0]) + '</span>' + (x[2] ? '<a class="dko__dev-link" href="' + x[2] + '">' + esc(x[1]) + '</a>' : esc(x[1])) + '</li>';
    }).join('');
  }
  function opts(list, cls, attr, cur) {
    return list.map(function (o) { return '<button type="button" class="' + cls + (o[0] === cur ? ' ' + cls + '--js-on' : '') + '" data-' + attr + '="' + esc(o[0]) + '" aria-pressed="' + (o[0] === cur) + '">' + o[1] + '</button>'; }).join('');
  }
  function render(root, st) {
    var isCam = st.d === 'cam', p = prov(st);
    if (!isCam) { fix(st); }
    mode(root, isCam);
    html(q(root, '.dko__tabs'), opts(D.dong.filter(function (d) { return sold(st, d.id).length; }).concat([{ id: 'cam', ten: 'Camera', tag: 'Play 4, IQ4S' }]).map(function (d) { return [d.id, esc(d.ten) + '<span class="dko__tab-tag' + (d.id === st.d ? ' dko__tab-tag--js-on' : '') + '">' + esc(d.tag) + '</span>']; }), 'dko__tab', 'dong', st.d));
    q(root, '.dko-cur-prov').textContent = p[1];
    q(root, '.dko-cur-ward').textContent = st.ward || 'Chọn phường / xã';
    html(q(root, '.dko__regions'), opts(p[3].map(function (r, i) { return [String(i), esc(r[0])]; }), 'dko__opt', 'vung', String(st.r)));
    show(q(root, '.dko__regions'), p[3].length > 1);
    if (isCam) { renderCam(root, st); return; }
    var g = find(st.ma), v = price(st, g), hint = q(root, '.dko__hint'), many = codesOf(st).length > 1;
    hint.textContent = !st.g ? 'Khu vực này có nhiều mức giá. Anh/chị chọn phường / xã để xem đúng giá.' : 'Giá dưới đây là giá phổ biến của khu vực. Anh/chị chọn phường / xã để xem đúng giá.';
    show(hint, !st.ward && (many || !st.g));
    var sv = Object.keys(D.dv).filter(function (s) { return sold(st, st.d, s).length; });
    html(q(root, '.dko-svc-list'), opts(sv.map(function (s) { return [s, esc(D.dv[s])]; }), 'dko__opt', 'dv', st.s));
    show(q(root, '.dko-svc'), st.d !== 'dn');
    html(q(root, '.dko-ver-list'), opts(sold(st, st.d, st.s).map(function (x) {
      return [x.ma, '<span class="dko__ver-name">' + esc(x.v) + '</span><span class="dko__ver-fit">' + esc(x.h) + '</span><span class="dko__ver-price">' + label(price(st, x)) + '</span>'];
    }), 'dko__ver', 'goi', st.ma));
    html(q(root, '.dko-pay-list'), opts(payOf(st.ma).map(function (k) { return [k, TEN[k]]; }), 'dko__opt', 'tra', st.pay));
    var sau = v > 0 && st.pay === 'sau';
    html(q(root, '.dko-online-list'), sau ? opts([['1', 'Có, giảm ' + fmt(D.online)], ['0', 'Không']], 'dko__opt', 'online', st.on ? '1' : '0') : '');
    show(q(root, '.dko-online'), sau);
    var km = v > 0 ? promo(st, g) : null;
    html(q(root, '.dko-km-list'), km ? opts([['1', 'Giảm ' + km.pt + '% cước tháng ' + kmMonths(km, parse(st.date)).join(', ')], ['0', 'Không áp dụng']], 'dko__opt', 'km', st.nokm ? '0' : '1') : '');
    show(q(root, '.dko-km'), !!km);
    var cam = v > 0 && camOf(st, g);
    html(q(root, '.dko-cam-list'), cam ? opts([['0', 'Không nhận camera'], ['1', 'Nhận 1 camera tặng']], 'dko__opt', 'cam', st.cam ? '1' : '0') : '');
    show(q(root, '.dko-cam'), cam);
    var o = bill(st, g, v), pic = q(root, '.dko__img');
    q(root, '.dko__name').textContent = g.ten;
    q(root, '.dko__place').textContent = place(st);
    show(q(root, '.dko__pic'), !!g.img);
    if (g.img && pic.getAttribute('src') !== g.img) { pic.setAttribute('src', g.img); }
    pic.setAttribute('alt', 'Gói ' + g.ten + ' FPT');
    html(q(root, '.dko__rows'), o.rows);
    html(q(root, '.dko__steps'), o.steps);
    show(q(root, '.dko-when'), !!o.steps);
    html(q(root, '.dko__devs'), devs(g));
    show(q(root, '.dko__more'), !!o.pays);
    if (!isEdit(root)) { q(root, '.dko__more').setAttribute('href', link(root, st, true)); }
    st.sum = 'Đăng ký online | ' + g.ten + ' | ' + o.sum + ' | Ngày dự kiến lắp: ' + dmy(parse(st.date));
    dealBox(root, st, o.gf);
    form(root, st);
    if (st.full || st.own) { detail(root, st, g, v, o); }
  }
  function form(root, st) {
    var n = q(root, '.dko-name'), t = q(root, '.dko-phone'), a = q(root, '.dko-addr'), ed = isEdit(root);
    var okN = n.value.trim().length > 1, okT = isPhone(t.value), ad = a.value.replace(/\s+/g, ' ').trim(), off = !ed && !(okN && okT);
    q(root, '.dko-sum').value = st.sum + (ad ? ' | Địa chỉ: ' + ad : '');
    q(root, '.dko-area').value = place(st);
    q(root, '.dko__send').classList.toggle('dko__send--js-off', off);
    n.parentNode.querySelector('.dko__err').classList.toggle('dko__err--js-show', !ed && !okN && !!st.tn);
    t.parentNode.querySelector('.dko__err').classList.toggle('dko__err--js-show', !ed && !okT && !!st.tt);
  }
  function loadWards(slug) {
    if (files[slug]) { return files[slug]; }
    var u = ['https://cdn.jsdelivr.net/gh/' + PH + slug + '.json', 'https://raw.githubusercontent.com/' + PH.replace('@', '/') + slug + '.json'];
    files[slug] = (function next(i) {
      if (i >= u.length) { files[slug] = null; return Promise.resolve(null); }
      return fetch(u[i]).then(function (r) { if (!r.ok) { throw 0; } return r.json(); }).catch(function () { return next(i + 1); });
    })(0);
    return files[slug];
  }
  function useWards(st, f) {
    var key = function (s) { return fold(s.replace(/^(Phường|Xã|Đặc khu) /, '')); }, seen = {};
    st.olds = {};
    st.wards = f.w.map(function (w) { return [w[0], w[1]]; }).sort(function (a, b) { return key(a[0]).localeCompare(key(b[0])); });
    st.wards.forEach(function (w) { var k = slug(w[0]); seen[k] = (seen[k] || 0) + 1; w[2] = seen[k] > 1 ? k + '-' + seen[k] : k; w[3] = norm(w[0]).split(' '); });
    Object.keys(f.o).forEach(function (name) {
      st.olds[name] = f.o[name].split(';').reduce(function (l, part) {
        var i = part.indexOf('='), d = part.slice(0, i).trim(), nd = norm(d).split(' ');
        return l.concat(part.slice(i + 1).split(',').map(function (x) { x = x.trim(); return { w: x, d: d, nd: nd, nw: norm(x + ' ' + d).split(' ') }; }));
      }, []);
    });
  }
  function needWards(root, st) {
    var at = prov(st)[0], ul = q(root, '.dko-list-ward');
    if (st.wards) { fillWards(root, st); return Promise.resolve(true); }
    ul.innerHTML = '<li class="dko__ward dko__ward--none">Đang tải danh sách...</li>';
    return loadWards(at).then(function (f) {
      if (prov(st)[0] !== at) { return false; }
      if (!f) { ul.innerHTML = NONE.replace('Không thấy phường / xã này.', 'Chưa tải được danh sách.'); return false; }
      if (!st.wards) { useWards(st, f); }
      fillWards(root, st);
      return true;
    });
  }
  function listWards(st, tk, ph, scope) {
    var top = '', rest = '';
    st.wards.forEach(function (w) {
      if (scope && scope.indexOf(w[1]) < 0) { return; }
      var note = '';
      if (tk.length && !hit(tk, w[3], ph)) {
        var o = null, only = false;
        (st.olds[w[0]] || []).some(function (e) {
          if (hit(tk, e.nd, ph)) { o = e; only = true; return true; }
          if (!o && e.w && hit(tk, e.nw, ph)) { o = e; }
          return false;
        });
        if (!o) { return; }
        note = '<span class="dko__ward-old">Trước đây: ' + esc(only || !o.w ? 'thuộc ' + short(o.d) : short(o.w) + ', ' + short(o.d)) + '</span>';
      }
      var li = '<li class="dko__ward" data-value="' + esc(w[0]) + '">' + esc(w[0]) + note + '</li>';
      if (note) { rest += li; } else { top += li; }
    });
    return top + rest;
  }
  function fillWards(root, st) {
    var tk = terms(q(root, '.dko-search-ward').value), h = listWards(st, tk, true, tk.length ? null : codesOf(st));
    if (!h && tk.length) { h = listWards(st, tk, false, null); }
    q(root, '.dko-list-ward').innerHTML = h || NONE;
  }
  function fillProv(root) {
    var k = fold(q(root, '.dko-search-prov').value).trim();
    q(root, '.dko-list-prov').innerHTML = D.p.map(function (p, i) {
      var at = -1;
      if (k && fold(p[1]).indexOf(k) < 0) { p[3].forEach(function (r, n) { if (at < 0 && fold(r[1]).indexOf(k) >= 0) { at = n; } }); if (at < 0) { return ''; } }
      return '<li class="dko__ward" data-tinh="' + i + '" data-vung="' + at + '">' + esc(p[1]) + (p[3].length > 1 ? '<span class="dko__ward-old">Gồm ' + esc(p[3].map(function (r) { return r[1]; }).join(', ')) + '</span>' : '') + '</li>';
    }).join('') || '<li class="dko__ward dko__ward--none">Không thấy tỉnh / thành này.</li>';
  }
  function setRegion(st, i) { var r = prov(st)[3][i]; st.r = r ? i : -1; st.g = r ? r[3] : prov(st)[2]; st.ward = ''; st.ws = ''; }
  function setProv(root, st, i, r) { st.p = i; st.wards = null; q(root, '.dko-search-ward').value = ''; setRegion(st, r >= 0 ? r : D.p[i][4]); }
  function setWard(st, name) {
    var w = (st.wards || []).filter(function (x) { return x[0] === name || x[2] === name; })[0];
    if (!w) { return; }
    prov(st)[3].forEach(function (r, i) { if (r[2].indexOf(w[1]) >= 0) { st.r = i; } });
    st.ward = w[0]; st.ws = w[2]; st.g = w[1];
  }
  function save(root, st) {
    if (isEdit(root) || !window.URL || !history.replaceState) { return; }
    history.replaceState(null, '', link(root, st));
  }
  function shut(root, keep) { root.querySelectorAll('.dko__picker').forEach(function (d) { if (d !== keep) { d.open = false; } }); }
  function start(root) {
    if (S.has(root)) { return; }
    var min = parse(today()), d1 = new Date(min.getFullYear(), min.getMonth(), min.getDate() + 1), dt = q(root, '.dko-day');
    var st = { d: 'sky', s: 'net', ma: 'SKY', pay: 'sau', n: [1, 0], cl: '7', use: 'co', wire: 0, date: iso(d1), d1: iso(d1), wards: null, on: false, gk: '', gt: '', gv: 0, me: !isEdit(root) && mine() };
    shut(root); popShut(root);
    setProv(root, st, 0, -1);
    dt.min = iso(min);
    dt.value = st.date;
    var click = function (e) {
      var t = e.target, b = t.closest('button'), w = t.closest('.dko__ward');
      if (b && (b.classList.contains('dko__act--save') || b.classList.contains('dko__act--mini') || b.classList.contains('dko__act--two'))) { saveShot(root, st, b); return; }
      if (t.closest('.dko-deal-btn')) {
        if (isEdit(root)) { return; }
        st.me = mine(!st.me);
        if (!st.me) { st.gk = st.gt = ''; st.gv = 0; st.gx = false; fillDeal(root, st); }
        render(root, st); save(root, st);
        if (st.me) { q(root, '.dko-deal').scrollIntoView({ block: 'center' }); }
        return;
      }
      if (t.closest('.dko__own-btn, .dko-own-edit')) { if (!isEdit(root)) { popOpen(root, st, !!t.closest('.dko-old-btn') || (!!st.kc && !!t.closest('.dko-own-edit'))); } return; }
      if (t.closest('.dko-old-new')) { ['.dko-own-name', '.dko-own-code', '.dko-own-phone', '.dko-old-fee'].forEach(function (c) { q(root, c).value = ''; }); q(root, '.dko-old-due').value = 'Trước ngày 12 hằng tháng'; popOpen(root, st, true); return; }
      if (t.classList.contains('dko__pop') || t.closest('.dko__pop-close')) { popShut(root); return; }
      if (t.closest('.dko__pop-go')) { popGo(root, st); return; }
      if (t.closest('.dko-own-copy')) { ownCopy(root, st); return; }
      if (b && root.contains(b)) {
        var a = function (n) { return b.getAttribute('data-' + n); };
        if (a('dong') === 'cam') { st.d = 'cam'; }
        else if (a('dong')) { st.d = a('dong'); st.s = ''; st.ma = ''; }
        else if (a('mang')) { st.use = a('mang'); }
        else if (a('cloud')) { st.cl = a('cloud'); }
        else if (a('sl')) { st.n[+a('sl').charAt(0)] += a('sl').charAt(1) === '+' ? 1 : -1; }
        else if (a('vung')) { setRegion(st, +a('vung')); }
        else if (a('dv')) { st.s = a('dv'); }
        else if (a('goi')) { st.ma = a('goi'); }
        else if (a('tra')) { st.pay = a('tra'); }
        else if (a('online')) { st.on = a('online') === '1'; }
        else if (a('loai')) { st.gk = a('loai') === 'khong' ? '' : a('loai'); }
        else if (a('km')) { st.nokm = a('km') === '0'; }
        else if (a('cam')) { st.cam = a('cam') === '1'; }
        else { return; }
        var c = b.className.split(' ')[0], keys = ['dong', 'vung', 'dv', 'goi', 'tra', 'online', 'loai', 'km', 'cam', 'mang', 'cloud', 'sl'].filter(a)[0], val = a(keys);
        render(root, st); save(root, st);
        root.querySelectorAll('.' + c + '[data-' + keys + ']').forEach(function (x) { if (x.getAttribute('data-' + keys) === val) { x.focus({ preventScroll: true }); } });
        if (keys === 'loai' && st.gk && !st.gt && !st.gv) { q(root, '.dko-deal-text').focus({ preventScroll: true }); }
        return;
      }
      if (w && w.hasAttribute('data-tinh')) { setProv(root, st, +w.getAttribute('data-tinh'), +w.getAttribute('data-vung')); }
      else if (w && w.getAttribute('data-value')) { setWard(st, w.getAttribute('data-value')); }
      else {
        if (t.closest('.dko__sendbox') && !isEdit(root)) {
          st.tn = st.tt = 1; form(root, st);
          if (q(root, '.dko__send').classList.contains('dko__send--js-off')) { q(root, q(root, '.dko-name').value.trim().length > 1 ? '.dko-phone' : '.dko-name').focus(); }
        }
        return;
      }
      q(root, '.dko-search-prov').value = ''; q(root, '.dko-search-ward').value = '';
      shut(root); render(root, st); save(root, st);
    };
    var input = function (e) {
      var c = e.target.classList;
      if (e.target.closest('.dko__pop')) { if (c.contains('dko-own-phone')) { e.target.value = cleanPhone(e.target.value); } if (c.contains('dko-old-fee') && e.type === 'change') { var fv = feeOf(e.target.value); e.target.value = fv ? fmt(fv).slice(0, -1) : ''; } return; }
      if (c.contains('dko-deal-text') || c.contains('dko-deal-money')) {
        if (c.contains('dko-deal-text')) { st.gt = cleanDeal(e.target.value); st.gx = e.type === 'change' && (st.gx || st.gt !== e.target.value.replace(/\s+/g, ' ').trim()); } else { st.gv = feeOf(e.target.value); }
        render(root, st);
        if (e.type === 'change') { fillDeal(root, st); save(root, st); }
        return;
      }
      if (e.type === 'change' && !c.contains('dko__date') && !c.contains('dko__input')) { return; }
      if (c.contains('dko-search-prov')) { fillProv(root); }
      else if (c.contains('dko-search-ward')) { if (st.wards) { fillWards(root, st); } }
      else if (c.contains('dko-wire')) { st.wire = wireOf(e.target.value); if (e.type === 'change') { e.target.value = st.wire; } render(root, st); save(root, st); }
      else if (c.contains('dko__date')) { if (parse(e.target.value) && e.target.value >= dt.min) { st.date = e.target.value; render(root, st); } }
      else if (c.contains('dko__input')) {
        if (c.contains('dko-phone')) { var v = cleanPhone(e.target.value); if (v !== e.target.value) { e.target.value = v; } }
        form(root, st);
      }
    };
    var blur = function (e) {
      var c = e.target.classList;
      if (c && c.contains('dko-day')) { e.target.value = st.date; }
      if (!c || !e.target.value) { return; }
      if (c.contains('dko-name')) { st.tn = 1; form(root, st); }
      if (c.contains('dko-phone')) { st.tt = 1; form(root, st); }
    };
    var toggle = function (e) {
      var d = e.target;
      if (!d.open || !d.classList.contains('dko__picker')) { return; }
      shut(root, d);
      if (d.classList.contains('dko__picker--prov')) { fillProv(root); } else { needWards(root, st); }
    };
    var doc = function (e) { if (!e.target.closest || !e.target.closest('.dko__picker')) { shut(root); } };
    var key = function (e) { if (e.key === 'Escape') { shut(root); popShut(root); }
      if (e.key === 'Enter' && e.target.closest && e.target.closest('.dko__pop') && e.target.tagName === 'INPUT') { popGo(root, st); } };
    root.addEventListener('click', click);
    root.addEventListener('input', input);
    root.addEventListener('change', input);
    root.addEventListener('focusout', blur);
    root.addEventListener('toggle', toggle, true);
    document.addEventListener('click', doc);
    document.addEventListener('keydown', key);
    S.set(root, function () {
      root.removeEventListener('click', click);
      root.removeEventListener('input', input);
      root.removeEventListener('change', input);
      root.removeEventListener('focusout', blur);
      root.removeEventListener('toggle', toggle, true);
      document.removeEventListener('click', doc);
      document.removeEventListener('keydown', key);
    });
    var u = new URLSearchParams(location.search), ph = u.get('phuong');
    D.p.forEach(function (p, i) { if (p[0] === u.get('tinh')) { setProv(root, st, i, u.get('vung') ? +u.get('vung') : -1); } });
    D.goi.forEach(function (g) { if (slug(g.ma) === u.get('goi')) { st.d = g.d; st.s = g.s; st.ma = g.ma; } });
    if (TEN[u.get('tra')]) { st.pay = u.get('tra'); }
    st.nokm = u.get('km') === '0';
    st.cam = u.get('cam') === '1';
    st.on = u.get('online') === '1';
    st.gt = cleanDeal(u.get('rieng')); st.gv = feeOf(u.get('giam') || ''); st.gk = st.gt || st.gv ? (u.get('loai') === 'voucher' ? 'voucher' : 'ck') : '';
    fillDeal(root, st);
    if (u.get('goi') === 'camera') {
      var num = function (k) { return Math.min(Math.max(parseInt(u.get(k), 10) || 0, 0), D.cam.max); }, n1 = num('p4'), n2 = Math.min(num('iq4s'), D.cam.max - n1);
      st.d = 'cam'; st.n = n1 + n2 ? [n1, n2] : [1, 0]; st.use = u.get('mang') === 'chua' ? 'chua' : 'co';
      st.wire = wireOf(u.get('day'));
      if (D.cam.cloud.some(function (c) { return c[0] === u.get('cloud'); })) { st.cl = u.get('cloud'); }
    }
    var day = parse(u.get('ngay'));
    if (day && iso(day) >= dt.min) { st.date = iso(day); dt.value = st.date; }
    st.full = u.get('xem') === 'chi-tiet' && !isEdit(root);
    var want = st.ma, wd = st.d, ws = st.s, wp = st.pay;
    render(root, st);
    if (ph) { needWards(root, st).then(function (ok) { if (ok && !st.ward) { st.ma = want; st.d = wd; st.s = ws; st.pay = wp; setWard(st, ph); render(root, st); } }); }
  }
  function init() { document.querySelectorAll('.dko').forEach(start); }
  function destroy() { document.querySelectorAll('.dko').forEach(function (r) { if (S.has(r)) { S.get(r)(); S.delete(r); } }); }
  window.dkoTinh = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
