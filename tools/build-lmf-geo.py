#!/usr/bin/env python3
# Build the /lap-mang-fpt "price by ward" module from repo data.
#   python3 tools/build-lmf-geo.py  -> modules/lap-mang-fpt/gia-theo-phuong_copN.html
# Reads: data/geo-phuong-hcm.json, data/tinh-ho-chi-minh.json, data/lap-mang-fpt.json
import json
import os
import re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(p):
    return json.load(open(os.path.join(R, p), encoding='utf-8'))


def norm(s):
    s = s.replace('–', '-').strip()
    s = re.sub(r'\s+', ' ', s)
    return re.sub(r'\s+-\s+V\.VIP$', ' V.VIP', s)


def data():
    geo = load('data/geo-phuong-hcm.json')['ma']
    tinh = load('data/tinh-ho-chi-minh.json')
    cfg = load('data/lap-mang-fpt.json')
    base = tinh['nhom'][cfg['nhom']]['gia']
    k = {norm(n): c for n, c in cfg['ten_goi'].items() if c in base}
    codes = sorted(set(k.values()))
    g = {n: {c: v['gia'][c] for c in codes if v['gia'].get(c)} for n, v in tinh['nhom'].items()}
    return {'k': k, 'g': g, 'm': geo}


HTML = '''<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">
<div class="lmfgeo">
<div class="lmfgeo__container ws1DefaultWidth">
<p class="lmfgeo__line"><span class="lmfgeo__label allowedit">Bạn đang xem giá tại</span> <span class="lmfgeo__place"></span></p>
</div>
</div>
<style>
.w1-freecustom-copN .lmfgeo{width:100%}
.w1-freecustom-copN .lmfgeo__container{max-width:120rem;margin-left:auto;margin-right:auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.w1-freecustom-copN .lmfgeo__line{display:none;margin:0;padding:1.2rem 0;text-align:center;font-size:1.5rem;line-height:1.5;color:#333333}
.w1-freecustom-copN .lmfgeo__line--js-on{display:block}
.w1-freecustom-copN .lmfgeo__place{font-weight:700}
</style>
<script>
(function(){
var D = __DATA__;
var EDIT_URL = /EditViewLight/i;
var EDIT_FRAME = '.divWs1LightMainFrame';
var CALL = 'Gọi báo giá';
var NUM = /\\d{1,3}(?:\\.\\d{3})+đ/;
var CARDS = [
{ card: '.cop47-price__card', name: '.cop47-price__name', price: '.cop47-price__price', unit: '.cop47-price__unit', btn: '.cop47-price__btn-reg', note: 'data-cop47-note' },
{ card: '.cop42-price__card, .cop42-price__more', name: '.cop42-price__name', price: '.cop42-price__amount', unit: '.cop42-price__unit', btn: '.cop42-price__btn', call: '.cop42-price__call' },
{ card: '.cam-price__card', name: '.cam-price__name', price: '.cam-price__amount', unit: '.cam-price__unit', btn: '.cam-price__btn', call: '.cam-price__call' },
{ card: '.bai__pkg', name: '.bai__pkg-name', price: '.bai__pkg-price', tail: '/tháng' }
];
var store = new WeakMap();
var done = { v: false };
function isEdit(root){ if(EDIT_URL.test(location.href)){ return true; } try { if(window.top && window.top !== window && EDIT_URL.test(window.top.location.href)){ return true; } } catch(e){ } return !!(root.closest && root.closest(EDIT_FRAME)); }
function fmt(v){ return String(v).replace(/\\B(?=(\\d{3})+(?!\\d))/g, '.') + 'đ'; }
function norm(s){ return String(s || '').replace(/–/g, '-').replace(/\\s+/g, ' ').trim().replace(/\\s+-\\s+V\\.VIP$/, ' V.VIP'); }
function txt(el){ return el ? norm(el.textContent) : ''; }
function place(){ var m = /[?&]cq_loc=(\\d+)/.exec(location.search); return m && D.m[m[1]] ? D.m[m[1]] : null; }
function low(g){ var v = 0; for(var c in g){ if(g.hasOwnProperty(c) && (!v || g[c] < v)){ v = g[c]; } } return v; }
function swapText(el, re, val){ if(!el){ return; } var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null, false); var n = w.nextNode(); while(n){ if(re.test(n.nodeValue)){ n.nodeValue = n.nodeValue.replace(re, val); return; } n = w.nextNode(); } }
function cards(g){
for(var i = 0; i < CARDS.length; i++){
var c = CARDS[i]; var list = document.querySelectorAll(c.card);
for(var j = 0; j < list.length; j++){
var el = list[j]; var name = txt(el.querySelector(c.name)); var code = D.k[name];
if(!code){ continue; }
var pe = el.querySelector(c.price); var v = g[code];
if(v){
if(pe){ pe.textContent = fmt(v) + (c.tail || ''); }
if(c.note){ var b = el.querySelector(c.btn); if(b && b.getAttribute(c.note)){ b.setAttribute(c.note, 'Đăng ký gói ' + name + ' - ' + fmt(v) + '/tháng'); } }
} else {
if(pe){ pe.textContent = CALL; }
var u = c.unit ? el.querySelector(c.unit) : null; if(u){ u.style.display = 'none'; }
var bt = c.btn ? el.querySelector(c.btn) : null;
if(c.call){ var ca = el.querySelector(c.call); if(bt && ca){ bt.style.display = 'none'; ca.style.display = 'flex'; } }
else if(bt){ bt.removeAttribute('data-cop47-form'); if(c.note){ bt.removeAttribute(c.note); } var s = bt.querySelector('span'); if(s){ s.textContent = CALL; } }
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
var min = low(g); var sky = g.SKY;
var t = document.querySelectorAll('.cop47-price__title'); for(var i = 0; i < t.length; i++){ swapText(t[i], NUM, fmt(min)); }
var h = document.querySelectorAll('.cop41-hero__item-hl'); for(var j = 0; j < h.length; j++){ if(/^Chỉ từ/i.test(txt(h[j].parentNode))){ swapText(h[j], NUM, fmt(min)); } }
var p = document.querySelectorAll('.cam-price__sub, .cam-price__note, .cam-price__q, .cam-price__a');
for(var k = 0; k < p.length; k++){
if(sky){ swapText(p[k], /Sky \\d{1,3}(?:\\.\\d{3})+đ/, 'Sky ' + fmt(sky)); swapText(p[k], /Sky \\d{1,3}(?:\\.\\d{3})+đ/, 'Sky ' + fmt(sky)); }
swapText(p[k], /\\(từ \\d{1,3}(?:\\.\\d{3})+đ\\/tháng\\)/, g['SKY AN TAM 7'] ? '(từ ' + fmt(g['SKY AN TAM 7']) + '/tháng)' : '(gọi báo giá)');
}
}
function apply(p){
if(done.v){ return; }
var g = D.g[p[1]]; if(!g){ return; }
done.v = true;
cards(g); table(g); prose(g);
}
function show(root, text){ var line = root.querySelector('.lmfgeo__line'); var pl = root.querySelector('.lmfgeo__place'); if(!line || !pl){ return; } pl.textContent = text; line.classList.add('lmfgeo__line--js-on'); }
function reset(root){ var line = root.querySelector('.lmfgeo__line'); var pl = root.querySelector('.lmfgeo__place'); if(line){ line.classList.remove('lmfgeo__line--js-on'); } if(pl){ pl.textContent = ''; } }
function init(){
var list = document.querySelectorAll('.lmfgeo');
for(var i = 0; i < list.length; i++){
var root = list[i]; reset(root);
if(isEdit(root)){ show(root, 'Phường …'); store.set(root, true); continue; }
var p = place(); if(!p){ continue; }
apply(p); show(root, p[0]); store.set(root, true);
}
}
function destroy(){ var list = document.querySelectorAll('.lmfgeo'); for(var i = 0; i < list.length; i++){ reset(list[i]); store.delete(list[i]); } }
window.lmfGeo = { init: init, destroy: destroy };
function run(){ setTimeout(init, 0); }
if(document.readyState === 'loading'){ document.addEventListener('DOMContentLoaded', run); } else { run(); }
})();
</script>
'''


def main():
    d = json.dumps(data(), ensure_ascii=False, separators=(',', ':'))
    out = HTML.replace('__DATA__', d)
    p = os.path.join(R, 'modules', 'lap-mang-fpt')
    os.makedirs(p, exist_ok=True)
    f = os.path.join(p, 'gia-theo-phuong_copN.html')
    open(f, 'w', encoding='utf-8').write(out)
    print('%s (%d bytes)' % (os.path.relpath(f, R), len(out.encode('utf-8'))))


if __name__ == '__main__':
    main()
