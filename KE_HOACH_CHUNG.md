# KẾ HOẠCH GOM DÙNG CHUNG – Thao chốt 05/12/2026

---- COPY VÀO CHAT MỚI ----
kết nối repo. Đọc KE_HOACH_CHUNG.md trong repo, làm từ bước 1 (không đọc lại chat cũ).
---- HẾT ----

Mục tiêu: kênh web + quảng cáo + bài viết + chặn click tặc dùng chung 1 nguồn sự thật.
Bot 247 KHÔNG đưa lên repo (code có token) – Thao chốt.
Chat làm kế hoạch này chỉ gắn thư mục Mac "viet bai tin tuc" (không gắn Google Ads): file tải tạm (bgf.html, sitemap) để ở `viet bai tin tuc/tam/` thay cho `Google Ads/tam/`.

## Đã chốt: làm 1, 2, 3, 4 (thứ tự: 3 → 1 → 2 → 4)

### 3. `data/chung.json` – sự thật đã chốt — XONG 05/12 (`tools/check-chung.js`, gắn vào check-bai.js + tinh.py)
- Phí hoà mạng 300.000đ (Wi-Fi 7: 750.000đ); hotline 0933 000 870 = "Hotline tư vấn" (không "tổng đài"); khuyến mãi trả trước 12T tặng IQ4S hoặc Play 4 + Cloud 12T, trả sau giảm 50K; modem AX3000CV2; chung cư trả trước 6 tháng; CCCD địa chỉ cũ/mới đều được; khách đang dùng → 1900 6600 / Hi FPT.
- Lấy từ `templates/tinh/HOI_TINH.md` (mục Mặc định) + `tin-tuc/QUY_TAC.md`. Skill seo-viet đang ghi 299.000đ → sai, nhắc Thao sửa skill.
- check-bai.js + tinh.py: cảnh báo khi chữ lệch chung.json (vd "299.000đ", "tổng đài 0933").

### 1. Giá 1 nguồn cho tin tức — code XONG 05/12 (`build-bai.py`, `dong-bo-tat-ca.py`, check-bai chặn giá gõ tay; chạy thật 14 tỉnh: lệch 0). Dán thử XONG 05/12: /lap-mang-fpt-hoi-nghia (id 246320); dán bằng 1 lệnh `__baiDan` (xem tin-tuc/QUY_TAC.md)
- Nguồn: /bang-gia-fpt → `data/tinh-<tinh>.json` (đã có, `tools/dong-bo-gia.py`).
- Bài tin tức viết `{GIA:<MÃ>@<tinh>}` (vd `{GIA:SKY@ho-chi-minh}`, nhóm mặc định của tỉnh) – file nguồn `tin-tuc/nguon/<slug>.html`, build ra `tin-tuc/bai/<slug>.html` (số thật). check-bai.js báo lỗi nếu bài có giá gõ tay.
- Lệnh "đồng bộ giá": cập nhật data tỉnh → build lại trang tỉnh + mọi bài có `{GIA:` → liệt kê trang/bài cần dán lại.
- Dán bài lên Light: Thao duyệt THỬ 1 BÀI do Claude tự dán (EditViewLight?url=<slug>, cách giống `__dang`; bài có ảnh Light tạo → chỉ thay chữ/bảng, giữ ảnh + ALT). Thử xong báo Thao trước khi làm bài khác.

### 2. Bảng giá nhúng vào bài — code XONG 05/12 (build-bai.py; chưa dán bài nào có bảng lên Light)
- Cú pháp trong bài: `{BANG_GIA:<tinh>:<nhom>}` – nhom = internet | combo | game | doanh-nghiep (đúng 4 nhóm thẻ ở `templates/tinh/cards.json`).
- Sinh bảng tĩnh ≤4 cột theo QUY_TAC (không JS), giá nhóm mặc định của tỉnh, dòng cuối link "Xem giá theo phường" → /lap-mang-fpt-<tinh>. Gói không bán (ẩn) thì bỏ dòng; "Gọi báo giá" giữ nguyên chữ.

