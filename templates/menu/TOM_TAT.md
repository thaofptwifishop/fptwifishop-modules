# MENU ĐẦU TRANG (khối .mnt) – chạy thật từ 15/12/2026
- **Bản gốc: cop1155 ở TRANG CHỦ (adsID 1203138, vị trí -11)**, gán dùng chung 469 mục (bài viết, sản phẩm, landing, 34 tỉnh, /lap-mang-fpt, tìm kiếm, giỏ hàng). ĐỪNG xoá ở trang chủ → mất ở mọi trang.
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
- 15/12 đợt 3: thay `fpt-menu` cop3 (1070661, đã xoá, sao lưu ở thư mục trên) bằng menu mới ở cong-tac-vien, dang-ky-lap-mang-fpt, 5 trang dang-ky-lap-mang-fpt-<tỉnh cũ>. Kiểm 399 trang: 393 có 1 menu.
- fcitizen giữ fpt-menu riêng cop91 (1107440).
- Chưa có menu nào: wifi-7-fpt-speedx, ngoai-hang-anh, tong-dai-lap-mang-fpt-vung-tau, mo-hinh-nha, bang-gia-fpt.
- 15/12: bỏ tên + chức danh Thao ở internet-wifi-ca-nhan (cop58), internet-wifi-cho-game-thu (cop66), goi-cuoc-fpt-gia-re (cop76, cop75 gồm khung tác giả + author trong schema).
- CHỜ THAO: quét 15/12 còn 36 bài viết hiện tên Thao (42 trang có trong schema), 32 trang hiện địa chỉ Chánh Nghĩa (có /lap-dat-fpt-play, /fpt-doanh-nghiep, /fpt-camera + trang camera lẻ). Trang goi-cuoc-fpt-gia-re còn địa chỉ trong schema LocalBusiness.
