# TIN TỨC fptwifishop.vn – tóm tắt (cập nhật 08/12/2026)

---- COPY VÀO CHAT MỚI ----
kết nối repo. Viết bài tin tức: <đề tài / từ khoá> (hoặc: sửa bài Light AI <link>).
Đọc trước: tin-tuc/TOM_TAT.md, tin-tuc/QUY_TAC.md (không đọc lại chat cũ).
---- HẾT ----

Gắn thư mục Mac: "viet bai tin tuc" (lưu bản HTML mỗi bài + file tải tạm ở `tam/`).

## File
- `QUY_TAC.md` – quy trình + văn phong + cách dán (`__baiDan`)
- `danh-sach.json` – tiêu đề, mô tả, URL, trạng thái từng bài
- `nguon/<slug>.html` (có thẻ `{GIA:..}`, `{BANG_GIA:..}`) → `python3 tools/build-bai.py` → `bai/<slug>.html` (dán vào Light)
- Chấm bài: `node tools/check-bai.js`; trùng chủ đề: `python3 tools/trang.py kiem "<từ khoá>"`; link nội bộ: `data/trang.json`
- Đổi giá: `python3 tools/dong-bo-tat-ca.py --nguon bgf.html` → danh sách trang/bài cần dán lại

## Liên kết với việc khác
- Nguồn đề tài: truy vấn KHÁCH CŨ bị phủ định ở Google Ads (đổi tên/mật khẩu wifi, tổng đài, Hi FPT…). Khi soi Ads mà phủ định loại này → Claude ghi vào danh sách đề tài dưới đây, Thao chọn viết hay không. Bài cho khách cũ: hướng dẫn + 1900 6600 / Hi FPT (`data/chung.json` khach_dang_dung).
- Khuyến mãi có hạn (FTEL30 đến 31/01/2027): `data/chung.json` dot_khuyen_mai; check-bai/check-chung tự cảnh báo khi bài còn nhắc KM đã hết hạn.
- Đổi giá: `dong-bo-tat-ca.py` liệt kê bài cần dán lại + nhắc kiểm giá trên quảng cáo.
- ĐỂ SAU (Thao 08/12): đếm bài nào ra khách từ tab KhachDeLai của bot.

## Đề tài chờ chọn (từ truy vấn khách cũ ở Ads)
- (trống)

## Còn chờ Thao
1. /doi-ten-wifi-fpt trùng 100% chủ đề bài cũ /cach-doi-ten-wifi-fpt-bang-dien-thoai-may-tinh-app-hi-fpt → giữ / gộp / link qua lại?
2. /hi-fpt thực ra là bài "theo dõi tiến trình hỗ trợ trên Hi FPT" → có cần trang Hi FPT riêng cho khách đang dùng không?
3. Sitemap thiếu 4 bài mới (đăng nhập modem, đổi tên WiFi, reset modem, KM giảm 30%) → kiểm cài đặt sitemap trong Light.
4. Skill seo-viet ghi phí hoà mạng 299.000đ (sai, đúng 300.000đ) → Thao tự sửa skill.
5. Bài /goi-vvip-fpt-play (id 442686): nguồn đã có ảnh + width/height → dán lại lên Light (`__baiDan`) khi Thao sửa xong trên Light.
6. Trang Light /lap-dat-fpt-play ghi phí lắp 299.000đ → sửa thành 300.000đ.
7. Thẻ `{THE_GOI:tinh:nhom}` (thẻ gói thường trong bài): chờ mẫu giao diện.
