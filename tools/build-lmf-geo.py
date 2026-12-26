#!/usr/bin/env python3
# Build the /lap-mang-fpt "price by location" module from repo data.
#   python3 tools/build-lmf-geo.py  -> modules/lap-mang-fpt/gia-theo-phuong_copN.html
# Reads: data/geo-phuong-hcm.json, data/tinh-*.json, data/lap-mang-fpt.json, data/trang.json
# Codes outside TP.HCM: page lazy-loads data/geo-vn.json (tools/build-geo-vn.py) at the commit written in data/geo-vn.sha
# ("<sha> <md5>", kept by tools/dong-bo-trang.py; never read from git log: Claude works in a shallow clone).
import glob
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import km

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIRST = ['ho-chi-minh', 'dong-nai']


def load(p):
    return json.load(open(os.path.join(R, p), encoding='utf-8'))


def norm(s):
    s = s.replace('–', '-').strip()
    s = re.sub(r'\s+', ' ', s)
    return re.sub(r'\s+-\s+V\.VIP$', ' V.VIP', s)


def data():
    cfg = load('data/lap-mang-fpt.json')
    hcm = load('data/tinh-%s.json' % cfg['tinh'])
    base = hcm['nhom'][cfg['nhom']]['gia']
    k = {norm(n): c for n, c in cfg['ten_goi'].items() if c in base}
    w7 = cfg.get('ma_wifi7', [])
    codes = sorted(set(k.values()) | set(w7))

    def pick(gia, d):
        return {c: gia[c] for c in codes if gia.get(c) and not (c in w7 and d.get('wifi7_bao_gia'))}

    g = {n: pick(v['gia'], hcm) for n, v in hcm['nhom'].items()}
    olds, oi = [], {}
    w = []
    for grp, v in hcm['nhom'].items():
        for name in v['phuong_xa']:
            ds = []
            for d in sorted((hcm.get('ten_cu') or {}).get(name, {})):
                if d not in oi:
                    oi[d] = len(olds)
                    olds.append(d)
                ds.append(oi[d])
            w.append([name, grp, ds])
    w.sort(key=lambda x: x[0])
    wi = {x[0]: i for i, x in enumerate(w)}
    m = {gid: wi[v[0]] for gid, v in load('data/geo-phuong-hcm.json')['ma'].items() if v[0] in wi}
    pages = {x['tinh'] for x in load('data/trang.json') if x.get('loai') == 'tinh'}
    p = []
    for f in sorted(glob.glob(os.path.join(R, 'data', 'tinh-*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        s = d['slug']
        if s == hcm['slug']:
            p.append([s, d['ten'], '', 0])
            continue
        md = d.get('mac_dinh')
        if not md or md not in d['nhom']:
            continue
        g[md] = pick(d['nhom'][md]['gia'], d)
        p.append([s, d['ten'], md, 1 if s in pages else 0])
    p.sort(key=lambda x: (FIRST.index(x[0]) if x[0] in FIRST else len(FIRST), x[1]))
    return {'k': k, 'g': g, 'w': w, 'o': olds, 'm': m, 'p': p}


HTML = '''<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">
<div class="lmfgeo">
<div class="lmfgeo__container ws1DefaultWidth">
<div class="lmfgeo__card">
<div class="lmfgeo__bar">
<span class="lmfgeo__ask"><i class="lmfgeo__pin fas fa-map-marker-alt"></i><span class="allowedit">Xem giá theo nơi bạn ở:</span></span>
<details class="lmfgeo__picker"><summary class="lmfgeo__head"><span class="lmfgeo__cur">Chọn tỉnh / thành</span><i class="lmfgeo__icon fas fa-chevron-down"></i></summary><div class="lmfgeo__box"><input type="text" class="lmfgeo__search" placeholder="Gõ tên tỉnh / thành..." autocomplete="off" aria-label="Tìm tỉnh / thành"><ul class="lmfgeo__list"></ul></div></details>
<details class="lmfgeo__picker"><summary class="lmfgeo__head"><span class="lmfgeo__cur">Chọn phường / xã</span><i class="lmfgeo__icon fas fa-chevron-down"></i></summary><div class="lmfgeo__box"><div class="lmfgeo__find"><i class="lmfgeo__findicon fas fa-search"></i><input type="text" class="lmfgeo__search lmfgeo__search--ward" placeholder="Gõ tên phường, vd: Tân Mỹ" autocomplete="off" aria-label="Tìm phường / xã"></div><p class="lmfgeo__tip">Gõ không dấu hoặc tên quận cũ cũng được</p><ul class="lmfgeo__list"></ul></div></details>
</div>
<p class="lmfgeo__line"><span class="lmfgeo__label allowedit">Bạn đang xem giá tại</span><span class="lmfgeo__place"></span><a class="lmfgeo__more ws1Link" href="tel:0933000870"></a><button type="button" class="lmfgeo__chg">Đổi khu vực</button></p>
</div>
<p class="lmfgeo__date">Bảng giá FPT tháng __THANG__ · cập nhật <time datetime="__ISO__">__NGAY__</time></p>
</div>
</div>
<style>
.w1-freecustom-copN .lmfgeo{position:relative;z-index:1;width:100%}
.w1-freecustom-copN .lmfgeo__container{max-width:120rem;margin-left:auto;margin-right:auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.w1-freecustom-copN .lmfgeo__card{max-width:80rem;margin:1.6rem auto;padding:0.4rem 1.2rem;border:0.2rem solid #fdba8c;border-radius:1.6rem;background:#fff7f0;box-shadow:0 0.6rem 1.8rem rgba(194,65,12,0.12);box-sizing:border-box}
.w1-freecustom-copN .lmfgeo__bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;padding:1.2rem 0 0}
.w1-freecustom-copN .lmfgeo__ask{display:flex;align-items:center;margin:0.4rem 0.8rem;color:#c2410c;font-size:1.7rem;font-weight:800}
.w1-freecustom-copN .lmfgeo__pin{margin-right:0.8rem;font-size:1.8rem}
.w1-freecustom-copN .lmfgeo__picker{position:relative;width:28rem;max-width:100%;margin:0.4rem}
.w1-freecustom-copN .lmfgeo__head{box-sizing:border-box;display:flex;align-items:center;justify-content:space-between;padding:1rem 1.4rem;border:0.2rem solid #c2410c;border-radius:1rem;background:#ffffff;color:#1d1d1d;font-size:1.5rem;font-weight:700;cursor:pointer;list-style:none}
.w1-freecustom-copN .lmfgeo__cur{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.w1-freecustom-copN .lmfgeo__icon{margin-left:1rem;color:#c2410c;font-size:1.3rem}
.w1-freecustom-copN .lmfgeo__box{box-sizing:border-box;position:absolute;top:100%;left:0;right:0;z-index:2;margin-top:0.4rem;padding:1rem;border:0.1rem solid #e3e6ee;border-radius:1rem;background:#ffffff;box-shadow:0 0.8rem 2.4rem rgba(30,50,120,0.18)}
.w1-freecustom-copN .lmfgeo__search{display:block;width:100%;padding:1rem 1.2rem;border:0.1rem solid #cfd5e3;border-radius:0.8rem;box-sizing:border-box;color:#1d1d1d;font-size:1.5rem}
.w1-freecustom-copN .lmfgeo__find{position:relative}
.w1-freecustom-copN .lmfgeo__findicon{position:absolute;top:50%;left:1.4rem;margin-top:-0.8rem;color:#c2410c;font-size:1.6rem;pointer-events:none}
.w1-freecustom-copN .lmfgeo__search--ward{padding:1.3rem 1.2rem 1.3rem 4.2rem;border:0.2rem solid #c2410c;background:#fff7f0;font-size:1.6rem;font-weight:600}
.w1-freecustom-copN .lmfgeo__tip{margin:0.6rem 0 0;color:#5b6475;font-size:1.3rem;line-height:1.4;text-align:left}
.w1-freecustom-copN .lmfgeo__cap{margin:0;padding:0.8rem 1rem 0.4rem;color:#c2410c;font-size:1.3rem;font-weight:800;line-height:1.4;list-style:none}
.w1-freecustom-copN .lmfgeo__item--near{background:#fff7f0;font-weight:700}
.w1-freecustom-copN .lmfgeo__list{max-height:28rem;margin:0.8rem 0 0;padding:0;overflow-y:auto;list-style:none}
.w1-freecustom-copN .lmfgeo__item{margin:0;padding:0.9rem 1rem;border-radius:0.6rem;color:#1d1d1d;font-size:1.4rem;line-height:1.4;cursor:pointer;list-style:none}
.w1-freecustom-copN .lmfgeo__item:hover{background:#fff1e6}
.w1-freecustom-copN .lmfgeo__old{display:block;margin-top:0.2rem;color:#6b6f7b;font-size:1.25rem;line-height:1.4}
.w1-freecustom-copN .lmfgeo__line{display:none;margin:0;padding:0.8rem 0 1.2rem;text-align:center;font-size:1.5rem;line-height:1.5;color:#1f2a44}
.w1-freecustom-copN .lmfgeo__line--js-on{display:block}
.w1-freecustom-copN .lmfgeo__place{margin-left:0.4rem;color:#c2410c;font-weight:800}
.w1-freecustom-copN .lmfgeo__more{display:none;margin-left:0.6rem;color:#4564ed;font-weight:600;text-decoration:underline}
.w1-freecustom-copN .lmfgeo__more--js-on{display:inline}
.w1-freecustom-copN .lmfgeo__picker--js-off{display:none}
.w1-freecustom-copN .lmfgeo__date{margin:0 0 1.2rem;text-align:center;color:#5b6475;font-size:1.3rem;line-height:1.5}
.w1-freecustom-copN .lmfgeo__chg{display:none;margin-left:0.8rem;padding:0.4rem 1.2rem;border:0.15rem solid #c2410c;border-radius:10rem;background:#ffffff;color:#c2410c;font-size:1.4rem;font-weight:700;cursor:pointer}
section[data-id="380196"][data-id],section[data-id="380216"][data-id]{display:none}
@media only screen and (max-width:767px){.bai__dock .bai__hello[class]{display:none}}
.cop47-price__speed .cop47-price__speed-label[class],.cop48-biz__speed .cop48-biz__speed-label[class]{font-size:1.2rem;line-height:1.4;white-space:nowrap}
.cop47-price__speed-val span,.cop48-biz__speed-val span{margin:0 1rem 0 .3rem}
.lmfgeo-hero{display:block;margin-top:0.4rem;color:#1f2a44;font-size:1.4rem;font-weight:600}
.lmfgeo-hero__place{color:#c2410c;font-weight:800}
.lmfgeo-hero__chg{margin-left:0.6rem;color:#0068ff;font-weight:700;text-decoration:underline;cursor:pointer}
@media (max-width:767px){
.w1-freecustom-copN .lmfgeo__card{margin:1.2rem auto}
.w1-freecustom-copN .lmfgeo__picker{width:100%}
.w1-freecustom-copN .lmfgeo--set:not(.lmfgeo--open) .lmfgeo__bar{display:none}
.w1-freecustom-copN .lmfgeo--set:not(.lmfgeo--open) .lmfgeo__chg{display:inline-block}
.w1-freecustom-copN .lmfgeo--set:not(.lmfgeo--open) .lmfgeo__line{padding-top:1.2rem}
}
</style>
<script>
(function(){
var D = __DATA__;
var GEO = '__GEO__';
var EDIT_URL = /EditViewLight/i;
var EDIT_FRAME = '.divWs1LightMainFrame';
var CALL = 'Gọi báo giá';
var TEL = 'tel:0933000870';
var NUM = /\\d{1,3}(?:\\.\\d{3})+đ/;
var CARDS = [
{ card: '.cop47-price__card', name: '.cop47-price__name', price: '.cop47-price__price', unit: '.cop47-price__unit', btn: '.cop47-price__btn-reg', note: 'data-cop47-note', form: 'data-cop47-form' },
{ card: '.cop42-price__card, .cop42-price__more', name: '.cop42-price__name', price: '.cop42-price__amount', unit: '.cop42-price__unit', btn: '.cop42-price__btn', call: '.cop42-price__call' },
{ card: '.cam-price__card', name: '.cam-price__name', price: '.cam-price__amount', unit: '.cam-price__unit', btn: '.cam-price__btn', call: '.cam-price__call' },
{ card: '.tri-price__card', name: '.tri-price__name', price: '.tri-price__amount', unit: '.tri-price__unit', btn: '.tri-price__btn', call: '.tri-price__call' },
{ card: '.bai__pkg', name: '.bai__pkg-name', price: '.bai__pkg-price', tail: '/tháng' }
];
var store = new WeakMap();
var orig = new WeakMap();
var docBound = { v: false };
var cur = null;
var curW = -1;
function isEdit(root){ if(EDIT_URL.test(location.href)){ return true; } try { if(window.top && window.top !== window && EDIT_URL.test(window.top.location.href)){ return true; } } catch(e){ } return !!(root.closest && root.closest(EDIT_FRAME)); }
function fmt(v){ return String(v).replace(/\\B(?=(\\d{3})+(?!\\d))/g, '.') + 'đ'; }
function norm(s){ return String(s || '').replace(/–/g, '-').replace(/\\s+/g, ' ').trim().replace(/\\s+-\\s+V\\.VIP$/, ' V.VIP'); }
function fold(s){ return String(s || '').toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/^(phuong|xa|dac khu|thanh pho|tp\\.?|tinh)\\s+/, ''); }
function txt(el){ return el ? norm(el.textContent) : ''; }
function low(g){ var v = 0; for(var c in g){ if(g.hasOwnProperty(c) && (!v || g[c] < v)){ v = g[c]; } } return v; }
function swapText(el, re, val){ if(!el){ return; } var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null, false); var n = w.nextNode(); while(n){ if(re.test(n.nodeValue)){ n.nodeValue = n.nodeValue.replace(re, val); return; } n = w.nextNode(); } }
function keep(bt, c){ if(orig.has(bt)){ return orig.get(bt); } var s = bt.querySelector('span'); var o = { text: s ? s.textContent : '', form: c.form ? bt.getAttribute(c.form) : null }; orig.set(bt, o); return o; }
function cards(g){
for(var i = 0; i < CARDS.length; i++){
var c = CARDS[i]; var list = document.querySelectorAll(c.card);
for(var j = 0; j < list.length; j++){
var el = list[j]; var name = txt(el.querySelector(c.name)); var code = D.k[name];
if(!code){ continue; }
var pe = el.querySelector(c.price); var v = g[code];
var u = c.unit ? el.querySelector(c.unit) : null;
var bt = c.btn ? el.querySelector(c.btn) : null;
var ca = c.call ? el.querySelector(c.call) : null;
var o = bt && c.form ? keep(bt, c) : null;
var s = bt && c.form ? bt.querySelector('span') : null;
if(v){
if(pe){ pe.textContent = fmt(v) + (c.tail || ''); }
if(u){ u.style.display = ''; }
if(bt && ca){ bt.style.display = ''; ca.style.display = ''; }
if(o){ if(o.form){ bt.setAttribute(c.form, o.form); } bt.setAttribute(c.note, 'Đăng ký gói ' + name + ' - ' + fmt(v) + '/tháng'); if(s){ s.textContent = o.text; } }
} else {
if(pe){ pe.textContent = CALL; }
if(u){ u.style.display = 'none'; }
if(bt && ca){ bt.style.display = 'none'; ca.style.display = 'flex'; }
if(o){ bt.removeAttribute(c.form); bt.removeAttribute(c.note); if(s){ s.textContent = CALL; } }
}
}
}
}
function table(g){
var rows = document.querySelectorAll('.smseo__tr');
for(var i = 0; i < rows.length; i++){
var td = rows[i].querySelectorAll('.smseo__td'); if(td.length < 3){ continue; }
var code = D.k[txt(td[0])]; if(!code){ continue; }
td[2].textContent = g[code] ? fmt(g[code]) : CALL;
}
}
function prose(g){
var min = low(g); var sky = g.SKY; var at = g['SKY AN TAM 7'];
var t = document.querySelectorAll('.cop47-price__title'); for(var i = 0; i < t.length; i++){ swapText(t[i], NUM, fmt(min)); }
var h = document.querySelectorAll('.cop41-hero__item-hl'); for(var j = 0; j < h.length; j++){ if(/^Chỉ từ/i.test(txt(h[j].parentNode))){ swapText(h[j], NUM, fmt(min)); } }
var p = document.querySelectorAll('.cam-price__sub, .cam-price__note, .cam-price__q, .cam-price__a');
for(var k = 0; k < p.length; k++){
if(sky){ swapText(p[k], /Sky \\d{1,3}(?:\\.\\d{3})+đ/, 'Sky ' + fmt(sky)); swapText(p[k], /Sky \\d{1,3}(?:\\.\\d{3})+đ/, 'Sky ' + fmt(sky)); }
swapText(p[k], /\\((?:từ \\d{1,3}(?:\\.\\d{3})+đ\\/tháng|gọi báo giá)\\)/, at ? '(từ ' + fmt(at) + '/tháng)' : '(gọi báo giá)');
}
}
function apply(grp){ var g = D.g[grp]; if(!g){ return false; } cards(g); table(g); prose(g); cur = g; if(window.fptKM){ window.fptKM.run(grp); } return true; }
function parts(root){ var pk = root.querySelectorAll('.lmfgeo__picker'); return { tinh: pk[0], phuong: pk[1], line: root.querySelector('.lmfgeo__line'), place: root.querySelector('.lmfgeo__place'), more: root.querySelector('.lmfgeo__more') }; }
function setCur(pk, text){ var c = pk && pk.querySelector('.lmfgeo__cur'); if(c){ c.textContent = text; } }
function line(root, place, more, href){ var p = parts(root); if(!p.line){ return; } p.place.textContent = place; if(more){ p.more.textContent = more; p.more.setAttribute('href', href); p.more.classList.add('lmfgeo__more--js-on'); } else { p.more.textContent = ''; p.more.setAttribute('href', TEL); p.more.classList.remove('lmfgeo__more--js-on'); } p.line.classList.add('lmfgeo__line--js-on'); }
function hero(place){ var h = document.querySelectorAll('.cop41-hero__item-hl'); for(var i = 0; i < h.length; i++){ var t = h[i].parentNode; if(!/^Chỉ từ/i.test(txt(t))){ continue; } var e = t.querySelector('.lmfgeo-hero'); if(!place){ if(e){ e.parentNode.removeChild(e); } continue; } if(!e){ e = document.createElement('span'); e.className = 'lmfgeo-hero'; e.innerHTML = '<i class="fas fa-map-marker-alt"></i> Giá tại <b class="lmfgeo-hero__place"></b><a class="lmfgeo-hero__chg">Đổi</a>'; e.querySelector('.lmfgeo-hero__chg').addEventListener('click', toPicker); t.appendChild(e); } e.querySelector('.lmfgeo-hero__place').textContent = place; } }
function toPicker(e){ if(e){ e.preventDefault(); } var root = document.querySelector('.lmfgeo'); if(!root){ return; } root.classList.add('lmfgeo--open'); root.scrollIntoView({ behavior: 'smooth', block: 'center' }); openWard(root); }
function openWard(root){ if(curW < 0){ return; } setTimeout(function(){ parts(root).phuong.open = true; }, 0); }
function done(root, place){ root.classList.add('lmfgeo--set'); root.classList.remove('lmfgeo--open'); hero(place); if(cur && window.wifi7Tinh && window.wifi7Tinh.dat){ window.wifi7Tinh.dat(cur, (txt(parts(root).place) || place).replace(' (giá tham khảo)', '')); } }
function hcm(){ for(var i = 0; i < D.p.length; i++){ if(!D.p[i][2]){ return D.p[i]; } } return null; }
function chooseWard(root, wi){ var w = D.w[wi]; if(!w){ return; } curW = wi; var p = parts(root); var h = hcm(); setCur(p.tinh, h ? h[1] : ''); setCur(p.phuong, w[0]); p.phuong.classList.remove('lmfgeo__picker--js-off'); if(apply(w[1])){ line(root, w[0], '', ''); done(root, w[0]); } }
function chooseProv(root, pi){
var v = D.p[pi]; if(!v){ return; } if(v[2]){ curW = -1; } var p = parts(root); setCur(p.tinh, v[1]);
if(!v[2]){ root.classList.add('lmfgeo--open'); p.phuong.classList.remove('lmfgeo__picker--js-off'); setCur(p.phuong, 'Chọn phường / xã'); p.phuong.open = true; fill(root, p.phuong); return; }
p.phuong.classList.add('lmfgeo__picker--js-off');
if(apply(v[2])){ if(v[3]){ line(root, v[1] + ' (giá tham khảo)', 'Xem giá theo phường / xã', '/lap-mang-fpt-' + v[0]); } else { line(root, v[1] + ' (giá tham khảo)', 'Gọi báo giá theo phường / xã', TEL); } done(root, v[1]); }
}
function fill(root, pk){
var p = parts(root); var ul = pk.querySelector('.lmfgeo__list'); var q = fold(pk.querySelector('.lmfgeo__search').value).trim(); var out = [];
if(pk === p.tinh){ for(var i = 0; i < D.p.length; i++){ if(!q || fold(D.p[i][1]).indexOf(q) >= 0){ out.push('<li class="lmfgeo__item" data-value="p' + i + '">' + D.p[i][1] + '</li>'); } } }
else {
var c = q ? null : D.w[curW]; var near = []; var all = [];
for(var j = 0; j < D.w.length; j++){
var w = D.w[j]; var old = []; var same = false;
for(var k = 0; k < w[2].length; k++){ old.push(D.o[w[2][k]]); if(c && j !== curW && c[2].indexOf(w[2][k]) >= 0){ same = true; } }
if(q && fold(w[0] + ' ' + old.join(' ')).indexOf(q) < 0){ continue; }
var li = function(x){ return '<li class="lmfgeo__item' + x + '" data-value="w' + j + '">' + w[0] + (old.length ? '<span class="lmfgeo__old">' + old.join(', ') + ' (cũ)</span>' : '') + '</li>'; };
if(same && near.length < 6){ near.push(li(' lmfgeo__item--near')); }
all.push(li(''));
}
if(near.length){ out.push('<li class="lmfgeo__cap">Gần ' + c[0] + '</li>' + near.join('') + '<li class="lmfgeo__cap">Tất cả phường / xã</li>'); }
out = out.concat(all);
}
ul.innerHTML = out.length ? out.join('') : '<li class="lmfgeo__item">Không tìm thấy, gọi 0933 000 870 để được báo giá</li>';
}
function onClick(e){
var root = e.currentTarget; if(e.target.closest && e.target.closest('.lmfgeo__chg')){ root.classList.add('lmfgeo--open'); openWard(root); return; } var it = e.target.closest ? e.target.closest('.lmfgeo__item') : null;
if(it){ var v = it.getAttribute('data-value') || ''; var pk = it.closest('.lmfgeo__picker'); if(pk){ pk.open = false; } if(v.charAt(0) === 'p'){ chooseProv(root, +v.slice(1)); } else if(v.charAt(0) === 'w'){ chooseWard(root, +v.slice(1)); } }
}
function onToggle(e){ var pk = e.target; if(!pk.classList || !pk.classList.contains('lmfgeo__picker') || !pk.open){ return; } var root = pk.closest('.lmfgeo'); var all = root.querySelectorAll('.lmfgeo__picker'); for(var i = 0; i < all.length; i++){ if(all[i] !== pk){ all[i].open = false; } } pk.querySelector('.lmfgeo__search').value = ''; var ul = pk.querySelector('.lmfgeo__list'); fill(root, pk); ul.scrollTop = 0; }
function onInput(e){ if(!e.target.classList.contains('lmfgeo__search')){ return; } fill(e.currentTarget, e.target.closest('.lmfgeo__picker')); }
function onDoc(e){ if(e.target && e.target.closest && e.target.closest('.lmfgeo')){ return; } var l = document.querySelectorAll('.lmfgeo__picker'); for(var i = 0; i < l.length; i++){ if(l[i].open && !l[i].contains(e.target)){ l[i].open = false; } } }
function reset(root){ curW = -1; root.classList.remove('lmfgeo--set', 'lmfgeo--open'); hero(''); var p = parts(root); if(p.line){ p.line.classList.remove('lmfgeo__line--js-on'); } if(p.place){ p.place.textContent = ''; } if(p.more){ p.more.textContent = ''; p.more.classList.remove('lmfgeo__more--js-on'); } var pk = root.querySelectorAll('.lmfgeo__picker'); for(var i = 0; i < pk.length; i++){ pk[i].open = false; pk[i].classList.remove('lmfgeo__picker--js-off'); var ul = pk[i].querySelector('.lmfgeo__list'); if(ul){ ul.innerHTML = ''; } var s = pk[i].querySelector('.lmfgeo__search'); if(s){ s.value = ''; } } setCur(pk[0], 'Chọn tỉnh / thành'); setCur(pk[1], 'Chọn phường / xã'); }
var far = { p: null };
function loadFar(){ if(far.p){ return far.p; } var u = ['https://cdn.jsdelivr.net/gh/' + GEO, 'https://raw.githubusercontent.com/' + GEO.replace('@', '/')]; far.p = (function next(i){ if(i >= u.length || !window.fetch){ return Promise.resolve(null); } return fetch(u[i]).then(function(r){ if(!r.ok){ throw 0; } return r.json(); }).catch(function(){ return next(i + 1); }); })(0); return far.p; }
function chooseFar(root, id){
loadFar().then(function(G){
if(!G || !G.m || !G.m.hasOwnProperty(id) || root.classList.contains('lmfgeo--set')){ return; }
var e = G.m[id]; var pv = G.p[e[0]]; if(!pv || !G.g[e[2]]){ return; }
D.g[e[2]] = G.g[e[2]]; var p = parts(root); setCur(p.tinh, pv[1]); p.phuong.classList.add('lmfgeo__picker--js-off');
if(!apply(e[2])){ return; }
var place = e[1] ? e[1] + ', ' + pv[1] : pv[1] + ' (giá tham khảo)';
if(pv[2]){ line(root, place, 'Xem giá theo phường / xã', '/lap-mang-fpt-' + pv[0]); } else if(e[1]){ line(root, place, '', ''); } else { line(root, place, 'Gọi báo giá theo phường / xã', TEL); }
done(root, e[1] || pv[1]);
});
}
function init(){
var list = document.querySelectorAll('.lmfgeo');
for(var i = 0; i < list.length; i++){
var root = list[i]; reset(root);
if(isEdit(root) || store.has(root)){ continue; }
root.addEventListener('click', onClick); root.addEventListener('toggle', onToggle, true); root.addEventListener('input', onInput);
store.set(root, true);
var m = /[?&]cq_loc=(\\d+)/.exec(location.search);
if(m && D.m.hasOwnProperty(m[1])){ chooseWard(root, D.m[m[1]]); } else if(m){ chooseFar(root, m[1]); }
}
if(!docBound.v){ document.addEventListener('click', onDoc); docBound.v = true; }
}
function destroy(){ var list = document.querySelectorAll('.lmfgeo'); for(var i = 0; i < list.length; i++){ var root = list[i]; if(store.has(root)){ root.removeEventListener('click', onClick); root.removeEventListener('toggle', onToggle, true); root.removeEventListener('input', onInput); store.delete(root); } reset(root); } if(docBound.v){ document.removeEventListener('click', onDoc); docBound.v = false; } }
window.lmfGeo = { init: init, destroy: destroy };
function run(){ setTimeout(init, 0); }
if(document.readyState === 'loading'){ document.addEventListener('DOMContentLoaded', run); } else { run(); }
})();
</script>
'''


def updated():
    cfg = load('data/lap-mang-fpt.json')
    m = re.search(r'(\d{2})/(\d{2})/(\d{4})', load('data/tinh-%s.json' % cfg['tinh'])['dong_bo_gia'])
    dd, mm, yy = m.groups()
    return {'__THANG__': '%s/%s' % (mm, yy), '__NGAY__': '%s/%s/%s' % (dd, mm, yy), '__ISO__': '%s-%s-%s' % (yy, mm, dd)}


def main():
    d = json.dumps(data(), ensure_ascii=False, separators=(',', ':'))
    sha, md5 = open(os.path.join(R, 'data', 'geo-vn.sha')).read().split()
    if hashlib.md5(open(os.path.join(R, 'data', 'geo-vn.json'), 'rb').read()).hexdigest() != md5:
        raise SystemExit('data/geo-vn.json da doi ma data/geo-vn.sha chua theo -> chay python3 tools/dong-bo-trang.py')
    out = HTML.replace('__DATA__', d).replace('__GEO__', 'thaofptwifishop/fptwifishop-modules@%s/data/geo-vn.json' % sha)
    for k, v in updated().items():
        out = out.replace(k, v)
    out += km.khoi(load('data/lap-mang-fpt.json')['nhom'])
    p = os.path.join(R, 'modules', 'lap-mang-fpt')
    os.makedirs(p, exist_ok=True)
    f = os.path.join(p, 'gia-theo-phuong_copN.html')
    open(f, 'w', encoding='utf-8').write(out)
    print('%s (%d bytes)' % (os.path.relpath(f, R), len(out.encode('utf-8'))))


if __name__ == '__main__':
    main()
