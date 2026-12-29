/* Tai anh tu repo len kho Light Files/224/. Chay o tab /Light1Product/ManageProduct?type=blog.
   await __upAnh('<sha 40 ky tu>', ['anh/tin-tuc/a.jpg', ...])  -> {xong, co:[da co san cung co byte], loi:[...]}
   Anh trung ten ma khac noi dung: KHONG ghi de, bao loi -> doi ten file. */
window.__upAnh=async function(sha,ds){
  if(!/^[0-9a-f]{40}$/.test(sha||''))return {err:'can SHA du 40 ky tu'};
  var sl=function(m){return new Promise(function(r){setTimeout(r,m)})},ten=function(p){return p.split('/').pop()};
  var dai=async function(n){var r=await fetch('/Files/224/'+n+'?t='+Date.now(),{cache:'no-store'});if(!r.ok||!/image/.test(r.headers.get('content-type')||''))return 0;return (await r.blob()).size};
  var kq={xong:[],co:[],loi:[]},can=[];
  for(var p of ds){var r=await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/'+sha+'/'+p);if(!r.ok){kq.loi.push(p+' raw '+r.status);continue}
    var b=await r.blob(),k=await dai(ten(p));if(k){(k===b.size?kq.co:kq.loi).push(ten(p)+(k===b.size?'':' trung ten, khac noi dung'));continue}
    can.push({n:ten(p),b:b})}
  if(can.length){var f=document.createElement('iframe');f.style.cssText='position:fixed;left:-3000px;width:1200px;height:900px';f.src='/Light1File/Home';document.body.appendChild(f);
    try{await new Promise(function(r){f.onload=r;setTimeout(r,20000)});await sl(2500);var w=f.contentWindow,i=f.contentDocument.querySelector('.mn1UploadImgBtn');if(!i)return {err:'khong thay o tai anh (chua dang nhap Light?)'};
      w.alert=function(){};
      for(var lo=0;lo<can.length;lo+=5){var x=can.slice(lo,lo+5),dt=new w.DataTransfer();x.forEach(function(a){dt.items.add(new w.File([a.b],a.n,{type:/png$/.test(a.n)?'image/png':/webp$/.test(a.n)?'image/webp':'image/jpeg'}))});i.files=dt.files;i.dispatchEvent(new w.Event('change',{bubbles:true}));
        for(var t=0;t<15;t++){await sl(1500);if(await dai(x[x.length-1].n))break}await sl(1000)}
    }finally{f.remove()}
    for(var a of can){(await dai(a.n)?kq.xong:kq.loi).push(a.n)}}
  return kq};
'up-anh loaded';
