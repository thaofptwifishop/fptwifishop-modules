/* Đổi CÂU trong bài tin tức theo danh sách (nạp sau tools/doi-chu.js). Giữ nguyên mọi thẻ HTML, đổi luôn câu trùng trong schema + mô tả.
   __dcau.thu({id:["cũ => mới", "@chữ trên nút"]})  -> bản xem trước vào __dc.moi, trả về câu không khớp + lỗi. Ghi: __dc.ghi()
   § = 0933 000 870, ¤ = 1900 6600, "~cũ => mới" = thay HTML nguyên văn, "@chữ" = nút không ghi số: đổi link sang tel:19006600 */
(function(){
var N='0933[ .]?000[ .]?870',T='(?:<[^>]+>)*',esc=function(c){return c.replace(/[.*+?^${}()|[\]\\\/]/g,'\\$&')};
var rx=function(s){var o='';s=s.trim();for(var i=0;i<s.length;i++){var c=s[i],cp=s.codePointAt(i);if(cp>65535){c=String.fromCodePoint(cp);i++}
 if(/\s/.test(c)){o+='(?:\\s|&nbsp;|<[^>]+>)+'}else if(s.substr(i,9)==='1900 6600'){o+='1900 ?6600';i+=8}else if(c==='§')o+='('+N+')';else if(c==='&')o+='(?:&amp;|&)';else o+=esc(c);
 if(i<s.length-1&&!/\s/.test(c)&&!/\s/.test(s[i+1]))o+=T}return new RegExp(o,'gu')};
var part=function(raw,txt){if(txt==null)return raw;var plain=raw.replace(/<[^>]+>/g,'').replace(/&nbsp;|\s+/g,' ').replace(/&amp;/g,'&');if(plain.replace(/\s/g,'')===txt.replace(/\s/g,''))return raw;
 var lead=(raw.match(/^(?:\s|<[^>]+>)*/)||[''])[0],rest=raw.slice(lead.length),tags=(rest.match(/<[^>]+>/g)||[]).join('');
 if(/^\s*([.,;:!?)]|$)/.test(txt))lead=lead.replace(/(<[^>]+>)|\s+|&nbsp;/g,function(m,t){return t||''});var sp=/^\s/.test(txt)&&!/\s$/.test(lead)?' ':'';var r=lead+sp+txt.replace(/^\s+/,'')+tags;for(var k=0;k<4;k++)r=r.replace(/<(strong|b|em|span)(?:\s[^>]*)?><\/\1>/g,'');return r};
var one=function(h,a,b){var n=0,re=rx(a),ia=a.trim().indexOf('§'),ib=b.search(/[§¤]/);
 h=h.replace(re,function(m){n++;var sp=m.match(new RegExp(N+'(?![^<]*>)')),p=b[ib];var lit=function(x){return x.replace(/§/g,'0933 000 870').replace(/¤/g,'1900 6600')};
  if(ia>=0&&ib>=0){return part(m.slice(0,sp.index),lit(b.slice(0,ib)))+(p==='§'?sp[0]:'1900 6600')+part(m.slice(sp.index+sp[0].length),lit(b.slice(ib+1)))}
  return part(m,lit(b))});return [h,n]};
var link=function(h,nut){return h.replace(/<a\b[^>]*0933000870[^>]*>([\s\S]*?)<\/a>/g,function(m,t){var v=t.replace(/<[^>]+>/g,'').replace(/\s+/g,' ').trim(),c=/1900 ?6600/.test(v)&&!/0933/.test(v);nut.forEach(function(x){if(v.indexOf(x.t)>=0){c=true;x.n++}});
  return c?m.replace(/^<a\b[^>]*>/,function(a){return a.replace(/href="[^"]*"/,'href="tel:19006600"').replace(/\s(target|rel)="[^"]*"/g,'')}):m})};
var dem=function(h){var o={};(h.match(/<\/?[a-z0-9]+/gi)||[]).forEach(function(t){o[t]=(o[t]||0)+1});return o};
window.__dcau={thu:function(E){var miss=[],loi=[],so=0;__dc.moi={};for(var id in E){var o=__dc.bai[id];if(!o){loi.push(id+' khong co');continue}
 var n={sub:o.sub,des:o.des,metaDes:o.metaDes},nut=[];E[id].forEach(function(e){if(e[0]==='@'){nut.push({t:e.slice(1),n:0});return}
  var p=e.split(' => '),c=0;if(e[0]==='~'){var q=n.sub.split(p[0].slice(1));if(q.length<2)miss.push(id+': '+e.slice(0,60));n.sub=q.join(p[1]);so+=q.length-1;return}['sub','des','metaDes'].forEach(function(k){if(!n[k])return;var r=one(String(n[k]),p[0],p[1]);n[k]=r[0];c+=r[1]});so+=c;if(!c)miss.push(id+': '+p[0])});
 n.sub=link(n.sub,nut);nut.forEach(function(x){if(!x.n)miss.push(id+': @'+x.t)});
 var a=dem(o.sub),b=dem(n.sub);for(var t in a)if(a[t]!==(b[t]||0)&&!/^<\/?(strong|b|em|span)$/i.test(t))loi.push(id+' the '+t);['strong','b','em','span'].forEach(function(t){if((b['<'+t]||0)-(a['<'+t]||0)!==(b['</'+t]||0)-(a['</'+t]||0))loi.push(id+' lech '+t)});
 if((n.sub.match(/<a\b[^>]*>\s*<\/a>/g)||[]).length>(o.sub.match(/<a\b[^>]*>\s*<\/a>/g)||[]).length)loi.push(id+' link rong');
 (n.sub.match(/<a\b[^>]*(?:0933000870|19006600)[^>]*>[\s\S]*?<\/a>/g)||[]).forEach(function(m){var h=/19006600/.test(m.match(/^<a[^>]*>/)[0]),v=m.replace(/<[^>]+>/g,'');if(h?/0933/.test(v):/1900 ?6600/.test(v))loi.push(id+' link lech: '+v)});
 (n.sub.match(/<script[^>]*ld\+json[^>]*>([\s\S]*?)<\/script>/g)||[]).forEach(function(s,i){var j=s.replace(/^<script[^>]*>|<\/script>$/g,'');try{JSON.parse(j)}catch(x){var old=(o.sub.match(/<script[^>]*ld\+json[^>]*>([\s\S]*?)<\/script>/g)||[])[i]||'';try{JSON.parse(old.replace(/^<script[^>]*>|<\/script>$/g,''));loi.push(id+' schema hong')}catch(y){}}});
 if(n.sub!==o.sub||n.des!==o.des||n.metaDes!==o.metaDes)__dc.moi[id]=n}
 return {bai:Object.keys(__dc.moi).length,cho:so,khongKhop:miss,loi:loi}},
 con:function(ids){return ids.map(function(id){var h=(__dc.moi[id]||__dc.bai[id]).sub,d=new DOMParser().parseFromString(h,'text/html');d.querySelectorAll('script,style').forEach(function(x){x.remove()});d.querySelectorAll('p,li,td,div,h1,h2,h3,h4,summary,br').forEach(function(x){x.append(' ¦ ')});var t=d.body.textContent.replace(/\s+/g,' ');return '#'+id+' '+[...t.matchAll(new RegExp('.{0,75}'+N+'.{0,45}','g'))].map(function(m){return '\n - '+m[0]}).join('')}).join('\n')}};
})();
'doi-cau loaded';
