/* Gộp bài tin tức: 301 + gỡ 2 sitemap + bỏ danh mục + đổi link và bài liên quan ở bài khác.
   Chạy ở tab /Light1Product/ManageProduct?type=blog. Lệnh in sẵn bằng: python3 tools/bai.py gop <bài giữ> <bài cũ> [bài cũ...]
   await __gop.thu('<bài giữ>',['<bài cũ>',...])  -> chỉ xem sẽ đổi gì, KHÔNG ghi
   await __gop.chay()                             -> làm đúng bản vừa xem, tự sao lưu, tự kiểm
   await __gop.cho()                              -> còn chạy thì gọi lại tới khi hết "dang"
   Chạy lại bao nhiêu lần cũng được: việc đã xong thì bỏ qua.
   Sao lưu (localStorage): __gopBak_<slug> = JSON cả bài cũ, __soBak_<id> = bài có đổi link, __smBak_<811|863>_<nhãn> */
(function(){
var W=window,G=W.__gop={dang:null,kq:null,kh:null},sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})};
var DP=function(h){return new DOMParser().parseFromString(h,'text/html')},esc=function(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')};
var sach=function(x){return String(x||'').trim().replace(/^https?:\/\/[^/]+/,'').replace(/^\/+|\/+$/g,'')};
var ves=async function(a){var r=await fetch('/'+a+'?t='+Date.now(),{cache:'no-store'});return {ok:r.ok,http:r.status,chuyen:r.redirected,ve:decodeURIComponent(new URL(r.url).pathname).slice(1)}};
/* thay link trong thân bài + schema: href, "url"/"item"/"@id" */
G.doiLink=function(s,cu,moi){var n=0,re=new RegExp('((?:href\\s*=\\s*["\']|"(?:url|item|@id)"\\s*:\\s*")(?:https?://(?:www\\.)?fptwifishop\\.vn)?/)('+cu.slice().sort(function(a,b){return b.length-a.length}).map(esc).join('|')+')/?(?=["\'#?])','g');return {s:String(s||'').replace(re,function(m,a){n++;return a+moi}),n:n}};
G.doiLQ=function(v,bo,moi,minh){var o=[];String(v||'').split(',').filter(Boolean).forEach(function(x){if(bo.indexOf(x)>-1)x=moi;if(x&&x!==minh&&o.indexOf(x)<0)o.push(x)});return o.length?','+o.join()+',':''};
/* qua giao diện của Light trong iframe ẩn (cách đã dùng 17/12-24/12) */
G._301=async function(cu,moi){var f=document.createElement('iframe');f.style.cssText='position:fixed;left:-3000px;width:1400px;height:900px';f.src='/Light1Redirect/ManageRedirect';document.body.appendChild(f);try{for(var i=0;i<40;i++){await sl(300);try{if(f.contentDocument.readyState==='complete'&&f.contentDocument.querySelector('.mn1RedirectBtn'))break}catch(e){}}await sl(600);var w=f.contentWindow,d=f.contentDocument;w.confirm=function(t){return /thêm chuyển hướng/i.test(t)};[['.mn1OriginSource',cu],['.mn1OriginTo',moi]].forEach(function(x){var e=d.querySelector(x[0]);e.value=x[1];['input','change'].forEach(function(k){e.dispatchEvent(new Event(k,{bubbles:true}))})});d.querySelector('.mn1RedirectBtn').click();await sl(3000)}finally{f.remove()}};
var bang=async function(){var m={};DP(await (await fetch('/Light1Redirect/ManageRedirect',{cache:'no-store'})).text()).querySelectorAll('tr').forEach(function(r){var a=r.querySelectorAll('a[href]');if(a.length>1)m[sach(a[0].getAttribute('href'))]=sach(a[1].getAttribute('href'))});return m};
var chay=function(ten,fn){if(G.dang)return Promise.resolve({err:'dang chay '+G.dang+', goi __gop.cho()'});G.dang=ten;G.kq=null;(async function(){try{G.kq=await fn()}catch(e){G.kq={err:String(e&&e.stack||e).slice(0,300)}}G.dang=null})();return G.cho()};
G.cho=async function(){for(var i=0;i<50&&G.dang;i++)await sl(500);return G.dang?{dang:G.dang,buoc:G.buoc||'',tiep:'await __gop.cho()'}:G.kq};
var lap=async function(moi,cu){
  if(!W.__dc||!(W.__dc.v>=2)||!W.__smSua)return {err:'nap light-tools.js va doi-chu.js ban moi truoc'};
  moi=sach(moi);cu=[...new Set(cu.map(sach))];if(!moi||!cu.length||cu.some(function(x){return !x}))return {err:'thieu bai'};if(cu.indexOf(moi)>-1)return {err:'bai giu nam trong danh sach bai cu'};
  G.buoc='doc bai';await __dc.tai();var B=__dc.bai,by={},M=await bang();for(var id in B)by[B[id].url]=id;
  if(!Object.keys(M).length)return {err:'khong doc duoc bang chuyen huong'};
  var v=await ves(moi);if(!v.ok||v.chuyen)return {err:'bai giu /'+moi+(v.chuyen?' dang chuyen huong ve /'+v.ve:' tra '+v.http)};var idM=by[moi]||'';
  var k={moi:moi,idMoi:idM,cu:[],bai:{}},ra={giu:moi+(idM?' (id '+idM+')':' (trang dich: bo o bai lien quan, khong thay)'),cu:{}};
  for(var a of cu){if(!by[a])return {err:'/'+a+' khong phai bai viet (hoac da xoa)'};var x=await ves(a);if(x.chuyen&&x.ve!==moi)return {err:'/'+a+' dang chuyen huong ve /'+x.ve+', khac bai giu'};if(!x.chuyen&&M[a]!==undefined)return {err:'/'+a+' co trong bang chuyen huong (ve /'+M[a]+') nhung chua chay'};var o=B[by[a]];k.cu.push({slug:a,id:by[a],xong:x.chuyen,dm:+o.parentID||0});ra.cu[a]='id '+by[a]+' | 301: '+(x.chuyen?'da co':'se them')+' | danh muc: '+(+o.parentID?'se bo '+o.parentID:'da bo')}
  var idCu=k.cu.map(function(x){return x.id}),lk=0,lq=0;
  for(var id in B){if(idCu.indexOf(id)>-1)continue;var o=B[id];if(M[o.url]!==undefined)continue;var n={},s=G.doiLink(o.sub,cu,moi),c=G.doiLink(o.script,cu,moi);if(s.n)n.sub=s.s;if(c.n)n.script=c.s;lk+=s.n+c.n;
    if(o.productRelateID&&o.productRelateID.split(',').some(function(x){return idCu.indexOf(x)>-1})){n.productRelateID=G.doiLQ(o.productRelateID,idCu,idM,id);lq++}
    if(Object.keys(n).length)k.bai[id]=n}
  ra.link=lk+' link, '+lq+' o bai lien quan o '+Object.keys(k.bai).length+' bai';ra.bai=Object.keys(k.bai).map(function(i){return B[i].url});
  if(idM&&k.bai[idM]&&k.bai[idM].sub)ra.luuY='bai giu dang co link toi bai cu -> se thanh link tro ve chinh no, nen sua cau do truoc';
  ra.sitemap=await __smSua([],idCu.map(function(x){return 'blog-'+x}),null);
  ra.vong=Object.keys(M).filter(function(x){return cu.indexOf(M[x])>-1});if(!ra.vong.length)delete ra.vong;
  G.kh=k;return ra};
G.thu=function(moi,cu){G.kh=null;return chay('thu',function(){return lap(moi,cu)})};
G.chay=function(){var k=G.kh;if(!k)return Promise.resolve({err:'chay __gop.thu() truoc'});return chay('chay',async function(){
  var B=__dc.bai,ra={giu:k.moi,cu:{},loi:[]},nhan=new Date(Date.now()+252e5).toISOString().slice(0,10)+'_'+(k.idMoi||k.moi);
  try{k.cu.forEach(function(x){if(!localStorage.getItem('__gopBak_'+x.slug))localStorage.setItem('__gopBak_'+x.slug,JSON.stringify(B[x.id]))});Object.keys(k.bai).forEach(function(id){var o=B[id];localStorage.setItem('__soBak_'+id,JSON.stringify({sub:o.sub,des:o.des,md:o.metaDes,img:o.img,pr:o.productRelateID,script:o.script}))})}catch(e){return {err:'khong sao luu duoc (bo nho trinh duyet day) -> CHUA doi gi'}}
  for(var x of k.cu){G.buoc='301 '+x.slug;if(!x.xong){await G._301(x.slug,k.moi);var v;for(var i=0;i<4;i++){v=await ves(x.slug);if(v.chuyen)break;await sl(1500)}if(!v.chuyen||v.ve!==k.moi){ra.loi.push(x.slug+': 301 chua chay, bo qua bai nay');continue}x.xong=true}ra.cu[x.slug]='301 ok'}
  var du=k.cu.filter(function(x){return x.xong});if(!du.length)return Object.assign(ra,{err:'chua bai nao 301 duoc, KHONG doi gi them'});
  if(du.length<k.cu.length)return Object.assign(ra,{err:'con bai chua 301 -> chay lai __gop.thu() roi __gop.chay(); chua dung toi sitemap, danh muc, link'});
  G.buoc='sitemap';ra.sitemap=await __smSua([],du.map(function(x){return 'blog-'+x.id}),nhan);[811,863].forEach(function(i){if(/^LOI/.test(ra.sitemap[i]))ra.loi.push('sitemap '+i)});
  for(var x of du){G.buoc='danh muc '+x.slug;if(!x.dm){ra.cu[x.slug]+=', danh muc da bo';continue}var l=await __dc.luu(x.id,{parentID:0});if(l.length)ra.loi.push(x.slug+' danh muc: '+l.join(', '));else ra.cu[x.slug]+=', da bo danh muc '+x.dm}
  var ds=Object.keys(k.bai),ok=0;for(var id of ds){G.buoc='link '+(ok+1)+'/'+ds.length;
    /* bài có thể vừa được sửa sau lúc thu(): tính lại trên bản đang chạy */
    var o=await __dc.mot(id),n={},idCu=du.map(function(x){return x.id}),cu=du.map(function(x){return x.slug}),s=G.doiLink(o.sub,cu,k.moi),c=G.doiLink(o.script,cu,k.moi);if(s.n)n.sub=s.s;if(c.n)n.script=c.s;if(o.productRelateID&&o.productRelateID.split(',').some(function(y){return idCu.indexOf(y)>-1}))n.productRelateID=G.doiLQ(o.productRelateID,idCu,k.idMoi,id);
    if(!Object.keys(n).length){ok++;continue}var l=await __dc.luu(id,n);if(l.length)ra.loi.push(o.url+': '+l.join(', '));else ok++}
  ra.link='da doi '+ok+'/'+ds.length+' bai';ra.saoLuu=nhan;G.kh=null;
  if(!ra.loi.length){delete ra.loi;ra.xong=true}else ra.tiep='chay lai __gop.thu(...) roi __gop.chay(): viec da xong tu bo qua';return ra})};
})();
'gop-bai loaded';
