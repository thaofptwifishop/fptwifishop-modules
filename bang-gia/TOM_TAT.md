# BẢNG GIÁ /bang-gia-fpt – tóm tắt (cập nhật 09/12/2026 tối)

---- COPY VÀO CHAT MỚI ----
kết nối repo. Làm bảng giá /bang-gia-fpt bằng API (__ag): làm mục "VIỆC KẾ TIẾP" trong bang-gia/TOM_TAT.md, gửi 1 bảng duyệt chung, mình duyệt xong mới lưu.
Đọc trước: bang-gia/TOM_TAT.md, bang-gia/QUY_TRINH_GIA.md mục "QUÉT BẰNG API" (không đọc lại chat cũ, không đọc mục cách quét cũ).
---- HẾT ----
(Xong lô thì sửa dòng trên sang lô kế tiếp.)

Gắn thư mục Mac: "viet bai tin tuc" (file tải tạm để ở `viet bai tin tuc/tam/`, vd bgf.html).

## VIỆC KẾ TIẾP (Thao chốt 09/12 18:14)
1. Quét API 8 tỉnh còn lại: Tuyên Quang, Lào Cai, Lạng Sơn, Cao Bằng, Sơn La, Điện Biên, Lai Châu + Hà Nội (Hà Nội đủ mọi phường/xã, xem nhóm nội/ngoại thành). Mỗi tỉnh nhóm mới từ N47, tick đã duyệt. Nhóm 2+ trong 1 tỉnh = giá riêng phường/xã (__bgf 'wards').
2. Combo Meta F1 V.VIP: Thao ĐỒNG Ý HIỆN (API: "Combo Meta F1 V.VIP (có box)", 359k ở Phú Thọ/Quảng Ninh). Điền giá API cho MỌI nhóm/tỉnh đang để "-" ở cột COMBO META F1 V.VIP → quét lại API 26 tỉnh đã duyệt (chỉ cần __ag.run, so cột này + Giga/Giga F1, báo khác biệt khác nếu có).
3. Quảng Ninh: Thao ĐỒNG Ý thêm giá riêng 3 xã Bình Liêu, Hoành Mô, Lục Hồn: Giga 190k, Giga F1 210k (nhóm mới, vd "Quảng Ninh – 3 xã có Giga"; các gói khác = N43).
4. Sky An Tâm 7 + Super Biz: Thao ĐỒNG Ý dùng giá API thay "Gọi báo giá". API 09/12: Sky An Tâm 7 1 cam 230k, từ 2 cam 245k; Sky F1/F2/F3 An Tâm 7 250k/270k/290k; Super 300/500/600/800 BIZ 450k/1.400k/2.500k/3.400k, bản Plus 750k/1.700k/2.800k/3.800k; Lux 500 800k (giá chưa VAT/chu kỳ? kiểm trường price của API trước khi điền).
   - Super Biz, LUX 500 đã có dòng trên /bang-gia-fpt → điền giá (cột Toàn quốc nếu mọi tỉnh giống nhau).
   - Sky An Tâm 7 CHƯA có dòng trên /bang-gia-fpt; trên trang tỉnh lấy từ templates/tinh/antam.json (module m2-an-tam). Đề xuất cách thêm (dòng mới trên /bang-gia-fpt hay sửa antam.json) cho Thao chọn TRƯỚC khi sửa.
   - Sau khi lưu: "đồng bộ giá" các trang tỉnh (templates/tinh/HOI_TINH.md: đổi mặc định "Sky An Tâm 7: Gọi báo giá") – làm ở chat trang tỉnh, không làm chung chat này.
5. Xong: ghi 1 dòng KE_HOACH.md, cập nhật mục Tình trạng, xoá mục VIỆC KẾ TIẾP đã làm.

## File
- `QUY_TRINH_GIA.md` – lệnh __bgf (xem/sửa/lưu), __ghSwap, quét fpt.vn (__qg)
- `KE_HOACH.md` – kế hoạch + nhật ký 02–03/12 (ghi tiếp 1 dòng/lần làm)
- `CAU_HINH_SO_SANH.md` – cấu hình gói fpt.vn vs fptisp
- Module: `modules/bang-gia-fpt/m1-bang-gia_copN.html` (cop422, `templates/bang-gia/`) – dán bằng __ghSwap, KHÔNG __ghPut
- Dữ liệu quét: `data/gia-fptvn-<tinh>-<ngay>.json`; trang tỉnh lấy giá: `tools/dong-bo-gia.py`

