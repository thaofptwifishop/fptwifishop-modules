/* Sua SEO hang loat cho bai tin tuc. Chay o tab /Light1Product/ManageProduct?type=blog, nap tools/doi-chu.js truoc.
   await __sua.thu()        -> gom MOI loi may sua duoc vao 1 lan ghi, tra bang tom tat (khong ghi)
   await __sua.thu(['link','lienquan','mota','anh','alt','null']) -> chi lam vai muc
   __sua.xem('mota')        -> xem chi tiet 1 muc (cu -> moi)
   await __dc.ghi()         -> ghi (tu sao luu, tu kiem tung bai)
   Muc: link = link trong bai tro toi trang da 301 -> doi thang ve trang dich (ca trong schema)
        lienquan = bai/san pham lien quan da 301 -> doi sang bai dich, dich khong phai bai thi bo
        mota = mo ta >170 ky tu hoac dinh the HTML -> chu thuan, cat o cuoi cau <=165
        anh = thieu anh dai dien (rong, #, null) -> anh dau tien trong bai mo duoc, khong co thi anh chung
        alt = anh thieu ALT -> tieu de muc gan nhat
   Bang 301 doc thang tu /Light1Redirect/ManageRedirect. Bai nguon da 301 thi bo qua. */
(function(){
var W=window.__sua={},DP=function(h){return new DOMParser().parseFromString(h,'text/html')};
var html=async function(u){return (await fetch(u,{cache:'no-store'})).text()};
var txt=function(h){return DP('<div>'+h+'</div>').body.textContent.replace(/\s+/g,' ').trim()};
var esc=function(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')},att=function(s){return s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;')};
var slug=function(h){return String(h||'').trim().replace(/^https?:\/\/(www\.)?fptwifishop\.vn/i,'').replace(/^\/+|\/+$/g,'')};
/* anh khong nen lam dai dien (banner goi ngung ban, anh mau, anh chup man hinh tuyen dung) */
W.anhBo=/6915e660eff1binternet-giga|\/Album\/01\/|5\.10\.57|noimage|Post 5|Screenshot|HI FPT\.PNG/i;
/* bai khong co anh nao: anh chung (rong thi og:image hong: chi con ten mien) */
W.anhChung='Files/224/lap-mang-fpt-telecom.jpg';
/* mo ta viet tay, uu tien hon cat tu dong: {'<slug>':'<mo ta>'} – gan truoc khi goi thu() */
W.tay={};
W.map301=async function(){var m={};DP(await html('/Light1Redirect/ManageRedirect')).querySelectorAll('tr').forEach(function(r){var a=r.querySelectorAll('a[href]');if(a.length<2)return;var x=slug(a[0].getAttribute('href')),y=slug(a[1].getAttribute('href'));if(x&&x!==y)m[x]=y});
  for(var k in m){var n=0;while(m[m[k]]!==undefined&&n++<5)m[k]=m[m[k]]}return m};
W.cat=function(s){s=txt(s);if(s.length<=170)return s;var c=s.match(/[^.!?]+(?:[.!?]+(?=\s|$)|[.!?](?=\S)[^.!?]*)*[.!?]*\s*/g)||[s],o='';for(var x of c){if((o+x).trim().length>165)break;o+=x}o=o.trim();if(o.length>=90)return o;
  var t=s.slice(0,163),i=Math.max(t.lastIndexOf(', '),t.lastIndexOf(' – '),t.lastIndexOf('; '));t=i>=90?t.slice(0,i):t.slice(0,t.lastIndexOf(' '));return t.replace(/[\s,;:–&-]+$/,'')+'.'};
W.thu=async function(muc){
  muc=muc||['link','lienquan','mota','anh','alt'];var co=function(x){return muc.indexOf(x)>-1};
  if(!__dc.bai)await __dc.tai();__dc.moi={};var B=__dc.bai,M=W.map=await W.map301(),L=W.log={},byUrl={},idUrl={};
  for(var id in B){byUrl[B[id].url]=id;idUrl[id]=B[id].url}
  DP(await html('/Light1Product/ManageProduct?type=product&categoryID=0&take=100')).querySelectorAll('tr[data-id]').forEach(function(r){var a=[...r.querySelectorAll('a[href]')].map(function(x){return x.getAttribute('href')}).find(function(h){return /^\/[^?/]+$/.test(h)&&!/Light1/.test(h)});if(a)idUrl[r.dataset.id]=slug(a)});
  var ks=Object.keys(M).sort(function(a,b){return b.length-a.length});if(!ks.length)return {err:'khong doc duoc bang 301'};
  var re=new RegExp('((?:href\\s*=\\s*["\']|"(?:url|item|@id)"\\s*:\\s*")(?:https?://(?:www\\.)?fptwifishop\\.vn)?/)('+ks.map(esc).join('|')+')/?(?=["\'#?])','g');
  var ghi=function(m,o,cu,moi){(L[m]=L[m]||[]).push(o.id+' '+o.url.slice(0,45)+' | '+cu+' => '+moi)},st={};
  for(var id in B){
    var o=B[id];if(M[o.url]!==undefined||/^vong-xoay/.test(o.url))continue;
    var n={sub:o.sub,des:o.des,metaDes:o.metaDes},s=o.sub||'';
    if(co('link'))s=s.replace(re,function(m,a,k){ghi('link',o,k,M[k]);return a+M[k]});
    if(co('alt'))s=s.replace(/<img\b[^>]*>/gi,function(m,p){var a=m.match(/\salt\s*=\s*("([^"]*)"|'([^']*)')/i),c=a?(a[2]!=null?a[2]:a[3]).trim():'';if(c.length>=3)return m;var h=[...s.slice(0,p).matchAll(/<h([23])\b[^>]*>([\s\S]*?)<\/h\1>/gi)],t=h.length?txt(h[h.length-1][2]):'';if(t.length<4)t=txt(o.name||'');t=t.replace(/^\d+[.)]\s*/,'').slice(0,120);if(!t)return m;ghi('alt',o,'',t.slice(0,50));return a?m.replace(a[0],function(){return ' alt="'+att(t)+'"'}):m.replace(/^<img/i,function(){return '<img alt="'+att(t)+'"'})});
    if(s!==(o.sub||''))n.sub=s;
    if(co('lienquan')&&o.productRelateID){var cu=o.productRelateID.split(',').filter(Boolean),mo=[];cu.forEach(function(x){var u=idUrl[x];if(u!==undefined&&M[u]!==undefined)x=byUrl[M[u]];if(x&&x!==id&&mo.indexOf(x)<0)mo.push(x)});
      if(mo.join()!==cu.join()){n.productRelateID=mo.length?','+mo.join()+',':'';ghi('lienquan',o,cu.length,mo.length)}}
    if(co('mota')&&o.metaDes&&(W.tay[o.url]||o.metaDes.trim().length>170||/<\w/.test(o.metaDes))){var d=W.cat(o.metaDes);if(W.tay[o.url])d=W.tay[o.url];if(d&&d!==o.metaDes){n.metaDes=d;ghi('mota',o,o.metaDes.length,d.length+' '+d)}}
    if(co('anh')&&(!/^\/?Files\//i.test(o.img||'')||/noimage/i.test(o.img))){for(var x of [...s.matchAll(/<img\b[^>]*?\ssrc\s*=\s*["']([^"']+)["']/gi)].map(function(x){return x[1]})){x=x.replace(/^https?:\/\/(www\.)?fptwifishop\.vn/i,'').replace(/^\/+/,'/').replace(/&amp;/g,'&');if(!/^\/Files\//i.test(x)||W.anhBo.test(x))continue;if(st[x]===undefined)st[x]=(await fetch(x,{method:'HEAD'})).status;if(st[x]===200){n.img=x.slice(1);break}}if(!n.img)n.img=W.anhChung;ghi('anh',o,'',n.img)}
    if(Object.keys(n).some(function(k){return n[k]!==o[k]}))__dc.moi[id]=n;
  }
  var t={bai:Object.keys(__dc.moi).length};for(var k in L)t[k]=L[k].length;return t};
W.xem=function(m,n){return (W.log[m]||[]).slice(0,n||200)};
})();
'sua loaded';
