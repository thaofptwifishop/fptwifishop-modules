#!/usr/bin/env node
/* Quet gia khuyen mai theo khai bao trong data/chung.json (dot_khuyen_mai[].bang_gia), chay tren Mac (Node 18+).
   node quet-km.js FTEL30 "Đồng Nai"     1 tinh (nhieu tinh: them ten)
   node quet-km.js FTEL30 --tat-ca       ca 34 tinh
   node quet-km.js FTEL30 --bao-cao      chi lam lai bao cao + file nhom (dung ca file <tinh>.ftel30.json cua quet-ftel30.js)
   them: --lai  --cham 300  --song 2  --nguon bgf.html  --chung duong/chung.json
   Ket qua: ./ket-qua-gia/<tinh>.<ma>.json, ./ket-qua-gia/km-<ma>.json (nhom gia nao duoc giam), BAO-CAO-KM-<MA>.txt */
const fs = require('fs'), path = require('path');
const SHOP = 'https://fpt.vn/shop', BGF = 'https://fptwifishop.vn/bang-gia-fpt', TEAM = 31;
const CHUNG_URL = 'https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/main/data/chung.json';
const SLUG_BGF = { hue: 'thua-thien-hue' };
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
const nk = s => nw(s).replace(/^(phuong|xa|dac khu|thi tran) /, '');
const k = v => v == null ? '-' : String(v / 1000);
const rd = f => { try { return JSON.parse(fs.readFileSync(f, 'utf8')) } catch (e) { return null } };
const wr = (f, o) => fs.writeFileSync(f, JSON.stringify(o));

async function docChung() {
  const f = opt('--chung') || [path.join(__dirname, '..', 'data', 'chung.json'), path.join(__dirname, 'chung.json')].find(x => fs.existsSync(x));
  if (f) return rd(f);
  return await (await fetch(CHUNG_URL + '?t=' + Date.now())).json();
}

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

async function quet(P, ten, KM) {
  const p = P.find(x => x.text === ten) || P.find(x => nw(x.text) === nw(ten));
  if (!p) { console.log('Khong thay tinh "' + ten + '". Ten dung: ' + P.map(x => x.text).join(', ')); return null }
  const GOI = Object.values(KM.bang_gia.goi);
  const sg = slug(p.text), duoi = '.' + KM.ma.toLowerCase(), f = path.join(OUT, sg + duoi + '.json');
  let st = rd(f);
  if (st && st.xong && !argv.includes('--lai')) { fs.renameSync(f, path.join(OUT, sg + duoi + '.truoc.json')); st = null }
  if (st && argv.includes('--lai')) st = null;
  if (!st) {
    const j = await post('/v2/location/get-district', { LocationId: p.id });
    st = { tinh: p.text, slug: sg, pid: p.id, goi: GOI, ten: {}, xong: false, W: {} };
    (j.data || []).forEach(w => { st.W[w.text + '#' + w.location_id] = { d: w.id, l: w.location_id, w: w.ward_id } });
  }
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
    process.stdout.write('\r' + p.text + ' (' + KM.ma + '): ' + xong + '/' + ds.length + '   ');
  } };
  await Promise.all(Array.from({ length: SONG }, viec));
  const loi = ds.filter(n => st.W[n].err);
  st.xong = !loi.length; st.ngay = new Date().toISOString().slice(0, 10);
  wr(f, st);
  console.log('\r' + p.text + ' (' + KM.ma + '): xong ' + (ds.length - loi.length) + '/' + ds.length + (loi.length ? ' – LOI ' + loi.length + ' (chay lai lenh de quet tiep)' : '') + ' (' + Math.round((Date.now() - t0) / 1000) + 's)');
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