## Tình trạng
- 26/34 tỉnh đã duyệt giá fpt.vn: Quảng Ninh N43, Bắc Ninh N44, Thái Nguyên N45, Phú Thọ N46, Thanh Hóa N38, Ninh Bình N39, Hưng Yên N40, Hải Phòng N41+N42 (Hải Dương cũ), Đắk Lắk N34, Gia Lai N35, Hà Tĩnh N36, Nghệ An N37, TP.HCM, Đồng Nai, Tây Ninh, An Giang N17, Cà Mau N18, Cần Thơ N19, Đồng Tháp N20, Vĩnh Long N21, Khánh Hòa N22–N25, Lâm Đồng N26–N28, Đà Nẵng N29–N30, Quảng Ngãi N31, Huế N32, Quảng Trị N33.
- 8 tỉnh còn giá cũ fptisp. N1 còn 5 tỉnh, N2 còn 2 tỉnh; N3, N4, N5, N8, N10 còn 0 tỉnh (giữ). Nhóm mới bắt đầu từ N47; sao lưu dùng ngày mới (__bgf_bk_<ngày><chữ>).
- Thứ tự còn lại (2 tỉnh/lần): Tuyên Quang + Lào Cai → Lạng Sơn + Cao Bằng → Sơn La + Điện Biên → Lai Châu. Hà Nội làm riêng sau cùng (kiểm kỹ cả xã).

## Cách quét
- TỪ 09/12 TỐI: dùng API `tools/api-gia-fptvn.js` (QUY_TRINH_GIA.md mục "QUÉT BẰNG API"): mọi phường + xã, 1 tỉnh vài phút, làm được nhiều tỉnh/lô. Các dòng dưới là cách cũ (__qg), chỉ dùng khi API hỏng.

## Cách quét cũ (Thao chốt)
- Sau __qg.stop() lượt run kế tiếp bị dừng ngay (cờ treo) → kiểm status sau ~20s, run lại. Chậm dần → tải lại trang là nhanh lại.
- Từ 09/12 Thao cho làm 4 tỉnh/lô, quét NỐI TIẾP (không song song). Điểm thiếu Combo Sky F1/Sky F3 kèm 'lỗi city' trang dang-ky-wifi = lỗi đọc, không phải khác giá. Lọc __qg.loi() bỏ dòng 'chưa quét'. __qg.start báo 'no location dialog' → __qg.stop, tải lại trang, nạp lại script.
- Tab fpt.vn treo (JS timeout 45s) → navigate lại trang, nạp script, __qg.resume() rồi run phần còn lại (sessionStorage giữ kết quả). __qg.start chạy nền (.then) + chờ 30s, tránh timeout.
- Trình duyệt Claude, fpt.vn/internet/ca-nhan, `tools/quet-gia-fptvn.js` SHA 18291dd. Nhắc Thao bấm Cmd+Shift+B cho hiện khung trình duyệt (ẩn thì chậm/treo).
- Quét ĐỦ mọi phường + 2 xã mẫu (tỉnh sáp nhập: 2 xã mẫu cho MỖI tỉnh cũ, danh sách `data/phuong-xa-34-tinh.json`). Trang dang-ky-wifi (SKY F3, Combo SKY F1) quét mẫu 3 điểm.
- __qg.start ra 0 phường: chọn tay 1 phường trong "Chọn địa chỉ lắp đặt" + Xác nhận rồi start lại. Chậm dần/nhiều phường trống: __qg.stop(), lưu __qg.json() vào localStorage, tải lại trang, quét tiếp. Phường lỗi đọc thì quét lại riêng, không kết luận khác giá.
- Gửi bảng nhóm giá từng tỉnh cho Thao duyệt TRƯỚC khi lưu. Mỗi tỉnh 1 nhóm riêng; duyệt xong tick "đã duyệt". Sao lưu trước khi sửa, không đè chữ Thao tự sửa. Lưu xong: tải lại trình sửa kiểm, commit data/gia-fptvn-<tinh>-<ngày>.json, ghi 1 dòng KE_HOACH.md.

## Còn chờ Thao (từ 03/12 – hỏi lại xem còn không)
- Duyệt giá miền Nam + link ảnh SpeedX2/X10, LUX 800, Super 500–800.
