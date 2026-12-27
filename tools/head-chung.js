/* Site-wide head code (/Light1Domain/ManageClientCode, box HeadCode: fonts, buttons + forms, Tag Manager, click-fraud script are all in this one box).
   Tab EditViewLight?url=thu-repo, after light-tools.js:
     await __headChung('head/_nut-form.html',SHA)          the file must be one <style id="ft...">: swaps the tag with that id, or adds it after the font block; nothing else in the box changes
     await __headChung('head/_nut-form.html',SHA,{xem:1})  compare only        {bo:1}  take the tag out again
   Reads the box back and opens 4 live pages. Box not equal to what was sent, or a page without the tag / without Tag Manager -> the old code goes back by itself.
   Code before the change: localStorage __headcode_bak_<time>.  await __headChungLui() = list, __headChungLui('<time>') = put that one back. */
(function(){
var W=window,sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})},T='/Light1Domain/ManageClientCode',O='textarea[name="HeadCode"]',N='.mn1SubmitClientCode';
var gio=function(){var d=new Date(),h=function(x){return String(x).padStart(2,'0')};return d.getFullYear()+h(d.getMonth()+1)+h(d.getDate())+'-'+h(d.getHours())+h(d.getMinutes())+h(d.getSeconds())};
var doc=async function(){var t=await (await fetch(T,{cache:'no-store'})).text(),e=new DOMParser().parseFromString(t,'text/html').querySelector(O);if(!e)throw 'khong thay o HeadCode (da dang nhap quan tri chua?)';return e.value};
var ghi=async function(moi){var f=await __khung(T,function(w){return w.document.querySelector(O)&&w.document.querySelector(N)});if(!f)throw 'khong mo duoc '+T;try{await sl(W.__nghi||1500);var w=f.contentWindow,e=w.document.querySelector(O);w.__cu=1;w.confirm=function(m){return /chắc chắn/.test(m)};e.value=moi;['input','change'].forEach(function(n){e.dispatchEvent(new w.Event(n,{bubbles:true}))});w.document.querySelector(N).click();for(var i=0;i<60;i++){await sl(500);try{if(!f.contentWindow.__cu&&f.contentDocument.readyState==='complete')break}catch(x){}}await sl(W.__nghi||800)}finally{f.remove()}};
var lech=function(a,b){var i=0;while(i<a.length&&a[i]===b[i])i++;return 'khac tu ky tu '+i+': can '+JSON.stringify(a.substr(i,50))+', that '+JSON.stringify(b.substr(i,50))};
var xemTrang=async function(the,bo){var ra={},S=W.__trangThu||['','lap-mang-fpt','lap-mang-fpt-dong-nai','tin-tuc'];for(var i=0;i<S.length;i++){var t=await (await fetch('/'+S[i]+'?t='+Date.now(),{cache:'no-store'})).text(),n=t.split(the).length-1;ra['/'+S[i]]=n===(bo?0:1)&&/gtm\.js\?id=/.test(t)?'OK':'the co '+n+' lan'+(/gtm\.js\?id=/.test(t)?'':', mat Tag Manager')}return ra};
W.__headChung=async function(path,sha,exp){exp=exp||{};var o=await __ghGet(path,sha,exp);if(o.err)return o;var the=o.code.trim(),x=the.match(/^<style id="(ft\w+)">[^<]*<\/style>$/);if(!x)return {err:'file phai la dung 1 the <style id="ft...">'};
 var cu=await doc(),re=new RegExp('\\n?<style id="'+x[1]+'">[^<]*</style>','g'),so=(cu.match(re)||[]).length,moi;if(so>1)return {err:'HeadCode dang co '+so+' the '+x[1]};
 if(exp.bo)moi=cu.replace(re,'');else if(so)moi=cu.replace(re,function(){return '\n'+the});else{var p=cu.match(/<style id="ftPhong">[\s\S]*?<\/style>(?:\s*<script>[\s\S]*?<\/script>)?/);if(!p)return {err:'khong thay khoi phong chu ftPhong'};var i=p.index+p[0].length;moi=cu.slice(0,i)+'\n'+the+cu.slice(i)}
 var tt={viec:exp.bo?'go the '+x[1]:so?'thay the '+x[1]:'them the '+x[1],truoc:cu.length,sau:moi.length};if(moi===cu)return Object.assign(tt,{xong:true,viec:'HeadCode da dung ban nay'});if(exp.xem)return tt;
 var ma=gio();localStorage.setItem('__headcode_bak_'+ma,cu);tt.banCu=ma;await ghi(moi);var lai=await doc();
 if(lai===moi){tt.trang=await xemTrang(the,exp.bo);if(Object.values(tt.trang).some(function(v){return v!=='OK'})){await fetch('/Light1NoSession/ClearCacheJS',{method:'POST'});await sl(W.__nghi||8000);tt.trang=await xemTrang(the,exp.bo)}if(Object.values(tt.trang).every(function(v){return v==='OK'}))return Object.assign(tt,{xong:true})}
 else tt.lech=lech(moi,lai);if(lai!==cu)await ghi(cu);return Object.assign(tt,{err:'chua dung nhu mong doi, da tra lai ban cu: '+((await doc())===cu?'duoc':'CHUA DUOC -> __headChungLui(\''+ma+'\')')})};
W.__headChungLui=async function(ma){var K='__headcode_bak_',L=Object.keys(localStorage).filter(function(k){return k.indexOf(K)===0}).map(function(k){return k.slice(K.length)}).sort();if(!ma)return L;var c=localStorage.getItem(K+ma);if(c===null)return {err:'khong co ban '+ma,co:L};var nay=await doc();localStorage.setItem(K+gio(),nay);if(nay!==c)await ghi(c);return {xong:(await doc())===c}};
})();
'head-chung loaded';
