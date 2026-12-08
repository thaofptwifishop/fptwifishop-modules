# QUY TRÌNH CẬP NHẬT GIÁ /bang-gia-fpt (API, từ 02/12/2026)

Thao gửi giá / ảnh / cấu hình (chat / ảnh / Excel / câu ngắn) → Claude mở trình sửa EditViewLight?url=bang-gia-fpt (trình duyệt Claude), nạp light-tools, gọi lệnh, đưa bảng trước→sau, rồi `await __bgfSave()`.
Chỉ đổi đúng ô được gọi – phần Thao sửa tay giữ nguyên.

## Nạp công cụ (mỗi lần mở trình sửa)
c=await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/light-tools.js')).text(); localStorage.setItem('__lt',c); eval(c)

## Xem (ít token)
- __bgf('export')            → bảng giá TSV: Mã gói × Toàn quốc / N1..N12
- __bgf('export','nhom')     → mã nhóm, tên, số tỉnh
- __bgf('export','tinh')     → tỉnh, nhóm, đã duyệt (x), số phường/xã
- __bgf('export','rieng','ho-chi-minh') → giá riêng phường/xã của 1 tỉnh

## Sửa
- Giá: __bgf('set','SKY F1','N9','210k')   ('' = bỏ giá; 'all' / 'Toàn quốc' = giá toàn quốc)
- Nhiều giá 1 lần: __bgf('set',[['GIGA','N12','200000'],['SKY','N12','215k']])
- Nhóm: __bgf('group','N12','HCM xã ngoại thành')   (có thì đổi tên, chưa có thì thêm)
- Tỉnh: __bgf('province','dong-nai','N6',true)   (nhóm; true = đã duyệt, false = chưa duyệt; bỏ trống = giữ)
- Giá riêng phường/xã: __bgf('wards','ho-chi-minh','N12',['Phường Bến Cát','Xã Bàu Bàng'],'set')
  'set' = thay danh sách · 'add' = thêm · 'del' = bỏ. Tên gõ không dấu / bỏ chữ Phường/Xã vẫn nhận.
  Phường/xã đang ở giá riêng khác của tỉnh sẽ tự chuyển sang nhóm mới; giá riêng rỗng tự xoá.
  Sai tên → báo "khongThay", không sửa gì.
- Ảnh / cấu hình gói: __bgf('card','SKY',{img:'/Files/224/tin-tuc/bang-gia-sky.webp',alt:'...',feats:['dòng 1','dòng 2']})  (thêm được name, tagline, badge, unit, down, up; nhiều gói: __bgf('card',[[goi,{...}],...]))
- LƯU: chọn module (bấm vào module) → await __bgfSave()   — __save() thường KHÔNG giữ thay đổi từ API (đã thử 02/12).

## Sửa code module mà GIỮ dữ liệu
await __ghSwap('cop422','modules/bang-gia-fpt/m1-bang-gia_copN.html','<SHA>',{blob:'8 ký tự',dry:1}) → bỏ dry để dán (chỉ thay <style> + <script>, tự đổi copN, tự lưu). Sau đó tải lại trình sửa.
KHÔNG dùng __ghPut cho trang này (đè mất giá Thao nhập). Bản lưu dự phòng trước khi dán: localStorage '__bgf_bak_0212' (trình duyệt Claude).

## Quét giá fpt.vn tự động (từ 03/12/2026) – tools/quet-gia-fptvn.js
Thao nói "quét giá tỉnh X" → Claude:
1. Mở fpt.vn/internet/ca-nhan (trình duyệt Claude), nạp script theo SHA:
   c=await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/quet-gia-fptvn.js  (bản chạy được: 18291dd)')).text(); eval(c)
2. await __qg.start('Tên tỉnh đúng như trên fpt.vn') → số phường/xã
3. __qg.run() chạy nền (dừng: __qg.stop(); quét lại mà đọc trống/ít gói hơn thì giữ kết quả cũ – từ 18291dd) (~15 giây/phường cho cả 2 trang; tự thử lại 3 lần phường lỗi/thiếu gói). Theo dõi: __qg.status()
4. Xong: __qg.loi() (còn lỗi thì kiểm tay), __qg.groups() → bảng nhóm giá + danh sách phường mỗi nhóm
5. Gửi Thao bảng nhóm để duyệt → tạo/sửa nhóm trên /bang-gia-fpt bằng __bgf (nhóm đông nhất = giá tỉnh, nhóm khác = giá riêng phường/xã) → sao lưu trước → __bgfSave
6. Lưu __qg.json() vào repo data/gia-fptvn-<tinh>-<ngay>.json
Lưu ý: script dựa vào giao diện fpt.vn – fpt.vn đổi giao diện thì phải sửa script. Không có API giá; script chọn phường trên trang rồi đọc giá khách thấy.
- Giới hạn fpt.vn (03/12 14:30): sau ~1 giờ quét liên tục (~400 lần tải trang), trang /internet/ca-nhan ngừng hiện giá cho MỌI phường (kể cả phường trước đó chạy được), trang /dang-ky-wifi vẫn chạy. Có thể fpt.vn tạm chặn. Script nay nghỉ 2 giây giữa mỗi phường và tự dừng khi 4 phường liền không có giá. Mỗi lần nên quét 1 tỉnh rồi nghỉ.
- QUY TẮC GIÁ (Thao chốt 03/12 14:17, sửa 03/12 15:00 sau Tây Ninh): chỉ TP.HCM cũ có giá khác theo phường nội/ngoại thành. Các tỉnh khác: XÃ cùng 1 giá → quét mẫu 2 xã; PHƯỜNG có thể khác nhau (Tây Ninh: 6/14 phường SKY 200k thay vì 190k) → QUÉT ĐỦ MỌI PHƯỜNG. Lệnh: __qg.run({wards:[...__qg.wards.map(w=>w.name||w).filter(n=>/^Phường/.test(n)), ...__qg.mau().filter(n=>!/^Phường/.test(n))]}). Nhóm đông nhất = giá tỉnh, nhóm khác = giá riêng phường. HÀ NỘI: kiểm kỹ cả xã – làm sau.
