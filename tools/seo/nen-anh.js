/* Nen anh nang trong bai tin tuc, tu tai len kho Light va doi link. Chay o tab /Light1Product/ManageProduct?type=blog, nap tools/doi-chu.js truoc.
   await __nen.do(250)      -> tim anh > 250KB dang dung trong bai (than bai + anh dai dien), tra danh sach
   __nen.chay([n])          -> nen (JPG, rong toi da 1200, <=200KB) + tai len Files/224/<ten>-nen.jpg (n anh dau; bo trong = het). Chay nen, xem __nen.kq / __nen.xongTai
   __nen.thu()              -> gom link moi vao __dc.moi (chi anh da tai len va mo duoc)
   await __dc.ghi()         -> ghi bai
   Bo qua anh danh sach kenh (khach phong to doc chu).
   Anh goc van nam trong kho, khong xoa. Khong dong toi anh o module trang. */
(function(){
var W=window.__nen={bang:{},kq:{}},sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})};
var RE=/(\ssrc\s*=\s*|\sdata-src\s*=\s*|url\(\s*|"(?:url|image|contentUrl)"\s*:\s*)(["']|&quot;|)((?:https?:\/\/(?:www\.)?fptwifishop\.vn)?\/{0,2}Files\/[^"'<>]+?\.(?:jpe?g|png|webp))/gi;
var chuan=function(u){u=u.replace(/&amp;/g,'&').replace(/^https?:\/\/(www\.)?fptwifishop\.vn/i,'').replace(/^\/*/,'/');try{return decodeURIComponent(u)}catch(e){return u}};
var ten=function(u){return u.split('/').pop().replace(/\.\w+$/,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,60)};
W.do=async function(kb){
  kb=kb||250;if(!__dc.bai)await __dc.tai();var S={};
  for(var id in __dc.bai){var o=__dc.bai[id],s=new Set([...(o.sub||'').matchAll(RE)].map(function(m){return chuan(m[3])}));if(/^\/?Files/i.test(o.img||''))s.add(chuan(o.img));s.forEach(function(u){(S[u]=S[u]||[]).push(id)})}
  var q=Object.keys(S),n=q.length;W.bang={};var dung={};
  await Promise.all([1,2,3,4,5,6,7,8].map(async function(){while(q.length){var u=q.shift();try{var r=await fetch(encodeURI(u),{method:'HEAD'}),k=Math.round((+r.headers.get('content-length')||0)/1024);if(r.ok&&k>kb&&!/danh-sach-kenh|iptv/i.test(u)&&!/-nen\.jpg$/.test(u))W.bang[u]={kb:k,bai:S[u].length}}catch(e){}}}));
  Object.keys(W.bang).sort().forEach(function(u){var t=ten(u),i=2,x=t;while(dung[x])x=t+'-'+i++;dung[x]=1;W.bang[u].moi='/Files/224/'+x+'-nen.jpg'});
  return {tongAnh:n,nang:Object.keys(W.bang).length,mb:Math.round(Object.values(W.bang).reduce(function(a,b){return a+b.kb},0)/1024)}};
W.nen=async function(u){var im=new Image();im.src=encodeURI(u);await im.decode();for(var rong of [1200,1000,800]){var k=Math.min(1,rong/im.naturalWidth),c=document.createElement('canvas');c.width=Math.round(im.naturalWidth*k);c.height=Math.round(im.naturalHeight*k);var x=c.getContext('2d');x.imageSmoothingQuality='high';x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(im,0,0,c.width,c.height);for(var q of [.84,.76,.68]){var b=await new Promise(function(r){c.toBlob(r,'image/jpeg',q)});if(b.size<=200*1024)return b}}return b};
var co=async function(u){var r=await fetch(u+'?t='+Date.now(),{method:'HEAD',cache:'no-store'});return r.ok&&/image/.test(r.headers.get('content-type')||'image')?Math.round((+r.headers.get('content-length')||0)/1024):0};
W.taiLen=async function(files){var f=document.createElement('iframe');f.style.cssText='position:fixed;left:-3000px;width:1200px;height:900px';f.src='/Light1File/Home';document.body.appendChild(f);try{await new Promise(function(r){f.onload=r;setTimeout(r,20000)});await sl(2500);var w=f.contentWindow,i=f.contentDocument.querySelector('.mn1UploadImgBtn'),dt=new w.DataTransfer();w.alert=function(){};files.forEach(function(x){dt.items.add(new w.File([x.b],x.n,{type:'image/jpeg'}))});i.files=dt.files;i.dispatchEvent(new w.Event('change',{bubbles:true}));for(var k=0;k<30;k++){await sl(1500);if(await co('/Files/224/'+files[files.length-1].n))break}await sl(1500)}finally{f.remove()}};
W.chay=async function(n){W.xongTai=0;var L=Object.keys(W.bang).filter(function(u){return !W.kq[u]||W.kq[u].loi});if(n)L=L.slice(0,n);
  while(L.length){var lo=L.splice(0,5),fs=[];for(var u of lo){try{var b=await W.nen(u);fs.push({u:u,b:b,n:W.bang[u].moi.split('/').pop()})}catch(e){W.kq[u]={loi:'nen '+e}}}
    if(!fs.length)continue;var can=[];for(var x of fs){if(!(await co(W.bang[x.u].moi)))can.push(x)}
    try{if(can.length)await W.taiLen(can)}catch(e){W.loi=String(e)}
    for(var x of fs){var k=await co(W.bang[x.u].moi);W.kq[x.u]=k?{tu:W.bang[x.u].kb,con:k}:{loi:'tai len khong thay'}}}
  W.xongTai=1;return W.tom()};
W.tom=function(){var v=Object.values(W.kq),ok=v.filter(function(x){return x.con});return {xong:ok.length,tuKB:ok.reduce(function(a,x){return a+x.tu},0),conKB:ok.reduce(function(a,x){return a+x.con},0),loi:Object.keys(W.kq).filter(function(u){return W.kq[u].loi}).map(function(u){return u+' '+W.kq[u].loi})}};
W.thu=function(){__dc.moi={};var c=0,D=function(u){var k=W.kq[u];return k&&k.con&&k.con<k.tu?W.bang[u].moi:null};
  for(var id in __dc.bai){var o=__dc.bai[id],n={des:o.des,metaDes:o.metaDes};
    n.sub=o.sub==null?o.sub:o.sub.replace(RE,function(m,a,q,u){var t=D(chuan(u));if(!t)return m;c++;return a+q+(/^https?:/i.test(u)?'https://fptwifishop.vn':'')+t});
    if(/^\/?Files/i.test(o.img||'')){var t=D(chuan(o.img));if(t){n.img=t.slice(1);c++}}
    if(n.sub!==o.sub||n.img!==undefined)__dc.moi[id]=n}
  return {bai:Object.keys(__dc.moi).length,cho:c}};
})();
'nen loaded';
