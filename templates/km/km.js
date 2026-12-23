(function(){
var K = __KM__;
var CARDS = [
{ card: '.cop42-price__card', name: '.cop42-price__name', price: '.cop42-price__amount', cost: '.cop42-price__cost', feat: 'li' },
{ card: '.lmt__card', attr: 'data-code', price: '.lmt__price', cost: '.lmt__row', feat: 'li', tag: '.lmt__tag' },
{ card: '.tch-combo__item', name: '.tch-combo__name', price: '.tch-combo__amount', cost: '.tch-combo__cost', feat: '.tch-combo__feat' }
];
var SUB = '[class*="__sub"]';
var EDIT_URL = /EditViewLight/i;
var cur = { g: null, ran: false };
function isEdit(){ if(EDIT_URL.test(location.href)){ return true; } try { if(window.top && window.top !== window && EDIT_URL.test(window.top.location.href)){ return true; } } catch(e){ } return !!document.querySelector('.divWs1LightMainFrame'); }
function today(){ return new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10); }
function fmt(v){ return String(v).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + 'đ'; }
function num(t){ var m = /(\d{1,3}(?:\.\d{3})+)đ/.exec(t || ''); return m ? +m[1].replace(/\./g, '') : 0; }
function code(c, el){ if(c.attr){ return el.getAttribute(c.attr) || ''; } var n = el.querySelector(c.name); return n ? n.textContent.replace(/–/g, '-').replace(/\s+/g, ' ').trim().replace(/\s+-\s+V\.VIP$/, ' V.VIP').toUpperCase() : ''; }
function pick(g, cd){ var t = today(), best = null; for(var i = 0; i < K.ds.length; i++){ var k = K.ds[i]; if(t < k.tu || t > k.den){ continue; } var n = String(g || '').replace(/^.*\//, ''), l = k.nhom[n] || k.nhom[n.replace(/[A-Z]$/, '')]; if(!l || l.indexOf(cd) < 0){ continue; } if(!best || k.den < best.den){ best = k; } } return best; }
function active(){ var t = today(); for(var i = 0; i < K.ds.length; i++){ if(t >= K.ds[i].tu && t <= K.ds[i].den){ return K.ds[i]; } } return null; }
function add(tag, cls, html){ var e = document.createElement(tag); e.className = 'fkm-add ' + cls; e.innerHTML = html; return e; }
function clear(el, c){
var x = el.querySelectorAll('.fkm-add'); for(var i = 0; i < x.length; i++){ x[i].parentNode.removeChild(x[i]); }
var h = el.querySelectorAll('.fkm-hid'); for(var j = 0; j < h.length; j++){ h[j].classList.remove('fkm-hid'); }
var pe = el.querySelector(c.price); if(pe && pe.getAttribute('data-fkm-moi') && pe.textContent === pe.getAttribute('data-fkm-moi')){ pe.textContent = pe.getAttribute('data-fkm-goc'); } if(pe){ pe.classList.remove('fkm-amt'); pe.removeAttribute('data-fkm-moi'); pe.removeAttribute('data-fkm-goc'); }
var tg = c.tag ? el.querySelector(c.tag) : null; if(tg && tg.hasAttribute('data-fkm-tag')){ tg.innerHTML = tg.getAttribute('data-fkm-tag'); tg.removeAttribute('data-fkm-tag'); tg.classList.remove('fkm-tag'); }
el.classList.remove('fkm-on');
}
function on(el, c, k, base){
var pe = el.querySelector(c.price), cost = el.querySelector(c.cost) || pe; var moi = Math.round(base * (100 - k.pt) / 10000) * 100;
var html = '<b>' + k.ma + '</b> ' + k.nhan; var tg = c.tag ? el.querySelector(c.tag) : null;
if(tg){ tg.setAttribute('data-fkm-tag', tg.innerHTML); tg.innerHTML = html; tg.classList.add('fkm-tag'); } else { cost.parentNode.insertBefore(add('div', 'fkm-tag', html), cost); }
cost.parentNode.insertBefore(add('span', 'fkm-old', fmt(base) + '/tháng'), cost);
pe.setAttribute('data-fkm-goc', pe.textContent); pe.textContent = fmt(moi); pe.setAttribute('data-fkm-moi', pe.textContent); pe.classList.add('fkm-amt');
cost.parentNode.insertBefore(add('p', 'fkm-note', 'Đến hết ' + k.den.split('-').reverse().join('/') + ', sau đó ' + fmt(base) + '/tháng<br>' + k.ghi), cost.nextSibling);
if(k.an){ var re = new RegExp(k.an, 'i'), f = el.querySelectorAll(c.feat); for(var i = 0; i < f.length; i++){ if(re.test(f[i].textContent)){ f[i].classList.add('fkm-hid'); } } }
el.classList.add('fkm-on');
}
function balance(c){
var on = document.querySelectorAll(c.card + '.fkm-on'), seen = [];
for(var i = 0; i < on.length; i++){
var list = on[i].parentNode; if(seen.indexOf(list) >= 0){ continue; } seen.push(list);
for(var j = 0; j < list.children.length; j++){
var el = list.children[j]; if(el.classList.contains('fkm-on') || !el.matches(c.card)){ continue; }
var cost = el.querySelector(c.cost); if(!cost){ continue; }
if(!c.tag){ cost.parentNode.insertBefore(add('div', 'fkm-ph', '<div class="fkm-tag"><b>' + active().ma + '</b> ' + active().nhan + '</div><span class="fkm-old">.</span>'), cost); } else { cost.parentNode.insertBefore(add('span', 'fkm-ph fkm-old', '.'), cost); }
cost.parentNode.insertBefore(add('p', 'fkm-ph fkm-note', '.<br>.'), cost.nextSibling);
}
}
}
function title(k){
var s = document.querySelectorAll(SUB);
for(var i = 0; i < s.length; i++){
var e = s[i];
if(e.hasAttribute('data-fkm-td')){ e.innerHTML = e.getAttribute('data-fkm-td'); e.removeAttribute('data-fkm-td'); }
if(k && k.td && k.td.cu && e.innerHTML.indexOf(k.td.cu) >= 0){ e.setAttribute('data-fkm-td', e.innerHTML); e.innerHTML = e.innerHTML.replace(k.td.cu, '<span class="fkm-td">' + k.td.moi + '</span>'); }
}
}
function run(g){
if(isEdit()){ return; }
cur.g = g || cur.g || K.mac; cur.ran = true; var any = null;
for(var i = 0; i < CARDS.length; i++){
var c = CARDS[i], list = document.querySelectorAll(c.card);
for(var j = 0; j < list.length; j++){
var el = list[j]; clear(el, c);
var pe = el.querySelector(c.price); var base = pe ? num(pe.textContent) : 0; if(!base){ continue; }
var k = pick(cur.g, code(c, el)); if(!k){ continue; }
on(el, c, k, base); any = any || k;
}
balance(c);
}
title(any ? active() : null);
}
window.fptKM = { run: run };
function start(){ setTimeout(function(){ if(!cur.ran){ run(null); } }, 50); }
if(document.readyState === 'loading'){ document.addEventListener('DOMContentLoaded', start); } else { start(); }
})();
