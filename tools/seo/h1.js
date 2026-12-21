/* Sua "nhieu H1" trong bai tin tuc. Chay o tab /Light1Product/ManageProduct?type=blog, nap tools/doi-chu.js truoc.
   await __h1.thu()  -> xem truoc: bai nao, H1 nao bo (trung tieu de), H1 nao doi thanh H2
   await __dc.ghi()  -> ghi (doi-chu tu sao luu + kiem)
   Quy tac: H1 dau tien trong than bai, dung gan dau bai (<=140 ky tu chu truoc no), giong tieu de bai -> bo the (cop1168 von da an no).
   H1 rong -> bo. Cac H1 con lai -> H2, giu nguyen thuoc tinh va noi dung. */
(function(){
var W=window.__h1={};
var txt=function(h){var d=new DOMParser().parseFromString('<div>'+h+'</div>','text/html');return d.body.textContent.replace(/\s+/g,' ').trim()};
var words=function(t){return t.toLowerCase().split(/[\s.,:;!?|&()\/\u2013\u2014-]+/).filter(Boolean)};
var same=function(a,b){var A=words(a),B=words(b),n=0,u={};if(A.length<3||B.length<3)return false;B.forEach(function(x){if(!u[x]&&A.indexOf(x)>-1)n++;u[x]=1});return n/Math.min(A.length,Object.keys(u).length)>=0.7};
W.thu=async function(){
  if(!__dc.bai)await __dc.tai();__dc.moi={};var rep=[],bo=0,doi=0;
  for(var id in __dc.bai){
    var o=__dc.bai[id],s=o.sub||'',k=0,log=[];
    if(!/<h1[\s>]/i.test(s))continue;
    var n=s.replace(/<h1\b([^>]*)>([\s\S]*?)<\/h1>/gi,function(m,a,inner,pos){
      var t=txt(inner),first=k++===0;
      if(!t&&!/<img/i.test(inner)){bo++;log.push('BO (rong)');return ''}
      if(first&&!/<img/i.test(inner)&&same(o.name||'',t)&&txt(s.slice(0,pos)).length<=140){bo++;log.push('BO "'+t.slice(0,60)+'"');return ''}
      doi++;log.push('H2 "'+t.slice(0,60)+'"');return '<h2'+a+'>'+inner+'</h2>'});
    if(n!==s){__dc.moi[id]={sub:n,des:o.des,metaDes:o.metaDes};rep.push(id+' '+o.url.slice(0,50)+' | '+log.join(' ; '))}
  }
  return {bai:rep.length,bo:bo,doiH2:doi,mau:rep}
};
})();
