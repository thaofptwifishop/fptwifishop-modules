# MENU ĐẦU TRANG (khối .mnt) – chạy thật từ 15/12/2026
- **Bản gốc: cop1155 ở TRANG CHỦ (adsID 1203138, vị trí -11)**, gán dùng chung 462 mục (bài viết, sản phẩm, landing, 34 tỉnh, /lap-mang-fpt, tìm kiếm, giỏ hàng). ĐỪNG xoá ở trang chủ → mất ở mọi trang.
- Sửa mục/link/giao diện:
  1. Sửa `MENU` trong `templates/menu/build.py` (hoặc menu.css / menu.html / menu.js) → `python3 templates/menu/build.py` → commit + push.
  2. Mở `EditViewLight?url=` (trang chủ), nạp light-tools theo SHA → `__sel('cop1155')` → `__ghPut('cop1155','modules/menu/menu_copN.html',SHA)`.
  3. Các trang khác còn bộ nhớ đệm → gửi lại đúng danh sách gán hiện có (đọc `.mn1StringProductID` ở `/Light1Ads/AddShareModule?adsID=1203138&categoryID=0` → POST `/Light1Ads/UpdateModuleShared`). Kiểm số mục không giảm trước khi gửi.
- Tỉnh trong mục Khu vực lấy từ `modules/trang-chu/chon-tinh_copN.html`.
- "Tự động chia sẻ khi thêm trang mới" = BẬT (giống menu cũ). Chưa thử với trang nhân bản → nhân bản xong kiểm trang có đúng 1 menu.
- Điện thoại: ngăn kéo để display:none đến khi mở (không tải font icon sớm); nút gọi là SVG. Trong trình sửa không đánh dấu mục đang xem (Light lưu luôn class).
- Đo chuyển đổi: GTM không dựa vào menu; nút tel: trên máy tính mở popup Gọi (.clp) như cũ.
- Menu cũ (w68-menu cop1, cop9, cop16–cop49) đã xoá 15/12. Sao lưu: Mac `viet bai tin tuc/tam/menu-cu-15-12/` (36 file).
- Kiểm 15/12: 401 trang, 377 có đúng 1 menu mới, 0 trang còn menu cũ, 0 lỗi.
- 15/12 đợt 2: gắn thêm 13 trang (internet-wifi-ca-nhan, internet-wifi-cho-game-thu, modem-access-point-fpt, modem-fpt-ax3000cv2/hv2, goi-cuoc-fpt-gia-re, 6 camera lẻ, đầu ghi NVR).
- CHỜ THAO: menu cũ kiểu khác `fpt-menu` cop3 (adsID 1070661, mục không có link) còn ở 7 trang: cong-tac-vien (TRANG GỐC, xoá ở đây là mất ở 6 trang kia), dang-ky-lap-mang-fpt, 5 trang dang-ky-lap-mang-fpt-<tỉnh cũ>. fcitizen dùng fpt-menu riêng cop91 (1107440).
- Chưa có menu nào: wifi-7-fpt-speedx, ngoai-hang-anh, tong-dai-lap-mang-fpt-vung-tau, mo-hinh-nha, bang-gia-fpt.
- CHỜ THAO: còn tên + chức danh của Thao trong hero ở internet-wifi-ca-nhan, internet-wifi-cho-game-thu, goi-cuoc-fpt-gia-re (Thao 23/11 không muốn ghi).
