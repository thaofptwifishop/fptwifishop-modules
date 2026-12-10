# BẢNG GIÁ /bang-gia-fpt – tóm tắt (cập nhật 10/12/2026 11:50)

---- COPY VÀO CHAT MỚI ----
kết nối repo. Làm bảng giá /bang-gia-fpt bằng API (__ag): làm mục "VIỆC KẾ TIẾP" trong bang-gia/TOM_TAT.md, gửi 1 bảng duyệt chung, mình duyệt xong mới lưu.
Đọc trước: bang-gia/TOM_TAT.md, bang-gia/QUY_TRINH_GIA.md mục "QUÉT BẰNG API" (không đọc lại chat cũ, không đọc mục cách quét cũ).
---- HẾT ----
(Xong lô thì sửa dòng trên sang lô kế tiếp.)

Gắn thư mục Mac: "viet bai tin tuc" (file tải tạm để ở `viet bai tin tuc/tam/`, vd bgf.html).

## VIỆC KẾ TIẾP (cập nhật 10/12 11:50)
1. lap-mang-fpt: Thao chọn GIÁ XÃ cho BD cũ (24 phường N57 vẫn để N12 trong data/tinh-ho-chi-minh.json). Đã chạy dong-bo-gia --ghi + build-lmf-geo (10/12) → còn dán cop1098 trên /lap-mang-fpt (__ghPut, SHA commit 10/12 + blob + len). Thẻ An Tâm 7 bang-gia mã "SKY AN TAM 7" (1 cam) / "SKY AN TAM 7 2CAM" khớp data.
2. Ảnh + tính năng thẻ An Tâm 7 (5 thẻ khối "Combo Internet + Camera An Tâm 7", mã SKY AN TAM 7, SKY AN TAM 7 2CAM, SKY F1/F2/F3 AN TAM 7): đang tạm ảnh Combo Sky – chờ Thao gửi ảnh → __bgf('card',...).
3. "Đồng bộ giá" trang tỉnh (templates/tinh/HOI_TINH.md) – làm ở chat trang tỉnh (Combo Meta F1, Giga, An Tâm 7, N57–N59 mới).
4. Thao chốt (10/12): Cà Mau 62 xã + Trà Vinh 3 xã API giá lạ (Giga 132/Sky 151) = lỗi API → giữ giá cũ, không sửa. Lẻ 1 xã (Công Hải, Bác Ái, Phước Hà, Hoàng Sa, Hậu Nghĩa) chưa xử lý.
5. Xong: ghi 1 dòng KE_HOACH.md, cập nhật Tình trạng, xoá mục đã làm.

## File
- `QUY_TRINH_GIA.md` – lệnh __bgf (xem/sửa/lưu), __ghSwap, quét fpt.vn (__qg)
- `KE_HOACH.md` – kế hoạch + nhật ký 02–03/12 (ghi tiếp 1 dòng/lần làm)
- `CAU_HINH_SO_SANH.md` – cấu hình gói fpt.vn vs fptisp
- Module: `modules/bang-gia-fpt/m1-bang-gia_copN.html` (cop422, `templates/bang-gia/`) – dán bằng __ghSwap, KHÔNG __ghPut
- Dữ liệu quét: `data/gia-fptvn-<tinh>-<ngay>.json`; trang tỉnh lấy giá: `tools/dong-bo-gia.py`

## Tình trạng
- 34/34 tỉnh đã duyệt giá fpt.vn (09/12 18:40). Mới nhất: N47 Tuyên Quang, N48 Lào Cai, N49 Lạng Sơn, N50 Cao Bằng, N51 Sơn La, N52 Điện Biên, N53 Lai Châu, N54/N55 Hà Nội ngoại/nội thành, N56 Quảng Ninh 3 xã có Giga.
- 10/12: quét API đủ 34 tỉnh; điền Combo Meta F1 V.VIP + Giga mọi nhóm; bỏ Combo SpeedX1 ở N6/N12/N14; N14 Sky 195; nhóm mới N57 (BD cũ 24 phường), N58 (BR-VT 9 phường có Giga), N59 (Phước Thắng, Tân Thành); khối mới "Combo Internet + Camera An Tâm 7" (5 thẻ, giá lẻ ở N6/N14/N54/N55/N58/N59 để trống = gọi báo giá).
- N1, N2, N3, N4, N5, N7, N8, N10 còn 0 tỉnh (giữ). Nhóm mới từ N60; sao lưu dùng ngày mới (__bgf_bk_<ngày><chữ>, 10/12 đã tới a).
- Nhóm riêng (giá phường/xã) KHÔNG có giá ô nào sẽ lấy giá nhóm tỉnh → nhóm mới phải điền đủ, gói không bán ghi "-".
- Super Biz, LUX 500: Toàn quốc đã đúng giá API.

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
