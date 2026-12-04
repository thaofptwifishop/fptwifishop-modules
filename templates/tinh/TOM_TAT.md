# TRANG TỈNH /lap-mang-fpt-<tinh> – tóm tắt để làm tiếp (04/12/2026)

---- COPY TỪ ĐÂY VÀO CHAT MỚI ----
kết nối repo. Làm tiếp trang tỉnh /lap-mang-fpt-ho-chi-minh.
Đọc trước: templates/tinh/TOM_TAT.md và README.md trong repo (không cần đọc lại chat cũ).
Hôm nay làm: việc 1, 2, 3, 5, 6 trong "Việc tiếp theo" (từng module một). cop462: xoá / giữ
---- HẾT ----

## Đã chốt
- 1 trang TP.HCM `/lap-mang-fpt-ho-chi-minh`, ô chọn phường gồm TP.HCM cũ + Bình Dương cũ + Vũng Tàu cũ (không làm trang Bình Dương riêng). Mẫu URL cố định `/lap-mang-fpt-{tinh}`.
- Trang nhân bản từ /lap-mang-fpt trong Light, giữ các module chung, chỉ thay module khác. Làm 1 module/lần.
- Giá ghi thẳng vào từng trang, KHÔNG tải trực tiếp từ /bang-gia-fpt (Thao xác nhận lại 04/12). Thao đổi giá trên /bang-gia-fpt rồi nói "đồng bộ giá TP.HCM" → `python3 tools/dong-bo-gia.py data/tinh-ho-chi-minh.json` (báo lệch) → `--ghi` → build.py → __ghPut cop464. 04/12 10:58: 58 giá khớp, 0 lệch. Combo Lux 500/800 V.VIP KHÔNG có trên /bang-gia-fpt (chỉ có Internet Lux 500 = 800k, Lux 800 = 1.000k) → giá 830k/1.030k đang ghi cứng trong cards.json, cần Thao xác nhận.
- Hàng 3 ô vùng trên ô chọn phường: TP.HCM / Bình Dương / Vũng Tàu (`vung` + `vung_mac_dinh` trong data). Mặc định ô Bình Dương (N12, Sky 195.000đ). Ô Vũng Tàu = N14. Ô TP.HCM (N9+N13+N15) khi chưa chọn phường thì ẩn số tiền, thẻ ghi "Chọn phường để xem giá" (bấm vào mở ô chọn phường). Mở danh sách thì chỉ hiện phường của ô đang chọn; gõ tìm thì tìm cả 3 vùng, chọn phường tự chuyển ô. Chọn phường thì giá theo phường, link ghi `?phuong=<slug>`; form ghi "TP. Hồ Chí Minh - <Phường>" hoặc "TP. Hồ Chí Minh - khu vực <vùng> cũ").
- Gói khu vực không bán thì ẩn. Mỗi nhóm 4 gói: Internet (Sky, F1, F2, F3) · Combo (Giga, Sky, Sky F1, Meta) · Game thủ (F-Game, Meta, Meta F1, SpeedX1) · Doanh nghiệp (Super300 Biz, Biz Plus, Combo Lux 500, Combo Lux 800).
- Giao diện thẻ giống cop74 của /lap-mang-fpt, đầu thẻ là ảnh gói FPT (/Files/224/tin-tuc/bang-gia-*.webp), nhãn khuyến mãi nằm dưới ảnh.
- Khuyến mãi áp dụng mọi phường: "Trả trước 12 tháng: tặng IQ4S hoặc Play 4 + Cloud 12 tháng" (khách tự chọn camera; link /camera-fpt-iq4s, /camera-fpt-play-4), "Hoặc giảm 50K khi thanh toán trả sau". Gói Meta cũng có khuyến mãi.
- Phí hoà mạng ghi 300.000đ (Thao chốt 04/12; skill seo-viet đang ghi 299.000đ – không theo).
- Modem mặc định AX3000CV2, link /modem-fpt-ax3000cv2.
- Form đăng ký MỚI (ws1GeneralForm, mẫu đã chốt cop184): chỉ popup trong module giá; trường hoten, dienthoai (kiểm tra số), goicuoc = "Tên gói - giá/tháng", tinhthanh = "TP. Hồ Chí Minh - <Phường>". Không dùng form cũ w76 cho module này.
- cop446 Sky An Tâm 7 (04/12): giữ giao diện cũ + 3 ô vùng + dòng "Đang xem giá ở", giá theo phường khách chọn ở cop464 (và ?phuong=), nút "Đăng ký ngay" → popup ws1GeneralForm (goicuoc "Sky An Tâm 7 - IQ4S (1 cam) - 205.000đ/tháng", tinhthanh như cop464). Nhóm chưa có giá → "Gọi báo giá"; TP.HCM giá khác nhau giữa các nhóm → "Chọn phường để xem giá" (bấm mở ô chọn phường cop464). Câu "Sky 195.000đ" ở ghi chú + FAQ đổi theo giá Sky của phường.

