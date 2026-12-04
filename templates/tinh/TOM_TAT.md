# TRANG TỈNH /lap-mang-fpt-<tinh> – tóm tắt để làm tiếp (04/12/2026, 14:10)

---- COPY TỪ ĐÂY VÀO CHAT MỚI ----
kết nối repo. Làm tiếp trang tỉnh /lap-mang-fpt-ho-chi-minh.
Đọc trước: templates/tinh/TOM_TAT.md và README.md trong repo (không cần đọc lại chat cũ).
Hôm nay làm: việc 1 và 2 trong "Việc tiếp theo" (từng module một). Trả lời của mình:
- Việc 1 (Combo Lux 500/800): ...
- Việc 2 (Bé AI ở Vũng Tàu cũ): ...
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
- cop446 Sky An Tâm 7 (04/12): giữ giao diện cũ + 3 ô vùng + dòng "Đang xem giá ở", giá theo phường khách chọn ở cop464 (và ?phuong=), nút "Đăng ký ngay" → popup ws1GeneralForm (goicuoc "Sky An Tâm 7 - IQ4S (1 cam) - 205.000đ/tháng", tinhthanh như cop464). Nhóm chưa có giá → "Gọi báo giá"; TP.HCM giá khác nhau giữa các nhóm → "Chọn phường để xem giá" (bấm mở ô chọn phường cop464). Câu "Sky 195.000đ" ở ghi chú đổi theo giá Sky của phường. Hỏi đáp An Tâm nằm ở cop450 (không còn trong cop446).

## Code (repo)
- Sinh module: `python3 templates/tinh/build.py data/tinh-ho-chi-minh.json` → `modules/lap-mang-fpt-ho-chi-minh/m1-bang-gia_copN.html`
- Hero + schema head: `python3 templates/tinh/build_hero.py data/tinh-<tinh>.json` → `m0-hero_copN.html` (mẫu `templates/tinh/hero.html`; H1/nhãn mặc định theo `ten_ngan`/`ten`, đổi được bằng `hero.h1`/`hero.tag` trong data; "Chỉ từ" = giá Sky thấp nhất) + `head/lap-mang-fpt-<tinh>.html` (Service + Breadcrumb từ `mo_ta`, `khu_vuc_schema`, giá Sky thấp/cao nhất; FAQPage lấy từ `.smseo__q/.smseo__a` trong `m3-seo_copN.html`). `mo_ta` phải trùng meta description của trang. Tỉnh mới: data (+ `mo_ta`, `khu_vuc_schema`) + bài SEO m3 → build_hero.py.
- Module An Tâm: `python3 templates/tinh/build_antam.py data/tinh-ho-chi-minh.json` → `m2-an-tam_copN.html` (nội dung `templates/tinh/antam.json`, giá trong data `nhom.<N>.gia["SKY AN TAM 7" | "SKY AN TAM 7 2CAM"]`; dong-bo-gia.py so cả 2 mã này nếu /bang-gia-fpt có thẻ cùng data-code).
- Thẻ gói/ảnh/khuyến mãi: `templates/tinh/cards.json` · CSS `lmt.css` · JS `lmt.js` (window.lmtPrice) · giá + phường theo nhóm: `data/tinh-ho-chi-minh.json` (N9 ngoại thành, N13 nội thành, N15 Thạnh An, N12 Bình Dương cũ, N14 Vũng Tàu cũ).
- Commit đã dán: bảng giá cop464 ở d6cf90d; hero cop465 ở c0801d4; banner cop466 ở 070bd57 (`templates/tinh/banner_copN.html`, dùng chung); 04/12 chiều: Zalo/Gọi cop460/461 ở 573d651, Bé AI cop459 ở bbb753e (`be-ai_copN`, `popup-zalo_copN`, `popup-goi_copN`), cop450 + head ở 746c3a9, An Tâm cop446 ở cd4b09d (đã bỏ hỏi đáp), cop453 ở d56eb50 (`vi-sao-chon_copN`), cop469 ở 6cc36a6 (`templates/tinh/thiet-bi_copN.html`, dùng chung); cop449 quy trình 3 bước + cop446 bỏ link FA ở 54d4cf5 (`templates/tinh/quy-trinh_copN.html`, dùng chung, nút "Đăng ký ngay" cuộn tới form cop452, không có form thì hiện nút Gọi).
- Font Awesome: `<head>` của Light đã nạp sẵn /Styles/fontawesome/all.min.css (cùng file với link mitmmarketing, đã so md5). Trang TP.HCM không còn link FA nào trong module (04/12, icon vẫn hiện). Module tỉnh mới KHÔNG đưa link FA vào.
- Trang tỉnh chưa chạy Ads → chữ theo hướng SEO (Thao 04/12). Không dùng "Tổng đài" cho số 0933 000 870 (đó không phải tổng đài FPT) → ghi "hotline"/"Gọi 0933 000 870"; hero nhãn "Đăng ký Internet FPT • <Tỉnh>", nút "GỌI 0933 000 870" (mẫu hero.html đã đổi); footer + popup Gọi ghi "Hotline tư vấn" (Thao chọn 04/12). Còn "TỔNG ĐÀI 24/7" ở menu cop16 dùng chung – không đụng.
- Footer cop458: `templates/tinh/footer_copN.html` (dùng chung, địa chỉ văn phòng giống mọi tỉnh).
- Module An Tâm có tên tỉnh: lấy `ten_ngan` trong data (vd "Hồ Chí Minh"), thiếu thì dùng `ten`.
- Dán: chọn module xong gọi `__ghPut` NGAY (đừng `__get` trước). `__ghPut` giờ tự so trang thật (`o.live`); `live:false` = lần dán không ăn (gặp 04/12 ở lần dán thứ 3 cùng phiên) → tải lại trình sửa, chọn lại module, dán lại.
- Lấy code module từ trang thật vào repo (không qua chat): `python3 tools/lay-module.py <slug> copXXX <file_copN.html>` (bỏ class --js-*, style="" do trình sửa lưu).
- Ô chọn phường tìm được theo tên cũ: gõ "quận 7", "f12 gò vấp", "p. tân thuận", "tp thủ đức"… ra phường mới kèm dòng "Trước đây: …"; không thấy thì hiện dòng Gọi/Zalo. Bảng tên cũ `ten_cu` trong `data/tinh-<tinh>.json`, sinh bằng `python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<tinh>.json "<Tỉnh mới>"` (CSV từ repo github tranngocminhhieu/vietnamadminunits, MIT). Làm tỉnh khác: chạy ten-cu.py trước build.py.
- Dán vào Light bằng trình duyệt Claude: mở EditViewLight?url=<trang>, nạp tools/light-tools.js (fetch raw GitHub theo SHA + eval), bấm chọn module rồi `__ghPut('copXXX', path, SHA40)`. `__add()` thêm freecustom ở CUỐI trang; đổi thứ tự: `__move('copMoi','copDungSau')` (gọi API vị trí /Light1NoSession/ChangeModulePosition, không cần kéo thả).
- Bé AI cop459 lấy giá từ thẻ gói đang hiện ở cop464 (`data-value` của `.bai__pkg` = `data-code` thẻ `.lmt__card`): có giá → hiện giá + "Giá tại <khu vực>"; ô TP.HCM chưa chọn phường → câu `pricewait`; khu vực không bán gói → câu `pricecall` (2 câu sửa được trong khối dữ liệu Bé AI). Trang không có bảng giá thì dùng giá ghi trong Bé AI.
- 3 form cop459/460/461 lấy tỉnh/phường từ dòng "Đang xem giá ở" của bảng giá (`.lmt .lmt__where-name`) lúc mở form → trường `tinhthanh`. Trang không có bảng giá thì để trống.

