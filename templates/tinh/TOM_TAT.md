# TRANG TỈNH /lap-mang-fpt-<tinh> – tóm tắt để làm tiếp (04/12/2026)

---- COPY TỪ ĐÂY VÀO CHAT MỚI ----
kết nối repo. Làm tiếp trang tỉnh /lap-mang-fpt-ho-chi-minh.
Đọc trước: templates/tinh/TOM_TAT.md và README.md trong repo (không cần đọc lại chat cũ).
Hôm nay làm: cop446 Sky An Tâm 7 (giá theo vùng + form mới).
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
- Giữ module Sky An Tâm 7 tặng camera (cop446).

## Code (repo)
- Sinh module: `python3 templates/tinh/build.py data/tinh-ho-chi-minh.json` → `modules/lap-mang-fpt-ho-chi-minh/m1-bang-gia_copN.html`
- Thẻ gói/ảnh/khuyến mãi: `templates/tinh/cards.json` · CSS `lmt.css` · JS `lmt.js` (window.lmtPrice) · giá + phường theo nhóm: `data/tinh-ho-chi-minh.json` (N9 ngoại thành, N13 nội thành, N15 Thạnh An, N12 Bình Dương cũ, N14 Vũng Tàu cũ).
- Commit mới nhất đã dán: d6cf90d97e3175489238d3b45a7f97c15b38daf9 (bảng giá → cop464; hero `m0-hero_copN.html` → cop465 ở c0801d4).
- Ô chọn phường tìm được theo tên cũ: gõ "quận 7", "f12 gò vấp", "p. tân thuận", "tp thủ đức"… ra phường mới kèm dòng "Trước đây: …"; không thấy thì hiện dòng Gọi/Zalo. Bảng tên cũ `ten_cu` trong `data/tinh-<tinh>.json`, sinh bằng `python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<tinh>.json "<Tỉnh mới>"` (CSV từ repo github tranngocminhhieu/vietnamadminunits, MIT). Làm tỉnh khác: chạy ten-cu.py trước build.py.
- Dán vào Light bằng trình duyệt Claude: mở EditViewLight?url=<trang>, nạp tools/light-tools.js (fetch raw GitHub theo SHA + eval), bấm chọn module rồi `__ghPut('copXXX', path, SHA40)`. `__add()` thêm freecustom ở CUỐI trang; đổi thứ tự module bằng icon mũi tên (kéo thả) góc trái trên module.

## Trạng thái trang /lap-mang-fpt-ho-chi-minh (04/12 11:00)
- Thứ tự: menu cop16, banner cop134/135, **cop465 hero H1**, cop464 bảng giá mới**, cop446 Sky An Tâm 7, cop449 quy trình 3 bước, cop450 bài SEO/FAQ (của /lap-mang-fpt), cop451, cop452 "Để lại số" (form cũ), form w76-cop14, cop453–cop462 (vì sao chọn, ưu đãi, popup Zalo/Gọi/Bé AI…).
- Đã xoá cop443/444/445/447/448. Hero mới cop465 (H1 "Lắp Mạng FPT Hồ Chí Minh – Có Mạng Ngay Trong Ngày", "Chỉ từ 195.000đ", tặng camera khi trả trước 12 tháng) – trang có 1 H1.
- Title "lắp mạng fpt hồ chí minh", chưa có meta description.

## Việc tiếp theo (từng module)
2. cop446 Sky An Tâm 7: giá đang ghi cứng 205k/245k (giá BD), nút trỏ `#dang-ky-camera` không tồn tại (cũng lỗi ở /lap-mang-fpt) → hỏi Thao giá theo vùng, chuyển sang form mới.
3. cop450 bài SEO + FAQ riêng TP.HCM; cop452 "Để lại số" chuyển form mới.
4. Meta description, schema head riêng trang.
5. Chờ Thao xác nhận: ảnh Combo Lux 800 (chưa có ảnh), Combo Lux 500 đang dùng ảnh Internet Lux500, dòng "Phù hợp nhà 1 trệt 3 lầu" của Sky F3, SpeedX1 để ở nhóm Game thủ.
6. ✅ 04/12 10:46 Thao gửi thử form popup: mail về, bot nhận đủ goicuoc + tinhthanh (IP 118.69.108.62 là công ty Thao, không cần lọc).
7. cop450 đang là bài SEO mini (smseo) chép nguyên /lap-mang-fpt (~1.500 chữ, trùng nội dung) và CHỨA schema Service của /lap-mang-fpt (@id/url sai trang) → viết lại bài + FAQ riêng TP.HCM, bỏ Service sai, schema đúng đưa vào head/lap-mang-fpt-ho-chi-minh.html. Head trang: meta description trống, og:image trỏ trang chủ.
