#!/usr/bin/env node
/* Soi nhanh gia vai goi o vai phuong/xa, khong quet ca tinh, khong mo trinh duyet.
   Mac: bash bai.sh soi "Hồ Chí Minh" "Thủ Dầu Một, Dĩ An" "SKY AN TAM 7, TRIPLE GIGA AN TAM 7"
   bang = /bang-gia-fpt, fpt.vn = API cong khai, AM = gia link AM. Phuong/xa cung ket qua gom 1 dong.
   Phuong de "" = 1 phuong/xa dai dien cho moi nhom gia cua tinh. Bo trong goi = chi in goi lech bang (bo lech da biet trong quet-gia-bo-qua.json). */
const G = require('./quet-gia.js'), T = require('./quet-triple.js');
const BQ = (() => { try { return require('./quet-gia-bo-qua.json') } catch (e) { return [] } })();
const cat = s => (s || '').split(',').map(x => x.trim()).filter(Boolean);
const num = v => typeof v === 'string' && v[0] === '~' ? +v.slice(1) : v;
const tim = (L, t) => L.find(x => G.nw(x.text) === G.nw(t)) || L.find(x => G.nk(x.text) === G.nk(t));
const trong = v => v == null || v === '-';
const TRI = Object.fromEntries(T.GOI.map(([s, m]) => [m, s])), CO_API = new Set(Object.values(G.MAP).concat('SKY F3'));

(async () => {
  const [tinh, ph, goi] = process.argv.slice(2);
  if (!tinh) return console.log('Cach dung: bash bai.sh soi "Tỉnh" ["phường, xã"] ["MÃ GÓI, MÃ GÓI"]');
  const p = tim((await G.post('/v1/locations/provinces/list', { page_size: 100 })).data, tinh);
  if (!p) return console.log('Khong thay tinh: ' + tinh);
  const W = (await G.post('/v1/locations/wards/list', { location_id: p.id, page_size: 1000 })).data;
  const B = G.docBgf(await (await fetch(G.BGF + '?t=' + Date.now())).text());
  const sg = G.slug(p.text), sb = G.SLUG_BGF[sg] || sg, mac = B.prov[sb], ov = B.over[sb] || {};
  const nhom = w => ov[G.nw(w.text)] || ov['~' + G.nk(w.text)] || mac;
  const ma = cat(goi).map(x => x.toUpperCase()), la = ma.filter(m => !B.C[m]);
  if (la.length) return console.log('Ma goi khong co tren /bang-gia-fpt: ' + la.join(', ') + '\nMa dung: ' + Object.keys(B.C).join(', '));
  const ds = [], co = new Set();
  if (cat(ph).length) cat(ph).forEach(n => { const w = tim(W, n); if (w) ds.push(w); else console.log('Khong thay phuong/xa: ' + n) });
  else W.forEach(w => { if (!co.has(nhom(w))) { co.add(nhom(w)); ds.push(w) } });

  let SW;   // the sales-link API has its own location ids
  const am = async (w, route) => {
    if (!route) return undefined;
    if (!SW) { const j = await T.post('/v2/location/get-location', {}); SW = (await T.post('/v2/location/get-district', { LocationId: tim(j.data || j, p.text).id })).data || [] }
    const x = tim(SW, w.text); if (!x) return undefined;
    await G.sl(300);
    const d = (await T.post('/package/get-by-route', { SaleTeamId: T.TEAM, LocationId: x.location_id, DistrictId: x.id, WardId: x.ward_id, BuildingId: 0, RouteName: route })).data;
    return d && d.RealMonth ? Math.round(d.RealMonth) : undefined;
  };
  const R = {};
  for (const w of ds) {
    const l = (await G.post('/v1.1/packages/list', { location: { province_id: p.id, ward_id: w.id }, page_size: 100, page: 1 })).data || [], a = G.gia(l), g = nhom(w);
    const bang = m => G.bang(B.C, m, g, mac)[0];
    // same rules as the full scan: national price with nothing in the API is not a mismatch
    const lech = m => {
      const [b, nguon] = G.bang(B.C, m, g, mac), v = num(a[m]);
      if (TRI[m] || !CO_API.has(m) || v === b || (trong(v) && trong(b)) || (v == null && (nguon === 'all' || m === 'SKY F3'))) return false;
      return !BQ.some(x => G.bqKhop(x, sg, m, b, v, w.text, 'thuong'));
    };
    for (const m of ma.length ? ma : Object.keys(B.C).filter(lech)) {
      const b = bang(m), c = await am(w, TRI[m] || (l.find(x => G.MAP[x.id] === m) || {}).slug), v = c !== undefined ? c : num(a[m]);
      const kq = m + ': bang ' + G.k(b) + ' | fpt.vn ' + G.k(a[m]) + ' | AM ' + G.k(c) + (v === b || (trong(v) && trong(b)) ? '' : ' <- LECH');
      (R[kq] = R[kq] || []).push(w.text + ' ' + g);
    }
    await G.sl(500);
  }
  const L = Object.keys(R);
  console.log(p.text + ' (nghin dong/thang, - = khong co; co gia AM thi so bang voi AM)');
  console.log(L.length ? L.map(x => x + ' : ' + R[x].join(', ')).join('\n') : 'khop bang: ' + ds.map(w => w.text + ' ' + nhom(w)).join(', '));
})().catch(e => { console.error('LOI: ' + (e.message || e)); process.exit(1) });