## Trạng thái trang /lap-mang-fpt-ho-chi-minh (04/12 14:00)
- Thứ tự: menu cop16, cop466 banner, cop465 hero H1, cop464 bảng giá, cop446 Sky An Tâm 7, cop449 quy trình 3 bước, cop450 bài SEO, cop452 form "Để lại số", cop453 vì sao chọn, cop455 popup IP FPT (Ads), cop456 popup Zalo chào, cop457 GA4 cuộn nhanh, cop469 Thiết bị & camera, cop458 footer, cop459 Bé AI, cop460 popup Zalo, cop461 popup Gọi, cop467 nút gọi nổi (`templates/tinh/nut-goi-noi_copN.html`), cop468 thanh dưới mobile (`templates/tinh/thanh-duoi-mobile_copN.html`). Muốn chọn cop467/cop468 trong trình sửa: bấm vào chính nút nổi / chuyển trình sửa sang màn điện thoại.
- `__check` 04/12 14:00: chỉ còn og:image (việc 5 của Thao) + 2 ảnh menu cop16 thiếu alt (menu dùng chung).
- Thao đã trả lời 04/12: lắp trong ngày ở cả 3 vùng; nhận khách Côn Đảo/Cần Giờ/Thạnh An; CCCD địa chỉ cũ hay mới đều được; chung cư có thể trả trước 6 tháng; An Tâm 7 bán cả 3 vùng, chỉ ghi giá Bình Dương 205k/245k, vùng khác "Gọi báo giá".
- Nhóm giá fpt.vn không theo "nội/ngoại thành": Q5, Q6, Q8, Gò Vấp, Bình Tân ở nhóm Sky 205k; Q10, Q11 ở nhóm 265k; Tân Phú, TP Thủ Đức, Cần Giờ chia 2 nhóm. Vũng Tàu cũ không bán Sky F2/F3.
- Mobile: Light tự dựng trang landing rộng 445px rồi thu nhỏ (meta viewport thứ 2) – của nền tảng, không phải lỗi module.

## Việc tiếp theo
1. Combo Lux 500/800: CHỜ Thao chọn (A) giữ + thêm vào /bang-gia-fpt hay (B) đổi sang Internet Lux 500/800 (800k/1.000k); kèm ảnh Combo Lux 800 chưa có, dòng "Phù hợp nhà 1 trệt 3 lầu" của Sky F3, SpeedX1 ở nhóm Game thủ.
2. Bé AI ở Vũng Tàu cũ: nhà 1 trệt 2 lầu vẫn gợi ý Sky F2 (Vũng Tàu cũ không bán) → hiện "Gọi 0933 000 870 để em báo giá đúng khu vực". CHỜ Thao: giữ vậy hay gợi ý gói khác (vd Sky F1)?
3. Khi có trang tỉnh thứ 2: khối "Khu vực khác".
4. Thao tự làm: Metatitle "Lắp Mạng FPT Hồ Chí Minh – Giá Theo Phường, Lắp Trong Ngày"; ảnh đại diện JPG 1200×630 → ô Img trong Sửa trang. Gửi thử 1 form Zalo/Gọi/Bé AI sau khi chọn phường để xem mail có dòng tinhthanh.
