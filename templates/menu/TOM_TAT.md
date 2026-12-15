# MENU ĐẦU TRANG (khối .mnt) – chạy thật từ 15/12/2026
- **Bản gốc: cop1155 ở TRANG CHỦ (adsID 1203138, vị trí -11)**, gán dùng chung 449 mục (bài viết, sản phẩm, landing, 34 tỉnh, /lap-mang-fpt, tìm kiếm, giỏ hàng). ĐỪNG xoá ở trang chủ → mất ở mọi trang.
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
- Trang KHÔNG có menu (26, giữ nguyên, chờ Thao): internet-wifi-ca-nhan, internet-wifi-cho-game-thu, modem-access-point-fpt, modem-fpt-ax3000cv2/hv2, cong-tac-vien, wifi-7-fpt-speedx, ngoai-hang-anh, goi-cuoc-fpt-gia-re, fcitizen, dang-ky-lap-mang-fpt (+ 5 tỉnh cũ), tong-dai-lap-mang-fpt-vung-tau, camera-fpt-iq3s/se3s/bullet5/bullet5i/dome5i/dome4w, dau-ghi-fpt-hybrid-nvr, mo-hinh-nha, bang-gia-fpt.
