(function () {
  if (window.bgoTao && window.bgoTao.destroy) { window.bgoTao.destroy(); }
  var D = __DATA__;
  var PH = '__PHUONG__';
  var LOGO = 'data:image/png;base64,__LOGO__';
  var LIB = ['https://cdn.jsdelivr.net/npm/exceljs@4.4.0/dist/exceljs.min.js', 'https://cdnjs.cloudflare.com/ajax/libs/exceljs/4.4.0/exceljs.min.js'];
  var PDF = [['https://cdn.jsdelivr.net/npm/pdfmake@0.2.20/build/pdfmake.min.js', 'https://cdn.jsdelivr.net/npm/pdfmake@0.2.20/build/vfs_fonts.js'], ['https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.2.20/pdfmake.min.js', 'https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.2.20/vfs_fonts.min.js']];
  var KEY = 'bgo_nguoi_bao_gia';
  var MAX = 4;
  var S = new WeakMap();
  var files = {};
  var lib = null;
  var plib = null;
  var made = new WeakMap();
  var TEN = { t12: 'Trả trước 12 tháng', t6: 'Trả trước 6 tháng', t3: 'Trả trước 3 tháng', sau: 'Trả sau hằng tháng' };
__CHUNG__
  function q(r, s) { return r.querySelector(s); }
  function fmt(v) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' đ'; }
  function today() { return new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10); }
  function dmy(s) { return s.split('-').reverse().join('/'); }
  function two(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + two(d.getMonth() + 1) + '-' + two(d.getDate()); }
  function parse(s) { var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ''); return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null; }
  function html(el, h) { if (el && el.innerHTML !== h) { el.innerHTML = h; } }
  function show(el, on) { if (el) { el.classList.toggle('bgo__off--js', !on); } }
  function val(root, c) { return q(root, c).value.replace(/\s+/g, ' ').trim(); }
  function find(ma) { return D.goi.filter(function (g) { return g.ma === ma; })[0]; }
  function dong(id) { return D.dong.filter(function (d) { return d[0] === id; })[0]; }
  function prov(st) { return D.p[st.p]; }
  function codesOf(st) { var r = prov(st)[3][st.r]; return r ? r[2] : Object.keys(D.g[prov(st)[0]]); }
  function price(st, g) {
    var G = D.g[prov(st)[0]], i = D.goi.indexOf(g);
    if (st.g) { return G[st.g][i]; }
    var vs = codesOf(st).map(function (c) { return G[c][i]; }).filter(function (v) { return v !== null; });
    if (!vs.length) { return null; }
    return vs.every(function (v) { return v === vs[0]; }) ? vs[0] : -1;
  }
  function promo(st, g) {
    var t = today(), k = D.km;
    if (!k || !st.g || t < k.tu || t > k.den || st.date > k.den) { return null; }
    var l = k.nhom[st.g] || k.nhom[st.g.replace(/[A-Z]$/, '')];
    return l && l.indexOf(g.ma) >= 0 ? k : null;
  }
  function payOf(ma) { return / F[123]( |$)/.test(ma) ? ['t3', 't6', 't12'] : (/BIZ|LUX/i.test(ma) ? ['sau', 't6', 't12'] : ['sau', 't3', 't6', 't12']); }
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
  function noPay(st) { return picked(st).filter(function (g) { return !payOf(g.ma).some(function (t) { return st.pay.indexOf(t) >= 0; }); }); }
  function sold(st, d) { return D.goi.filter(function (g) { return g.d === d && price(st, g) !== null; }); }
  function picked(st) { return D.goi.filter(function (g) { return st.sel.indexOf(g.ma) >= 0 && price(st, g) !== null; }); }
  /* one model feeds the preview, the print page and the Excel file */
  function model(root, st) {
    var L = picked(st), m = st.pay[0] === 'sau' ? 0 : +st.pay[0].slice(1), R = [], P = L.map(function (g) { return price(st, g); }), F = L.map(function (g) { return dong(g.d)[3]; });
    var add = function (k, label, cells, o) { R.push(Object.assign({ k: k, label: label, cells: cells }, o || {})); };
    var all = function (v) { return L.map(function () { return v; }); };
    add('sec', 'CẤU HÌNH VÀ THIẾT BỊ');
    add('text', 'Tốc độ tải xuống / tải lên', L.map(function (g) { return g.tocdo; }), { bold: 1 });
    add('text', 'Phù hợp', L.map(function (g) { return g.ph; }));
    add('text', 'Thiết bị, dịch vụ kèm theo', L.map(function (g) { return g.tb.join('\n+ '); }));
    var many = st.pay.length > 1, on = parse(st.date), K = L.map(function (g) { return st.nokm ? null : promo(st, g); }), k = K.filter(Boolean)[0];
    var may = function (t, l) { return l.map(function (v, i) { return payOf(L[i].ma).indexOf(t) >= 0 ? v : 'Không áp dụng'; }); };
    var ftel = function () { if (k) { add('vnd', 'Cước tháng ' + kmMonths(k, on).join(', ') + ' (đã giảm ' + k.pt + '%)', may('sau', P.map(function (v, i) { return K[i] && v > 0 ? Math.round(v * (100 - k.pt) / 10000) * 100 : '–'; })), { bold: 1 }); } };
    var gift = function () {
      add('tang', 'Tặng thêm tháng cước', all(1), { id: 'tang', bold: 1 });
      if (many) { add('thang', 'Tổng thời gian sử dụng', all(13), { f: ['tang', '+12'] }); } else { add('thang', 'Tổng thời gian sử dụng', all(13), { f: ['so', '+', 'tang'] }); }
      if (st.qua && L.some(function (g) { return g.cam; })) { add('text', 'Quà tặng', L.map(function (g) { return g.cam ? '1 Camera AI (Play 4 hoặc IQ4S) + Cloud 12 tháng' : '–'; })); }
    };
    var cut = function (t, n) {
      if (!k || n === 12) { return null; }
      var l = P.map(function (v, i) { return K[i] && v > 0 ? offOf(v, K[i], on, n) : 0; });
      add('vnd', 'Được giảm ' + k.pt + '% cước ' + kmDays(k, on), may(t, l), { id: t + 'o', bold: 1 });
      return l;
    };
    var sum = function (t, n, id) {
      var o = cut(t, n);
      return function () { add('vnd', 'TỔNG THANH TOÁN', may(t, P.map(function (v, i) { return v < 0 ? v : v * n + F[i] - (o ? o[i] : 0); })), { f: o ? [id, '+', 'phi', '-', t + 'o'] : [id, '+', 'phi'], total: 1 }); };
    };
    if (many) {
      add('sec', 'GIÁ CƯỚC (đã gồm VAT)');
      add('vnd', 'Cước hằng tháng', P, { id: 'cuoc', bold: 1 });
      add('vnd', 'Phí hoà mạng (đóng 1 lần)', F, { id: 'phi' });
      Object.keys(TEN).reverse().filter(function (t) { return st.pay.indexOf(t) >= 0; }).forEach(function (t) {
        add('sec', TEN[t].toUpperCase());
        if (t === 'sau') { add('vnd', 'ĐÓNG KHI LẮP XONG', may(t, F), { f: ['phi', ''], total: 1 }); ftel(); return; }
        var n = +t.slice(1);
        add('vnd', 'Cước ' + n + ' tháng', may(t, P.map(function (v) { return v < 0 ? v : v * n; })), { id: t, f: ['cuoc', '*' + n] });
        sum(t, n, t)();
        if (n === 12) { gift(); }
      });
    } else {
      var p0 = st.pay[0];
      add('sec', (m ? 'CHI PHÍ TRẢ TRƯỚC ' + m + ' THÁNG' : 'CHI PHÍ TRẢ SAU HẰNG THÁNG') + ' (đã gồm VAT)');
      add('vnd', 'Cước hằng tháng', P, { id: 'cuoc', bold: 1 });
      if (m) {
        add('thang', 'Số tháng trả trước', may(p0, all(m)), { id: 'so' });
        add('vnd', 'Cước trả trước', may(p0, P.map(function (v) { return v < 0 ? v : v * m; })), { id: 'tra', f: ['cuoc', '*', 'so'] });
        var end = sum(p0, m, 'tra');
        add('vnd', 'Phí hoà mạng (đóng 1 lần)', F, { id: 'phi' });
        end();
        if (m === 12) { add('sec', 'KHUYẾN MÃI'); gift(); }
      } else {
        add('vnd', 'Phí hoà mạng (đóng khi lắp xong)', may(p0, F), { total: 1 });
        if (k) { add('sec', 'KHUYẾN MÃI'); ftel(); }
      }
    }
    var kmNote = k && st.pay.some(function (t) { return t !== 't12'; });
    var now = today(), who = val(root, '.bgo-nguoi') || 'Đỗ Đức Thảo', tel = val(root, '.bgo-sdt') || '0933 000 870', mail = val(root, '.bgo-mail');
    var place = (val(root, '.bgo-diachi') ? val(root, '.bgo-diachi') + ', ' : '') + (st.ward ? st.ward + ', ' : '') + prov(st)[1];
    return {
      cols: L.map(function (g) { return g.ten; }), rows: R, khach: val(root, '.bgo-khach') || 'Quý khách hàng', noi: place, ngay: dmy(now), tra: many ? Object.keys(TEN).reverse().filter(function (t) { return st.pay.indexOf(t) >= 0; }).map(function (t) { return t === 'sau' ? 'Trả sau' : 'trả trước ' + t.slice(1) + ' tháng'; }).join(', ').replace(/^t/, 'T') : TEN[st.pay[0]],
      lienhe: 'Liên hệ: ' + who + '  |  Điện thoại/Zalo: ' + tel + (mail ? '  |  Email: ' + mail : ''),
      note: [
        'Giá áp dụng tại ' + (st.ward ? st.ward + ', ' : '') + prov(st)[1] + ', theo chính sách và khuyến mãi của FPT Telecom tại ngày báo giá.',
        'Thiết bị Wi-Fi do FPT Telecom trang bị cho mượn trong thời gian sử dụng dịch vụ. Miễn phí công lắp đặt.',
        (st.pay.indexOf('sau') < 0 ? '' : 'Trả sau: cước đóng trước ngày 12 hằng tháng. ') + 'Xuất hoá đơn VAT theo tên công ty hoặc cá nhân. Công ty đăng ký cần giấy phép kinh doanh và căn cước của người đứng tên.',
        'Hợp đồng ký trực tiếp với FPT Telecom. Thanh toán qua ứng dụng Hi FPT hoặc mã QR có đơn vị nhận là FPT Telecom, không chuyển vào tài khoản cá nhân.'
      ].concat(kmNote ? ['Ưu đãi giảm ' + k.pt + '% chỉ áp dụng cho cước ' + kmDays(k, on) + ', tính theo ngày lắp dự kiến ' + dmy(st.date) + '. Tháng lắp đặt tính theo số ngày sử dụng. Sau đó cước về giá gốc.'] : []),
      cuoi: 'Báo giá được tạo từ trang fptwifishop.vn vào ngày ' + dmy(now) + '. Liên hệ ' + who + ' – ' + tel + ' để được tư vấn chi tiết.'
    };
  }
  var HEAD = 'CÔNG TY CỔ PHẦN VIỄN THÔNG FPT (FPT TELECOM)';
  function text(r, v) {
    if (v === -1) { return 'Chọn phường'; }
    if (typeof v !== 'number') { return v; }
    return r.k === 'vnd' ? fmt(v) : (r.k === 'tang' ? 'Tặng ' + v + ' tháng' : v + ' tháng');
  }
  function sheet(M) {
    var n = M.cols.length, w = Math.round(76 / n), bd = 'border:1px solid #bfbfbf;padding:5px 7px;vertical-align:middle;';
    var h = '<table style="width:100%;border-collapse:collapse;margin-bottom:8px"><tr><td style="width:120px;padding:0 14px 0 0;border:0"><img src="' + LOGO + '" alt="Logo FPT" width="106" height="64" style="display:block;opacity:1;width:106px;height:64px"></td><td style="border:0;padding:0;text-align:left"><strong style="color:#0066b3;font-size:1.1em">' + HEAD + '</strong><br><span style="color:#595959">' + esc(M.lienhe) + '</span></td></tr></table>';
    h += '<div style="margin:6px 0 10px;color:#c2410c;font-size:1.6em;font-weight:bold;text-align:center">BÁO GIÁ DỊCH VỤ INTERNET FPT</div>';
    h += '<table style="width:100%;border-collapse:collapse;margin-bottom:10px"><tr><td style="width:64%;border:0;padding:2px 0;text-align:left">Kính gửi: <strong>' + esc(M.khach) + '</strong></td><td style="border:0;padding:2px 0;text-align:right;white-space:nowrap">Ngày báo giá: <strong>' + M.ngay + '</strong></td></tr><tr><td style="border:0;padding:2px 0;text-align:left">Địa chỉ lắp đặt: <strong>' + esc(M.noi) + '</strong></td><td style="border:0;padding:2px 0;text-align:right;white-space:nowrap">Hình thức: <strong>' + M.tra + '</strong></td></tr></table>';
    h += '<table style="width:100%;border-collapse:collapse;table-layout:fixed"><tr><td style="' + bd + 'width:24%;background:#0066b3;color:#fff;font-weight:bold;text-align:left">GÓI CƯỚC</td>' + M.cols.map(function (c) { return '<td style="' + bd + 'width:' + w + '%;background:#0066b3;color:#fff;font-weight:bold;text-align:center">' + esc(c) + '</td>'; }).join('') + '</tr>';
    M.rows.forEach(function (r) {
      if (r.k === 'sec') { h += '<tr><td colspan="' + (n + 1) + '" style="' + bd + 'background:#dce9f5;color:#0066b3;font-weight:bold;text-align:left">' + r.label + '</td></tr>'; return; }
      var bg = r.total ? 'background:#fff0e5;' : '';
      h += '<tr><td style="' + bd + 'text-align:left;font-weight:bold;' + (bg || 'background:#f2f6fa;') + '">' + r.label + '</td>' + r.cells.map(function (v) { return '<td style="' + bd + bg + 'text-align:center;' + (r.total ? 'color:#c2410c;' : '') + (r.total || r.bold ? 'font-weight:bold' : '') + '">' + esc(text(r, v)).replace(/\n/g, '<br>') + '</td>'; }).join('') + '</tr>';
    });
    h += '</table><div style="margin:10px 0 3px;color:#0066b3;font-weight:bold;text-align:left">Ghi chú</div>' + M.note.map(function (t, i) { return '<div style="margin:0 0 3px;text-align:left">' + (i + 1) + '. ' + esc(t) + '</div>'; }).join('');
    return h + '<div style="margin-top:10px;font-style:italic;text-align:center">' + esc(M.cuoi) + '</div>';
  }
  function fname(M) { return 'Bao gia Internet FPT - ' + (fold(M.khach).replace(/[^a-z0-9]+/g, ' ').trim().replace(/(^| )[a-z]/g, function (c) { return c.toUpperCase(); }).slice(0, 60) || 'Khach hang'); }
  function script(u) {
    return new Promise(function (ok, no) {
      var t = document.createElement('script');
      t.src = u; t.onload = ok; t.onerror = no;
      document.head.appendChild(t);
    });
  }
  function loadLib() {
    if (window.ExcelJS) { return Promise.resolve(window.ExcelJS); }
    if (!lib) {
      lib = script(LIB[0]).catch(function () { return script(LIB[1]); }).then(function () { return window.ExcelJS; });
      lib.catch(function () { lib = null; });
    }
    return lib;
  }
  function loadPdf() {
    if (!plib) {
      var two = function (p) { return script(p[0]).then(function () { return script(p[1]); }); };
      plib = two(PDF[0]).catch(function () { return two(PDF[1]); }).then(function () { return window.pdfMake; });
      plib.catch(function () { plib = null; });
    }
    return plib;
  }
  function pdfDoc(M, size, seen) {
    var n = M.cols.length, land = n > 2, pad = size * 0.42, W = [land ? 150 : 135];
    var cell = function (t, o) { return Object.assign({ text: t, alignment: 'center' }, o || {}); };
    var body = [[cell('GÓI CƯỚC', { alignment: 'left', bold: true, color: '#ffffff', fillColor: '#0066b3' })].concat(M.cols.map(function (c) { return cell(c, { bold: true, color: '#ffffff', fillColor: '#0066b3' }); }))];
    M.cols.forEach(function () { W.push('*'); });
    M.rows.forEach(function (x) {
      if (x.k === 'sec') { body.push([cell(x.label, { alignment: 'left', bold: true, color: '#0066b3', fillColor: '#dce9f5', colSpan: n + 1 })].concat(M.cols.map(function () { return {}; }))); return; }
      body.push([cell(x.label, { alignment: 'left', bold: true, fillColor: x.total ? '#fff0e5' : '#f2f6fa' })].concat(x.cells.map(function (v) { return cell(text(x, v), { bold: !!(x.bold || x.total), color: x.total ? '#c2410c' : '#1d1d1d', fillColor: x.total ? '#fff0e5' : null }); })));
    });
    var pair = function (a, b) { return { text: [a + ' ', { text: b, bold: true }] }; };
    return {
      pageSize: 'A4', pageOrientation: land ? 'landscape' : 'portrait', pageMargins: [28, 22, 28, 22], info: { title: fname(M) },
      footer: function (c, all) { seen.n = all; return null; },
      defaultStyle: { font: 'Roboto', fontSize: size, color: '#1d1d1d', lineHeight: 1.12 },
      content: [
        { columns: [{ image: LOGO, width: 74 }, { width: '*', margin: [12, 8, 0, 0], stack: [{ text: HEAD, bold: true, fontSize: size + 2, color: '#0066b3' }, { text: M.lienhe, color: '#595959', margin: [0, 3, 0, 0] }] }] },
        { text: 'BÁO GIÁ DỊCH VỤ INTERNET FPT', bold: true, fontSize: size + 8, color: '#f37021', alignment: 'center', margin: [0, 4, 0, 6] },
        { columns: [{ width: '60%', stack: [pair('Kính gửi:', M.khach), pair('Địa chỉ lắp đặt:', M.noi)] }, { width: '40%', alignment: 'right', stack: [pair('Ngày báo giá:', M.ngay), pair('Hình thức:', M.tra)] }] },
        { margin: [0, 6, 0, 6], table: { widths: W, body: body, dontBreakRows: true }, layout: { hLineWidth: function () { return 0.6; }, vLineWidth: function () { return 0.6; }, hLineColor: function () { return '#bfbfbf'; }, vLineColor: function () { return '#bfbfbf'; }, paddingTop: function () { return pad; }, paddingBottom: function () { return pad; } } },
        { text: 'Ghi chú', bold: true, color: '#0066b3', margin: [0, 0, 0, 2] }
      ].concat(M.note.map(function (t, i) { return { text: (i + 1) + '. ' + t, fontSize: size - 0.5, margin: [0, 0, 0, 1.5] }; }), [{ text: M.cuoi, italics: true, alignment: 'center', margin: [0, 5, 0, 0] }])
    };
  }
  /* shrink the type until the quote fits one A4 page */
  function pdf(L, M) {
    var sizes = [10, 9.3, 8.6, 8, 7.4, 6.8, 6.2];
    return (function next(i) {
      return new Promise(function (ok, no) {
        var seen = { n: 1 };
        try { L.createPdf(pdfDoc(M, sizes[i], seen)).getBlob(function (b) { ok(seen.n > 1 && i < sizes.length - 1 ? next(i + 1) : b); }); } catch (e) { no(e); }
      });
    })(0);
  }
  function lines(t, w) { return String(t).split('\n').reduce(function (s, x) { return s + Math.max(1, Math.ceil(x.length / w)); }, 0); }
  function excel(E, M) {
    var wb = new E.Workbook(), n = M.cols.length, W = [28];
    wb.creator = 'fptwifishop.vn';
    var ws = wb.addWorksheet('Bao gia', { views: [{ showGridLines: false }], pageSetup: { paperSize: 9, orientation: n > 2 ? 'landscape' : 'portrait', fitToPage: true, fitToWidth: 1, fitToHeight: 1, horizontalCentered: true, margins: { left: 0.4, right: 0.4, top: 0.4, bottom: 0.4, header: 0.2, footer: 0.2 } } });
    var cw = n === 1 ? 66 : (n === 2 ? 38 : 27);
    for (var i = 0; i < n; i++) { W.push(cw); }
    W.forEach(function (w, j) { ws.getColumn(j + 1).width = w; });
    var last = n + 1, total = W.reduce(function (a, b) { return a + b; }, 0), r = 1;
    var bd = { style: 'thin', color: { argb: 'FFBFBFBF' } }, box = { left: bd, right: bd, top: bd, bottom: bd };
    var font = function (o) { return Object.assign({ name: 'Arial', size: 10 }, o || {}); };
    var fill = function (c) { return { type: 'pattern', pattern: 'solid', fgColor: { argb: 'FF' + c } }; };
    var put = function (row, col, v, f, h, to) {
      var c = ws.getCell(row, col);
      if (to && to > col) { ws.mergeCells(row, col, row, to); }
      c.value = v; c.font = font(f); c.alignment = { horizontal: h || 'left', vertical: 'middle', wrapText: true };
      return c;
    };
    ws.addImage(wb.addImage({ base64: LOGO, extension: 'png' }), { tl: { col: 0, row: 0 }, ext: { width: 126, height: 76 } });
    put(1, 2, HEAD, { bold: true, size: 12, color: { argb: 'FF0066B3' } }, 'left', last);
    put(2, 2, M.lienhe, { size: 9, color: { argb: 'FF595959' } }, 'left', last);
    ws.getRow(1).height = 26; ws.getRow(2).height = n < 3 ? 28 : 20; ws.getRow(3).height = 14;
    put(4, 1, 'BÁO GIÁ DỊCH VỤ INTERNET FPT', { bold: true, size: 18, color: { argb: 'FFF37021' } }, 'center', last);
    ws.getRow(4).height = 32;
    r = 5;
    [['Kính gửi:', M.khach], ['Địa chỉ lắp đặt:', M.noi], ['Ngày báo giá:', M.ngay], ['Hình thức:', M.tra]].forEach(function (x) {
      put(r, 1, x[0], { color: { argb: 'FF595959' } }); put(r, 2, x[1], { bold: true }, 'left', last); ws.getRow(r).height = 14 * lines(x[1], total - 34) + 3; r++;
    });
    ws.getRow(r).height = 8; r++;
    [['GÓI CƯỚC'].concat(M.cols)].forEach(function (x) { x.forEach(function (v, j) { var c = put(r, j + 1, v, { bold: true, color: { argb: 'FFFFFFFF' } }, j ? 'center' : 'left'); c.fill = fill('0066B3'); c.border = box; }); ws.getRow(r).height = 26; r++; });
    var at = {}, NF = { vnd: '#,##0" đ"', thang: '0" tháng"', tang: '"Tặng "0" tháng"' };
    M.rows.forEach(function (x) {
      if (x.k === 'sec') { for (var j = 1; j <= last; j++) { ws.getCell(r, j).border = box; } var s = put(r, 1, x.label, { bold: true, color: { argb: 'FF0066B3' } }, 'left', last); s.fill = fill('DCE9F5'); s.border = box; ws.getRow(r).height = 18; r++; return; }
      if (x.id) { at[x.id] = r; }
      var lab = put(r, 1, x.label, { bold: true }), hi = lines(x.label, 27); lab.border = box; lab.fill = fill(x.total ? 'FFF0E5' : 'F2F6FA');
      x.cells.forEach(function (v, j) {
        var L = ws.getColumn(j + 2).letter, num = typeof v === 'number';
        var c = put(r, j + 2, num && x.f ? { formula: L + at[x.f[0]] + x.f[1] + (x.f[2] ? L + at[x.f[2]] : '') + (x.f[3] ? x.f[3] + L + at[x.f[4]] : ''), result: v } : v, { bold: !!(x.bold || x.total), color: { argb: x.total ? 'FFC2410C' : 'FF000000' } }, 'center');
        c.border = box;
        if (num) { c.numFmt = NF[x.k]; } else { hi = Math.max(hi, lines(v, cw - 3)); }
        if (x.total) { c.fill = fill('FFF0E5'); }
      });
      ws.getRow(r).height = Math.max(x.total ? 26 : 19, hi * 13.5 + 6); r++;
    });
    ws.getRow(r).height = 8; r++;
    put(r, 1, 'Ghi chú', { bold: true, color: { argb: 'FF0066B3' } }, 'left', last); r++;
    M.note.forEach(function (t, j) { put(r, 1, (j + 1) + '. ' + t, { size: 9 }, 'left', last); ws.getRow(r).height = 12.5 * lines(t, total * 1.05) + 3; r++; });
    ws.getRow(r).height = 6; r++;
    put(r, 1, M.cuoi, { italic: true }, 'center', last); ws.getRow(r).height = 14 * lines(M.cuoi, total) + 6;
    ws.pageSetup.printArea = 'A1:' + ws.getColumn(last).letter + r;
    return wb.xlsx.writeBuffer();
  }
  function msg(root, t, ok) { var m = q(root, '.bgo__msg'); m.textContent = t || ''; m.classList.toggle('bgo__msg--js-ok', !!ok); }
  function ready(root, st) {
    if (!st.ward) { msg(root, 'Anh/chị chọn phường / xã trước để báo giá đúng.'); q(root, '.bgo__pickers').scrollIntoView({ behavior: 'smooth', block: 'center' }); return false; }
    if (!picked(st).length) { msg(root, 'Anh/chị chọn ít nhất 1 gói cước.'); return false; }
    var no = noPay(st);
    if (no.length) { msg(root, 'Gói ' + no.map(function (g) { return g.ten; }).join(', ') + ' không có hình thức thanh toán đang chọn. Anh/chị chọn thêm hình thức khác.'); return false; }
    return true;
  }
  function isIos() { return /iPhone|iPad|iPod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1); }
  function inApp() { return /Zalo|FBAN|FBAV|FB_IAB|Instagram/i.test(navigator.userAgent); }
  /* iOS opens PDF blobs instead of saving them, so hand the file to the share sheet there */
  function share(b, f, kind, win, say) {
    return win.navigator.share({ files: [f] }).then(function () { say('Đã xong. Lưu máy: chọn "Lưu vào Tệp". Gửi khách: chọn Zalo.', true); }, function (e) {
      if (e && e.name === 'AbortError') { say(''); return; }
      b.textContent = 'Bấm lần nữa để lưu file';
      say('File đã sẵn sàng, anh/chị bấm lại nút để lưu hoặc gửi.', true);
    });
  }
  function saveFile(kind, M, b, doc, say) {
    var x = kind === 'xlsx', win = doc.defaultView, key = kind + JSON.stringify(M), had = made.get(b), name = x ? 'Tải file Excel' : 'Tải file PDF';
    b.textContent = name;
    if (had && had.key === key) { share(b, had.file, kind, win, say); return; }
    b.classList.add('bgo__act--js-busy'); b.disabled = true; b.textContent = 'Đang tạo file...'; say('');
    (x ? loadLib().then(function (E) { return excel(E, M); }).then(function (buf) { return new Blob([buf], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' }); }) : loadPdf().then(function (L) { return pdf(L, M); })).then(function (blob) {
      var full = fname(M) + '.' + kind, f = null;
      b.textContent = name;
      if (isIos()) {
        try { f = new win.File([blob], full, { type: blob.type }); if (!win.navigator.canShare || !win.navigator.canShare({ files: [f] })) { f = null; } } catch (e) { f = null; }
        if (f) { made.set(b, { key: key, file: f }); return share(b, f, kind, win, say); }
        blob = new Blob([blob], { type: 'application/octet-stream' });
      }
      var u = URL.createObjectURL(blob), a = doc.createElement('a');
      a.href = u; a.download = full; doc.body.appendChild(a); a.click(); a.remove();
      setTimeout(function () { URL.revokeObjectURL(u); }, 60000);
      if (inApp()) { say('Nếu chưa thấy file, hãy mở trang này bằng Chrome hoặc Safari rồi tải lại.'); } else { say('Đã tải file ' + full, true); }
    }).catch(function () { b.textContent = name; say('Chưa tạo được file. Anh/chị kiểm tra mạng rồi bấm lại.'); }).then(function () {
      b.classList.remove('bgo__act--js-busy'); b.disabled = false;
    });
  }
  function down(root, st, kind, b) {
    if (ready(root, st)) { saveFile(kind, model(root, st), b, document, function (t, ok) { msg(root, t, ok); }); }
  }
  function openTab(root, st) {
    if (!ready(root, st)) { return; }
    var M = model(root, st), w = window.open('', '_blank'), n = M.rows.length;
    if (!w) { msg(root, 'Trình duyệt đang chặn tab mới. Anh/chị cho phép mở cửa sổ rồi bấm lại.'); return; }
    msg(root, '');
    w.document.write('<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=820"><title>' + esc(fname(M)) + '</title><style>@page{size:A4 ' + (M.cols.length > 2 ? 'landscape' : 'portrait') + ';margin:8mm}body{margin:0;background:#eef1f7;color:#1d1d1d;font:13px/1.45 Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}.p{max-width:1040px;margin:20px auto 0;padding:26px;box-sizing:border-box;background:#fff;box-shadow:0 4px 18px rgba(30,50,120,.14)}.a{display:flex;flex-wrap:wrap;max-width:1052px;margin:16px auto 0}.b{width:calc(25% - 12px);margin:0 6px 10px;padding:15px 6px;border:2px solid #15803d;border-radius:10px;background:#15803d;color:#fff;font:bold 17px/1.3 Arial,sans-serif;text-align:center;text-decoration:none;box-sizing:border-box;cursor:pointer}.c{border-color:#c2410c;background:#fff;color:#c2410c}.z{border-color:#2a52c9;background:#fff;color:#2a52c9}.m{min-height:24px;margin:0 0 24px;color:#b91c1c;font-size:15px;font-weight:bold;text-align:center}@media print{body{background:#fff;font-size:11px;line-height:1.35}.a,.m{display:none}.p{max-width:none;margin:0;padding:0;box-shadow:none;zoom:' + (n > 20 ? 0.82 : (n > 15 ? 0.9 : 1)) + '}td{padding-top:3px!important;padding-bottom:3px!important}}</style></head><body><div class="p">' + sheet(M) + '</div><div class="a"><button type="button" class="b x">Tải file Excel</button><button type="button" class="b c y">Tải file PDF</button><a class="b c" href="tel:0933000870">Gọi 0933 000 870</a><a class="b z" href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener">Nhắn Zalo</a></div><p class="m" role="status"></p></body></html>');
    w.document.close();
    var m = w.document.querySelector('.m');
    [['.x', 'xlsx'], ['.y', 'pdf']].forEach(function (o) {
      var b = w.document.querySelector(o[0]);
      b.addEventListener('click', function () { saveFile(o[1], M, b, w.document, function (t, ok) { m.textContent = t; m.style.color = ok ? '#15803d' : '#b91c1c'; }); });
    });
  }
  function opts(list, attr, cur) {
    return list.map(function (o) { return '<button type="button" class="bgo__opt' + (o[0] === cur ? ' bgo__opt--js-on' : '') + '" data-' + attr + '="' + esc(o[0]) + '" aria-pressed="' + (o[0] === cur) + '">' + esc(o[1]) + '</button>'; }).join('');
  }
__PICK__
  function view(root, st) {
    var M = model(root, st);
    html(q(root, '.bgo__sheet'), M.cols.length ? sheet(M) : 'Chọn ít nhất 1 gói cước để xem báo giá.');
  }
  function render(root, st) {
    var p = prov(st);
    q(root, '.bgo-cur-prov').textContent = p[1];
    q(root, '.bgo-cur-ward').textContent = st.ward || 'Chọn phường / xã';
    html(q(root, '.bgo__regions'), opts(p[3].map(function (r, i) { return [String(i), r[0]]; }), 'vung', String(st.r)));
    show(q(root, '.bgo__regions'), p[3].length > 1);
    show(q(root, '.bgo__hint'), !st.ward);
    html(q(root, '.bgo-pay-list'), Object.keys(TEN).map(function (k) { var on = st.pay.indexOf(k) >= 0; return '<button type="button" class="bgo__opt' + (on ? ' bgo__opt--js-on' : '') + '" data-tra="' + k + '" aria-pressed="' + on + '">' + (on ? '✓ ' : '') + TEN[k] + '</button>'; }).join(''));
    var ds = D.dong.filter(function (d) { return sold(st, d[0]).length; });
    if (!ds.some(function (d) { return d[0] === st.d; })) { st.d = 'dn'; }
    html(q(root, '.bgo-dong-list'), opts(ds.map(function (d) { return [d[0], d[1]]; }), 'dong', st.d));
    var full = picked(st).length >= MAX;
    html(q(root, '.bgo__packs'), sold(st, st.d).map(function (g) {
      var on = st.sel.indexOf(g.ma) >= 0, v = price(st, g);
      return '<button type="button" class="bgo__pack' + (on ? ' bgo__pack--js-on' : (full ? ' bgo__pack--js-full' : '')) + '" data-goi="' + esc(g.ma) + '" aria-pressed="' + on + '"><span class="bgo__pack-name">' + (on ? '✓ ' : '') + esc(g.ten) + '</span>' + esc(g.tocdo) + '<span class="bgo__pack-price">' + (v < 0 ? 'Chọn phường' : fmt(v) + '/tháng') + '</span></button>';
    }).join(''));
    show(q(root, '.bgo__check'), st.pay.indexOf('t12') >= 0 && picked(st).some(function (g) { return g.cam; }));
    if (st.ward && isIos() && !isEdit(root)) { loadPdf().catch(function () { }); }
    show(q(root, '.bgo-na'), picked(st).some(function (g) { return st.pay.some(function (t) { return payOf(g.ma).indexOf(t) < 0; }); }));
    var km = st.pay.some(function (t) { return t !== 't12'; }) && picked(st).map(function (g) { return promo(st, g); }).filter(Boolean)[0];
    html(q(root, '.bgo-km-list'), km ? opts([['1', 'Giảm ' + km.pt + '% cước tháng ' + kmMonths(km, parse(st.date)).join(', ')], ['0', 'Không áp dụng']], 'km', st.nokm ? '0' : '1') : '');
    show(q(root, '.bgo-km'), !!km);
    show(q(root, '.bgo-max'), false);
    view(root, st);
  }
  function save(root, st) {
    if (isEdit(root) || !window.URL || !history.replaceState) { return; }
    var u = new URL(location.href), o = { tinh: prov(st)[0], vung: st.ws || st.r < 0 ? '' : String(st.r), phuong: st.ws, goi: picked(st).map(function (g) { return slug(g.ma); }).join('.'), tra: st.pay.join('.'), km: st.nokm ? '0' : '' };
    Object.keys(o).forEach(function (k) { if (o[k]) { u.searchParams.set(k, o[k]); } else { u.searchParams.delete(k); } });
    history.replaceState(null, '', u.toString());
  }
  function shut(root, keep) { root.querySelectorAll('.bgo__picker').forEach(function (d) { if (d !== keep) { d.open = false; } }); }
  function start(root) {
    if (S.has(root)) { return; }
    var st = { d: 'dn', sel: ['Super 300 BIZ', 'LUX 500', 'LUX 800'], pay: ['t12'], qua: false, nokm: false, date: '', wards: null }, WHO = ['.bgo-nguoi', '.bgo-sdt', '.bgo-mail'];
    var now = parse(today()), dt = q(root, '.bgo-ngay');
    st.date = iso(new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1));
    dt.min = today(); dt.value = st.date;
    shut(root);
    setProv(root, st, 0, 0);
    try { var o = JSON.parse(localStorage.getItem(KEY) || 'null'); if (o && !isEdit(root)) { WHO.forEach(function (c, i) { if (typeof o[i] === 'string') { q(root, c).value = o[i]; } }); } } catch (e) { }
    var click = function (e) {
      var t = e.target, b = t.closest('button'), w = t.closest('.bgo__ward');
      if (b && root.contains(b)) {
        var a = function (n) { return b.getAttribute('data-' + n); };
        if (b.classList.contains('bgo-excel')) { down(root, st, 'xlsx', b); return; }
        if (b.classList.contains('bgo-pdf')) { down(root, st, 'pdf', b); return; }
        if (b.classList.contains('bgo-xem')) { openTab(root, st); return; }
        if (a('vung')) { setRegion(st, +a('vung')); }
        else if (a('tra')) { var pi = st.pay.indexOf(a('tra')); if (pi < 0) { st.pay.push(a('tra')); } else if (st.pay.length > 1) { st.pay.splice(pi, 1); } }
        else if (a('km')) { st.nokm = a('km') === '0'; }
        else if (a('dong')) { st.d = a('dong'); }
        else if (a('goi')) {
          var i = st.sel.indexOf(a('goi'));
          if (i >= 0) { st.sel.splice(i, 1); }
          else {
            if (picked(st).length >= MAX) { show(q(root, '.bgo-max'), true); return; }
            st.sel = picked(st).map(function (g) { return g.ma; }).concat(a('goi'));
          }
        } else { return; }
        var key = ['vung', 'tra', 'km', 'dong', 'goi'].filter(a)[0], v = a(key);
        msg(root, ''); render(root, st); save(root, st);
        root.querySelectorAll('button[data-' + key + ']').forEach(function (x) { if (x.getAttribute('data-' + key) === v) { x.focus({ preventScroll: true }); } });
        return;
      }
      if (w && w.hasAttribute('data-tinh')) { setProv(root, st, +w.getAttribute('data-tinh'), +w.getAttribute('data-vung')); }
      else if (w && w.getAttribute('data-value')) { setWard(st, w.getAttribute('data-value')); }
      else { return; }
      q(root, '.bgo-search-prov').value = ''; q(root, '.bgo-search-ward').value = '';
      msg(root, ''); shut(root); render(root, st); save(root, st);
    };
    var input = function (e) {
      var c = e.target.classList;
      if (c.contains('bgo-search-prov')) { fillProv(root); }
      else if (c.contains('bgo-search-ward')) { if (st.wards) { fillWards(root, st); } }
      else if (c.contains('bgo-qua')) { st.qua = e.target.checked; view(root, st); }
      else if (c.contains('bgo-ngay')) { if (parse(e.target.value) && e.target.value >= dt.min) { st.date = e.target.value; render(root, st); } }
      else if (c.contains('bgo__input')) {
        view(root, st);
        if (!isEdit(root) && WHO.some(function (x) { return c.contains(x.slice(1)); })) { try { localStorage.setItem(KEY, JSON.stringify(WHO.map(function (x) { return val(root, x); }))); } catch (err) { } }
      }
    };
    var toggle = function (e) {
      var d = e.target;
      if (!d.open || !d.classList.contains('bgo__picker')) { return; }
      shut(root, d);
      if (d.classList.contains('bgo__picker--prov')) { fillProv(root); } else { needWards(root, st); }
    };
    var doc = function (e) { if (!e.target.closest || !e.target.closest('.bgo__picker')) { shut(root); } };
    var esck = function (e) { if (e.key === 'Escape') { shut(root); } };
    root.addEventListener('click', click);
    root.addEventListener('input', input);
    root.addEventListener('toggle', toggle, true);
    document.addEventListener('click', doc);
    document.addEventListener('keydown', esck);
    S.set(root, function () {
      root.removeEventListener('click', click);
      root.removeEventListener('input', input);
      root.removeEventListener('toggle', toggle, true);
      document.removeEventListener('click', doc);
      document.removeEventListener('keydown', esck);
    });
    st.qua = q(root, '.bgo-qua').checked;
    var u = new URLSearchParams(location.search), ph = u.get('phuong');
    D.p.forEach(function (p, i) { if (p[0] === u.get('tinh')) { setProv(root, st, i, u.get('vung') ? +u.get('vung') : -1); } });
    var gs = (u.get('goi') || '').split('.'), l = D.goi.filter(function (g) { return gs.indexOf(slug(g.ma)) >= 0; }).slice(0, MAX);
    if (l.length) { st.sel = l.map(function (g) { return g.ma; }); st.d = l[0].d; }
    var ts = (u.get('tra') || '').split('.'), tl = Object.keys(TEN).filter(function (t) { return ts.indexOf(t) >= 0; });
    if (tl.length) { st.pay = tl; }
    st.nokm = u.get('km') === '0';
    render(root, st);
    if (ph) { needWards(root, st).then(function (ok) { if (ok && !st.ward) { setWard(st, ph); render(root, st); } }); }
  }
  function init() { document.querySelectorAll('.bgo').forEach(start); }
  function destroy() { document.querySelectorAll('.bgo').forEach(function (r) { if (S.has(r)) { S.get(r)(); S.delete(r); } }); }
  window.bgoTao = { init: init, destroy: destroy };
  if (document.readyState === 'loading') { document.addEventListener('DOMContentLoaded', init); } else { init(); }
})();
