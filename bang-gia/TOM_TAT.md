# BẢNG GIÁ /bang-gia-fpt – tóm tắt (cập nhật 13/12/2026 15:10)

---- COPY VÀO CHAT MỚI ----
kết nối repo. Đọc bang-gia/TOM_TAT.md mục "VIỆC KẾ TIẾP" (đợt quét 13/12). Làm 4 việc đã chốt: kiểm fpt.vn mục A+B, rồi sửa /bang-gia-fpt mục C+D, gửi mình bảng trước→sau trước khi lưu.
---- HẾT ----

Gắn thư mục Mac: "viet bai tin tuc" (báo cáo quét ở `quet-gia/ket-qua-gia/`, file tải tạm ở `tam/`).

## VIỆC KẾ TIẾP – đợt quét 13/12 (Thao chốt 15:07)
Quét: Thao chạy `quet-gia.js` + `quet-triple.js` trên Mac (QUY_TRINH_GIA.md mục "QUÉT GIÁ TRÊN MAC"). Đọc `ket-qua-gia/BAO-CAO.txt`, `BAO-CAO-TRIPLE.txt`; cần danh sách phường thì đọc `<tinh>.json`/`<tinh>.triple.json` bằng script nhỏ. Giá thường 33/34 khớp (đã bỏ qua: An Tâm 7 bảng trống, Giga lẻ ngưng bán, Hoàng Sa, ĐN Sky F3 ~ – xem tools/quet-gia-bo-qua.json).
A. KIỂM fpt.vn – Khánh Hòa: Xã Công Hải (N66) API lệch gần hết (Sky 190→200, Sky F1 220→210, FGAME 250→240, Meta F1 270→330, Meta 250→không bán, Combo Sky F1 259→249, Combo Meta F1 359→349, An Tâm…); Xã Bác Ái + Phước Hà (N24) API có Sky F2 230, bảng "-".
B. KIỂM link AM (fpt.vn/sale/thaodd3-16) 1–2 tỉnh: Triple API rẻ hơn bảng đúng 10k cả 4 gói ở 12 tỉnh: Bắc Ninh, Phú Thọ, An Giang, Vĩnh Long, Đồng Tháp, Thái Nguyên, Cần Thơ, Tuyên Quang, Cao Bằng, Lạng Sơn, Lào Cai, Cà Mau (vd N44: 230/249/250/349 → 220/239/240/339; miền Tây Giga F1 260→250). Đúng → sửa cả 12 (hỏi Thao trước).
C. Đồng Nai: chuyển Xã Nhơn Trạch, Trảng Bom, Trị An từ N6 sang N63 (Triple 230/260 như N63; giá thường 2 nhóm giống nhau) – Thao đồng ý.
D. HCM N15 (Xã Thạnh An): TRIPLE GIGA F1 AN TAM 7 250→260 – Thao đồng ý.
Sau khi lưu: đồng bộ giá (trang tỉnh / tin tức / /lap-mang-fpt) như QUY_TRINH_GIA.md; ghi 1 dòng KE_HOACH.md; xoá mục đã xong.
- Còn (cũ): ảnh + tính năng 5 thẻ An Tâm 7 chờ Thao gửi ảnh → __bgf('card',...). Cà Mau 62 xã + Trà Vinh 3 xã API giá lạ (10/12) = giữ giá cũ.

## TRIPLE tặng cam (11/12)
- Khối "Combo Internet + Truyền hình + Camera (Triple)" trên /bang-gia-fpt: 4 thẻ TRIPLE GIGA / SKY / GIGA F1 / META AN TAM 7. ĐỦ 34 tỉnh (11/12 23:50, Thao duyệt trước). Mức: 230/249/250/349 (đa số Bắc + ĐNB), 230/249/260/349 (miền Tây, Biên Hòa N63), 230/249/240/349 + 220/239/230/339 (miền Trung/Tây Nguyên), HN nội thành 255/289/-/389, Đồng Nai 220/249/250/349. Nhóm mới chỉ cho Triple: N60–N69 (ô internet trống = kế thừa nhóm tỉnh; N62 chép N28, N66 Công Hải chép N24). Data: data/gia-fptvn-triple-33-tinh-11-12.json. Sao lưu __bgf_bk_20261211c.
- Quét: tools/api-triple-fptvn.js (__tr), SaleTeamId 31 = giá link AM thaodd3-16 – cách dùng ở QUY_TRINH_GIA.md mục "QUÉT GÓI TRIPLE". Data: data/gia-fptvn-triple-<tinh>-<dd-mm>.json. Tỉnh mới có nhóm riêng → điền đủ, gói không bán "-".
- Trang tỉnh: module Triple (m6-triple, sau khối An Tâm) có ở cả 34 trang (12/12) + /lap-mang-fpt cop1134 (sau khối internet cop74, giá đổi theo cop1098). Đổi giá Triple → `python3 tools/triple-tinh.py --nguon bgf.html` → tinh.py → dán m6 (tỉnh có tách nhóm: dán thêm m1/m2/m4) → dong-bo-geo.sh.
- Sky An Tâm 7: trang tỉnh/tin tức//lap-mang-fpt giữ "Gọi báo giá" (Thao 11/12) → dong-bo-tat-ca sẽ kéo giá An Tâm sang 31 tỉnh: KHÔNG dán phần đó.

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
