#!/usr/bin/env node
/* Quet gia fpt.vn qua API, chay tren Mac (Node 18+), khong can trinh duyet.
   node quet-gia.js "Phú Thọ"            1 tinh (nhieu tinh: "Phú Thọ" "Huế")
   node quet-gia.js --tat-ca             ca 34 tinh (~1 gio)
   node quet-gia.js --bao-cao            chi lam lai bao cao tu ket qua da quet
   them: --lai (quet lai tu dau)  --nguon bgf.html (doc /bang-gia-fpt tu file)  --cham 1000 (ms nghi giua 2 lan goi)  --song 2 (so luong goi cung luc, 1-4)
   Ket qua: ./ket-qua-gia/<tinh>.json, bao cao ngan ./ket-qua-gia/BAO-CAO.txt
   Bo qua lech da biet: quet-gia-bo-qua.json (dat canh file nay) */
const fs = require('fs'), path = require('path');
const API = 'https://apis.fpt.vn/ecp/public', BGF = 'https://fptwifishop.vn/bang-gia-fpt';
const H = { 'client-id': 'fptvn', 'Content-Type': 'application/json', Accept: 'application/json' };
const MAP = {
  42: 'GIGA', 5: 'GIGA F1', 1: 'SKY', 16: 'SKY F1', 17: 'SKY F2', 8: 'FGAME', 4: 'META', 18: 'META F1',
  28: 'COMBO GIGA V.VIP', 34: 'COMBO SKY V.VIP', 7: 'COMBO SKY F1 V.VIP', 6: 'COMBO META V.VIP', 77: 'COMBO META F1 V.VIP',
  89: 'COMBO SPEEDX1 V.VIP', 90: 'COMBO SPEEDX1 F1 V.VIP', 87: 'SpeedX1', 88: 'SpeedX1 F1', 91: 'SpeedX2', 93: 'SpeedX2 PRO',
  94: 'SpeedX10', 95: 'SpeedX10 PRO', 109: 'Super 300 BIZ', 108: 'Super 300 BIZ Plus', 22: 'LUX 500',
  110: 'Super 500 BIZ', 111: 'Super 500 BIZ Plus', 112: 'Super 600 BIZ', 113: 'Super 600 BIZ Plus', 114: 'Super 800 BIZ', 115: 'Super 800 BIZ Plus',
  105: 'SKY AN TAM 7', 83: 'SKY AN TAM 7 2CAM', 107: 'SKY F1 AN TAM 7', 117: 'SKY F2 AN TAM 7', 119: 'SKY F3 AN TAM 7',
  15: '+META F2', 79: '+COMBO SPEEDX2 V.VIP', 80: '+COMBO SPEEDX10 V.VIP', 82: '+COMBO LUX 800 V.VIP', 84: '+GIGA AN TAM 7 2CAM'
};
const SLUG_BGF = { hue: 'thua-thien-hue' };
const argv = process.argv.slice(2);
const opt = k => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null };
const CHAM = +(opt('--cham') || 1000);
const OUT = path.resolve('ket-qua-gia');
if (require.main === module) fs.mkdirSync(OUT, { recursive: true });
const sl = ms => new Promise(r => setTimeout(r, ms));
const bo = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D');
const slug = s => bo(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const nw = s => bo(s).replace(/[’‘ʼ`´]/g, "'").toLowerCase().replace(/\s+/g, ' ').trim();
const nk = s => nw(s).replace(/^(phuong|xa|dac khu|thi tran) /, ''); // Phuong X = Xa X (bang /bang-gia-fpt doi khi khac tien to fpt.vn)
const k = v => v == null ? '-' : (typeof v === 'string' ? (v[0] === '~' ? '~' + (+v.slice(1) / 1000) : v) : String(v / 1000));
const rd = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')) } catch (e) { return null } };
const wr = (f, o) => fs.writeFileSync(f, JSON.stringify(o));

async function post(p, body) {
  for (let t = 0; t < 5; t++) {
    try {
      const r = await fetch(API + p, { method: 'POST', headers: H, body: JSON.stringify(body) });
      if (r.status === 429 || r.status >= 500) throw new Error('http ' + r.status);
      const j = await r.json();
      if (!j.success) throw new Error((j.error && j.error.code) || 'fail');
      return j;
    } catch (e) { if (t === 4) throw e; await sl(2000 * 2 ** t) }
  }
}

function gia(list) {
  const o = {}, by = {};
  list.forEach(p => { if (p.price && p.price.price != null) by[p.id] = Math.round(p.price.price) });
  Object.keys(MAP).forEach(id => { if (by[id] != null) o[MAP[id]] = by[id] });
  if (by[119] != null && by[117] != null && by[17] != null) o['SKY F3'] = '~' + (by[119] - (by[117] - by[17]));
  return o;
}

async function quet(P, ten) {
  const p = P.find(x => x.text === ten) || P.find(x => nw(x.text) === nw(ten));
  if (!p) { console.log('Khong thay tinh "' + ten + '". Ten dung: ' + P.map(x => x.text).join(', ')); return null }
  const sg = slug(p.text), f = path.join(OUT, sg + '.json');
  let st = rd(f);
  if (st && st.xong && !argv.includes('--lai')) { fs.renameSync(f, path.join(OUT, sg + '.truoc.json')); st = null }
  if (st && argv.includes('--lai')) st = null;
  if (!st) {
    const w = (await post('/v1/locations/wards/list', { location_id: p.id, page_size: 1000 })).data;
    st = { tinh: p.text, slug: sg, pid: p.id, bat_dau: new Date().toISOString(), xong: false, W: {} };
    w.forEach(x => { st.W[x.text] = { id: x.id } });
  }
  const ds = Object.keys(st.W), t0 = Date.now(), SONG = Math.max(1, Math.min(4, +(opt('--song') || 2)));
  let lam = 0, xong = ds.filter(n => st.W[n].g && !st.W[n].err).length, i = 0;
  const viec = async () => { while (i < ds.length) {
    const w = st.W[ds[i++]];
    if (w.g && !w.err) continue;
    try {
      let all = [], pg = 1, j;
      do { j = await post('/v1.1/packages/list', { location: { province_id: p.id, ward_id: w.id }, page_size: 100, page: pg }); all = all.concat(j.data || []); pg++ } while (j.meta && j.meta.pagination && j.meta.pagination.has_next && pg < 5);
      w.g = gia(all); delete w.err;
    } catch (e) { w.err = String(e.message || e) }
    lam++; xong++;
    if (lam % 5 === 0) wr(f, st);
    process.stdout.write('\r' + p.text + ': ' + xong + '/' + ds.length + '   ');
    await sl(CHAM);
  } };
  await Promise.all(Array.from({ length: SONG }, viec));
  const loi = ds.filter(n => st.W[n].err);
  st.xong = !loi.length; st.ngay = new Date().toISOString().slice(0, 10);
  wr(f, st);
  console.log('\r' + p.text + ': xong ' + (ds.length - loi.length) + '/' + ds.length + (loi.length ? ' – LOI ' + loi.length + ' (chay lai lenh de quet tiep)' : '') + ' (' + Math.round((Date.now() - t0) / 1000) + 's)');
  return sg;
}

function docBgf(t) {
  const C = {}, prov = {}, over = {};
  const re = /<li class="bgf__card[^"]*" data-code="([^"]+)"/g;
  let m;
  while ((m = re.exec(t))) {
    const j = t.indexOf('<ul class="bgf__prices">', m.index), e = t.indexOf('</ul>', j), o = {};
    t.slice(j, e).replace(/data-code="([^"]+)"[^>]*>([^<]*)</g, (_, c, v) => { v = v.trim(); o[c] = /^\d+$/.test(v) ? +v : (v === '' ? undefined : '-') });
    C[dec(m[1])] = o;
  }
  t.replace(/class="bgf__prov[^"]*" data-code="([^"]+)" data-value="([^"]*)"/g, (_, s, g) => { prov[s] = g });
  t.replace(/class="bgf__over[^"]*" data-code="([^"]+)" data-value="([^"]+)">([^<]*)</g, (_, s, g, txt) => {
    dec(txt).split(';').forEach(w => { if (w.trim()) { (over[s] = over[s] || {})[nw(w)] = g; (over[s]['~' + nk(w)] = over[s]['~' + nk(w)] || g) } });
  });
  return { C, prov, over };
}
function dec(s) { return s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>') }

function bang(C, ma, g, mac) {
  const c = C[ma]; if (!c) return null;
  for (const x of [g, mac, 'all']) if (x && c[x] !== undefined) return [c[x], x];
  return [undefined];
}

const bqKhop = (x, sg, ma, vb, na, n, loai) => (x.loai || 'thuong') !== 'ca-hai' && (x.loai || 'thuong') !== loai ? false :
  (x.tinh === '*' || [].concat(x.tinh).includes(sg)) && (x.goi === '*' || [].concat(x.goi).includes(ma)) &&
  (!x.bang_trong || vb == null || vb === '-') &&
  (x.api == null || (typeof x.api === 'object' ? x.api[ma] == null || x.api[ma] === na : x.api === na)) &&
  (!x.phuong || x.phuong.map(nw).includes(nw(n)));
const bqTen = (x, i) => '#' + (i + 1) + ' ' + (x.ghi_chu || '').split(/[:(;]/)[0].trim().slice(0, 40);

function baoCao(dsSlug, B) {
  const BQ = rd(path.join(__dirname, 'quet-gia-bo-qua.json')) || [], BQT = {};
  const L = ['BAO CAO QUET GIA ' + new Date().toLocaleString('vi-VN'), 'Don vi: nghin dong. Dong lech: <nhom> [phuong/xa]: goi bang → api (bang = /bang-gia-fpt, api = fpt.vn, - = khong ban/chua co gia, ~ = suy tu An Tam 7). ⚠ = lech >= 20k hoac chi 1 phan nhom -> kiem tren trang fpt.vn truoc khi sua.', ''];
  let tongOk = 0;
  for (const sg of dsSlug) {
    const st = rd(path.join(OUT, sg + '.json')); if (!st) continue;
    const tr = rd(path.join(OUT, sg + '.truoc.json'));
    const sb = SLUG_BGF[sg] || sg, mac = B.prov[sb], ov = B.over[sb] || {};
    const ds = Object.keys(st.W).filter(n => st.W[n].g);
    const loi = Object.keys(st.W).filter(n => !st.W[n].g);
    const gom = {}, tq = {}; let bq = 0; const bqT = {};
    if (!mac) L.push(st.tinh + ': KHONG THAY tinh tren /bang-gia-fpt (ma ' + sb + ')');
    for (const n of ds) {
      const a = st.W[n].g, g = (ov[nw(n)] || ov['~' + nk(n)] || mac);
      for (const ma of new Set(Object.keys(a).concat(Object.keys(B.C)))) {
        if (ma[0] === '+' || !B.C[ma] || !Object.values(MAP).concat('SKY F3').includes(ma)) continue;
        const va = a[ma], [vb, src] = bang(B.C, ma, g, mac);
        const na = typeof va === 'string' ? +va.slice(1) : va;
        if (na === vb || (va == null && (vb == null || vb === '-'))) continue;
        if (va == null && ma === 'SKY F3') continue;
        if (va == null && src === 'all') { (tq[ma] = tq[ma] || new Set()).add(n); continue }
        { const i = BQ.findIndex(x => bqKhop(x, sg, ma, vb, na, n, 'thuong')); if (i >= 0) { bq++; bqT[i] = (bqT[i] || 0) + 1; BQT[i] = (BQT[i] || 0) + 1; continue } }
        const key = [g, ma, k(vb), k(va)].join('|');
        (gom[key] = gom[key] || []).push(n);
      }
    }
    const nhomG = {};
    ds.forEach(n => { const g = (ov[nw(n)] || ov['~' + nk(n)] || mac); (nhomG[g] = nhomG[g] || []).push(n) });
    const ks = Object.keys(gom);
    const head = st.tinh + ' (' + sg + ', nhom ' + mac + ', ' + ds.length + '/' + Object.keys(st.W).length + ' phuong/xa, quet ' + st.ngay + ')';
    if (!ks.length) { tongOk++; L.push(head + ': KHOP' + (bq ? ' (bo qua ' + bq + ' lech da biet)' : '') + (loi.length ? ' | chua quet duoc ' + loi.length : '')) }
    else {
      L.push(head + ': LECH ' + ks.length + ' muc' + (bq ? ' (bo qua ' + bq + ' da biet)' : ''));
      const cum = {};
      ks.forEach(key => { const [g, ma, vb, va] = key.split('|'), id = g + '|' + gom[key].slice().sort().join(';'); (cum[id] = cum[id] || []).push([ma, vb, va]) });
      const so = (a, b) => { const x = parseFloat(a.replace('~', '')), y = parseFloat(b.replace('~', '')); return !isNaN(x) && !isNaN(y) && Math.abs(x - y) >= 20 };
      Object.keys(cum).sort().forEach(id => {
        const [g, pj] = id.split('|'), ph = pj.split(';'), tong = (nhomG[g] || []).length, it = cum[id];
        const canh = ph.length < tong || it.some(x => so(x[1], x[2])) ? '⚠ ' : '  ';
        L.push(' ' + canh + g + ' [' + (ph.length === tong ? 'ca nhom ' + tong : ph.length + '/' + tong + ': ' + (ph.length <= 10 ? ph.join(', ') : ph.slice(0, 10).join(', ') + '…')) + ']: ' + it.map(x => x[0] + ' ' + x[1] + ' → ' + x[2]).join(', '));
      });
    }
    const tk = Object.keys(tq);
    if (tk.length) L.push('   (tham khao) goi gia toan quoc ma API khong co o tinh nay: ' + tk.map(m => m + (tq[m].size < ds.length ? ' ' + tq[m].size + '/' + ds.length : '')).join(', '));
    if (loi.length) L.push('   chua quet duoc: ' + loi.slice(0, 10).join(', ') + (loi.length > 10 ? '…' : ''));
    if (bq) L.push('   bo qua theo quy tac: ' + Object.keys(bqT).map(i => bqTen(BQ[i], +i) + ': ' + bqT[i]).join('; '));
    if (tr) {
      const doi = {};
      Object.keys(st.W).forEach(n => {
        const a = (st.W[n] || {}).g, b = (tr.W[n] || {}).g; if (!a || !b) return;
        new Set(Object.keys(a).concat(Object.keys(b))).forEach(ma => { if (String(a[ma]) !== String(b[ma])) { const x = ma + ' ' + k(b[ma]) + '->' + k(a[ma]); doi[x] = (doi[x] || 0) + 1 } });
      });
      const them = Object.keys(st.W).filter(n => !tr.W[n]), mat = Object.keys(tr.W).filter(n => !st.W[n]);
      const dk = Object.keys(doi);
      if (dk.length || them.length || mat.length) L.push('   so voi lan quet ' + (tr.ngay || '?') + ': ' + dk.map(x => x + ' (' + doi[x] + ')').join('; ') + (them.length ? ' | phuong moi: ' + them.join(', ') : '') + (mat.length ? ' | mat phuong: ' + mat.join(', ') : ''));
    }
  }
  const khongTrung = BQ.map((x, i) => [x, i]).filter(([x, i]) => !BQT[i] && ((x.loai || 'thuong') === 'thuong' || x.loai === 'ca-hai') && (x.tinh === '*' || [].concat(x.tinh).some(t => dsSlug.includes(t))));
  if (khongTrung.length) L.push('', 'Quy tac bo qua KHONG trung dong nao (co the fpt.vn da sua gia hoac gia API da doi khac gia ghim -> xem lai, xoa quy tac neu het can): ' + khongTrung.map(([x, i]) => bqTen(x, i)).join('; '));
  L.push('', 'Tong: ' + dsSlug.length + ' tinh, khop ' + tongOk + ', lech ' + (dsSlug.length - tongOk) + '.');
  const txt = L.join('\n') + '\n';
  fs.writeFileSync(path.join(OUT, 'BAO-CAO.txt'), txt);
  return txt;
}

if (require.main === module) (async () => {
  const P = (await post('/v1/locations/provinces/list', { page_size: 100 })).data;
  const ten = argv.filter((a, i) => a[0] !== '-' && !['--nguon', '--cham', '--song'].includes(argv[i - 1]));
  let ds = [];
  if (argv.includes('--bao-cao')) ds = fs.readdirSync(OUT).filter(f => /^[a-z-]+\.json$/.test(f) && true).map(f => f.slice(0, -5));
  else {
    const list = argv.includes('--tat-ca') ? P.map(x => x.text) : ten;
    if (!list.length) { console.log('Cach dung: node quet-gia.js "Phú Thọ"  |  node quet-gia.js --tat-ca  |  node quet-gia.js --bao-cao'); return }
    for (const t of list) { const s = await quet(P, t); if (s) ds.push(s) }
  }
  const nguon = opt('--nguon');
  const html = nguon ? fs.readFileSync(nguon, 'utf8') : await (await fetch(BGF + '?t=' + Date.now())).text();
  const B = docBgf(html);
  if (!Object.keys(B.C).length) { console.log('Khong doc duoc /bang-gia-fpt'); return }
  console.log('\n' + baoCao(ds, B));
  console.log('Da luu: ' + path.join(OUT, 'BAO-CAO.txt'));
})().catch(e => { console.error('LOI: ' + (e.message || e)); process.exit(1) });
module.exports = { MAP, SLUG_BGF, BGF, post, gia, docBgf, bang, bqKhop, slug, nw, nk, k, sl };
