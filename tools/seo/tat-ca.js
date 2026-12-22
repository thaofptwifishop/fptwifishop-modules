/* KHAM + SUA SEO TOAN SITE bang 1 lenh. Chay o tab /Light1Product/ManageProduct?type=blog:
   (0,eval)(await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/seo/tat-ca.js')).text()); await __seo.nap('<SHA>')
   __seo.kham()      -> chay nen ~4 phut, xem JSON.stringify(__seo.tom()): loi may sua duoc (sua, nen) + loi trang (quet)
   __seo.sua()       -> ghi loi may sua duoc trong bai (link 301, bai lien quan, mo ta, anh dai dien, ALT). Mo ta moi: doc __sua.xem('mota') TRUOC
   __seo.nenAnh()    -> nen anh >250KB, tai len kho, doi link trong bai (khoang 2 giay/anh)
   Ket qua o __seo.kq; loi ghi 'http 500' = Light qua tai, chay lai la duoc. */
(function(){
var W=window.__seo={kq:{},buoc:'chua chay'},G='https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/';
W.nap=async function(sha){for(var f of ['doi-chu.js','seo/sua.js','seo/nen-anh.js','seo/quet.js','seo/trang.js']){var r=await fetch(G+sha+'/tools/'+f);if(!r.ok)return 'khong tai duoc '+f;(0,eval)(await r.text())}return 'ok'};
var nen=function(ten,fn){W.buoc=ten+'...';(async function(){try{await fn();W.buoc=ten+' xong'}catch(e){W.buoc=ten+' LOI '+e}})();return 'dang chay nen, xem __seo.tom()'};
var ghi=async function(){var r=await __dc.ghi();if(Object.keys(r.loi).length)r=await __dc.ghi();return r};
W.kham=function(){return nen('kham',async function(){__dc.bai=null;W.kq.sua=await __sua.thu();W.kq.nen=await __nen.do(250);var q=await __quet.chay();W.kq.quet={trang:q.trang,dem:q.dem,chuyen:q.chuyen,loi:q.loi}})};
W.sua=function(){return nen('sua',async function(){await __sua.thu();W.kq.ghiSua=await ghi();W.kq.sua=await __sua.thu()})};
W.nenAnh=function(){return nen('nenAnh',async function(){W.kq.nen=await __nen.do(250);W.kq.taiLen=await __nen.chay();__nen.thu();W.kq.ghiNen=await ghi();W.kq.nen=await __nen.do(250)})};
W.tom=function(){return {buoc:W.buoc,kq:W.kq}};
})();
'tat-ca loaded';
