# TRANG TỈNH /lap-mang-fpt-<tinh> – tóm tắt để làm tiếp (04/12/2026)

---- COPY TỪ ĐÂY VÀO CHAT MỚI ----
kết nối repo. Làm tiếp trang tỉnh /lap-mang-fpt-ho-chi-minh.
Đọc trước: templates/tinh/TOM_TAT.md và README.md trong repo (không cần đọc lại chat cũ).
Hôm nay làm: (chọn 1) giá An Tâm 7 (1 cam / từ 2 cam): nội thành ..., ngoại thành ..., Vũng Tàu ..., Thạnh An ... / Combo Lux 500-800: chọn A hoặc B / trang tỉnh khác: ...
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
- Commit mới nhất đã dán: 8012dbdb8288b43c3b84ffceeb04ba40606f74cd (An Tâm → cop446). Bảng giá cop464 ở d6cf90d; hero cop465 ở c0801d4.
- Dán: chọn module xong gọi `__ghPut` NGAY (đừng `__get` trước – ô code mở sẵn làm lần dán không ăn, 04/12).
- Ô chọn phường tìm được theo tên cũ: gõ "quận 7", "f12 gò vấp", "p. tân thuận", "tp thủ đức"… ra phường mới kèm dòng "Trước đây: …"; không thấy thì hiện dòng Gọi/Zalo. Bảng tên cũ `ten_cu` trong `data/tinh-<tinh>.json`, sinh bằng `python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<tinh>.json "<Tỉnh mới>"` (CSV từ repo github tranngocminhhieu/vietnamadminunits, MIT). Làm tỉnh khác: chạy ten-cu.py trước build.py.
- Dán vào Light bằng trình duyệt Claude: mở EditViewLight?url=<trang>, nạp tools/light-tools.js (fetch raw GitHub theo SHA + eval), bấm chọn module rồi `__ghPut('copXXX', path, SHA40)`. `__add()` thêm freecustom ở CUỐI trang; đổi thứ tự module bằng icon mũi tên (kéo thả) góc trái trên module.

## Trạng thái trang /lap-mang-fpt-ho-chi-minh (04/12 12:10)
- Thứ tự: menu cop16, banner cop134/135, cop465 hero H1, cop464 bảng giá, cop446 Sky An Tâm 7, cop449 quy trình 3 bước, cop450 bài SEO TP.HCM, cop451, cop452 form "Để lại số" mới, cop453–cop462 (vì sao chọn, ưu đãi, popup Zalo/Gọi/Bé AI…).
- Xong 04/12: cop452 form "Để lại số" mới (`m4-de-lai-so_copN.html`, sinh bằng `python3 templates/tinh/build_dls.py data/tinh-ho-chi-minh.json`; giữ giao diện cũ; ws1GeneralForm: dienthoai + tinhthanh "TP. Hồ Chí Minh - <Phường>" + goicuoc "Để lại số - tư vấn"; chọn phường + 3 vùng, đọc danh sách phường từ cop464; tự theo phường khách chọn ở bảng giá); xoá form cũ w76-cop14 — CHỜ Thao gửi tay 1 lượt để kiểm tra mail. Hero cop465; bảng giá cop464 (tìm phường theo tên cũ, 3 ô vùng); cop450 bài SEO riêng (`m3-seo_copN.html`: giá 5 khu vực, tìm phường cũ, chi phí, thời gian lắp, giấy tờ, 6 FAQ); meta description (ô MetaDes trong Sửa trang); schema `head/lap-mang-fpt-ho-chi-minh.html` (Service + Breadcrumb + FAQPage 6 câu, khớp FAQ cop450) dán ở Mã Code Riêng; form popup đã thử ra mail.
- Thao đã trả lời 04/12: lắp trong ngày ở cả 3 vùng; nhận khách Côn Đảo/Cần Giờ/Thạnh An; CCCD địa chỉ cũ hay mới đều được; chung cư có thể phải trả trước 6 tháng; Sky An Tâm 7 bán ở cả 3 vùng.
- Lưu ý nhóm giá fpt.vn không theo "nội/ngoại thành": Q5, Q6, Q8, Gò Vấp, Bình Tân ở nhóm Sky 205k; Q10, Q11 ở nhóm 265k; Tân Phú, TP Thủ Đức, Cần Giờ bị chia 2 nhóm. Vũng Tàu cũ không bán Sky F2/F3.

## Việc tiếp theo (từng module)
1. cop446 Sky An Tâm 7: ✅ khung (04/12 12:10). CHỜ GIÁ: chỉ có Bình Dương 205k (1 cam) / 245k (từ 2 cam); TP.HCM nội thành (N13), ngoại thành (N9), Thạnh An (N15), Vũng Tàu (N14) đang "Gọi báo giá". Gói chưa có trên /bang-gia-fpt. Có giá → ghi vào data (hoặc thêm thẻ data-code "SKY AN TAM 7" / "SKY AN TAM 7 2CAM" trên /bang-gia-fpt rồi đồng bộ) → build_antam.py → __ghPut cop446. Popup cop446 đã ra mail (Thao thử 04/12 11:56, đủ goicuoc + tinhthanh).
2. ✅ 04/12 11:40 nút "Đăng ký" ở cop449, cop451, cop453, cop454 → cuộn tới form cop452 + focus ô số điện thoại (thêm hàm `toForm()` thẳng trong Light, không qua repo; không có form thì vẫn gọi 0933 000 870 như cũ). Thao giữ popup cop460 (Zalo) và cop461 (Gọi). cop446 "Đăng ký ngay" đã chuyển popup (04/12).
3. Combo Lux 500/800 V.VIP (830k/1.030k) không có trên /bang-gia-fpt: CHỜ Thao chọn (A) giữ + thêm vào /bang-gia-fpt hay (B) đổi sang Internet Lux 500/800 (800k/1.000k). Kèm: ảnh Combo Lux 800 chưa có, Lux 500 đang dùng ảnh Internet Lux500; dòng "Phù hợp nhà 1 trệt 3 lầu" của Sky F3; SpeedX1 ở nhóm Game thủ.
4. Thao tự làm: ảnh đại diện trang (ô Img trong Sửa trang → og:image đang trỏ trang chủ); cân nhắc Metatitle (đang là tên trang viết thường "lắp mạng fpt hồ chí minh").
