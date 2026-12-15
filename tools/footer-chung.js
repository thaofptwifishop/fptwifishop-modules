// Shared footer cop290 (adsID 1192274). Load after light-tools.js (by SHA).
// __fcGan(slug,id) : renumber own modules before old footer to < 13, then share cop290 to the page. Any admin tab.
// __fcXoa()        : on EditViewLight of the page, delete the OLD footer (never cop290). Permanent: back up first.
// __fcXem(slug)    : live order + counts.
(function(){
var W=window,ADS='1192274',SH=13,sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})};
var cop=function(s){return (s.className.match(/cop\d+/)||[''])[0]};
var isOld=function(s){return s.dataset.id!==ADS&&/w1-freecustom-cop/.test(s.className)&&!!s.querySelector('.ft-cop9')};
var post=async function(u,o){var f=new FormData();for(var k in o)f.append(k,o[k]);var r=await fetch(u,{method:'POST',body:f});return r.status+' '+(await r.text()).slice(0,60)};
var live=async function(slug){var t=await (await fetch('/'+slug+'?t='+Date.now(),{cache:'no-store'})).text();return {t:t,s:[...new DOMParser().parseFromString(t,'text/html').querySelectorAll('section[data-position]')].filter(function(s){return s.dataset.id})}};
W.__fcXem=async function(slug){var l=await live(slug);return {slug:slug,n:l.s.length,order:l.s.map(function(s){return cop(s)+':'+s.dataset.position}).join(' '),vp:l.t.split('VĂN PHÒNG FPT TELECOM').length-1,cn:l.t.split('Chánh Nghĩa').length-1,old:l.s.filter(isOld).map(cop)}};
W.__fcGan=async function(slug,id){
  var l=await live(slug),old=l.s.filter(isOld);
  if(l.s.some(function(s){return s.dataset.id===ADS}))return {slug:slug,err:'already shared'};
  if(old.length!==1)return {slug:slug,err:'old footers '+old.length};
  var fi=l.s.indexOf(old[0]),n=l.s.slice(0,fi).filter(function(s){return +s.dataset.position>0}).length;
  if(l.s.slice(fi).some(function(s){return +s.dataset.position<=SH}))return {slug:slug,err:'module after footer has position <= 13'};
  if(n>20||l.s.slice(0,fi).some(function(s){return +s.dataset.position<=0&&+s.dataset.position>-9}))return {slug:slug,err:'unexpected positions'};
  var seq0=l.s.map(function(s){return s.dataset.id}).join(),m={},k=6-n;
  if(k<-8)return {slug:slug,err:'too many modules'};
  l.s.forEach(function(s,i){m[s.dataset.id]=(i<fi&&+s.dataset.position>0)?String(k++):s.dataset.position});
  var r=await post('/Light1NoSession/ChangeModulePosition',{dataPosition:JSON.stringify(m),pageID:'landing-'+id});
  await post('/Light1Ads/ClearCacheByUrlJS',{url:'/'+slug});await sl(800);
  var l2=await live(slug);
  if(l2.s.map(function(s){return s.dataset.id}).join()!==seq0)return {slug:slug,err:'order changed after renumber',r:r};
  var h=new DOMParser().parseFromString(await (await fetch('/Light1Ads/AddShareModule?adsID='+ADS+'&categoryID='+id,{cache:'no-store'})).text(),'text/html');
  var inp=h.querySelectorAll('.mn1StringProductID');
  if(inp.length!==1||!/^,(landing-\d+,)+$/.test(inp[0].value))return {slug:slug,err:'share list unreadable',v:inp.length&&inp[0].value};
  var cur=inp[0].value,nx=cur+'landing-'+id+',';
  var r2=await post('/Light1Ads/UpdateModuleShared',{adsID:ADS,moduleSharedID:nx});
  await post('/Light1Ads/ClearCacheByUrlJS',{url:'/'+slug});await sl(800);
  var x=await __fcXem(slug);x.shared=nx.split(',').length-2;x.r=r+' / '+r2;return x};
W.__fcXoa=async function(){
  var slug=new URLSearchParams(location.search).get('url');
  for(var i=0;i<40;i++){if(document.querySelector('iframe.ws1LightMainFrame')&&__fd()&&__fd().querySelector('section.w1-freecustom-cop290')&&document.querySelector('.lp1BtnDeleteModule'))break;await sl(400)}
  await sl(1500);
  if(!__fd().querySelector('section.w1-freecustom-cop290'))return {slug:slug,err:'cop290 not on page'};
  var old=[...__fd().querySelectorAll('section[data-id]')].filter(isOld);
  if(old.length!==1)return {slug:slug,err:'old footers '+old.length};
  var c=cop(old[0]),b=__cops();__yes();await __sel(c);
  var v=(await __open()).value;
  if(!v.includes('w1-freecustom-'+c)||v.includes('cop290')||!v.includes('ft-cop9'))return {slug:slug,err:'wrong module selected'};
  document.querySelector('.lp1BtnDeleteModule').click();await sl(3000);
  var a=__cops(),x=await __fcXem(slug);x.lost=b.filter(function(y){return !a.includes(y)});return x};
})();
