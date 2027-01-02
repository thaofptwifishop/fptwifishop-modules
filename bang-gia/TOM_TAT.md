# BẢNG GIÁ /bang-gia-fpt – tóm tắt (cập nhật 14/12/2026 16:30)

---- COPY VÀO CHAT MỚI ----
kết nối repo. Đọc bang-gia/TOM_TAT.md mục FTEL30. Mình đã chạy xong quet-ftel30 --tat-ca và quet-km.js FTEL30 --bao-cao (quet-gia/ket-qua-gia), đọc BAO-CAO-KM-FTEL30.txt, gửi mình bảng nhóm được giảm trước khi dán /lap-mang-fpt.
---- HẾT ----

Gắn thư mục Mac: "viet bai tin tuc" (báo cáo quét ở `quet-gia/ket-qua-gia/`, file tải tạm ở `tam/`).

## VIỆC KẾ TIẾP
- CHỜ THAO (02/01/2027, "check sau", chưa sửa gì): (1) SKY AN TAM 7 2CAM hết giá trên fpt.vn ở N41, N44–N50 → ngưng bán thì để "-"; (2) N17–N21 (miền Tây) fpt.vn hiện giá ×70% ở Combo V.VIP + Sky An Tâm 7 → tạm giữ giá gốc, chưa rõ gói camera có được giảm không.
- Đợt quét 13/12 đã xử lý xong (xem KE_HOACH 13/12 15:40). Báo cáo làm lại: giá thường + Triple 34/34 khớp.
- Lần sau: Thao chạy `quet-gia.js` / `quet-triple.js` trên Mac → Claude đọc BAO-CAO*.txt.
- An Tâm (Thao 26/12): chỉ Internet + camera, 230.000đ là gói Triple → web giữ 205.000đ (Bình Dương cũ; ô trên /bang-gia-fpt cũng đã sửa 26/12), nơi khác gọi báo giá; máy không kéo ô An Tâm từ /bang-gia-fpt nữa (`data/dong-bo-giu.json` mục `tinh`). m2-an-tam lệch repo chỉ code JS không chạy trên trang tỉnh → không cần dán riêng.
- Còn (cũ): ảnh + tính năng 5 thẻ An Tâm 7 chờ Thao gửi ảnh → __bgf('card',...). Cà Mau 62 xã + Trà Vinh 3 xã API giá lạ (10/12) = giữ giá cũ.

## FTEL30 (14/12)
- ĐÃ XONG 14/12: km-ftel30.json (60 nhóm; N13 HCM nội thành + N55 HN nội thành không giảm Combo Giga) → live /lap-mang-fpt cop1098, 34 trang tỉnh (m1-bang-gia), trang chủ cop284. Tự hết hạn sau 31/01/2027.
- Đợt KM mới / quét lại: QUY_TRINH_GIA.md mục "KHUYẾN MÃI TRÊN BẢNG GIÁ". `tools/quet-ftel30.js` cách dùng mục "QUÉT GIÁ KM FTEL30".
- km.js đã thêm thẻ tch-combo (trang chủ): cop1098 + m1 tỉnh trên trang vẫn bản cũ (chạy đúng), lần dán sau sẽ kèm.

