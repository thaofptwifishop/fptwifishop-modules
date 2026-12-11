/* Quét giá gói Triple (Internet + FPT Play + Camera tặng) theo giá link AM. Chạy trong tab fpt.vn (cần CSRF của trang).
   API: POST /shop/api/selfservice/package/get-by-route  {SaleTeamId, LocationId, DistrictId, WardId, BuildingId, RouteName}
   SaleTeamId 31 = giá link AM (fpt.vn/sale/thaodd3-16); 29 (mặc định web) cao hơn ~25k.
   __tr.tinh()                    danh sách tỉnh (id hệ selfservice, khác id apis.fpt.vn)
   __tr.slugs()                   lấy slug Triple trên trang đang mở (/dang-ky-wifi); không có thì dùng SLUG mặc định
   __tr.run('Hồ Chí Minh')        quét mọi phường/xã x mọi gói (nền, nghỉ 0,3s/lần gọi, tự thử lại, checkpoint localStorage __tr_<Tỉnh>)
   __tr.status() / __tr.stop()
   __tr.bang('Hồ Chí Minh')       bảng gọn: mỗi nhóm giá 1 dòng
   __tr.data('Hồ Chí Minh')       dữ liệu gọn để lưu repo (data/gia-fptvn-triple-<tinh>-<ngay>.json)
*/
(function () {
  var TEAM = 31;
  var SLUG = [
    'triple-giga-an-tam-play4-vvip-lite',
    'triple-sky-an-tam-play4-vvip-lite',
    'triple-giga-f1-at7-play4-vvip-lite',
    'triple-meta-at7-iq4s-vvip-lite'
  ];
  var csrf = function () { var m = document.querySelector('meta[name=csrf-token]'); return m ? m.content : '' };
  var H = function () { return { 'Content-Type': 'application/json', 'X-CSRF-TOKEN': csrf(), 'X-Requested-With': 'XMLHttpRequest' } };
  var sl = function (ms) { return new Promise(function (r) { setTimeout(r, ms) }) };
  async function post(path, body) {
    for (var t = 0; t < 5; t++) {
      try {
        var ac = new AbortController(), to = setTimeout(function () { ac.abort() }, 20000);
        var r = await fetch('/shop/api/selfservice' + path, { method: 'POST', headers: H(), body: JSON.stringify(body), signal: ac.signal });
        clearTimeout(to);
        if (r.status === 429 || r.status >= 500) throw new Error('http ' + r.status);
        return await r.json();
      } catch (e) { if (t === 4) throw e; await sl(2000 * Math.pow(2, t)) }
    }
  }
  var key = function (t) { return '__tr_' + t };
  var load = function (t) { try { return JSON.parse(localStorage.getItem(key(t)) || 'null') } catch (e) { return null } };
  var save = function (t, o) { try { localStorage.setItem(key(t), JSON.stringify(o)) } catch (e) {} };
  var A = window.__tr = { busy: false, stopF: false, cur: null, SLUG: SLUG, TEAM: TEAM };

  A.tinh = async function () {
    if (!A.P) { var j = await post('/v2/location/get-location', {}); A.P = j.data || j }
    return A.P.map(function (p) { return p.id + ' ' + p.text + ' (' + p.desc + ')' });
  };
  A.slugs = function () {
    var s = [];
    document.querySelectorAll('a[href*="/shop/internet/register/triple-"]').forEach(function (a) {
      var v = a.getAttribute('href').split('/').pop().split('?')[0]; if (s.indexOf(v) < 0) s.push(v);
    });
    if (s.length) A.SLUG = s;
    return A.SLUG;
  };
  async function gia(w, slug) {
    var j = await post('/package/get-by-route', { SaleTeamId: A.TEAM, LocationId: w[2], DistrictId: w[0], WardId: w[3], BuildingId: 0, RouteName: slug });
    var d = j && j.data;
    if (!d) return { g: '-', ct: '' };
    return { g: d.RealMonth ? Math.round(d.RealMonth / 1000) : '-', ct: d.ProgramName || '', ten: d.PackageName };
  }
  A.run = async function (tinh) {
    if (A.busy) return 'dang chay';
    await A.tinh();
    var p = A.P.find(function (x) { return x.text === tinh });
    if (!p) return 'khong thay tinh: ' + tinh;
    var st = load(tinh);
    if (!st || st.slug.join() !== A.SLUG.join()) st = { tinh: tinh, pid: p.id, slug: A.SLUG.slice(), ten: {}, wards: null, R: {} };
    if (!st.wards) {
      var j = await post('/v2/location/get-district', { LocationId: p.id });
      st.wards = (j.data || j).map(function (w) { return [w.id, w.text, w.location_id, w.ward_id] });
    }
    save(tinh, st); A.busy = true; A.stopF = false; A.cur = tinh;
    (async function () {
      for (var i = 0; i < st.wards.length && !A.stopF; i++) {
        var w = st.wards[i]; if (st.R[w[1] + '#' + w[2]] && !st.R[w[1] + '#' + w[2]].err) continue;
        try {
          var g = [], ct = '';
          for (var k = 0; k < st.slug.length; k++) {
            var x = await gia(w, st.slug[k]); g.push(x.g); if (x.ct && !ct) ct = x.ct; if (x.ten) st.ten[st.slug[k]] = x.ten;
            await sl(300);
          }
          st.R[w[1] + '#' + w[2]] = { g: g, ct: ct };
        } catch (e) { st.R[w[1] + '#' + w[2]] = { err: String(e) } }
        save(tinh, st);
      }
      A.busy = false;
    })();
    return 'bat dau: ' + st.wards.length + ' phuong x ' + st.slug.length + ' goi (~' + Math.ceil(st.wards.length * st.slug.length * 0.45 / 60) + ' phut)';
  };
  A.stop = function () { A.stopF = true; return 'dung' };
  A.status = function (tinh) {
    var st = load(tinh || A.cur); if (!st) return 'chua chay';
    var R = Object.values(st.R);
    return { busy: A.busy, tinh: st.tinh, xong: R.filter(function (r) { return !r.err }).length, loi: R.filter(function (r) { return r.err }).length, tong: st.wards ? st.wards.length : 0 };
  };
  A.groups = function (tinh) {
    var st = load(tinh || A.cur); if (!st) return null;
    var by = {};
    Object.keys(st.R).forEach(function (k) {
      var r = st.R[k]; if (r.err) return;
      var key = r.g.join('/') + '|' + r.ct;
      (by[key] = by[key] || { gia: r.g, chinh_sach: r.ct, phuong: [] }).phuong.push(k);
    });
    var nhom = Object.values(by).sort(function (a, b) { return b.phuong.length - a.phuong.length });
    nhom.forEach(function (n) { n.so = n.phuong.length });
    return { tinh: st.tinh, pid: st.pid, goi: st.slug.map(function (s) { return st.ten[s] || s }), slug: st.slug, nhom: nhom };
  };
  A.bang = function (tinh) {
    var G = A.groups(tinh); if (!G) return 'chua co';
    return ['Gói: ' + G.goi.join(' | ')].concat(G.nhom.map(function (n, i) {
      return 'N' + (i + 1) + ' (' + n.so + ' phường, ' + n.chinh_sach + '): ' + n.gia.join(' / ');
    })).join('\n');
  };
  A.data = function (tinh) {
    var G = A.groups(tinh); if (!G) return null;
    return {
      ngay: new Date().toISOString().slice(0, 10),
      nguon: 'fpt.vn /shop/api/selfservice/package/get-by-route, SaleTeamId ' + A.TEAM + ' (giá link AM fpt.vn/sale/thaodd3-16); giá nghìn đồng/tháng; "-" = không bán; #<id> = mã tỉnh cũ (8 HCM, 64 BR-VT, 65 BD)',
      tinh: G.tinh, pid: G.pid, goi: G.goi, slug: G.slug,
      nhom: G.nhom.map(function (n) { return { gia: n.gia, chinh_sach: n.chinh_sach, so: n.so, phuong: n.phuong.map(function (p) { return p.replace(/^(Phường|Xã) /, '') }) } })
    };
  };
})();
