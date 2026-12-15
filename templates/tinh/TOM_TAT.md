# TRANG TỈNH /lap-mang-fpt-<tinh> – tóm tắt (cập nhật 09/12/2026)

---- COPY TỪ ĐÂY VÀO CHAT MỚI ----
kết nối repo. Làm lô trang tỉnh /lap-mang-fpt-<tinh>.
Đọc trước: templates/tinh/TOM_TAT.md, templates/tinh/HOI_TINH.md (không đọc lại chat cũ).
Mỗi tỉnh 1 dòng (đã nhân bản trang trong Light, hoặc bảo Claude tự nhân bản):
- <Tỉnh> | https://fptwifishop.vn/EditViewLight?url=lap-mang-fpt-<tinh> | 1. vùng mặc định <…> 2. lắp <trong ngày / 24h / hẹn lịch> 3. FAQ riêng <…>
---- HẾT ----

Gắn thư mục Mac: "viet bai tin tuc" (file tải tạm ở `viet bai tin tuc/tam/`, vd bgf.html tải bằng curl trên Mac vì cloud không tải được fptwifishop.vn).
Chi tiết đã chốt, code từng module, trạng thái từng trang: `CHI_TIET.md` (chỉ mở khi cần). Việc đã xong: `NHAT_KY.md`.

## Đã xong – 34/34 trang
tuyen-quang, lao-cai, lang-son, cao-bang, son-la, dien-bien, lai-chau, ha-noi (09/12, hen_lich; Hà Nội 2 nhóm: mặc định N54 ngoại thành, 48 phường N55 nội thành), quang-ninh, bac-ninh, thai-nguyen, phu-tho (09/12), thanh-hoa, ninh-binh, hung-yen, hai-phong (09/12), dak-lak, gia-lai, ha-tinh, nghe-an (09/12), ho-chi-minh, dong-nai, lam-dong, tay-ninh, can-tho, an-giang, ca-mau, dong-thap, vinh-long, da-nang, hue, khanh-hoa, quang-ngai, quang-tri. `trang-tinh.py` khớp hết module, title, mô tả, FAQ.
- Đủ 34 tỉnh. Đồng bộ giá đợt 10/12 xong (NHAT_KY).

## Quy trình nhanh (chi tiết `HOI_TINH.md`)
Phiếu 3 câu → `tao-data.py` (data từ /bang-gia-fpt + CSV tỉnh cũ) → viết ô `seo` → `tinh.py <tinh>` → `__dang` → `__quanTri` + `__headTinh` (metatitle/mô tả/head) → `trang-tinh.py` chạy trên Mac. Thao chỉ: trả lời 3 câu, (nhân bản trang), up og:image.

## Quy tắc chốt (chính – đủ hơn ở CHI_TIET.md)
- Schema head + FAQ: Thao duyệt sẵn → sinh xong dán luôn.
- Giá ghi thẳng vào trang, KHÔNG tải sống từ /bang-gia-fpt; đổi giá → "đồng bộ giá <tỉnh>" (`dong-bo-gia.py` → `--ghi` → build → dán) → LUÔN chạy tiếp `bash tools/dong-bo-geo.sh` + dán cop1098 /lap-mang-fpt nếu script báo (Claude tự làm, Thao không phải nhớ). Gói không bán thì ẩn; thiếu giá → "Gọi báo giá".
- Phí hoà mạng 300.000đ (Wi-Fi 7: 750.000đ); hotline 0933 000 870 = "Hotline tư vấn", KHÔNG "tổng đài"; sự thật chung ở `data/chung.json`.
- Trang tỉnh chưa chạy Ads → chữ theo SEO. Không đưa link Font Awesome vào module. Làm 1 module/lần khi sửa giao diện; không tự quyết giao diện mới.
- Footer 34 trang tỉnh = module dùng chung cop290 (trang chủ, adsID 1192274): sửa 1 nơi ở trang chủ. /lap-mang-fpt dùng cop107 riêng → sửa thêm ở đó. Nhân bản trang KHÔNG mang footer chung → gán thêm: `__fcGan(slug,id)` nếu còn footer cũ, hoặc AddShareModule. Module riêng trước footer phải có vị trí < 13. KHÔNG bấm xoá cop290 ở trang tỉnh.
- Wi-Fi 7: tỉnh nào làm thì kiểm fpt.vn có bán chưa.

## Còn chờ Thao
1. og:image cả 34 trang (ô Img trang nhân bản đang chứa chữ "Light1Category/ManageCategory" → chọn ảnh lại).
2. Metatitle: /lap-mang-fpt-ho-chi-minh đang chữ thường "Lắp mạng fpt hồ chí minh"; Lâm Đồng không dấu + meta description = `mo_ta`.
3. Miền Trung (Đà Nẵng, Huế, Khánh Hoà, Quảng Ngãi, Quảng Trị): Claude đặt `--lap hen_lich` (không cam kết trong ngày) – Thao xác nhận đúng chưa. Đà Nẵng: xem lại N29/Hoàng Sa (Thao: để sau). (Đắk Lắk, Gia Lai, Hà Tĩnh, Nghệ An, Thanh Hóa, Ninh Bình, Hưng Yên, Hải Phòng, Quảng Ninh, Bắc Ninh, Thái Nguyên, Phú Thọ: Thao chốt hen_lich 09/12.)
4. Ảnh Internet Lux 800 → thêm `img` vào cards.json → build → dán.
5. Cách kiểm "fpt.vn có bán Wi-Fi 7" cho tỉnh khác (dữ liệu 04/12 ở CHI_TIET.md "Việc tiếp theo").
6. Khối "Khu vực khác" (link chéo trang tỉnh): chờ mẫu giao diện; dữ liệu sẵn `python3 tools/trang.py khu-vuc <tinh>`.
7. Sitemap thiếu các trang tỉnh (quét 05/12) → Thao kiểm cài đặt sitemap trong Light.
8. Gửi thử 1 form Zalo/Gọi/Bé AI sau khi chọn phường xem mail có dòng tinhthanh.
9. (Thao: để sau, 10/12) HCM mục Vũng Tàu: 9 phường N58 giá thật SKY 205 (trang đang 195 theo N14) + N59; N57 đã bỏ (lỗi API). Thêm thẻ Combo Meta F1 V.VIP, Combo Giga F1 (Giga/Giga F1 lẻ đã ngưng bán – Thao 13/12, không thêm), Sky F1/F2/F3 An Tâm 7 (chưa có thẻ trên trang tỉnh).
11. Đồng bộ giá: Sky An Tâm 7 các tỉnh giữ "Gọi báo giá" (Thao 11/12) – đừng dán m2-an-tam tỉnh khác.
10. Quảng Ninh: dong-bo-gia báo 3 xã đổi nhóm (N56 Giga: Bình Liêu, Hoành Mô, Lục Hồn) – data trang tỉnh chưa theo.
12. (Thao: để sau, 15/12) Gom banner chung: cop566 Cà Mau (adsID 1194369) đã gán An Giang; còn 32 tỉnh → gán + sao lưu + xoá banner cũ từng trang. Sau đó mới tới 9 module giống hệt còn lại (Bé AI, popup làm sau cùng). Chi tiết: NHAT_KY 15/12. Trong lúc chờ: đổi banner phải sửa cop566 + 32 trang riêng.