function baoCao(dsSlug, B, KM) {
  const BG = KM.bang_gia, pt = BG.phan_tram / 100, duoi = '.' + KM.ma.toLowerCase();
  const L = ['BAO CAO KHUYEN MAI ' + KM.ma + ' ' + new Date().toLocaleString('vi-VN'),
    'Don vi: nghin dong. Moi nhom gia (/bang-gia-fpt) x goi: GIAM = moi phuong duoc giam dung ' + BG.phan_tram + '% gia bang; KHONG = khong phuong nao giam; ⚠ = mot phan hoac gia giam khac gia bang x ' + (100 - BG.phan_tram) + '% (mac dinh KHONG hien, Thao quyet).', ''];
  const NH = {}, nhomTinh = {};
  for (const sg of dsSlug) {
    const st = rd(path.join(OUT, sg + duoi + '.json')); if (!st) continue;
    const sb = SLUG_BGF[sg] || sg, mac = B.prov[sb], ov = B.over[sb] || {};
    const ten = n => n.split('#')[0];
    const ds = Object.keys(st.W).filter(n => st.W[n].g);
    for (const n of ds) {
      const g = ov[nw(ten(n))] || ov['~' + nk(ten(n))] || mac;
      if (!g) continue;
      (nhomTinh[g] = nhomTinh[g] || new Set()).add(st.tinh);
      for (const [ma, rt] of Object.entries(BG.goi)) {
        const v = st.W[n].g[rt], vb = bang(B.C, ma, g, mac);
        const o = ((NH[g] = NH[g] || {})[ma] = NH[g][ma] || { tong: 0, dung: 0, khong: 0, lech: {} });
        o.tong++;
        if (!v || v[1] == null) { o.khong++; continue }
        const can = typeof vb === 'number' ? Math.round(vb * (1 - pt)) : null;
        if (can != null && Math.abs(v[1] - can) <= 1000) o.dung++;
        else { const x = k(typeof vb === 'number' ? vb : null) + '→' + k(v[1]); o.lech[x] = (o.lech[x] || 0) + 1 }
      }
    }
    L.push(st.tinh + ': ' + ds.length + '/' + Object.keys(st.W).length + ' phuong/xa, quet ' + (st.ngay || '?'));
  }
  L.push('');
  const out = { ma: KM.ma, tu: KM.tu, den: KM.den, phan_tram: BG.phan_tram, so_thang: BG.so_thang, ngay_quet: new Date().toISOString().slice(0, 10), nhom: {} };
  Object.keys(NH).sort((a, b) => (+a.replace(/\D/g, '') - +b.replace(/\D/g, '')) || a.localeCompare(b)).forEach(g => {
    const it = [], cho = [];
    for (const ma of Object.keys(BG.goi)) {
      const o = NH[g][ma]; if (!o) continue;
      const lech = Object.keys(o.lech);
      if (o.dung === o.tong) { cho.push(ma); it.push(ma + ' GIAM') }
      else if (o.khong === o.tong) it.push(ma + ' KHONG')
      else it.push('⚠ ' + ma + ' giam dung ' + o.dung + '/' + o.tong + (o.khong ? ', khong giam ' + o.khong : '') + (lech.length ? ', lech ' + lech.map(x => x + ' (' + o.lech[x] + ')').join(' ') : ''));
    }
    if (cho.length) out.nhom[g] = cho;
    L.push(g + ' [' + [...(nhomTinh[g] || [])].join(', ') + ']: ' + it.join(' | '));
  });
  L.push('', 'Nhom duoc hien giam: ' + Object.keys(out.nhom).length + '/' + Object.keys(NH).length + '. File cho trang: ' + path.join(OUT, 'km-' + KM.ma.toLowerCase() + '.json') + ' (Claude chep vao repo data/).');
  fs.writeFileSync(path.join(OUT, 'km-' + KM.ma.toLowerCase() + '.json'), JSON.stringify(out, null, 1));
  const txt = L.join('\n') + '\n';
  fs.writeFileSync(path.join(OUT, 'BAO-CAO-KM-' + KM.ma + '.txt'), txt);
  return txt;
}

(async () => {
  const ma = (argv[0] || '').toUpperCase();
  const CH = await docChung();
  const KM = (CH.dot_khuyen_mai || []).find(x => x.ma === ma && x.bang_gia);
  if (!KM) { console.log('Cach dung: node quet-km.js <MA> "Tinh" | --tat-ca | --bao-cao. Ma co khai bao bang_gia: ' + (CH.dot_khuyen_mai || []).filter(x => x.bang_gia).map(x => x.ma).join(', ')); return }
  const duoi = '.' + KM.ma.toLowerCase() + '.json';
  const ten = argv.slice(1).filter((a, i, A) => a[0] !== '-' && !['--nguon', '--cham', '--song', '--chung'].includes(A[i - 1]));
  let ds = [];
  if (argv.includes('--bao-cao')) ds = fs.readdirSync(OUT).filter(f => f.endsWith(duoi) && !f.includes('.truoc.')).map(f => f.slice(0, -duoi.length));
  else {
    const P = (await post('/v2/location/get-location', {})).data;
    const list = argv.includes('--tat-ca') ? P.map(x => x.text) : ten;
    if (!list.length) { console.log('Chua chon tinh: node quet-km.js ' + KM.ma + ' "Đồng Nai" | --tat-ca'); return }
    for (const t of list) { const s = await quet(P, t, KM); if (s) ds.push(s) }
  }
  const nguon = opt('--nguon');
  const B = docBgf(nguon ? fs.readFileSync(nguon, 'utf8') : await (await fetch(BGF + '?t=' + Date.now())).text());
  if (!Object.keys(B.C).length) { console.log('Khong doc duoc /bang-gia-fpt'); return }
  console.log('\n' + baoCao(ds, B, KM));
  console.log('Da luu: ' + path.join(OUT, 'BAO-CAO-KM-' + KM.ma + '.txt'));
})().catch(e => { console.error('LOI: ' + (e.message || e)); process.exit(1) });
