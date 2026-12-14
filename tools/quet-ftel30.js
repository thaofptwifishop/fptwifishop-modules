#!/usr/bin/env node
/* Quet gia goi khuyen mai FTEL30 (giam 30% cuoc 3 thang dau, link AM fpt.vn/sale/thaodd3-21 -> fpt.vn/ftel30), chay tren Mac (Node 18+).
   Danh sach goi tu doc tu trang fpt.vn/ftel30 (link co duoi -ftel30), khong can sua code khi FPT doi goi.
   node quet-ftel30.js "Đồng Nai"      1 tinh (nhieu tinh: them ten)
   node quet-ftel30.js --tat-ca        ca 34 tinh
   node quet-ftel30.js --bao-cao       chi lam lai bao cao
   them: --lai (quet lai tu dau)  --cham 300 (ms)  --song 2 (1-4)
   Ket qua: ./ket-qua-gia/<tinh>.ftel30.json, bao cao ./ket-qua-gia/BAO-CAO-FTEL30.txt
   Moi goi/phuong: [gia goc, gia 3 thang dau (null = API khong ap giam), phi thiet bi] */
const fs = require('fs'), path = require('path');
const SHOP = 'https://fpt.vn/shop', LDP = 'https://fpt.vn/ftel30', TEAM = 31;
const GOI_DU_PHONG = [
  'combo-internet-giga-vvip-lite-ftel30', 'combo-internet-sky-vvip-lite-ftel30', 'combo-internet-meta-vvip-lite-ftel30',
  'goi-sky-an-tam-7-play4-ftel30', 'goi-sky-an-tam-7-iq4s-ftel30', 'goi-giga-an-tam-7-play4-ftel30',
  'triple-sky-an-tam-play4-vvip-lite-ftel30', 'triple-sky-an-tam-iq4s-vvip-lite-ftel30', 'triple-giga-an-tam-play4-vvip-lite-ftel30'
];
const UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36';
const argv = process.argv.slice(2);
const opt = k => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null };
const CHAM = +(opt('--cham') || 300), SONG = Math.max(1, Math.min(4, +(opt('--song') || 2)));
const OUT = path.resolve('ket-qua-gia');
fs.mkdirSync(OUT, { recursive: true });
const sl = ms => new Promise(r => setTimeout(r, ms));
const bo = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D');
const slug = s => bo(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const nw = s => bo(s).replace(/[’‘ʼ`´]/g, "'").toLowerCase().replace(/\s+/g, ' ').trim();
const k = v => v == null ? '-' : String(v / 1000);
const rd = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')) } catch (e) { return null } };
const wr = (f, o) => fs.writeFileSync(f, JSON.stringify(o));

let S = null, dangLay = null;
async function phien() {
  if (dangLay) return dangLay;
  dangLay = (async () => {
    const r = await fetch(SHOP + '/internet/register/triple-sky-an-tam-play4-vvip-lite', { headers: { 'User-Agent': UA } });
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

async function layGoi() {
  try {
    const h = await (await fetch(LDP, { headers: { 'User-Agent': UA } })).text();
    const ds = [...new Set([...h.matchAll(/\/internet\/([a-z0-9-]+-ftel30)\b/g)].map(m => m[1]))];
    if (ds.length) return ds;
  } catch (e) {}
  console.log('Khong doc duoc danh sach goi tu ' + LDP + ' -> dung danh sach co san');
  return GOI_DU_PHONG;
}

async function quet(P, ten, GOI) {
  const p = P.find(x => x.text === ten) || P.find(x => nw(x.text) === nw(ten));
  if (!p) { console.log('Khong thay tinh "' + ten + '". Ten dung: ' + P.map(x => x.text).join(', ')); return null }
  const sg = slug(p.text), f = path.join(OUT, sg + '.ftel30.json');
  let st = rd(f);
  if (st && st.xong && !argv.includes('--lai')) { fs.renameSync(f, path.join(OUT, sg + '.ftel30.truoc.json')); st = null }
  if (st && argv.includes('--lai')) st = null;
  if (!st) {
    const j = await post('/v2/location/get-district', { LocationId: p.id });
    st = { tinh: p.text, slug: sg, pid: p.id, goi: GOI, ten: {}, xong: false, W: {} };
    (j.data || []).forEach(w => { st.W[w.text + '#' + w.location_id] = { d: w.id, l: w.location_id, w: w.ward_id } });
  }
  st.ten = st.ten || {};
  const ds = Object.keys(st.W), t0 = Date.now();
  let i = 0, lam = 0, xong = ds.filter(n => st.W[n].g && !st.W[n].err).length;
  const viec = async () => { while (i < ds.length) {
    const w = st.W[ds[i++]];
    if (w.g && !w.err) continue;
    try {
      const g = {};
      for (const rt of st.goi) {
        const j = await post('/package/get-by-route', { SaleTeamId: TEAM, LocationId: w.l, DistrictId: w.d, WardId: w.w, BuildingId: 0, RouteName: rt });
        const d = j && j.data;
        if (d && d.PackageName) st.ten[rt] = d.PackageName;
        const goc = d && d.DataCms && d.DataCms.price ? Math.round(d.DataCms.price) : null;
        if (d && d.RealMonth) g[rt] = d.HasPolicy ? [goc, Math.round(d.RealMonth), Math.round(d.ProductPrice || 0)] : [goc || Math.round(d.RealMonth), null, null];
        await sl(CHAM);
      }
      w.g = g; delete w.err;
    } catch (e) { w.err = String(e.message || e) }
    lam++; xong++;
    if (lam % 5 === 0) wr(f, st);
    process.stdout.write('\r' + p.text + ' (FTEL30): ' + xong + '/' + ds.length + '   ');
  } };
  await Promise.all(Array.from({ length: SONG }, viec));
  const loi = ds.filter(n => st.W[n].err);
  st.xong = !loi.length; st.ngay = new Date().toISOString().slice(0, 10);
  wr(f, st);
  console.log('\r' + p.text + ' (FTEL30): xong ' + (ds.length - loi.length) + '/' + ds.length + (loi.length ? ' – LOI ' + loi.length + ' (chay lai lenh de quet tiep)' : '') + ' (' + Math.round((Date.now() - t0) / 1000) + 's)');
  return sg;
}

const oGia = v => !v ? '-' : v[1] == null ? k(v[0]) + ' (khong giam)' : k(v[0]) + '→' + k(v[1]) + (v[2] ? ' +TB ' + k(v[2]) : '');

function baoCao(dsSlug) {
  const L = ['BAO CAO QUET GIA FTEL30 ' + new Date().toLocaleString('vi-VN'),
    'Don vi: nghin dong. goc→3 thang dau (+TB = phi thiet bi/camera tra 1 lan). "khong giam" = API chua ap FTEL30 o phuong do. ⚠ = gia giam khac goc x 70%.', ''];
  const tenGoi = {}, tong = {};
  for (const sg of dsSlug) {
    const st = rd(path.join(OUT, sg + '.ftel30.json')); if (!st) continue;
    Object.assign(tenGoi, st.ten || {});
    const tr = rd(path.join(OUT, sg + '.ftel30.truoc.json'));
    const ds = Object.keys(st.W).filter(n => st.W[n].g), loi = Object.keys(st.W).filter(n => !st.W[n].g);
    const ten = n => n.split('#')[0];
    L.push(st.tinh + ' (' + ds.length + '/' + Object.keys(st.W).length + ' phuong/xa, quet ' + st.ngay + ')');
    for (const rt of st.goi) {
      const dem = {};
      ds.forEach(n => { const x = oGia(st.W[n].g[rt]); (dem[x] = dem[x] || []).push(ten(n)) });
      const ks = Object.keys(dem).sort((a, b) => dem[b].length - dem[a].length);
      const lech = ds.some(n => { const v = st.W[n].g[rt]; return v && v[1] != null && Math.abs(v[1] - Math.round(v[0] * 0.7)) > 1000 });
      L.push(' ' + (lech ? '⚠' : ' ') + ' ' + (st.ten[rt] || rt) + ': ' + ks.map((x, i) => x + (ks.length > 1 ? ' [' + (i === 0 ? dem[x].length : dem[x].length + ': ' + dem[x].slice(0, 6).join(', ') + (dem[x].length > 6 ? '…' : '')) + ']' : '')).join(' | '));
      (tong[rt] = tong[rt] || {});
      ks.forEach(x => { tong[rt][x] = (tong[rt][x] || 0) + dem[x].length });
    }
    if (loi.length) L.push('   chua quet duoc ' + loi.length + ': ' + loi.slice(0, 10).map(ten).join(', ') + (loi.length > 10 ? '…' : ''));
    if (tr) {
      const doi = {};
      Object.keys(st.W).forEach(n => {
        const a = (st.W[n] || {}).g, b = (tr.W[n] || {}).g; if (!a || !b) return;
        new Set(Object.keys(a).concat(Object.keys(b))).forEach(rt => { const x = oGia(b[rt]), y = oGia(a[rt]); if (x !== y) { const s = (st.ten[rt] || rt) + ' ' + x + ' -> ' + y; doi[s] = (doi[s] || 0) + 1 } });
      });
      const dk = Object.keys(doi);
      L.push('   so voi lan quet ' + (tr.ngay || '?') + ': ' + (dk.length ? dk.map(x => x + ' (' + doi[x] + ')').join('; ') : 'khong doi'));
    }
    L.push('');
  }
  L.push('TONG HOP ' + dsSlug.length + ' tinh (so phuong/xa theo tung muc gia):');
  Object.keys(tong).forEach(rt => L.push('  ' + (tenGoi[rt] || rt) + ': ' + Object.keys(tong[rt]).sort((a, b) => tong[rt][b] - tong[rt][a]).map(x => x + ' (' + tong[rt][x] + ')').join(' | ')));
  const txt = L.join('\n') + '\n';
  fs.writeFileSync(path.join(OUT, 'BAO-CAO-FTEL30.txt'), txt);
  return txt;
}

(async () => {
  const ten = argv.filter((a, i) => a[0] !== '-' && !['--cham', '--song'].includes(argv[i - 1]));
  let ds = [];
  if (argv.includes('--bao-cao')) ds = fs.readdirSync(OUT).filter(f => /^[a-z0-9-]+\.ftel30\.json$/.test(f)).map(f => f.replace('.ftel30.json', ''));
  else {
    const P = (await post('/v2/location/get-location', {})).data;
    const list = argv.includes('--tat-ca') ? P.map(x => x.text) : ten;
    if (!list.length) { console.log('Cach dung: node quet-ftel30.js "Đồng Nai"  |  node quet-ftel30.js --tat-ca  |  node quet-ftel30.js --bao-cao'); return }
    const GOI = await layGoi();
    console.log('Goi FTEL30 (' + GOI.length + '): ' + GOI.join(', '));
    for (const t of list) { const s = await quet(P, t, GOI); if (s) ds.push(s) }
  }
  console.log('\n' + baoCao(ds));
  console.log('Da luu: ' + path.join(OUT, 'BAO-CAO-FTEL30.txt'));
})().catch(e => { console.error('LOI: ' + (e.message || e)); process.exit(1) });
