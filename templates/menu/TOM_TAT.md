# MENU ĐẦU TRANG MỚI (khối .mnt) – 15/12/2026
- Mẫu bố cục: menu fptisp.net/internet-wifi-fpt; màu theo trang mình (#c2410c, #fff0e4, #1f2a44). Nội dung mục: Thao chốt 15/12.
- Sửa mục/link: `MENU` trong `templates/menu/build.py` → `python3 templates/menu/build.py` → `modules/menu/menu_copN.html`. Danh sách tỉnh lấy từ `modules/trang-chu/chon-tinh_copN.html`.
- Bản thử: /thu-repo cop1154 (noindex). Đã kiểm: 1280 / 1024 / điện thoại, xổ xuống, ngăn kéo, tìm kiếm (/all?search=), tự sáng mục đang xem, đè đúng lên nội dung trang chủ + Cà Mau.
- Menu cũ: w68-menu-cop1 (id 380784) dùng chung 339 trang; 35 trang có bản riêng (/lap-mang-fpt cop9 + 34 tỉnh cop16–cop49); 26 trang không có menu.
- CHỜ THAO DUYỆT giao diện → tạo bản gốc ở trang chủ → gán dùng chung theo đợt → gỡ menu cũ. /lap-mang-fpt (đang chạy Ads) làm sau cùng, kiểm GTM đo bấm gọi `tel:` trước.