## TRIPLE tặng cam (11/12)
- Khối "Combo Internet + Truyền hình + Camera (Triple)" trên /bang-gia-fpt: 4 thẻ TRIPLE GIGA / SKY / GIGA F1 / META AN TAM 7. ĐỦ 34 tỉnh (11/12 23:50, Thao duyệt trước). Mức: 230/249/250/349 (đa số Bắc + ĐNB), 230/249/260/349 (miền Tây, Biên Hòa N63), 230/249/240/349 + 220/239/230/339 (miền Trung/Tây Nguyên), HN nội thành 255/289/-/389, Đồng Nai 220/249/250/349. Nhóm mới chỉ cho Triple: N60–N69 (ô internet trống = kế thừa nhóm tỉnh; N62 chép N28, N66 Công Hải chép N24). Data: data/gia-fptvn-triple-33-tinh-11-12.json. Sao lưu __bgf_bk_20261211c.
- Quét: tools/api-triple-fptvn.js (__tr), SaleTeamId 31 = giá link AM thaodd3-16 – cách dùng ở QUY_TRINH_GIA.md mục "QUÉT GÓI TRIPLE". Data: data/gia-fptvn-triple-<tinh>-<dd-mm>.json. Tỉnh mới có nhóm riêng → điền đủ, gói không bán "-".
- Trang tỉnh: module Triple (m6-triple, sau khối An Tâm) có ở cả 34 trang (12/12) + /lap-mang-fpt cop1134 (sau khối internet cop74, giá đổi theo cop1098). Đổi giá Triple → như mọi giá khác: `dong-bo-tat-ca.py` (QUY_TRINH_GIA.md mục đầu).
- Sky An Tâm 7: trang tỉnh/tin tức//lap-mang-fpt giữ "Gọi báo giá" (Thao 11/12) → dong-bo-tat-ca tự bỏ qua (`data/dong-bo-giu.json` mục `tinh`).

## File
- `QUY_TRINH_GIA.md` – lệnh __bgf (xem/sửa/lưu), __ghSwap, quét fpt.vn (__qg)
- `KE_HOACH.md` – kế hoạch + nhật ký 02–03/12 (ghi tiếp 1 dòng/lần làm)
- `CAU_HINH_SO_SANH.md` – cấu hình gói fpt.vn vs fptisp
- Module: `modules/bang-gia-fpt/m1-bang-gia_copN.html` (cop422, `templates/bang-gia/`) – dán bằng __ghSwap, KHÔNG __ghPut
- Dữ liệu quét: `data/gia-fptvn-<tinh>-<ngay>.json`; trang tỉnh lấy giá: `tools/dong-bo-gia.py`

## Tình trạng
- 34/34 tỉnh đã duyệt giá fpt.vn (09/12 18:40). Mới nhất: N47 Tuyên Quang, N48 Lào Cai, N49 Lạng Sơn, N50 Cao Bằng, N51 Sơn La, N52 Điện Biên, N53 Lai Châu, N54/N55 Hà Nội ngoại/nội thành, N56 Quảng Ninh 3 xã có Giga.
- 10/12: quét API đủ 34 tỉnh; điền Combo Meta F1 V.VIP + Giga mọi nhóm; bỏ Combo SpeedX1 ở N6/N12/N14; N14 Sky 195; nhóm mới N57 (BD cũ 24 phường), N58 (BR-VT 9 phường có Giga), N59 (Phước Thắng, Tân Thành); khối mới "Combo Internet + Camera An Tâm 7" (5 thẻ, giá lẻ ở N6/N14/N54/N55/N58/N59 để trống = gọi báo giá).
- N1, N2, N3, N4, N5, N7, N8, N10 còn 0 tỉnh (giữ). Nhóm mới từ N70; sao lưu dùng ngày mới (__bgf_bk_<ngày><chữ>, 10/12 đã tới a).
- Nhóm riêng (giá phường/xã) KHÔNG có giá ô nào sẽ lấy giá nhóm tỉnh → nhóm mới phải điền đủ, gói không bán ghi "-".
- Super Biz, LUX 500: Toàn quốc đã đúng giá API.

## Cách quét
- Chính: script trên Mac (QUY_TRINH_GIA.md "QUÉT GIÁ TRÊN MAC"). Dự phòng: api-gia-fptvn.js / api-triple-fptvn.js trong trình duyệt; cách cũ __qg chỉ khi API hỏng (chi tiết QUY_TRINH_GIA.md).

## Còn chờ Thao (từ 03/12 – hỏi lại xem còn không)
- Duyệt giá miền Nam + link ảnh SpeedX2/X10, LUX 800, Super 500–800.
