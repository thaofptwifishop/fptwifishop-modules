/* Quét giá fpt.vn bằng API công khai (thay quet-gia-fptvn.js). Chạy trong tab fpt.vn.
   __ag.run('Phú Thọ')            quét mọi phường/xã của tỉnh (nền, nghỉ 1s/lần gọi, tự thử lại, checkpoint localStorage)
   __ag.status()                  tiến độ
   __ag.stop()                    dừng (giữ kết quả; run lại sẽ quét tiếp phần còn thiếu)
   __ag.groups('Phú Thọ')         nhóm giá (cùng mẫu __qg.groups: cot, nhom[{gia,phuong,so}])
   __ag.bang('Phú Thọ')           bảng duyệt gọn: mỗi nhóm 1 dòng "mã gói: giá"
   __ag.data('Phú Thọ')           dữ liệu gọn để lưu repo (giá theo nhóm + danh sách phường)
   __ag.lech()                    so 2 bộ ward → nhóm khác nhau ở gói nào
*/
(function () {
  var API = 'https://apis.fpt.vn/ecp/public', H = { 'client-id': 'fptvn', 'Content-Type': 'application/json', 'Accept': 'application/json' };
  var MAP = {
    42: 'GIGA', 5: 'GIGA F1', 1: 'SKY', 16: 'SKY F1', 17: 'SKY F2', 8: 'FGAME', 4: 'META', 18: 'META F1',
    28: 'COMBO GIGA V.VIP', 34: 'COMBO SKY V.VIP', 7: 'COMBO SKY F1 V.VIP', 6: 'COMBO META V.VIP', 77: 'COMBO META F1 V.VIP',
    89: 'COMBO SPEEDX1 V.VIP', 90: 'COMBO SPEEDX1 F1 V.VIP', 87: 'SpeedX1', 88: 'SpeedX1 F1', 91: 'SpeedX2', 93: 'SpeedX2 PRO',
    94: 'SpeedX10', 95: 'SpeedX10 PRO', 109: 'Super 300 BIZ', 108: 'Super 300 BIZ Plus', 22: 'LUX 500',
    110: 'Super 500 BIZ', 111: 'Super 500 BIZ Plus', 112: 'Super 600 BIZ', 113: 'Super 600 BIZ Plus', 114: 'Super 800 BIZ', 115: 'Super 800 BIZ Plus',
    15: '+META F2', 79: '+COMBO SPEEDX2 V.VIP', 80: '+COMBO SPEEDX10 V.VIP', 82: '+COMBO LUX 800 V.VIP',
    105: '+AN TAM 7 SKY 1CAM', 83: '+AN TAM 7 SKY 2CAM', 107: '+AN TAM 7 SKY F1', 117: '+AN TAM 7 SKY F2', 119: '+AN TAM 7 SKY F3',
    84: '+AN TAM 7 GIGA 2CAM'
  };
  var ORDER = [42, 5, 1, 16, 17, 'SKY F3', 8, 4, 18, 15, 28, 34, 7, 6, 77, 89, 90, 79, 80, 82, 87, 88, 91, 93, 94, 95, 22, 109, 108, 110, 111, 112, 113, 114, 115, 105, 83, 107, 117, 119, 84].map(function (k) { return MAP[k] || k });
  var sl = function (ms) { return new Promise(function (r) { setTimeout(r, ms) }) };
  async function post(path, body) {
    for (var t = 0; t < 5; t++) {
      try {
        var r = await fetch(API + path, { method: 'POST', headers: H, body: JSON.stringify(body) });
        if (r.status === 429 || r.status >= 500) throw new Error('http ' + r.status);
        var j = await r.json();
        if (!j.success) throw new Error((j.error && j.error.code) || 'fail');
        return j;
      } catch (e) { if (t === 4) throw e; await sl(2000 * Math.pow(2, t)) }
    }
  }
  var key = function (t) { return '__ag_' + t };
  var load = function (t) { try { return JSON.parse(localStorage.getItem(key(t)) || 'null') } catch (e) { return null } };
  var save = function (t, o) { try { localStorage.setItem(key(t), JSON.stringify(o)) } catch (e) {} };
  var A = window.__ag = { busy: false, stopF: false, cur: null, log: [] };
  A.provinces = async function () {
    if (!A.P) A.P = (await post('/v1/locations/provinces/list', { page_size: 100 })).data;
    return A.P;
  };
  function gia(list) {
    var o = {}, by = {};
    list.forEach(function (p) { by[p.id] = p.price && p.price.price; var c = MAP[p.id]; if (c && by[p.id] != null) o[c] = by[p.id] });
    /* Sky F3 thường không có trong API: suy từ Sky F3 An Tâm 7 trừ chênh An Tâm của Sky F2 (đánh dấu ~) */
    if (by[119] != null && by[117] != null && by[17] != null) o['SKY F3'] = '~' + (by[119] - (by[117] - by[17]));
    return o;
  }
  A.run = async function (tinh) {
    if (A.busy) return 'dang chay';
    var P = await A.provinces(), p = P.find(function (x) { return x.text === tinh });
    if (!p) return 'khong thay tinh: ' + tinh + ' (co: ' + P.map(function (x) { return x.text }).join(', ') + ')';
    var st = load(tinh) || { tinh: tinh, pid: p.id, wards: null, R: {} };
    if (!st.wards) st.wards = (await post('/v1/locations/wards/list', { location_id: p.id, page_size: 1000 })).data.map(function (w) { return [w.id, w.text] });
    save(tinh, st); A.busy = true; A.stopF = false; A.cur = tinh;
    (async function () {
      for (var i = 0; i < st.wards.length && !A.stopF; i++) {
        var w = st.wards[i]; if (st.R[w[1]] && !st.R[w[1]].err) continue;
        try {
          var j = await post('/v1.1/packages/list', { location: { province_id: p.id, ward_id: w[0] }, page_size: 100 });
          var o = gia(j.data || []); o._id = w[0]; o._n = (j.data || []).length;
          if (j.meta && j.meta.pagination && j.meta.pagination.has_next) o._trang = j.meta.pagination.total_pages;
          st.R[w[1]] = o;
        } catch (e) { st.R[w[1]] = { err: String(e.message || e), _id: w[0] } }
        if (i % 5 === 0) save(tinh, st);
        await sl(1000);
      }
      save(tinh, st); A.busy = false;
    })();
    return { tinh: tinh, pid: p.id, wards: st.wards.length, daCo: Object.keys(st.R).filter(function (k) { return !st.R[k].err }).length };
  };
  A.stop = function () { A.stopF = true; return 'dung sau lan goi dang chay' };
  A.status = function (tinh) {
    var st = load(tinh || A.cur); if (!st) return 'chua co';
    var R = st.R, ks = Object.keys(R);
    return { tinh: st.tinh, busy: A.busy, xong: ks.filter(function (k) { return !R[k].err }).length + '/' + st.wards.length, loi: ks.filter(function (k) { return R[k].err }).map(function (k) { return k + ': ' + R[k].err }), nhieuTrang: ks.filter(function (k) { return R[k]._trang }) };
  };
  A.groups = function (tinh) {
    var st = load(tinh || A.cur), R = st.R, cols = {};
    Object.keys(R).forEach(function (k) { Object.keys(R[k]).forEach(function (c) { if (c[0] !== '_' && c !== 'err') cols[c] = 1 }) });
    var cot = ORDER.filter(function (c) { return cols[c] });
    var g = {};
    Object.keys(R).forEach(function (k) {
      if (R[k].err) return;
      var s = cot.map(function (c) { var v = R[k][c]; return v == null ? '-' : (String(v)[0] === '~' ? '~' + (+String(v).slice(1) / 1000) : v / 1000) }).join(',');
      (g[s] = g[s] || []).push(k);
    });
    var nhom = Object.keys(g).map(function (s) { return { gia: s, phuong: g[s].sort(), so: g[s].length } }).sort(function (a, b) { return b.so - a.so });
    return { tinh: st.tinh, cot: cot.join(','), nhom: nhom };
  };
  A.bang = function (tinh) {
    var G = A.groups(tinh), cot = G.cot.split(',');
    return G.nhom.map(function (n, i) {
      var v = n.gia.split(','), base = G.nhom[0].gia.split(',');
      var s = i === 0 ? cot.map(function (c, j) { return c + ' ' + v[j] }).join(' | ') : 'khác nhóm 1: ' + cot.map(function (c, j) { return v[j] !== base[j] ? c + ' ' + base[j] + '→' + v[j] : null }).filter(Boolean).join(' | ');
      return 'Nhóm ' + (i + 1) + ' (' + n.so + '): ' + s + (i && n.so <= 12 ? ' || ' + n.phuong.join(', ') : '');
    }).join('\n');
  };
  A.data = function (tinh) {
    var G = A.groups(tinh), st = load(tinh || A.cur);
    return { tinh: G.tinh, pid: st.pid, ngay: new Date().toISOString().slice(0, 10), nguon: 'API fpt.vn packages/list, ' + st.wards.length + ' phường/xã; SKY F3 ~ = suy từ Sky F3 An Tâm 7', cot: G.cot.split(','), nhom: G.nhom.map(function (n) { return { gia: n.gia.split(','), phuong: n.phuong } }), ma: st.wards };
  };
  A.lech = function (tinh, a, b) {
    var R = load(tinh || A.cur).R; return Object.keys(Object.assign({}, R[a], R[b])).filter(function (c) { return c[0] !== '_' && R[a][c] !== R[b][c] }).map(function (c) { return c + ': ' + R[a][c] + ' / ' + R[b][c] });
  };
})();
