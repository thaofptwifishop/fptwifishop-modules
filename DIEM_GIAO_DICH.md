# ĐIỂM GIAO DỊCH FPT (văn phòng) – 29/12/2026

---- COPY VÀO CHAT MỚI ----
kết nối repo, đọc DIEM_GIAO_DICH.md, đồng bộ văn phòng
---- HẾT ----

## ⚠️ BẢN ĐỒ: CHỈ DÙNG MY MAPS (29/12, Thao phát hiện lỗi)
Nhúng Google Maps theo tên/địa chỉ (`maps?q=<chữ>&output=embed`) hiện trang doanh nghiệp + SĐT của sale FPT khác (vd "Lắp Đặt Wifi FPT Vĩnh Long"). KHÔNG dùng lại cách này, cả ở trang tỉnh. Hướng: nhúng My Maps "Điểm giao dịch FPT Telecom toàn quốc" (tài khoản web u/2, mid 1EACQ79VEk5WJrNXU56hkpn7plXKNKJ0; 282 ghim cam, chỉ địa chỉ + giờ; nền "Tập bản đồ đơn giản": có tên đường, không có tên cửa hàng – đừng đổi nền). 29/12: đã chia sẻ công khai, tên tài khoản đổi thành "FPT WiFi Shop". Khung: `https://www.google.com/maps/d/embed?mid=<mid>&hl=vi&ll=<lat>,<lng>&z=17&ehbc=C2410C&noprof=1` (noprof = ẩn hồ sơ chủ bản đồ), vị trí từng điểm ở `data/ban-do-diem-giao-dich.kml` (Google tìm theo địa chỉ, đã đối chiếu; nhập lại bằng file KML này, CSV thì không giấu được cột tọa độ). Dự phòng: `maps?q=<lat>,<lng>&output=embed` chỉ hiện ghim, không hiện thẻ. Thao duyệt, bật lên web 29/12 (cop1205, cop1206, cop1210).
- iPhone (29/12): Safari + Firefox trên iPhone của Thao để trống MỌI khung Google (cả khung Google Maps thường, cả ngoài web mình); Chrome, Edge, Android, máy tính đều hiện. Chưa rõ nguyên nhân, giả lập không lặp lại được. Thao chọn giữ Google Map + dòng ghi chú trong khung, chỉ hiện trên iPhone/iPad không phải Chrome/Edge. Bản thay thế đã làm sẵn, chạy được trên iPhone đó: OpenStreetMap + Leaflet, nhánh `thu-ban-do` (chưa dùng; ghim dò bằng Google, nên dò lại bằng nguồn OSM trước khi dùng).

## Đang có
- 1 nguồn: `data/phong-giao-dich.json` (303 điểm: 302 của fpt.vn + Bàu Bàng). Mọi nơi lấy từ đây: /diem-giao-dich-fpt (landing 97872, cop1206), bài /danh-sach-diem-giao-dich-tai-binh-duong (blog 163576).
- Vị trí ghim: `data/ban-do-diem-giao-dich.kml` (đúng file đã nhập vào My Maps); thẻ không có ghim thì không hiện nút. Điểm mới/đổi địa chỉ: sửa ghim trong My Maps + thêm vào KML. `data/ban-do-diem.json` + `tools/ban-do-diem.py` chỉ dùng để dò vị trí.
- 21 điểm chưa có bản đồ: Bàu Bàng, Đông Anh, Chí Linh, Vĩnh Yên, Phúc Yên, Kiên Lương, Sông Cầu, Ý Yên, Văn Giang, Phù Ninh, Việt Yên, Tân Hiệp, Nam Từ Liêm, Tiên Lãng, Hoàng Mai (Nghệ An), Lai Châu, Ân Thi, Bắc Kạn, An Biên, Lạc Thủy, Phụng Hiệp.
- Code thẻ: `tools/diem_giao_dich.py` (`nhom(t)` = thẻ của 1 tỉnh), `templates/goi/diem-giao-dich.css|js` (tìm kiếm + khung bản đồ mở dưới hàng thẻ, 1 khung/trang).
- 29/12: bài toàn quốc cũ 301 → /diem-giao-dich-fpt (NHAT_KY). Khoảng 19/01/2027 so Search Console.

