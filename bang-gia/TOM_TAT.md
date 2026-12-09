# BẢNG GIÁ /bang-gia-fpt – tóm tắt (cập nhật 08/12/2026)

---- COPY VÀO CHAT MỚI ----
kết nối repo. Làm bảng giá /bang-gia-fpt: quét giá 4 tỉnh [Tuyên Quang], [Lào Cai], [Lạng Sơn], [Cao Bằng] (nối tiếp, 1 bảng duyệt chung).
Đọc trước: bang-gia/TOM_TAT.md, bang-gia/QUY_TRINH_GIA.md mục "QUÉT BẰNG API" (không đọc lại chat cũ).
---- HẾT ----
(Xong lô thì sửa dòng trên sang lô kế tiếp.)

Gắn thư mục Mac: "viet bai tin tuc" (file tải tạm để ở `viet bai tin tuc/tam/`, vd bgf.html).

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
- Chờ Thao: có thêm Combo Meta F1 V.VIP 359k (API có, trước ẩn)? Quảng Ninh 3 xã Bình Liêu, Hoành Mô, Lục Hồn có Giga/Giga F1 → thêm giá riêng xã?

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
