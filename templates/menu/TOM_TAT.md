# MENU ĐẦU TRANG (khối .mnt) – chạy thật từ 15/12/2026
- **Bản gốc: cop1155 ở TRANG CHỦ (adsID 1203138, vị trí -11)**, gán dùng chung 469 mục (bài viết, sản phẩm, landing, 34 tỉnh, /lap-mang-fpt, tìm kiếm, giỏ hàng). ĐỪNG xoá ở trang chủ → mất ở mọi trang.
- Sửa mục/link/giao diện:
  1. Sửa `MENU` trong `templates/menu/build.py` (hoặc menu.css / menu.html / menu.js) → `python3 templates/menu/build.py` → commit + push.
  2. Mở `EditViewLight?url=` (trang chủ), nạp light-tools theo SHA → `__sel('cop1155')` → `__ghPut('cop1155','modules/menu/menu_copN.html',SHA)`.
  3. Dò mọi trang trong sitemap xem `data-ban` của cop1155 đã là bản mới chưa (~20 giây, 4 luồng). 26/12 lần 2: dán xong mọi trang tự có bản mới, KHÔNG cần gửi lại danh sách gán. Chỉ khi còn trang giữ bản cũ mới gửi lại đúng danh sách hiện có (đọc `.mn1StringProductID` ở `/Light1Ads/AddShareModule?adsID=1203138&categoryID=0` → POST `/Light1Ads/UpdateModuleShared`), kiểm số mục không giảm trước khi gửi.
- Tỉnh trong mục Khu vực lấy từ `modules/trang-chu/chon-tinh_copN.html`.
- "Tự động chia sẻ khi thêm trang mới" = BẬT (giống menu cũ). Chưa thử với trang nhân bản → nhân bản xong kiểm trang có đúng 1 menu.
- Điện thoại: ngăn kéo để display:none đến khi mở (không tải font icon sớm); nút gọi là SVG. Trong trình sửa không đánh dấu mục đang xem (Light lưu luôn class).
- Đo chuyển đổi: GTM không dựa vào menu; nút tel: trên máy tính mở popup Gọi (.clp) như cũ.
- Menu cũ (w68-menu cop1, cop9, cop16–cop49) đã xoá 15/12. Sao lưu: Mac `viet bai tin tuc/tam/menu-cu-15-12/` (36 file).
- Kiểm 15/12: 401 trang, 377 có đúng 1 menu mới, 0 trang còn menu cũ, 0 lỗi.
- 15/12 đợt 2: gắn thêm 13 trang (internet-wifi-ca-nhan, internet-wifi-cho-game-thu, modem-access-point-fpt, modem-fpt-ax3000cv2/hv2, goi-cuoc-fpt-gia-re, 6 camera lẻ, đầu ghi NVR).
- 15/12 đợt 3: thay `fpt-menu` cop3 (1070661, đã xoá, sao lưu ở thư mục trên) bằng menu mới ở cong-tac-vien, dang-ky-lap-mang-fpt, 5 trang dang-ky-lap-mang-fpt-<tỉnh cũ>. Kiểm 399 trang: 393 có 1 menu.
- fcitizen giữ fpt-menu riêng cop91 (1107440).
- Chưa có menu nào: mo-hinh-nha, bang-gia-fpt (ngoai-hang-anh, tong-dai-lap-mang-fpt-vung-tau đã 301).
- 15/12: bỏ tên + chức danh Thao ở internet-wifi-ca-nhan (cop58), internet-wifi-cho-game-thu (cop66), goi-cuoc-fpt-gia-re (cop76, cop75 gồm khung tác giả + author trong schema).
- 15/12: bỏ địa chỉ Chánh Nghĩa ở 16 trang dịch vụ (footer riêng → 3 văn phòng Bắc/Trung/Nam; schema /lap-dat-fpt-play, /fpt-doanh-nghiep, /fpt-camera, goi-cuoc-fpt-gia-re: LocalBusiness → Organization, bỏ address). Footer các trang này vẫn là module RIÊNG, chưa dùng cop290. Sao lưu: Mac `viet bai tin tuc/tam/dia-chi-cu-15-12/`.
- CHỜ THAO: 36 bài viết hiện tên Thao (42 trang có trong schema); 46 bài tin tức còn địa chỉ Chánh Nghĩa (2 bài danh sách điểm giao dịch có thể giữ).
- Trang còn giá cũ + phương án: `KE_HOACH_TRANG_GIA_CU.md`.
- ✅ 22/12 Thêm mục Internet → "Gói giá rẻ nhất" (/goi-cuoc-fpt-gia-re). Kiểm 410 trang trong sitemap: 406 có mục mới, 4 trang vốn không có menu này (ngoai-hang-anh, wifi-7-fpt-speedx, tong-dai-lap-mang-fpt-vung-tau, fcitizen). Bản cũ: localStorage `__modBak_cop1155_22_12`; danh sách gán: `__shareBak_1203138_22_12_giare`.
- ✅ 26/12 Menu kèm `het-han.js` + `data/het-han.json`: hết `den` của đợt khuyến mãi thì tự ẩn banner, đổi chữ. Dò 383 trang: 381 có, trừ /ngoai-hang-anh, /fcitizen (không có chữ FTEL30). Thử giả ngày 01/02/2027 trên 8 trang thật: sạch. Danh sách gán 481 mục (482 cũ có 1 mục trùng). Bản cũ: localStorage `__modBak_cop1155_26_12`, `__shareBak_1203138_26_12`.
- ✅ 26/12 Thêm mục "Gói cước" (bấm vào mở /cac-goi-mang-fpt) sau mục Internet: Gói Sky, Gói Giga, Gói Meta, Gói WiFi 7. Thanh trên giờ có 8 mục: ở 992px chỉ còn dư ~17px mỗi bên → thêm mục cấp 1 nữa thì phải bỏ bớt hoặc gom mục khác; tên dài kiểu "Xem theo gói" bị tràn. F-Game vẫn ở Internet → "Internet game thủ". Dò 383 trang: 381 có bản mới, trừ /ngoai-hang-anh, /fcitizen. Bản cũ: localStorage `__modBak_cop1155_26_12_goi`.
- ✅ 26/12 lần 3: thêm `thanh.js` = thanh Gọi / Zalo / Đăng ký trên điện thoại cho trang chưa có thanh riêng (tự ẩn khi thấy `-mbar`, `cop0-gcrbar`; mảng OFF: trang không hiện); ô tìm kiếm mở /tim-kiem. Bản cũ: `git show 0a1c68a:modules/menu/menu_copN.html`.
- ✅ 29/12 Thêm Hỗ trợ → "Điểm giao dịch FPT" (/diem-giao-dich-fpt). Dò 384 trang: 383 có bản mới, trừ /fcitizen. Bản cũ: `git show ee9ca27:modules/menu/menu_copN.html`.
- ✅ 30/12 Thêm Gói cước → "Gói đa phiên" (/goi-da-phien-fpt). Dò 389 trang: có bản mới, trừ /fcitizen. 18 trang tỉnh còn đệm cũ vài phút sau khi dán → POST `/Light1Ads/ClearCacheByUrlJS` {url} từng trang. Bản cũ: `git show cc09961:modules/menu/menu_copN.html`.