### 4. `data/trang.json` – danh sách mọi trang — XONG 05/12 (`tools/trang.py`, quét bằng `tools/lay-trang.sh` trên Mac; 383 trang)
- Lệnh: `trang.py tao <tsv>` (gộp lần quét, giữ trường Thao ghi trong `sua_tay`), `trang.py kiem "<từ khoá>"` (kiểm trùng trước khi chọn bài), `trang.py trung` (nhóm trang cùng nơi/từ khoá), `trang.py khu-vuc <tinh>` (danh sách link cho khối "Khu vực khác" – chờ Thao gửi mẫu giao diện).
- loai/tinh/noi/tu_khoa_chinh là tự đoán (Article schema → tin-tuc, Product → san-pham, còn lại landing; nơi theo tên phường mới/cũ trong tiêu đề); sai chỗ nào sửa tay + thêm tên trường vào `sua_tay`. ads: chỉ /lap-mang-fpt, /lap-dat-fpt-play.
- Mỗi trang: url, loai (tinh | tin-tuc | landing | san-pham), tinh, tu_khoa_chinh, ads (có làm trang đích QC không).
- Nguồn: 14 trang tỉnh (TOM_TAT tỉnh), `tin-tuc/danh-sach.json`, sitemap fptwifishop.vn (358 URL, tải trên Mac bằng curl).
- Dùng: sinh khối "Khu vực khác" (link chéo các trang tỉnh – việc chờ ở TOM_TAT tỉnh), kiểm trùng chủ đề khi chọn bài mới.

## Tin tức – công cụ XONG 05/12 (thử thật trên bài SpeedX id 441284)
- `tools/lay-bai.py` lấy bài Light về repo; `__baiDan` đổi luôn Tên/Tiêu đề SEO/Mô tả theo danh-sach.json, tự tìm bài theo H1; build tự thêm schema FAQPage; check-bai báo tên lạ (data/tu-da-chot.json), tên combo thiếu "Combo", trang cùng chủ đề; đếm FAQ đúng. Thẻ `{THE_WIFI7:tinh}`.
- Mục 5 link nội bộ từ trang.json — XONG 05/12: check-bai bỏ danh sách LINKS gõ tay, lấy từ data/trang.json; `trang.py lien-ket`, `trang.py them` (đã thêm 4 trang sitemap sót: /hi-fpt, /cach-khieu-nai-mang-fpt, /quen-mat-khau-wi-fi-phai-lam-sao-6-cach-xem-lai-nhanh, /cach-chan-nguoi-la-dung-wifi-fpt-gioi-han-thiet-bi-truy-cap).
- Chưa làm: `{THE_GOI:tinh:nhom}` thẻ gói thường — chờ Thao gửi mẫu giao diện (không tự quyết giao diện).

## Việc chờ
- ~~Giá theo phường~~ XONG 05/12: `{GIA:MÃ@tinh/phuong}`, `{BANG_GIA:tinh:nhom:phuong}` (phường hoặc mã nhóm N13).
- Thao duyệt chữ cột "Phù hợp" (`phu_hop` trong templates/tinh/cards.json) trước khi dán bài đầu tiên có bảng.
- Skill seo-viet ghi 299.000đ: Thao tự sửa.
- /hi-fpt thực ra là bài "Cách theo dõi tiến trình hỗ trợ trên Hi FPT", không phải trang giới thiệu app → Thao xem có cần trang Hi FPT riêng cho khách đang dùng không.
- /doi-ten-wifi-fpt (bài mới) trùng chủ đề bài cũ /cach-doi-ten-wifi-fpt-bang-dien-thoai-may-tinh-app-hi-fpt (100%) → Thao chọn giữ/gộp/link qua lại.
- Sitemap (quét 05/12): THIẾU 14 trang tỉnh, /fpt-camera, /modem-access-point-fpt, 2 trang modem, 4 bài tin tức mới (đăng nhập modem, đổi tên WiFi, reset modem, KM giảm 30%) → Thao kiểm cài đặt sitemap trong Light.
- Tiêu đề trang /lap-mang-fpt-ho-chi-minh đang là "Lắp mạng fpt hồ chí minh" (chữ thường, giống lỗi Lâm Đồng) → sửa metatitle.
- Khối "Khu vực khác": chờ Thao gửi mẫu giao diện (dữ liệu sẵn: `trang.py khu-vuc <tinh>`).

## Chưa làm (để sau)
- 5 bot 247 lên repo: KHÔNG (có token). 6 `data/ads.json`: chưa chốt. 7 file mục lục gốc: chưa chốt.
