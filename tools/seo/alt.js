/* Dien ALT cho anh thieu ALT (hoac ALT < 3 ky tu) trong bai tin tuc. Nap tools/doi-chu.js truoc.
   await __alt.thu()  -> xem truoc tung anh: ALT moi = tieu de muc (h2/h3) gan nhat phia tren, khong co thi = ten bai
   await __dc.ghi()   -> ghi */
(function(){
var W=window.__alt={};
var txt=function(h){var d=new DOMParser().parseFromString('<div>'+h+'</div>','text/html');return d.body.textContent.replace(/\s+/g,' ').trim()};
var esc=function(s){return s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;')};
W.thu=async function(){
  if(!__dc.bai)await __dc.tai();__dc.moi={};var rep=[],tong=0;
  for(var id in __dc.bai){
    var o=__dc.bai[id],s=o.sub||'',log=[];
    var n=s.replace(/<img\b[^>]*>/gi,function(m,pos){
      var a=m.match(/\salt\s*=\s*("([^"]*)"|'([^']*)')/i),cur=a?(a[2]!=null?a[2]:a[3]).trim():'';
      if(cur.length>=3)return m;
      var hs=[...s.slice(0,pos).matchAll(/<h([23])\b[^>]*>([\s\S]*?)<\/h\1>/gi)],t=hs.length?txt(hs[hs.length-1][2]):'';
      if(t.length<4)t=txt(o.name||'');t=t.replace(/^\d+[.)]\s*/,'').slice(0,120);if(!t)return m;
      tong++;log.push(t.slice(0,50));
      return a?m.replace(a[0],' alt="'+esc(t)+'"'):m.replace(/^<img/i,'<img alt="'+esc(t)+'"')});
    if(n!==s){__dc.moi[id]={sub:n,des:o.des,metaDes:o.metaDes};rep.push(id+' '+o.url.slice(0,45)+' | '+log.join(' ; '))}
  }
  return {bai:rep.length,anh:tong,mau:rep}
};
})();
