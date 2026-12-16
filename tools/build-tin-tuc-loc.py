#!/usr/bin/env python3
# python3 tools/build-tin-tuc-loc.py -> modules/tin-tuc/loc-chuyen-muc_copN.html
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
TABS=[('','Tất cả',165),('khuyen-mai','Khuyến mãi &amp; bảng giá',41),('huong-dan','Hướng dẫn &amp; sửa lỗi',58),('truyen-hinh','Truyền hình &amp; bóng đá',21),('camera','Camera',3),('doanh-nghiep','Doanh nghiệp',17),('khu-vuc','Lắp mạng theo khu vực',19)]
M='.w1-freecustom-copN '
L='.w16-bloglist.w16-bloglist-cop0'
btn='\n'.join(f'<div class="ttl__item ws1adsitem{" ws1NoDelete" if i==0 else ""}"><button class="ttl__btn{" ttl__btn--js-active" if i==0 else ""}" type="button" data-value="{k}" aria-pressed="{"true" if i==0 else "false"}"><span class="ttl__name allowedit">{t}</span><span class="ttl__num">{n}</span></button></div>' for i,(k,t,n) in enumerate(TABS))
css=f'''{M}.ttl{{width:100%;padding:2.8rem 0 0;background:rgb(255,255,255)}}
{M}.ttl__container{{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}}
{M}.ttl__list{{display:flex;flex-wrap:wrap;margin:0 -.4rem}}
{M}.ttl__item{{margin:0 .4rem .8rem}}
{M}.ttl__btn{{display:flex;align-items:center;min-height:4.4rem;padding:.6rem 1.5rem;border:.1rem solid rgb(227,230,238);border-radius:2.2rem;background:rgb(255,255,255);color:rgb(31,42,68);font-family:inherit;font-size:1.5rem;font-weight:600;line-height:1.35;cursor:pointer;box-sizing:border-box}}
{M}.ttl__btn:hover{{border-color:rgb(194,65,12);color:rgb(194,65,12)}}
{M}.ttl__btn.ttl__btn--js-active{{border-color:rgb(194,65,12);background:rgb(194,65,12);color:rgb(255,255,255)}}
{M}.ttl__num{{margin-left:.7rem;font-size:1.3rem;font-weight:400}}
{M}.ttl__more{{display:none}}
{L}{{padding-top:1.6rem}}
{L}.ttl--js-busy{{opacity:.5}}
{L}.ttl--js-on .w16-bloglist__group > .w16-bloglist__items{{display:none}}
{L}.ttl--js-on .w16-bloglist__group > .w16-bloglist__paging{{display:none}}
{L} .ttl__more{{display:block;min-height:4.8rem;margin:2.4rem auto 0;padding:.8rem 3.2rem;border:.2rem solid rgb(194,65,12);border-radius:1rem;background:rgb(255,255,255);color:rgb(194,65,12);font-family:inherit;font-size:1.5rem;font-weight:700;cursor:pointer}}
@media only screen and (min-width:992px){{
.light-main.main:has(.tts) > .w1-freecustom.w1-freecustom-cop1166{{top:0}}
.w1-freecustom-cop1166 .tts{{padding-top:1.6rem}}
}}
@media only screen and (max-width:767px){{
{M}.ttl{{padding-top:2rem}}
{M}.ttl__btn{{padding:.6rem 1.2rem;font-size:1.4rem}}
}}'''
js=r'''(function(){
var RULES=[
["khuyen-mai",/cho gia dinh va doanh nghiep/],
["camera",/camera/],
["doanh-nghiep",/doanh nghiep|super biz|biz\d|lux\d|van phong|showroom|truong hoc|quan game|cyber|phong gym|cho spa|cho pos|cua hang|quan cafe/],
["truyen-hinh",/ngoai hang anh|^(?!dang ky lap|combo).*fpt play|vtvcab|world cup|^truyen hinh|the thao|smart tv/],
["huong-dan",/tong dai|bao hong|su co|bao tri|^hotline|so dien thoai|cac loi|^loi |khac phuc|xu ly|sua loi|speedtest|do toc do|huong dan su dung|huong dan chi tiet|^cach (?!chon)|hi fpt|packet loss| la gi|hoa don|giay to|doi goi cuoc|can lam gi|bao nhieu mbps/],
["khu-vuc",/^(dang ky )?lap (mang|wifi|combo).*(binh duong|thuan an|thuan giao|di an|thu dau mot|dong nai|tan khanh|tan dong hiep|lai thieu|chung cu)|cu dan|bac tan uyen|phong tro/],
["khuyen-mai",/khuyen mai|uu dai|bang gia|gia (mang|lap|cuoc)|goi |phi |combo|gia re|speedx|bang thong|bao nhieu tien|195k|套餐|lap (dat|mang)|so sanh/]
];
var STEP=15,posts=null,wait=null,ticket=0;
function norm(s){return (s||"").replace(/&amp;/g,"&").replace(/&nbsp;/g," ").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"").replace(/đ/g,"d").replace(/\s+/g," ").trim();}
function cat(t){var n=norm(t),i;for(i=0;i<RULES.length;i++){if(RULES[i][1].test(n)){return RULES[i][0];}}return "";}
function root(){return document.querySelector(".w1-freecustom-copN .ttl");}
function list(){return document.querySelector(".w16-bloglist.w16-bloglist-cop0");}
function editing(){try{return window.top!==window&&/EditViewLight/i.test(window.top.location.href);}catch(e){return false;}}
function getPage(p){return fetch("/tin-tuc"+(p>1?"?page="+p:"")).then(function(r){if(!r.ok){throw new Error("http");}return r.text();}).then(function(t){return new DOMParser().parseFromString(t,"text/html");});}
function load(){
if(posts){return Promise.resolve(posts);}
if(wait){return wait;}
wait=getPage(1).then(function(d){
var max=1,a=d.querySelectorAll(".w16-bloglist__paging__items"),jobs=[],p;
a.forEach(function(x){max=Math.max(max,parseInt(x.textContent,10)||1);});
for(p=2;p<=Math.min(max,20);p++){jobs.push(getPage(p));}
return Promise.all(jobs).then(function(ds){
var seen={},out=[];
[d].concat(ds).forEach(function(doc){doc.querySelectorAll(".w16-bloglist__items").forEach(function(e){
var n=e.querySelector(".w16-bloglist__items__content__name"),h=n&&n.getAttribute("href");
if(!h||seen[h]){return;}
seen[h]=1;out.push({el:e,cat:cat(n.textContent)});
});});
posts=out;return out;
});
});
wait.catch(function(){wait=null;});
return wait;
}
function counts(r){r.querySelectorAll(".ttl__btn").forEach(function(b){var v=b.getAttribute("data-value"),n=v?posts.filter(function(x){return x.cat===v;}).length:posts.length;b.querySelector(".ttl__num").textContent=n;});}
function active(r,v){r.querySelectorAll(".ttl__btn").forEach(function(b){var on=b.getAttribute("data-value")===v;b.classList.toggle("ttl__btn--js-active",on);b.setAttribute("aria-pressed",on?"true":"false");});}
function clear(l){var o=l.querySelector(".ttl__result");if(o){o.remove();}l.classList.remove("ttl--js-on","ttl--js-busy");}
function row(e){
var c=document.importNode(e,true),f=c.querySelector(".w16-bloglist__items__imgbox"),i=c.querySelector(".w16-bloglist__items__imgbox__img"),s=i?i.getAttribute("src")||"":"";
if(f){f.style.backgroundImage=s.indexOf("/Files/")>-1?"url(\""+s+"\")":"none";}
return c;
}
function draw(r,l,v){
var items=posts.filter(function(x){return x.cat===v;}),box=document.createElement("div"),more=r.querySelector(".ttl__more").cloneNode(true),n=0;
clear(l);
box.className="ttl__result";
function next(){items.slice(n,n+STEP).forEach(function(x){box.insertBefore(row(x.el),more);});n+=STEP;if(n>=items.length){more.remove();}}
box.appendChild(more);
more.addEventListener("click",next);
next();
l.querySelector(".w16-bloglist__group").appendChild(box);
l.classList.add("ttl--js-on");
}
function address(v){var u=new URL(location.href);if(v){u.searchParams.set("chuyen-muc",v);}else{u.searchParams.delete("chuyen-muc");}history.replaceState(history.state,"",u.pathname+u.search+u.hash);}
function pick(v,keep){
var r=root(),l=list(),t=++ticket;
if(!r||!l){return;}
active(r,v);
if(!keep){address(v);}
if(!v){clear(l);return;}
l.classList.add("ttl--js-busy");
load().then(function(){if(t!==ticket){return;}counts(r);draw(r,l,v);}).catch(function(){if(t!==ticket){return;}clear(l);active(r,"");address("");});
}
function onClick(e){
var b=e.target.closest?e.target.closest(".w1-freecustom-copN .ttl__btn"):null;
if(!b||editing()){return;}
pick(b.getAttribute("data-value")||"");
}
function init(){
document.removeEventListener("click",onClick);
document.addEventListener("click",onClick);
var r=root(),v=new URLSearchParams(location.search).get("chuyen-muc")||"";
if(!r||editing()){return;}
if(v&&[].some.call(r.querySelectorAll(".ttl__btn"),function(b){return b.getAttribute("data-value")===v;})){pick(v,true);}
}
function destroy(){document.removeEventListener("click",onClick);var l=list();if(l){clear(l);}}
window.ttlFilter={init:init,destroy:destroy};
if(document.readyState==="loading"){document.addEventListener("DOMContentLoaded",init);}else{init();}
})();'''
html=f'''<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">
<div class="ttl"><div class="ttl__container ws1DefaultWidth">
<div class="ttl__list" role="group" aria-label="Lọc tin tức theo chuyên mục">
{btn}
</div>
<button class="ttl__more" type="button">Xem thêm bài viết</button>
</div></div>
<style>
{css}
</style>
<script>
{js}
</script>
'''
open(os.path.join(R,'modules/tin-tuc/loc-chuyen-muc_copN.html'),'w').write(html)
