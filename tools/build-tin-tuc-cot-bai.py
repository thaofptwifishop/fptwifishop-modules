#!/usr/bin/env python3
# python3 tools/build-tin-tuc-cot-bai.py -> modules/tin-tuc/cot-bai-viet_copN.html
import os,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
M='.w1-freecustom-copN '
D='.w47-blogdetail.w47-blogdetail-cop0'
# chay thu giao dien moi: THU='<data-productid bai>'; THU='' = bat cho moi bai
THU=''
N=(f'.light-main:has(.w47-blogdetail__first__heading__title[data-productid="{THU}"]) ' if THU else '')+D
# 'nhom': [[link, ten]...] – toi da 8 bai, trang hien 5 bai dau khac bai dang xem
BAI={
'su-co':[['mang-fpt-bi-loi-hom-nay-cach-khac-phuc-nhanh-chong','Mạng FPT bị lỗi hôm nay: cách khắc phục nhanh'],['den-modem-fpt-bao-loi-y-nghia-tung-mau','Đèn modem FPT báo lỗi: ý nghĩa từng màu'],['reset-modem-fpt-dung-cach-va-xu-ly-khi-reset-xong-mat-mang','Reset modem FPT đúng cách'],['mang-fpt-cham-phai-lam-sao','Mạng FPT chậm phải làm sao? 7 cách khắc phục'],['huong-dan-tao-yeu-cau-bao-tri-mang-fpt-qua-ung-dung-hi-fpt','Báo bảo trì mạng FPT qua ứng dụng Hi FPT'],['los-tren-wifi-la-gi-cach-khac-phuc-loi-los-nhanh-nhat','Đèn LOS là gì? Cách khắc phục lỗi LOS']],
'wifi':[['cach-doi-ten-wifi-fpt-bang-dien-thoai-may-tinh-app-hi-fpt','Cách đổi tên WiFi FPT'],['doi-mat-khau-wifi-fpt','Cách đổi mật khẩu WiFi FPT qua Hi FPT'],['cach-dang-nhap-modem-fpt-dia-chi-tai-khoan-va-mat-khau','Cách đăng nhập modem FPT'],['cach-chan-nguoi-la-dung-wifi-fpt-gioi-han-thiet-bi-truy-cap','Cách chặn người lạ dùng WiFi FPT'],['quen-mat-khau-wi-fi-phai-lam-sao-6-cach-xem-lai-nhanh','Quên mật khẩu Wi-Fi: 6 cách xem lại nhanh'],['wifi-5-vach-nhung-vao-mang-cham-vi-sao-va-cach-khac-phuc-hieu-qua','WiFi 5 vạch nhưng vào mạng chậm: vì sao?']],
'tai-khoan':[['tong-dai-fpt-lam-viec-may-gio','Tổng đài FPT làm việc đến mấy giờ?'],['cach-tra-cuu-ma-khach-hang-fpt','Cách tra cứu mã khách hàng FPT'],['cach-thanh-toan-cuoc-mang-fpt-qua-hi-fpt','Thanh toán cước mạng FPT qua Hi FPT'],['tai-hoa-don-dien-tu-fpt-bang-hi-fpt','Tải hóa đơn điện tử FPT bằng Hi FPT'],['chuyen-dia-diem-mang-fpt','Chuyển địa điểm mạng FPT: phí và thủ tục'],['chuyen-nhuong-hop-dong-fpt-thu-tuc-nhanh-gon-dung-quy-dinh','Chuyển nhượng hợp đồng FPT: giấy tờ cần chuẩn bị']],
'gia':[['wifi-fpt-gia-bao-nhieu','Mạng FPT bao nhiêu tiền 1 tháng?'],['goi-cuoc-fpt-uu-dai-lap-wifi-nhanh-gia-re','Gói cước FPT ưu đãi đang áp dụng'],['lap-mang-fpt-can-giay-to-gi','Lắp mạng FPT cần giấy tờ gì?'],['chi-phi-lap-mang-fpt-theo-tung-truong-hop','Chi phí lắp mạng FPT theo từng trường hợp'],['goi-sky-f1-f2-f3-fpt-khac-gi-nhau','Gói Sky F1, F2, F3 khác gì nhau?'],['fpt-ra-mat-goi-cuoc-speedx-wi-fi-7','FPT SpeedX: gói cước Wi-Fi 7']],
'khu-vuc':[['lap-mang-fpt-can-giay-to-gi','Lắp mạng FPT cần giấy tờ gì?'],['lap-mang-fpt-thu-dau-mot','Lắp mạng FPT Thủ Dầu Một'],['lap-mang-fpt-thuan-an','Lắp mạng FPT Thuận An'],['lap-mang-fpt-di-an','Lắp mạng FPT Dĩ An'],['lap-mang-fpt-bien-hoa','Lắp mạng FPT Biên Hòa'],['lap-mang-fpt-tan-uyen','Lắp mạng FPT Tân Uyên']],
'truyen-hinh':[['huong-dan-dang-ky-fpt-play','Hướng dẫn đăng ký FPT Play'],['goi-vvip-fpt-play','Gói V.VIP FPT Play và combo Internet'],['danh-sach-kenh-truyen-hinh-fpt-play','Danh sách kênh truyền hình FPT Play'],['dang-nhap-fpt-play-tren-tv','Đăng nhập FPT Play trên TV'],['xem-vtvcab-tren-fpt','Xem VTVcab trên FPT được không?'],['xem-ngoai-hang-anh-tren-smart-tv','Cách xem Ngoại hạng Anh trên Smart TV']],
'camera':[['lap-mang-fpt-tang-camera','Lắp mạng FPT tặng camera'],['tong-dai-camera-fpt','Tổng đài camera FPT: báo lỗi, bảo hành'],['goi-an-tam-fpt-camera','Gói An Tâm FPT Camera'],['camera-fpt-offline-upload-yeu-nguyen-nhan-cach-xu-ly','Camera FPT offline: nguyên nhân và cách xử lý'],['camera-fpt-co-bao-mat-hay-khong-co-de-bi-hack-khong-cac-truong-hop-camera-fpt-da-bi-hack','Camera FPT có bảo mật không?'],['quy-dinh-lap-camera-noi-cong-cong-nhung-dieu-can-biet','Quy định lắp camera nơi công cộng']],
'doanh-nghiep':[['internet-doanh-nghiep-fpt','Internet doanh nghiệp FPT: IP tĩnh, router riêng'],['cac-goi-mang-fpt-cho-doanh-nghiep','Các gói mạng FPT cho doanh nghiệp'],['goi-lux800-super-biz-fpt-nen-chon-goi-nao','Lux800 và Super Biz: nên chọn gói nào?'],['huong-dan-chon-goi-wifi-phu-hop-cho-quan-cafe','Chọn gói WiFi cho quán cafe'],['lap-mang-fpt-cho-cua-hang-pos-binh-duong','Lắp mạng FPT cho cửa hàng có máy POS'],['lap-mang-fpt-cho-nha-hang-quan-an-binh-duong-biz300','Lắp mạng FPT cho nhà hàng, quán ăn']],
'tuyen-dung':[['tuyen-cong-tac-vien-kinh-doanh-fpt-toan-quoc','Tuyển cộng tác viên FPT toàn quốc'],['tuyen-cong-tac-vien-kinh-doanh-fpt-hcm','Tuyển cộng tác viên FPT TP.HCM'],['tuyen-cong-tac-vien-kinh-doanh-fpt-dong-nai','Tuyển cộng tác viên FPT Đồng Nai'],['tuyen-cong-tac-vien-kinh-doanh-fpt-binh-duong','Tuyển cộng tác viên FPT Bình Dương'],['fpt-telecom-tuyen-dung-mien-nam-toan-quoc','FPT Telecom tuyển dụng toàn quốc']],
}
# o lien he: nhom -> [tieu de, mo ta, chu nut, link nut]
BAN={
'truyen-hinh':['Truyền hình FPT Play','Xem giá combo Internet và truyền hình FPT.','Xem gói truyền hình','/lap-dat-fpt-play'],
'camera':['Lắp camera FPT','Xem giá camera và gói lưu trữ FPT.','Xem giá camera','/fpt-camera'],
'doanh-nghiep':['Internet doanh nghiệp FPT','Xem các gói mạng cho công ty, cửa hàng.','Xem gói doanh nghiệp','/fpt-doanh-nghiep'],
'tuyen-dung':['Cộng tác viên FPT','Đăng ký bán hàng cùng FPT Telecom.','Đăng ký cộng tác viên','/cong-tac-vien'],
}
# xet tu tren xuong, theo duong dan bai
RULES=r'''[
["tuyen-dung",/tuyen-dung|tuyen-cong-tac-vien/],
["camera",/camera/],
["doanh-nghiep",/doanh-nghiep(?!-2025$)|super-biz|biz\d|lux\d|van-phong|showroom|truong-hoc|quan-game|phong-gym|cho-spa|cua-hang-(pos|spa|fpt)|quan-cafe|aruba|mikrotik|draytek/],
["truyen-hinh",/ngoai-hang-anh|fifa|world-cup|vtvcab|the-thao|smart-tv|^truyen-hinh|^(goi-vvip|loi|share|huong-dan-dang-ky|dang-nhap|fpt|danh-sach-kenh|xem).*fpt-play/],
["khu-vuc",/^(tong-dai|hotline)-lap|^goi-tong-dai/],
["khu-vuc",/^(dang-ky-)?lap-(mang|wifi).*(binh-duong|dong-nai|vung-tau|bien-hoa|thuan|di-an|thu-dau-mot|tan-|ben-cat|bau-bang|phu-|chung-cu|long-|nhon-trach|hoi-nghia|uyen-hung|vinh-tan|khanh-binh|thanh-phuoc|hoa-loi|thoi-hoa|dong-hoa|chanh-|binh-|dau-tieng|lac-an|hieu-liem|phuoc-|minh-thanh|tru-van-tho|an-phu|my-phuoc|lai-thieu)|cu-dan|^fpt-internet/],
["su-co",/^loi-pon/],
["tai-khoan",/tong-dai|bao-hong|hotline|so-dien-thoai|^hi-fpt|hoa-don-dien-tu|thanh-toan|dong-tien|ma-khach-hang|kiem-tra-goi-cuoc|chuyen-dia-diem|chuyen-nhuong|huy-hop-dong|khieu-nai|thay-doi-goi-cuoc|khach-hang-fpt-lau-nam|hang-xom|cuoc-fpt-tang|mang-fpt-tang-gia|diem-giao-dich|su-dung-(ung-dung-)?hi-fpt|mini-app|app-fpt-life|nang-bang-thong|f-safe/],
["wifi",/^(cach|huong-dan)-(?!chon|dang-ky|sua|khac-phuc|bao|do-)|^11-cach|doi-mat-khau|quen-mat-khau|ten-wifi|chan-nguoi-la|hack-wifi|wifi-5-vach|ket-noi-wifi|phat-wifi|di-dong|tat-wifi|^1gb|chuan-wifi|bang-tan|la-gi(?!.*loi)|^wi-?fi-[678]|wi-fi-6e|wifi-8|gpon|starlink|mesh|bat-dang-nhap/],
["su-co",/loi|cham|lag|ping|speedtest|toc-do-mang|kiem-tra-mang|khac-phuc|xu-ly|bao-tri|reset|den-modem|bo-nho-day|packet|mang-yeu/]
]'''
S0=BAI['gia'][:5]
li='\n'.join(f'<div class="tbs__post ws1adsitem{" ws1NoDelete" if i==0 else ""}"><a class="tbs__postlink ws1Link" href="/{u}"><span class="tbs__posttext allowedit">{t}</span></a></div>' for i,(u,t) in enumerate(S0))
DV=[('/internet-wifi-ca-nhan','Internet gia đình'),('/lap-dat-fpt-play','Truyền hình'),('/fpt-camera','Camera'),('/internet-wifi-cho-game-thu','Gói F-Game'),('/fpt-ra-mat-goi-cuoc-speedx-wi-fi-7','Wi-Fi 7'),('/fpt-doanh-nghiep','Doanh nghiệp'),('/khuyen-mai-lap-mang-fpt','Khuyến mãi')]
dv='\n'.join(f'<div class="tbs__item ws1adsitem{" ws1NoDelete" if i==0 else ""}"><a class="tbs__link ws1Link" href="{u}"><span class="tbs__linktext allowedit">{t}</span></a></div>' for i,(u,t) in enumerate(DV))
css=f'''{M}.tbs{{padding:0 0 3.2rem;background:rgb(255,255,255)}}
{M}.tbs__container{{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}}
{M}.tbs__card{{margin:0 0 1.6rem;padding:2rem;border:.1rem solid rgb(227,230,238);border-radius:1.6rem;background:rgb(255,255,255);box-sizing:border-box}}
{M}.tbs__card--main{{border-color:rgb(250,215,190);background:rgb(255,246,239)}}
{M}.tbs__title{{margin:0 0 .6rem;color:rgb(29,29,29);font-size:1.8rem;font-weight:700;line-height:1.4}}
{M}.tbs__text{{margin:0 0 1.4rem;color:rgb(75,85,99);font-size:1.5rem;line-height:1.6}}
{M}.tbs__btnbox{{margin:0 0 1rem}}
{M}.tbs__btn{{display:flex;align-items:center;justify-content:center;width:100%;min-height:4.8rem;padding:.8rem 1rem;border:.2rem solid rgb(194,65,12);border-radius:1rem;background:rgb(255,255,255);color:rgb(194,65,12);font-size:1.5rem;font-weight:700;line-height:1.3;text-align:center;text-decoration:none;box-sizing:border-box}}
{M}.tbs__btn--solid{{background:rgb(194,65,12);color:rgb(255,255,255)}}
{M}.tbs__btn--zalo{{border-color:rgb(42,82,201);color:rgb(42,82,201)}}
{M}.tbs__note{{margin:0;color:rgb(75,85,99);font-size:1.4rem;line-height:1.5;text-align:center}}
{M}.tbs__tel{{color:rgb(194,65,12);font-weight:700;text-decoration:none;white-space:nowrap}}
{M}.tbs__help{{display:none}}
{M}.tbs--js-help .tbs__help{{display:block}}
{M}.tbs--js-help .tbs__sale{{display:none}}
{M}.tbs__post{{border-top:.1rem solid rgb(236,238,243)}}
{M}.tbs__post:first-child{{border-top:0}}
{M}.tbs__postlink{{display:block;padding:1.1rem 0;color:rgb(31,42,68);font-size:1.5rem;font-weight:500;line-height:1.45;text-decoration:none}}
{M}.tbs__post:last-child .tbs__postlink{{padding-bottom:0}}
{M}.tbs__postlink:hover{{color:rgb(194,65,12)}}
{M}.tbs__list{{display:flex;flex-wrap:wrap;margin:.8rem -.4rem -.8rem}}
{M}.tbs__item{{margin:0 .4rem .8rem}}
{M}.tbs__link{{display:flex;align-items:center;min-height:4.4rem;padding:.6rem 1.4rem;border:.1rem solid rgb(227,230,238);border-radius:2.2rem;background:rgb(255,255,255);color:rgb(31,42,68);font-size:1.4rem;font-weight:600;line-height:1.35;text-decoration:none;box-sizing:border-box}}
{M}.tbs__link:hover{{border-color:rgb(194,65,12);color:rgb(194,65,12)}}
.light-main:has(.tbs) {D} .w47-blogdetail__second{{display:none}}
.light-main:has(.tbs) {D} .w47-blogdetail__first{{width:100%;max-width:100%}}
{D} .w47-blogdetail__first__text{{overflow-wrap:break-word}}
{D} .w47-blogdetail__first__text a{{overflow-wrap:anywhere;white-space:normal}}
{D} .w47-blogdetail__first__text iframe{{max-width:100%}}
{D} .le1tblcontent,{D} .tbs__scroll{{max-width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch}}
{D} .w47-blogdetail__first__heading__vote{{display:none}}
{D} .w47-blogdetail__first__heading__info{{position:relative;margin-bottom:1.6rem;padding:.6rem 0}}
{D} .w47-blogdetail__first__heading__info__social__icon{{display:flex;align-items:center;justify-content:center;width:4rem;height:4rem;margin-left:1rem;border-radius:50%;background:rgb(24,119,242);color:rgb(255,255,255);font-size:1.8rem;text-decoration:none}}
{D} .w47-blogdetail__first__heading__info__social__icon:hover{{color:rgb(255,255,255)}}
{D} .tbs__sharezl{{color:rgb(255,255,255);font-size:1.2rem;font-weight:700;line-height:1}}
{D} .tbs__sharemsg{{position:absolute;top:100%;right:0;z-index:1;max-width:100%;padding:.8rem 1.2rem;border-radius:.8rem;background:rgb(31,42,68);color:rgb(255,255,255);font-size:1.4rem;line-height:1.4;box-sizing:border-box}}
{N} .w47-blogdetail__first__heading__title{{width:auto;color:rgb(29,29,29);font-size:2.8rem;line-height:1.35}}
{N} .w47-blogdetail__first__text{{font-family:Poppins,sans-serif;text-align:left}}
{N} .w47-blogdetail__first__text *:not(i):not(icon):not(pre):not(code):not(kbd):not([class*="fa-"]):not(#tbs-x){{font-family:Poppins,sans-serif}}
{N} .w47-blogdetail__tableoct{{padding:1.6rem 0}}
{N} .w47-blogdetail__tableoct__group{{padding:.4rem;border:.1rem solid rgb(227,230,238);border-radius:1.2rem;background:rgb(248,249,252)}}
{N} .w47-blogdetail__tableoct__heading{{padding:.8rem 1.2rem;min-height:4.4rem;box-sizing:border-box}}
{N} .w47-blogdetail__tableoct__heading:hover{{background:rgb(248,249,252);color:rgb(194,65,12)}}
{N} .w47-blogdetail__tableoct__heading__title__icon{{color:rgb(194,65,12);font-size:1.8rem}}
{N} .w47-blogdetail__tableoct__heading__title__text{{margin-left:.8rem;font-size:1.7rem}}
{N} .w47-blogdetail__tableoct__checkbox:checked ~ .w47-blogdetail__tableoct__heading .w47-blogdetail__tableoct__heading__icon{{transform:rotate(180deg)}}
{N} .w47-blogdetail__tableoct__body{{transition:none}}
{N} .w47-blogdetail__tableoct__checkbox:checked ~ .w47-blogdetail__tableoct__body{{overflow-y:auto}}
{N} .w47-blogdetail__tableoct__body__ol{{margin:0;padding:0 0 .8rem}}
{N} .w47-blogdetail__tableoct__body__ol > .w47-blogdetail__tableoct__body__ol__text{{font-size:1.5rem}}
{N} .w47-blogdetail__tableoct__body__ol__text{{margin:0;padding:.7rem 1.2rem .7rem 3.2rem;color:rgb(31,42,68);line-height:1.5}}
{N} .w47-blogdetail__tableoct__body__ol--1__text{{margin:0;padding:.7rem 0 .7rem 1.2rem;color:rgb(75,85,99);font-size:1.4rem;line-height:1.5}}
{N} .w47-blogdetail__tableoct__body__ol__text:hover{{color:rgb(194,65,12)}}
{N} .w47-blogdetail__tableoct__body__ol__text:hover .w47-blogdetail__tableoct__body__ol--1__text{{color:rgb(75,85,99)}}
{N} .w47-blogdetail__tableoct__body__ol__text:hover .w47-blogdetail__tableoct__body__ol--1__text:hover{{color:rgb(194,65,12)}}
{N} .w47-blogdetail__tableoct__body__ol__text::after{{display:none}}
{N} .w47-blogdetail__tableoct__body__ol--1__text::after{{display:none}}
{N} .w47-blogdetail__tableoct__body__ol__text__lbl{{left:.8rem;width:2rem;text-align:center}}
{N} .tbs__dup{{display:none}}
@media only screen and (max-width:767px){{
{N} .w47-blogdetail__first__heading__title{{font-size:2.4rem}}
}}
@media only screen and (min-width:992px){{
.light-main.main:has(.tbs){{display:grid;grid-auto-flow:row dense;grid-template-columns:minmax(0,1fr) minmax(0,88rem) minmax(0,34rem) minmax(0,1fr)}}
.light-main.main:has(.tbs) > *{{grid-column:1 / -1;min-width:0}}
.light-main.main:has(.tbs) > {D}{{grid-column:2}}
.light-main.main:has(.tbs) > .w1-freecustom.w1-freecustom-copN{{grid-column:3;height:auto}}
{M}.ws1FreeCustomGroup{{height:100%}}
{M}.tbs{{height:100%;padding:2rem 0 4.8rem;box-sizing:border-box}}
{M}.tbs__container{{height:100%;padding-left:.8rem}}
{M}.tbs__card--main{{position:sticky;top:1.6rem;z-index:1;box-shadow:0 0 0 1.6rem rgb(255,255,255)}}
}}'''
js='''(function(){
var POSTS=%s;
var SALE=%s;
var RULES=%s;
var HELP={"su-co":1,"wifi":1,"tai-khoan":1};
var HELP_URL=/offline|^loi-fpt-play|^dang-nhap-fpt-play|^tong-dai-camera|camera-yeu/;
var SALE_URL=/^khach-hang-fpt-lau-nam|^1gb|starlink|gpon|^wi-?fi-[678]|^so-sanh|^wifi-the/;
function editing(){try{return window.top!==window&&/EditViewLight/i.test(window.top.location.href);}catch(e){return false;}}
function group(s){var i;for(i=0;i<RULES.length;i++){if(RULES[i][1].test(s)){return RULES[i][0];}}return "gia";}
function init(){
var r=document.querySelector(".w1-freecustom-copN .tbs");
if(!r||editing()){return;}
var s=decodeURIComponent(location.pathname).replace(/^\\/+|\\/+$/g,"").toLowerCase(),g=group(s),help=(HELP[g]&&!SALE_URL.test(s))||HELP_URL.test(s),b=SALE[g];
r.classList.toggle("tbs--js-help",!!help);
if(b&&!help){
var box=r.querySelector(".tbs__sale"),a=box.querySelector(".tbs__btn--solid");
box.querySelector(".tbs__title").textContent=b[0];
box.querySelector(".tbs__text").textContent=b[1];
a.querySelector(".tbs__btntext").textContent=b[2];
a.setAttribute("href",b[3]);
}
var l=POSTS[g].filter(function(x){return x[0].toLowerCase()!==s;});
r.querySelectorAll(".tbs__post").forEach(function(e,i){
if(!l[i]){e.style.display="none";return;}
e.querySelector(".tbs__postlink").setAttribute("href","/"+l[i][0]);
e.querySelector(".tbs__posttext").textContent=l[i][1];
});
}
function tables(){
if(editing()){return;}
document.querySelectorAll(".w47-blogdetail__first__text table").forEach(function(x){
if(x.closest(".le1tblcontent,.tbs__scroll")||x.parentElement.closest("table")){return;}
var w=document.createElement("div");
w.className="tbs__scroll";
x.parentNode.insertBefore(w,x);
w.appendChild(x);
});
}
function pad(n){return (n<10?"0":"")+Number(n);}
function dateVN(t){
var m=/^\\s*(\\d{1,2})\\/(\\d{1,2})\\/(\\d{4})\\s+(\\d{1,2}):(\\d{2})(?::\\d{2})?\\s*(AM|PM)\\s*$/i.exec(t);
if(!m){return t;}
return pad(m[2])+"/"+pad(m[1])+"/"+m[3]+" "+pad(Number(m[4])%%12+(/pm/i.test(m[6])?12:0))+":"+m[5];
}
function notice(box,t){
var n=box.querySelector(".tbs__sharemsg");
if(!n){n=document.createElement("span");n.className="tbs__sharemsg";n.setAttribute("role","status");box.appendChild(n);}
n.textContent=t;n.style.display="block";
clearTimeout(notice.t);
notice.t=setTimeout(function(){n.style.display="none";},5000);
}
function copy(t){
if(navigator.clipboard&&window.isSecureContext){return navigator.clipboard.writeText(t);}
return new Promise(function(ok,no){
var i=document.createElement("textarea"),d=false;
i.value=t;i.style.position="fixed";i.style.opacity="0";
document.body.appendChild(i);i.select();
try{d=document.execCommand("copy");}catch(e){d=false;}
i.remove();
if(d){ok();}else{no();}
});
}
function heading(){
if(editing()){return;}
var H=".w47-blogdetail__first__heading__",box=document.querySelector(H+"info");
if(!box||box.querySelector(".tbs__sharezl")){return;}
var vote=document.querySelector(H+"vote"),d=box.querySelector(H+"info__date__text"),url=location.origin+location.pathname;
if(vote){vote.remove();}
if(d){d.textContent=dateVN(d.textContent);}
box.querySelectorAll(H+"info__social__icon").forEach(function(a){
if(a.querySelector(".fa-facebook")){
a.href="https://www.facebook.com/sharer/sharer.php?u="+encodeURIComponent(url);
a.target="_blank";a.rel="noopener";
a.setAttribute("aria-label","Chia sẻ bài viết lên Facebook");
return;
}
if(!a.querySelector(".fa-youtube")){return;}
a.innerHTML='<span class="tbs__sharezl">Zalo</span>';
a.setAttribute("role","button");a.setAttribute("tabindex","0");
a.setAttribute("aria-label","Chia sẻ bài viết qua Zalo");
var run=function(){
if(navigator.share&&/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)){
navigator.share({title:document.title,url:url}).catch(function(){});
return;
}
copy(url).then(function(){notice(box,"Đã chép link bài viết. Mở Zalo rồi dán để gửi.");},function(){notice(box,"Chưa chép được link. Bạn chép ở thanh địa chỉ nhé.");});
};
a.addEventListener("click",function(e){e.preventDefault();run();});
a.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();run();}});
});
}
var TRY="@THU@";
function words(t){return t.toLowerCase().split(/[\\s.,:;!?|&()\\/\\u2013\\u2014-]+/).filter(Boolean);}
function same(a,b){
var A=words(a),B=words(b),n=0,u={};
if(A.length<3||B.length<3){return false;}
B.forEach(function(x){if(!u[x]&&A.indexOf(x)>-1){n+=1;}u[x]=1;});
return n/Math.min(A.length,Object.keys(u).length)>=0.7;
}
function layout(){
var P=".w47-blogdetail__",t=document.querySelector(P+"first__heading__title"),c=document.querySelector(P+"first__text");
if(editing()||!t||!c||(TRY&&t.getAttribute("data-productid")!==TRY)){return;}
var k=document.querySelector(P+"tableoct__checkbox");
if(k&&window.matchMedia("(max-width:767px)").matches){k.checked=false;}
var h=c.querySelector("h1"),r,p;
if(h&&!h.querySelector("img")&&same(t.textContent,h.textContent)){
r=document.createRange();r.setStart(c,0);r.setEndBefore(h);
p=r.cloneContents();
p.querySelectorAll("style,script").forEach(function(x){x.remove();});
if(p.textContent.trim().length<=140){
h.classList.add("tbs__dup");
p=h.parentElement;
if(p!==c&&p.textContent.trim()===h.textContent.trim()&&!p.querySelector("img,iframe,svg")){p.classList.add("tbs__dup");}
}
}
if(/justify/.test(c.innerHTML)){
c.querySelectorAll("p,li,div,h2,h3,h4,span").forEach(function(x){if(getComputedStyle(x).textAlign==="justify"){x.style.textAlign="left";}});
}
c.querySelectorAll('[style*="font-family"]').forEach(function(x){if(!/^(I|PRE|CODE)$/.test(x.tagName)){x.style.fontFamily="";}});
var g=group(decodeURIComponent(location.pathname).replace(/^\\/+|\\/+$/g,"").toLowerCase());
c.querySelectorAll('a[href="#"]').forEach(function(x){
var s=x.textContent;
if(/thể thao|ngoại hạng/i.test(s)||(g==="truyen-hinh"&&/đăng ký|combo/i.test(s))){x.setAttribute("href",SALE["truyen-hinh"][3]);}
else if(/đăng ký/i.test(s)){x.setAttribute("href",SALE[g]?SALE[g][3]:"/lap-mang-fpt");}
});
}
window.tbsColumn={init:init,group:group,tables:tables,heading:heading,layout:layout,dateVN:dateVN};
heading();
layout();
init();
tables();
})();'''%(json.dumps(BAI,ensure_ascii=False,separators=(',',':')),json.dumps(BAN,ensure_ascii=False,separators=(',',':')),RULES)
js=js.replace('@THU@',THU)
html=f'''<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">
<div class="tbs"><div class="tbs__container ws1DefaultWidth">
<div class="tbs__card tbs__card--main">
<div class="tbs__sale">
<p class="tbs__title ws1Name">Lắp mạng FPT</p>
<p class="tbs__text ws1Des">Xem giá và đăng ký Internet FPT tại nơi bạn ở.</p>
<div class="tbs__btnbox ws1adsitem ws1NoDelete"><a class="tbs__btn tbs__btn--solid ws1Link" href="/lap-mang-fpt"><span class="tbs__btntext allowedit">Xem giá theo khu vực</span></a></div>
<div class="tbs__btnbox ws1adsitem"><a class="tbs__btn ws1Link" href="tel:0933000870"><span class="tbs__btntext allowedit">Gọi 0933 000 870</span></a></div>
<div class="tbs__btnbox ws1adsitem"><a class="tbs__btn tbs__btn--zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="noopener"><span class="tbs__btntext allowedit">Nhắn Zalo</span></a></div>
<p class="tbs__note allowedit">7h – 23h tất cả các ngày, ngoài giờ nhắn Zalo</p>
</div>
<div class="tbs__help">
<p class="tbs__title ws1Name">Đang dùng mạng FPT?</p>
<p class="tbs__text ws1Des">Báo hỏng, hỏi cước, bảo hành: gọi tổng đài FPT, hỗ trợ 24/7.</p>
<div class="tbs__btnbox ws1adsitem ws1NoDelete"><a class="tbs__btn tbs__btn--solid ws1Link" href="tel:19006600"><span class="tbs__btntext allowedit">Gọi 1900 6600</span></a></div>
<div class="tbs__btnbox ws1adsitem"><a class="tbs__btn ws1Link" href="/huong-dan-tao-yeu-cau-bao-tri-mang-fpt-qua-ung-dung-hi-fpt"><span class="tbs__btntext allowedit">Báo hỏng qua Hi FPT</span></a></div>
<p class="tbs__note">Lắp mạng mới: <a class="tbs__tel" href="tel:0933000870">0933 000 870</a></p>
</div>
</div>
<div class="tbs__card">
<p class="tbs__title ws1Name">Bài cùng chủ đề</p>
<div class="tbs__posts">
{li}
</div>
</div>
<div class="tbs__card">
<p class="tbs__title ws1Name">Gói cước và dịch vụ FPT</p>
<div class="tbs__list">
{dv}
</div>
</div>
</div></div>
<style>
{css}
</style>
<script>
{js}
</script>
'''
open(os.path.join(R,'modules/tin-tuc/cot-bai-viet_copN.html'),'w').write(html)
