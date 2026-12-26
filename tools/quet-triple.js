#!/usr/bin/env node
/* Quet gia goi Triple (Internet + FPT Play + Camera tang) theo gia link AM, chay tren Mac (Node 18+).
   Tu lay ma bao mat (CSRF + cookie) tu trang fpt.vn/shop, khong can trinh duyet.
   node quet-triple.js "Quảng Ninh"     1 tinh (nhieu tinh: them ten)
   node quet-triple.js --tat-ca         ca 34 tinh
   node quet-triple.js --bao-cao        chi lam lai bao cao
   them: --lai (quet lai tu dau)  --nguon bgf.html  --cham 300 (ms)  --song 2 (1-4)
   Ket qua: ./ket-qua-gia/<tinh>.triple.json, bao cao ./ket-qua-gia/BAO-CAO-TRIPLE.txt */
const fs = require('fs'), path = require('path');
const SHOP = 'https://fpt.vn/shop', BGF = 'https://fptwifishop.vn/bang-gia-fpt', TEAM = 31;
const GOI = [
  ['triple-giga-an-tam-play4-vvip-lite', 'TRIPLE GIGA AN TAM 7'],
  ['triple-sky-an-tam-play4-vvip-lite', 'TRIPLE SKY AN TAM 7'],
  ['triple-giga-f1-at7-play4-vvip-lite', 'TRIPLE GIGA F1 AN TAM 7'],
  ['triple-meta-at7-iq4s-vvip-lite', 'TRIPLE META AN TAM 7']
];
const SLUG_BGF = { hue: 'thua-thien-hue' };
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36';
const argv = process.argv.slice(2);
const opt = k => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null };
const CHAM = +(opt('--cham') || 300), SONG = Math.max(1, Math.min(4, +(opt('--song') || 2)));
const OUT = path.resolve('ket-qua-gia');
if (require.main === module) fs.mkdirSync(OUT, { recursive: true });
const sl = ms => new Promise(r => setTimeout(r, ms));
const bo = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D');
const slug = s => bo(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const nw = s => bo(s).replace(/[’‘ʼ`´]/g, "'").toLowerCase().replace(/\s+/g, ' ').trim();
const nk = s => nw(s).replace(/^(phuong|xa|dac khu|thi tran) /, ''); // Phuong X = Xa X (bang /bang-gia-fpt doi khi khac tien to fpt.vn)
const k = v => v == null ? '-' : String(v / 1000);
const rd = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')) } catch (e) { return null } };
const wr = (f, o) => fs.writeFileSync(f, JSON.stringify(o));

let S = null, dangLay = null;
async function phien() {
  if (dangLay) return dangLay;
  dangLay = (async () => {
    const r = await fetch(SHOP + '/internet/register/' + GOI[1][0], { headers: { 'User-Agent': UA } });
    const h = await r.text(), m = h.match(/name="csrf-token" content="([^"]+)"/);
    if (!m) throw new Error('khong lay duoc ma bao mat (CSRF) tu fpt.vn/shop');
    const ck = (r.headers.getSetCookie ? r.headers.getSetCookie() : [r.headers.get('set-cookie') || '']).map(c => c.split(';')[0]).filter(Boolean).join('; ');
    S = { token: m[1], cookie: ck };
  })();
  try { await dangLay } finally { dangLay = null }
}
async function post(p, body) {
  for (let t = 0; t < 5; t++) {
    try {
      if (!S) await phien();
      const r = await fetch(SHOP + '/api/selfservice' + p, { method: 'POST', body: JSON.stringify(body), headers: { 'User-Agent': UA, 'Content-Type': 'application/json', 'X-Requested-With': 'XMLHttpRequest', 'X-CSRF-TOKEN': S.token, Cookie: S.cookie } });
      if (r.status === 419 || r.status === 401 || r.status === 403) { S = null; throw new Error('het han ma bao mat (' + r.status + ')') }
      if (r.status === 429 || r.status >= 500) throw new Error('http ' + r.status);
      return await r.json();
    } catch (e) { if (t === 4) throw e; await sl(2000 * 2 ** t) }
  }
}

async function quet(P, ten) {
  const p = P.find(x => x.text === ten) || P.find(x => nw(x.text) === nw(ten));
  if (!p) { console.log('Khong thay tinh "' + ten + '". Ten dung: ' + P.map(x => x.text).join(', ')); return null }
  const sg = slug(p.text), f = path.join(OUT, sg + '.triple.json');
  let st = rd(f);
  if (st && st.xong && !argv.includes('--lai')) { fs.renameSync(f, path.join(OUT, sg + '.triple.truoc.json')); st = null }
  if (st && argv.includes('--lai')) st = null;
  if (!st) {
    const j = await post('/v2/location/get-district', { LocationId: p.id });
    st = { tinh: p.text, slug: sg, pid: p.id, goi: GOI.map(x => x[1]), xong: false, W: {} };
    (j.data || []).forEach(w => { st.W[w.text + '#' + w.location_id] = { d: w.id, l: w.location_id, w: w.ward_id } });
  }
  const ds = Object.keys(st.W), t0 = Date.now();
  let i = 0, lam = 0, xong = ds.filter(n => st.W[n].g && !st.W[n].err).length;
  const viec = async () => { while (i < ds.length) {
    const w = st.W[ds[i++]];
    if (w.g && !w.err) continue;
    try {
      const g = {};
      for (const [rt, ma] of GOI) {
        const j = await post('/package/get-by-route', { SaleTeamId: TEAM, LocationId: w.l, DistrictId: w.d, WardId: w.w, BuildingId: 0, RouteName: rt });
        const d = j && j.data;
        if (d && d.RealMonth) g[ma] = Math.round(d.RealMonth);
        if (d && d.ProgramName) w.ct = d.ProgramName;
        await sl(CHAM);
      }
      w.g = g; delete w.err;
    } catch (e) { w.err = String(e.message || e) }
    lam++; xong++;
    if (lam % 5 === 0) wr(f, st);
    process.stdout.write('\r' + p.text + ' (Triple): ' + xong + '/' + ds.length + '   ');
  } };
  await Promise.all(Array.from({ length: SONG }, viec));
  const loi = ds.filter(n => st.W[n].err);
  st.xong = !loi.length; st.ngay = new Date().toISOString().slice(0, 10);
  wr(f, st);
  console.log('\r' + p.text + ' (Triple): xong ' + (ds.length - loi.length) + '/' + ds.length + (loi.length ? ' – LOI ' + loi.length + ' (chay lai lenh de quet tiep)' : '') + ' (' + Math.round((Date.now() - t0) / 1000) + 's)');
  return sg;
}

function dec(s) { return s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'") }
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
function bang(C, ma, g, mac) {
  const c = C[ma]; if (!c) return undefined;
  for (const x of [g, mac, 'all']) if (x && c[x] !== undefined) return c[x];
  return undefined;
}

const bqKhop = (x, sg, ma, vb, na, n, loai) => (x.loai || 'thuong') !== 'ca-hai' && (x.loai || 'thuong') !== loai ? false :
  (x.tinh === '*' || [].concat(x.tinh).includes(sg)) && (x.goi === '*' || [].concat(x.goi).includes(ma)) &&
  (!x.bang_trong || vb == null || vb === '-') &&
  (x.api == null || (typeof x.api === 'object' ? x.api[ma] == null || x.api[ma] === na : x.api === na)) &&
  (!x.phuong || x.phuong.map(nw).includes(nw(n)));
const bqTen = (x, i) => '#' + (i + 1) + ' ' + (x.ghi_chu || '').split(/[:(;]/)[0].trim().slice(0, 40);

function baoCao(dsSlug, B) {
  const BQ = rd(path.join(__dirname, 'quet-gia-bo-qua.json')) || [], BQT = {};
  const L = ['BAO CAO QUET GIA TRIPLE ' + new Date().toLocaleString('vi-VN'), 'Don vi: nghin dong. Dong lech: <nhom> [phuong/xa]: goi bang → api (bang = /bang-gia-fpt, api = fpt.vn gia link AM, - = khong ban/chua co gia). ⚠ = lech >= 20k hoac chi 1 phan nhom.', ''];
  let ok = 0;
  for (const sg of dsSlug) {
    const st = rd(path.join(OUT, sg + '.triple.json')); if (!st) continue;
    const tr = rd(path.join(OUT, sg + '.triple.truoc.json'));
    const sb = SLUG_BGF[sg] || sg, mac = B.prov[sb], ov = B.over[sb] || {};
    const ds = Object.keys(st.W).filter(n => st.W[n].g), loi = Object.keys(st.W).filter(n => !st.W[n].g);
    const ten = n => n.split('#')[0];
    const gom = {}, nhomG = {}; let bq = 0; const bqT = {};
    ds.forEach(n => { const g = (ov[nw(ten(n))] || ov['~' + nk(ten(n))] || mac); (nhomG[g] = nhomG[g] || []).push(n) });
    for (const n of ds) {
      const a = st.W[n].g, g = (ov[nw(ten(n))] || ov['~' + nk(ten(n))] || mac);
      for (const ma of st.goi) {
        const va = a[ma], vb = bang(B.C, ma, g, mac);
        if (va === vb || (va == null && (vb == null || vb === '-'))) continue;
        { const i = BQ.findIndex(x => bqKhop(x, sg, ma, vb, va, ten(n), 'triple')); if (i >= 0) { bq++; bqT[i] = (bqT[i] || 0) + 1; BQT[i] = (BQT[i] || 0) + 1; continue } }
        const key = g + '|' + ma + '|' + k(vb) + '|' + k(va);
        (gom[key] = gom[key] || []).push(n);
      }
    }
    const head = st.tinh + ' (' + sg + ', nhom ' + mac + ', ' + ds.length + '/' + Object.keys(st.W).length + ' phuong/xa, quet ' + st.ngay + ')';
    const ks = Object.keys(gom);
    if (!mac) L.push(st.tinh + ': KHONG THAY tinh tren /bang-gia-fpt (ma ' + sb + ')');
    if (!ks.length) { ok++; L.push(head + ': KHOP' + (bq ? ' (bo qua ' + bq + ' da biet)' : '') + (loi.length ? ' | chua quet duoc ' + loi.length : '')) }
    else {
      L.push(head + ': LECH' + (bq ? ' (bo qua ' + bq + ' da biet)' : ''));
      const cum = {};
      ks.forEach(key => { const [g, ma, vb, va] = key.split('|'), id = g + '|' + gom[key].map(ten).sort().join(';'); (cum[id] = cum[id] || []).push([ma, vb, va]) });
      const so = (a, b) => !isNaN(+a) && !isNaN(+b) && Math.abs(a - b) >= 20;
      Object.keys(cum).sort().forEach(id => {
        const [g, pj] = id.split('|'), ph = pj.split(';'), tong = (nhomG[g] || []).length, it = cum[id];
        const canh = ph.length < tong || it.some(x => so(x[1], x[2])) ? '⚠ ' : '  ';
        L.push(' ' + canh + g + ' [' + (ph.length === tong ? 'ca nhom ' + tong : ph.length + '/' + tong + ': ' + (ph.length <= 10 ? ph.join(', ') : ph.slice(0, 10).join(', ') + '…')) + ']: ' + it.map(x => x[0] + ' ' + x[1] + ' → ' + x[2]).join(', '));
      });
    }
    if (loi.length) L.push('   chua quet duoc: ' + loi.slice(0, 10).map(ten).join(', ') + (loi.length > 10 ? '…' : ''));
    const ct = [...new Set(ds.map(n => st.W[n].ct).filter(Boolean))];
    if (ct.length > 1) L.push('   (tham khao) nhieu chuong trinh: ' + ct.join(' | '));
    if (bq) L.push('   bo qua theo quy tac: ' + Object.keys(bqT).map(i => bqTen(BQ[i], +i) + ': ' + bqT[i]).join('; '));
    if (tr) {
      const doi = {};
      Object.keys(st.W).forEach(n => {
        const a = (st.W[n] || {}).g, b = (tr.W[n] || {}).g; if (!a || !b) return;
        new Set(Object.keys(a).concat(Object.keys(b))).forEach(ma => { if (a[ma] !== b[ma]) { const x = ma + ' ' + k(b[ma]) + '->' + k(a[ma]); doi[x] = (doi[x] || 0) + 1 } });
      });
      const dk = Object.keys(doi);
      if (dk.length) L.push('   so voi lan quet ' + (tr.ngay || '?') + ': ' + dk.map(x => x + ' (' + doi[x] + ')').join('; '));
    }
  }
  const khongTrung = BQ.map((x, i) => [x, i]).filter(([x, i]) => !BQT[i] && ((x.loai || 'thuong') === 'triple' || x.loai === 'ca-hai') && (x.tinh === '*' || [].concat(x.tinh).some(t => dsSlug.includes(t))));
  if (khongTrung.length) L.push('', 'Quy tac bo qua KHONG trung dong nao (co the fpt.vn da sua gia hoac gia API da doi khac gia ghim -> xem lai, xoa quy tac neu het can): ' + khongTrung.map(([x, i]) => bqTen(x, i)).join('; '));
  L.push('', 'Tong: ' + dsSlug.length + ' tinh, khop ' + ok + ', lech ' + (dsSlug.length - ok) + '.');
  const txt = L.join('\n') + '\n';
  fs.writeFileSync(path.join(OUT, 'BAO-CAO-TRIPLE.txt'), txt);
  return txt;
}

if (require.main === module) (async () => {
  const P = (await post('/v2/location/get-location', {})).data;
  const ten = argv.filter((a, i) => a[0] !== '-' && !['--nguon', '--cham', '--song'].includes(argv[i - 1]));
  let ds = [];
  if (argv.includes('--bao-cao')) ds = fs.readdirSync(OUT).filter(f => /^[a-z-]+\.triple\.json$/.test(f)).map(f => f.replace('.triple.json', ''));
  else {
    const list = argv.includes('--tat-ca') ? P.map(x => x.text) : ten;
    if (!list.length) { console.log('Cach dung: node quet-triple.js "Quảng Ninh"  |  node quet-triple.js --tat-ca  |  node quet-triple.js --bao-cao'); return }
    for (const t of list) { const s = await quet(P, t); if (s) ds.push(s) }
  }
  const nguon = opt('--nguon');
  const B = docBgf(nguon ? fs.readFileSync(nguon, 'utf8') : await (await fetch(BGF + '?t=' + Date.now())).text());
  if (!Object.keys(B.C).length) { console.log('Khong doc duoc /bang-gia-fpt'); return }
  console.log('\n' + baoCao(ds, B));
  console.log('Da luu: ' + path.join(OUT, 'BAO-CAO-TRIPLE.txt'));
})().catch(e => { console.error('LOI: ' + (e.message || e)); process.exit(1) });
module.exports = { GOI, TEAM, post };
