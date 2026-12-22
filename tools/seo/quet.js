/* Quet SEO truc tiep toan site (trang that, khong dung ket qua quet cu cua Light). Chay o tab bat ky cua fptwifishop.vn.
   await __quet.chay()        -> doc 2 sitemap, mo tung trang (5 luong), tra bang loi:
     h1 (so H1 khac 1), anh404 (anh noi bo loi), alt (so anh thieu ALT), mo (mo ta <70 hoac >170 ky tu), title (<20 ky tu), ogimg (og:image hong), noindex-trong-sitemap, link301 (link toi trang da chuyen huong, chi tiet __quet.kq[i].l301)
   await __quet.chay(['/a','/b']) -> chi quet cac duong dan nay
   __quet.anh404              -> gom anh 404 theo file, kem trang dang dung */
(function(){
var W=window.__quet={};
/* loi gia: anh o danh sach bai lien quan (cot cu dang an) + anh nguoi danh gia, mau cua Light, minh khong sua duoc */
var GIA='.w47-blogdetail__second__blog__wrap,.w47-blogdetail__first__review';
var ST={},st=async function(u){if(ST[u]!==undefined)return ST[u];try{ST[u]=(await fetch(u,{cache:'no-store'})).status}catch(e){ST[u]='err'}return ST[u]};
W.urls=async function(){var s=new Set();for(var m of ['/sitemap.xml','/sitemap-thang-12.xml']){var x=await (await fetch(m,{cache:'no-store'})).text();(x.match(/<loc>([^<]+)<\/loc>/g)||[]).forEach(function(l){s.add(new URL(l.slice(5,-6)).pathname)})}return [...s]};
var anhCua=function(d){var u=new Set();d.querySelectorAll('img').forEach(function(i){if(i.closest(GIA))return;['src','data-src'].forEach(function(a){var v=(i.getAttribute(a)||'').trim();if(v&&!/^data:/.test(v))u.add(v)})});d.querySelectorAll('[style*="url("]').forEach(function(e){if(e.closest(GIA))return;[...e.getAttribute('style').matchAll(/url\(\s*(['"]?)(.*?)\1\s*\)/g)].forEach(function(m){if(m[2]&&m[2]!=='null')u.add(m[2]);})});return [...u]};
W.mot=async function(p){
  var r=await fetch(p,{cache:'no-store'});if(r.redirected)return {p:p,chuyen:new URL(r.url).pathname};
  var d=new DOMParser().parseFromString(await r.text(),'text/html'),o={p:p,loi:[]};
  var h1=d.querySelectorAll('h1');if(h1.length!==1)o.loi.push('h1='+h1.length);
  var md=(d.querySelector('meta[name=description]')||{}).content||'';md=md.trim();if(md.length<70||md.length>170)o.loi.push('mo='+md.length);
  if((d.title||'').trim().length<20)o.loi.push('title='+(d.title||'').trim().length);
  var na=[...d.querySelectorAll('img')].filter(function(i){var v=(i.getAttribute('src')||i.getAttribute('data-src')||'').trim();return !i.closest(GIA)&&(i.getAttribute('alt')||'').trim().length<3&&v&&!/^\/#?$/.test(v)&&!/histats|googletagmanager|facebook\.com\/tr/.test(v)}).length;if(na)o.loi.push('alt='+na);
  var og=(d.querySelector('meta[property="og:image"]')||{}).content||'';if(!/\.(jpe?g|png|webp|gif)/i.test(og))o.loi.push('ogimg');
  if(/noindex/i.test((d.querySelector('meta[name=robots]')||{}).content||''))o.loi.push('noindex-trong-sitemap');
  var l3=new Set();if(W.map)d.querySelectorAll('a[href]').forEach(function(a){if(a.closest('.w47-blogdetail__second__blog'))return;var h=a.getAttribute('href').replace(/^https?:\/\/(www\.)?fptwifishop\.vn/i,'').replace(/[?#].*$/,'').replace(/^\/+|\/+$/g,'');if(W.map[h]!==undefined)l3.add(h)});if(l3.size){o.loi.push('link301='+l3.size);o.l301=[...l3]}
  var bad=[];for(var a of anhCua(d)){var abs;try{abs=new URL(a,location.origin+p).href}catch(e){continue}if(abs.indexOf(location.origin)!==0)continue;var s=await st(abs);if(s!==200)bad.push(s+' '+a)}
  if(bad.length){o.loi.push('anh404='+bad.length);o.anh=bad}
  return o};
W.chay=async function(ds){
  W.map={};new DOMParser().parseFromString(await (await fetch('/Light1Redirect/ManageRedirect')).text(),'text/html').querySelectorAll('tr').forEach(function(r){var a=r.querySelectorAll('a[href]');if(a.length>1)W.map[a[0].getAttribute('href').replace(/^\/+|\/+$/g,'')]=1});
  var q=(ds||await W.urls()).slice(),kq=[],n=q.length;W.kq=kq;
  await Promise.all([0,1,2,3,4].map(async function(){while(q.length){var p=q.shift();try{kq.push(await W.mot(p))}catch(e){kq.push({p:p,loi:['err '+e]})}}}));
  var dem={};kq.forEach(function(o){(o.loi||[]).forEach(function(l){var k=l.split('=')[0];dem[k]=(dem[k]||0)+1})});
  var g={};kq.forEach(function(o){(o.anh||[]).forEach(function(a){(g[a]=g[a]||[]).push(o.p)})});W.anh404=g;
  return {trang:n,chuyen:kq.filter(function(o){return o.chuyen}).map(function(o){return o.p+' -> '+o.chuyen}),dem:dem,loi:kq.filter(function(o){return o.loi&&o.loi.length}).map(function(o){return o.p+' | '+o.loi.join(' ')})}};
})();
