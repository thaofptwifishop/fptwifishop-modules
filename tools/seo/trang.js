/* Sua title / mo ta / robots / ten cua TRANG (landing, bloglist, productlist) khong can bam tay. Chay o tab bat ky cua fptwifishop.vn (da dang nhap).
   await __trang.sua([{slug:'cong-tac-vien',title:'...',des:'...',robots:'noindex,follow',ten:'...',anh:'Files/224/x.jpg'}])   (anh = og:image, KHONG co / dau)
     head:'<script type="application/ld+json">...' = ca o Ma Code Rieng (goi qua __headNhieu cua light-tools.js cho nhanh)
     loai mac dinh landing; danh muc bai viet: type:'bloglist', san pham: type:'productlist'. Chi ghi o nao co truyen vao.
   Moi trang: mo form Sua trong iframe an -> dien -> CAP NHAT -> xoa cache -> doc lai trang that, tra title/mo ta/robots dang chay.
   Ban cu: localStorage __trangBak_<slug>. KHONG gan the br vao ten. Trang con (nam long trong dong cua trang cha, vd home-1) cung chay. */
(function(){
var W=window.__trang={v:2},sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})};
var nen=function(x){return String(x||'').replace(/\s+/g,'')};
var doi=async function(fn,n){for(var i=0;i<(n||40);i++){var v;try{v=fn()}catch(e){}if(v)return v;await sl(300)}return null};
W.xem=async function(s){var r=await fetch('/'+s+'?t='+Date.now(),{cache:'no-store'}),t=await r.text(),d=new DOMParser().parseFromString(t,'text/html'),q=function(x){var e=d.querySelector(x);return e?e.getAttribute('content'):null};return {title:d.title.trim(),des:q('meta[name=description]')||'',robots:q('meta[name=robots]'),anh:q('meta[property="og:image"]')||'',h1:d.querySelectorAll('h1').length,code:d.querySelectorAll('script[type="application/ld+json"]').length,html:function(){return nen(t)}}};
var cu0=function(g){return (g('.mn1Script')||{value:''}).value};
W.mot=async function(o){
  var f=document.createElement('iframe');f.style.cssText='position:fixed;left:-3000px;width:1300px;height:900px';
  f.src='/Light1Category/ManageCategory?type='+(o.type||'landing')+'&take=300';document.body.appendChild(f);
  try{
    var tr=await doi(function(){var a=f.contentDocument.querySelector('tr[data-id] a[href="/'+o.slug+'"]');while(a&&!a.querySelector('[class*=mn1UpdateCategoryBtn],[class*="mn1Update"]'))a=a.parentElement;return a});if(!tr)return {slug:o.slug,err:'khong thay trang'};
    await sl(800);var w=f.contentWindow,d=f.contentDocument;w.confirm=function(){return true};w.alert=function(){};
    tr.querySelector('[class*="mn1Update"]').click();
    var u=await doi(function(){var e=d.querySelector('#Url');return e&&e.value.trim()===o.slug&&e});if(!u)return {slug:o.slug,err:'form khong mo'};
    await sl(700);var g=function(s){return d.querySelector(s)},M={title:'.mn1InputMetaTitle',des:'.mn1InputMetaDes',robots:'.mn1SelectRobots',ten:'#Name',anh:'#Img',head:'.mn1Script'},cu={},len=cu0(g).length;
    var truoc=await W.xem(o.slug);if(o.head!==undefined&&cu0(g)&&truoc.html().indexOf(nen(cu0(g)))<0)return {slug:o.slug,err:'o Ma Code Rieng khac trang dang chay, khong ghi'};
    for(var k in M)cu[k]=(g(M[k])||{}).value;localStorage.setItem('__trangBak_'+o.slug,JSON.stringify(cu));
    for(var k in M)if(o[k]!==undefined){var e=g(M[k]);if(!e)return {slug:o.slug,err:'thieu o '+k};e.value=o[k];if(k==='head')['input','change'].forEach(function(z){e.dispatchEvent(new w.Event(z,{bubbles:true}))});if(e.value.replace(/\r/g,'')!==o[k].replace(/\r/g,''))return {slug:o.slug,err:'khong dien duoc '+k}}
    if(g('#Url').value.trim()!==o.slug||(o.head===undefined&&cu0(g).length!==len))return {slug:o.slug,err:'form lech, khong ghi'};
    g('.mn1SubmitCreateBtn').click();await sl(3500);
    var fd=new FormData();fd.append('url','/'+o.slug);await fetch('/Light1Ads/ClearCacheByUrlJS',{method:'POST',body:fd});
    var a=await W.xem(o.slug),loi=[];if(o.title!==undefined&&a.title!==o.title)loi.push('title');if(o.des!==undefined&&a.des!==o.des)loi.push('mo ta');if(o.robots!==undefined&&(a.robots||'').replace(/\s/g,'')!==o.robots)loi.push('robots');if(o.anh!==undefined&&!a.anh.endsWith('/'+o.anh))loi.push('anh');if(o.head!==undefined){if(a.html().indexOf(nen(o.head))<0)loi.push('head')}else if(a.code!==truoc.code)loi.push('mat schema');if(a.h1!==truoc.h1)loi.push('h1');
    delete a.html;return {slug:o.slug,loi:loi,moi:a}
  }catch(x){return {slug:o.slug,err:String(x)}}finally{f.remove()}};
W.sua=async function(ds){var r=[];W.kq=r;for(var o of ds)r.push(await W.mot(o));return r};
})();
'trang loaded';