## Code (repo)
- Sinh module: `python3 templates/tinh/build.py data/tinh-ho-chi-minh.json` → `modules/lap-mang-fpt-ho-chi-minh/m1-bang-gia_copN.html`
- Module An Tâm: `python3 templates/tinh/build_antam.py data/tinh-ho-chi-minh.json` → `m2-an-tam_copN.html` (nội dung `templates/tinh/antam.json`, giá trong data `nhom.<N>.gia["SKY AN TAM 7" | "SKY AN TAM 7 2CAM"]`; dong-bo-gia.py so cả 2 mã này nếu /bang-gia-fpt có thẻ cùng data-code).
- Thẻ gói/ảnh/khuyến mãi: `templates/tinh/cards.json` · CSS `lmt.css` · JS `lmt.js` (window.lmtPrice) · giá + phường theo nhóm: `data/tinh-ho-chi-minh.json` (N9 ngoại thành, N13 nội thành, N15 Thạnh An, N12 Bình Dương cũ, N14 Vũng Tàu cũ).
- Commit đã dán: An Tâm cop446 ở 6108489; banner cop466 ở 070bd57 (`templates/tinh/banner_copN.html`, dùng chung mọi tỉnh); bảng giá cop464 ở d6cf90d; hero cop465 ở c0801d4.
- Module An Tâm có tên tỉnh: lấy `ten_ngan` trong data (vd "Hồ Chí Minh"), thiếu thì dùng `ten`.
- Dán: chọn module xong gọi `__ghPut` NGAY (đừng `__get` trước – ô code mở sẵn làm lần dán không ăn, 04/12).
- Ô chọn phường tìm được theo tên cũ: gõ "quận 7", "f12 gò vấp", "p. tân thuận", "tp thủ đức"… ra phường mới kèm dòng "Trước đây: …"; không thấy thì hiện dòng Gọi/Zalo. Bảng tên cũ `ten_cu` trong `data/tinh-<tinh>.json`, sinh bằng `python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<tinh>.json "<Tỉnh mới>"` (CSV từ repo github tranngocminhhieu/vietnamadminunits, MIT). Làm tỉnh khác: chạy ten-cu.py trước build.py.
- Dán vào Light bằng trình duyệt Claude: mở EditViewLight?url=<trang>, nạp tools/light-tools.js (fetch raw GitHub theo SHA + eval), bấm chọn module rồi `__ghPut('copXXX', path, SHA40)`. `__add()` thêm freecustom ở CUỐI trang; đổi thứ tự module bằng icon mũi tên (kéo thả) góc trái trên module.

## Trạng thái trang /lap-mang-fpt-ho-chi-minh (04/12 12:40)
- Thứ tự: menu cop16, banner cũ cop134/135 (Thao sẽ xoá), cop466 banner mới, cop465 hero H1, cop464 bảng giá, cop446 Sky An Tâm 7, cop449 quy trình 3 bước, cop450 bài SEO, cop452 form "Để lại số", cop453 vì sao chọn, cop455 popup IP FPT (Ads), cop456 popup Zalo chào, cop457 GA4 cuộn nhanh, cop458 footer, cop459 Bé AI, cop460 popup Zalo, cop461 popup Gọi, cop462 CSS chống treo (không tác dụng ở trang này), cop467 nút gọi nổi (`templates/tinh/nut-goi-noi_copN.html`), cop468 thanh dưới mobile Đầu trang/Gọi/Zalo/Đăng ký (`templates/tinh/thanh-duoi-mobile_copN.html`). Muốn chọn cop467/cop468 trong trình sửa: bấm vào chính nút nổi / chuyển trình sửa sang màn điện thoại.
- Đã xong 04/12: hero cop465; bảng giá cop464 (3 ô vùng, tìm phường theo tên cũ); cop446 An Tâm (theo vùng/phường, popup form đã ra mail + Telegram, tên tỉnh, mobile vuốt ngang); cop450 bài SEO + schema head (Service + Breadcrumb + FAQPage 6 câu); cop452 form "Để lại số"; nút Đăng ký cop449/451/453/454 → cuộn tới cop452 (`toForm()` sửa thẳng trong Light); meta description; banner mới cop466 (chỉ máy tính, ảnh FPT khao lớn 1920×717 tải ưu tiên, mobile không tải ảnh, bấm cuộn tới cop452).
- Thao đã trả lời 04/12: lắp trong ngày ở cả 3 vùng; nhận khách Côn Đảo/Cần Giờ/Thạnh An; CCCD địa chỉ cũ hay mới đều được; chung cư có thể trả trước 6 tháng; An Tâm 7 bán cả 3 vùng, chỉ ghi giá Bình Dương 205k/245k, vùng khác "Gọi báo giá".
- Nhóm giá fpt.vn không theo "nội/ngoại thành": Q5, Q6, Q8, Gò Vấp, Bình Tân ở nhóm Sky 205k; Q10, Q11 ở nhóm 265k; Tân Phú, TP Thủ Đức, Cần Giờ chia 2 nhóm. Vũng Tàu cũ không bán Sky F2/F3.
- Mobile: Light tự dựng trang landing rộng 445px rồi thu nhỏ (meta viewport thứ 2) – của nền tảng, không phải lỗi module.

