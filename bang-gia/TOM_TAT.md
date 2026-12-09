# BẢNG GIÁ /bang-gia-fpt – tóm tắt (cập nhật 08/12/2026)

---- COPY VÀO CHAT MỚI ----
kết nối repo. Làm bảng giá /bang-gia-fpt: quét giá 2 tỉnh [Đắk Lắk] và [Gia Lai].
Đọc trước: bang-gia/TOM_TAT.md, bang-gia/QUY_TRINH_GIA.md (không đọc lại chat cũ).
---- HẾT ----
(Xong 2 tỉnh thì sửa dòng trên sang 2 tỉnh kế tiếp.)

Gắn thư mục Mac: "viet bai tin tuc" (file tải tạm để ở `viet bai tin tuc/tam/`, vd bgf.html).

## File
- `QUY_TRINH_GIA.md` – lệnh __bgf (xem/sửa/lưu), __ghSwap, quét fpt.vn (__qg)
- `KE_HOACH.md` – kế hoạch + nhật ký 02–03/12 (ghi tiếp 1 dòng/lần làm)
- `CAU_HINH_SO_SANH.md` – cấu hình gói fpt.vn vs fptisp
- Module: `modules/bang-gia-fpt/m1-bang-gia_copN.html` (cop422, `templates/bang-gia/`) – dán bằng __ghSwap, KHÔNG __ghPut
- Dữ liệu quét: `data/gia-fptvn-<tinh>-<ngay>.json`; trang tỉnh lấy giá: `tools/dong-bo-gia.py`

## ĐANG DỞ 09/12 (Thao tạm dừng 08:16 – làm tiếp ở công ty)
Lô 4 tỉnh: Đắk Lắk, Gia Lai, Hà Tĩnh, Nghệ An (làm nối tiếp, 1 bảng duyệt chung).
- Đắk Lắk: XONG quét (14 phường + 2 xã) – 1 giá: Giga F1 205k, Sky 200k, Sky F1 210k, Sky F2 230k, F-Game 240k, Meta F1 330k, Combo Giga 220k, Combo Sky 239k, Combo Sky F1 249k, Combo Meta 339k. Chưa đưa lên /bang-gia-fpt.
- Gia Lai: ca-nhan xong 25 phường + 2 xã Gia Lai cũ, cùng giá Đắk Lắk; 5 điểm (An Bình, Hoài Nhơn, Hoài Nhơn Nam, Quy Nhơn Đông, xã AlBá) thiếu Combo Sky F1 → quét lại riêng. Còn: 2 xã Bình Định cũ (Tuy Phước, Phù Cát).
- Hà Tĩnh, Nghệ An: chưa quét.
- Kết quả gốc: localStorage `__qg_daklak`, `__qg_gialai` (tab fpt.vn trình duyệt Claude, máy Mac nhà); bản gọn: data/gia-fptvn-{dak-lak,gia-lai}-09-12.json.
- Lưu ý: __qg.loi() in cả xã "chưa quét" rất dài → lọc `.filter(x=>!/chưa quét/.test(x))`. dang-ky-wifi quét đủ mọi điểm (chậm) – chỉ cần 3 điểm mẫu.
Câu mở chat: "kết nối repo. Làm tiếp lô 4 tỉnh bảng giá (đọc mục ĐANG DỞ trong bang-gia/TOM_TAT.md)."

## Tình trạng
- 14/34 tỉnh đã duyệt giá fpt.vn: TP.HCM, Đồng Nai, Tây Ninh, An Giang N17, Cà Mau N18, Cần Thơ N19, Đồng Tháp N20, Vĩnh Long N21, Khánh Hòa N22–N25, Lâm Đồng N26–N28, Đà Nẵng N29–N30, Quảng Ngãi N31, Huế N32, Quảng Trị N33.
- 20 tỉnh còn giá cũ fptisp. N3 còn 2 tỉnh (Gia Lai, Đắk Lắk); N4, N5 còn 0 tỉnh (giữ). Nhóm mới bắt đầu từ N34; sao lưu dùng ngày mới (__bgf_bk_<ngày><chữ>).
- Thứ tự còn lại (2 tỉnh/lần): Đắk Lắk + Gia Lai → Hà Tĩnh + Nghệ An → Thanh Hóa + Ninh Bình → Hưng Yên + Hải Phòng → Quảng Ninh + Bắc Ninh → Thái Nguyên + Phú Thọ → Tuyên Quang + Lào Cai → Lạng Sơn + Cao Bằng → Sơn La + Điện Biên → Lai Châu. Hà Nội làm riêng sau cùng (kiểm kỹ cả xã).

## Cách quét (Thao chốt)
- Trình duyệt Claude, fpt.vn/internet/ca-nhan, `tools/quet-gia-fptvn.js` SHA 18291dd. Nhắc Thao bấm Cmd+Shift+B cho hiện khung trình duyệt (ẩn thì chậm/treo).
- Quét ĐỦ mọi phường + 2 xã mẫu (tỉnh sáp nhập: 2 xã mẫu cho MỖI tỉnh cũ, danh sách `data/phuong-xa-34-tinh.json`). Trang dang-ky-wifi (SKY F3, Combo SKY F1) quét mẫu 3 điểm.
- __qg.start ra 0 phường: chọn tay 1 phường trong "Chọn địa chỉ lắp đặt" + Xác nhận rồi start lại. Chậm dần/nhiều phường trống: __qg.stop(), lưu __qg.json() vào localStorage, tải lại trang, quét tiếp. Phường lỗi đọc thì quét lại riêng, không kết luận khác giá.
- Gửi bảng nhóm giá từng tỉnh cho Thao duyệt TRƯỚC khi lưu. Mỗi tỉnh 1 nhóm riêng; duyệt xong tick "đã duyệt". Sao lưu trước khi sửa, không đè chữ Thao tự sửa. Lưu xong: tải lại trình sửa kiểm, commit data/gia-fptvn-<tinh>-<ngày>.json, ghi 1 dòng KE_HOACH.md.

## Còn chờ Thao (từ 03/12 – hỏi lại xem còn không)
- Duyệt giá miền Nam + link ảnh SpeedX2/X10, LUX 800, Super 500–800.