## "Đồng bộ văn phòng" (Thao nói câu này khi FPT thêm/bớt điểm)
1. Lấy mảng `offices` trong HTML trang fpt.vn/vi/khach-hang-ca-nhan/ho-tro/lien-he-24-7/diem-giao-dich (firecrawl rawHtml, maxAge 0) → raw.json; báo Thao điểm khác.
2. `python3 tools/phong-giao-dich.py raw.json <dd/mm/yyyy>`. Đổi tổng số → sửa số 303 trong `ladypage/diem-giao-dich-fpt.txt`.
3. Điểm mới/đổi địa chỉ: `tools/ban-do-diem.py` (3 bước ở đầu file).
4. `python3 tools/lp.py xong diem-giao-dich-fpt`, `python3 tools/bai.py xong --nho danh-sach-diem-giao-dich-tai-binh-duong` (nếu Bình Dương đổi), `python3 tools/tinh.py <tinh>` cho tỉnh có thay đổi rồi dán lại m7.

## Module trên 34 trang tỉnh (✅ 29/12 đã lên đủ 34 trang)
- Vị trí: ngay trên chân trang, dưới khối "Thiết bị & camera" (vị trí < 13). Ghi thẳng địa chỉ vào trang, chỉ điểm của tỉnh đó.
- Thẻ: tên, địa chỉ, giờ, nút "Xem bản đồ" (khung trong trang, KHÔNG rời trang). KHÔNG ghi 1900 6600. Màu, thẻ đồng nhất với web.
- Hiện 6 điểm đầu + "Xem thêm"; tỉnh sáp nhập có nút chọn tỉnh cũ.
- Ghi chú: "Đây là văn phòng của FPT Telecom, hỗ trợ đóng cước và hợp đồng. Đăng ký lắp mới gọi 0933 000 870." + link "Xem tất cả điểm giao dịch" → /diem-giao-dich-fpt#<tinh>.
- ✅ 29/12 (Thao duyệt) TP.HCM đã lên web: cop1211, data-id 1231084, vị trí 12, ngay trên footer cop290: `modules/lap-mang-fpt-ho-chi-minh/m7-diem-giao-dich_copN.html` (mặc định mở Bình Dương như bảng giá). Sinh bằng `python3 templates/tinh/build_diem.py data/tinh-<tinh>.json` (thêm CSS/JS: `templates/tinh/diem-giao-dich.css|js`); đã chạy thử đủ 34 tỉnh không lỗi.
- Theo bảng giá (Thao 29/12): khách chọn khu vực / phường ở bảng giá thì khối này đổi theo. Điện thoại: phường đó có văn phòng → chỉ hiện văn phòng đó; không có → 3 điểm, điểm cùng quận/huyện cũ lên đầu (`ten_cu`), còn lại sau "Xem thêm". Máy tính: vẫn 6 điểm, cùng cách xếp.
- ✅ 29/12: 33 tỉnh còn lại lên web, cop1212 (An Giang) đến cop1244 (Vĩnh Long) theo thứ tự chữ cái không dấu của slug, bỏ TP.HCM; vị trí 12, trên footer cop290. Ô `diem_giao_dich` đã bật ở cả 34 tỉnh → `tools/tinh.py` tự sinh, `bai.sh lech` tự kiểm.
- Khớp phường: `build_diem.py` tự đổi phường/xã cũ trong địa chỉ sang phường mới (`ten_cu`); 5 văn phòng khai tay ở `TAY` (Ea Kar, Cư Jút, Văn Yên, Châu Cầu, Quảng Lợi). Kỳ Anh (Hà Tĩnh) cố ý để trống: địa chỉ không ghi phường, ghim không nằm ở Xã Kỳ Anh. Văn phòng mới mà lệnh in "chua ro phuong" → thêm vào `TAY`.
- Sửa sau này: sinh lại → đẩy → `__dangNhieu([['lap-mang-fpt-<tinh>',['m7-diem-giao-dich']]],SHA)`. KHÔNG `__add` lần nữa.
- 29/12 đã sửa: JS của khối phải kiểm `window.top` (trình sửa nạp trang trong iframe), thiếu thì HTML lưu dính trạng thái chạy ("Xem thêm -2 điểm"). Dán lại đủ 34 trang.
- ✅ 29/12 (Thao duyệt) link tới /diem-giao-dich-fpt: menu Hỗ trợ (cop1155) + chân trang chung cop290, cột Hỗ trợ, dưới "Báo hỏng 1900 6600" (360/384 trang). 24 trang còn lại dùng chân trang riêng (gồm /lap-mang-fpt, camera, modem) CHƯA dán bản mới, `bai.sh lech` sẽ báo LA → không phải lỗi; Thao chốt 29/12: để nguyên, chưa dán (lệnh dán có sẵn trong `templates/chan-trang/build.py`).
- Để sau (Thao 29/12): có thể thêm module văn phòng giao dịch vào cuối /lap-mang-fpt, chỉ làm khi Thao yêu cầu.