## Việc tiếp theo (rà toàn trang 04/12, Thao đã trả lời 12:29)
1. 3 form cop459 (Bé AI), cop460 (Zalo), cop461 (Gọi) chưa gửi tỉnh/phường → thêm ô ẩn tinhthanh "TP. Hồ Chí Minh - <Phường>" theo phường khách chọn ở cop464 (như cop452). Lấy code từ HTML trang thật (đừng đẩy qua chat) → repo → sửa → __ghPut. Giữ tên trường `phone` (Telegram đang đọc được).
2. Gộp hỏi đáp An Tâm vào cop450 (Thao đồng ý): bỏ phần hỏi đáp trong cop446 (antam.json); chuyển 3 câu (có mất tiền camera không / An Tâm khác gì gói Sky lẻ trả trước 12 tháng – viết không ghi số tiền vì giá Sky theo phường / IQ4S hay Play4) sang cop450 (`m3-seo_copN.html`) + FAQPage trong `head/lap-mang-fpt-ho-chi-minh.html`; câu "giấy tờ" trùng cop450 → bỏ.
3. cop453 (Thao chọn A): thay ô "10.000+ khách hàng" bằng thông tin không phải số khách (đề xuất "Trong ngày – có mạng ngay trong ngày ở TP.HCM, Bình Dương, Vũng Tàu cũ"); bỏ 3 nút cuối (ngay trên đã có form cop452). Đưa code cop453 vào repo trước.
4. ✅ 04/12 12:50: đã xoá cop451 ("Cần tư vấn nhanh?") + cop454 ("Nhận thêm ưu đãi"); phần nổi tách sang module mới cop467 (nút gọi nổi, z-index 2 – nằm dưới các popup) + cop468 (thanh dưới mobile); bỏ code form cũ w76; nút "Đăng ký" → cuộn tới form cop452.
5. cop462: module chỉ có CSS chống treo mobile cho cop34/w13-support (module của /lap-mang-fpt, không có ở trang này), cao 0px nên trong trình sửa không thấy/không bấm chọn được. CHỜ Thao đồng ý xoá; muốn xoá phải làm nó hiện tạm (chèn CSS tạm vào khung trình sửa) rồi chọn → xoá.
6. Thêm hàng nhỏ 4 ô "Thiết bị & camera" trước footer (Thao đồng ý): IQ4S → /camera-fpt-iq4s, Play 4 → /camera-fpt-play-4, Modem AX3000CV2 → /modem-fpt-ax3000cv2, Mesh → /modem-access-point-fpt; dùng ảnh thật lấy từ các trang đó, không tự thiết kế ảnh.
7. Đưa code cop449, cop453 (có toForm) vào repo; dọn code thừa: ghi chú tiếng Việt cop453, đoạn mở form cũ w76, link Font Awesome lặp (giữ 1).
8. Script sinh hero (m0) + schema head từ data → tỉnh mới chỉ cần file data + bài SEO. Khi có trang tỉnh thứ 2: khối "Khu vực khác".
9. Combo Lux 500/800: CHỜ Thao chọn (A) giữ + thêm vào /bang-gia-fpt hay (B) đổi sang Internet Lux 500/800 (800k/1.000k); kèm ảnh Combo Lux 800 chưa có, dòng "Phù hợp nhà 1 trệt 3 lầu" của Sky F3, SpeedX1 ở nhóm Game thủ.
10. Thao tự làm: xoá banner cũ cop134/cop135 (banner mới cop466 giữ như hiện tại: chỉ máy tính, khuyến mãi 30K FGold vẫn chạy); Metatitle "Lắp Mạng FPT Hồ Chí Minh – Giá Theo Phường, Lắp Trong Ngày" (Thao đồng ý); ảnh đại diện JPG 1200×630 → ô Img trong Sửa trang.
