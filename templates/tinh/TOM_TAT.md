# TRANG TỈNH /lap-mang-fpt-<tinh> – tóm tắt để làm tiếp (05/12/2026, 12:30)

---- COPY TỪ ĐÂY VÀO CHAT MỚI ----
kết nối repo. Làm lô trang tỉnh /lap-mang-fpt-<tinh>.
Đọc trước: templates/tinh/TOM_TAT.md, templates/tinh/HOI_TINH.md, README.md trong repo (không đọc lại chat cũ).
Mỗi tỉnh 1 dòng (đã nhân bản trang trong Light):
- <Tỉnh> | https://fptwifishop.vn/EditViewLight?url=lap-mang-fpt-<tinh> | 1. vùng mặc định <…> 2. lắp <trong ngày / 24h / hẹn lịch> 3. FAQ riêng <…>
- <Tỉnh> | … | …
---- HẾT ----

## Đã xong (05/12)
- 9 trang: /lap-mang-fpt-ho-chi-minh, -dong-nai, -lam-dong, -tay-ninh, -can-tho, -an-giang, -ca-mau, -dong-thap, -vinh-long. Còn chờ Thao: og:image cả 9 (ô Img trang nhân bản chứa chữ "Light1Category/ManageCategory" → chọn ảnh lại); Lâm Đồng: metatitle có dấu + meta description (= `mo_ta`).
- Lô 05/12 trưa (An Giang cop548–565 · Cà Mau cop567–584 · Đồng Tháp cop586–603 · Vĩnh Long cop605–622): phiếu cả 4 = vùng mặc định tỉnh cùng tên, lắp trong ngày hoặc 24h (`--lap 24h`), không FAQ riêng. Vùng: An Giang cũ/Kiên Giang cũ (N17/N17B, 102) · Cà Mau cũ/Bạc Liêu cũ (N18/N18B, 64) · Đồng Tháp cũ/Tiền Giang cũ (N20/N20B, 102) · Vĩnh Long cũ/Bến Tre cũ/Trà Vinh cũ (N21/N21B/N21C, 124); cùng giá Sky 195k. `trang-tinh.py`: 19/19 khớp, title + mô tả khớp, FAQ 9/9 cả 4; còn og:image. Mẹo: `__dang` thật chạy >45s → gọi không await (`__dang(L,S).then(r=>window.__R=r)`) rồi đọc `window.__R` ở lần gọi sau.
- Giá trong bài SEO tự lấy từ data (`{GIA:..}`), đổi giá → build lại là bài cập nhật; tinh.py cảnh báo nếu "từ …đ" trong mo_ta lệch giá Sky thấp nhất (khi đó sửa cả ô mô tả trong Light).
- Còn làm được ngay (đã duyệt giá trên /bang-gia-fpt): Đà Nẵng, Huế, Khánh Hoà, Quảng Ngãi, Quảng Trị (đã thử tao-data). 15 tỉnh Bắc/Bắc Trung Bộ/Tây Nguyên ghi "chưa duyệt" → Thao duyệt giá trước. Đà Nẵng: nhóm N29 phía Đà Nẵng cũ chỉ còn 1 phường/xã (N30 Sky 205k có 15) — xem lại khi làm. Làm theo lô 3–4 tỉnh/chat.
- QUY TRÌNH NHANH (05/12 trưa): xem `templates/tinh/HOI_TINH.md` — phiếu 3 câu → `tao-data.py` (data tự dựng từ /bang-gia-fpt + CSV tỉnh cũ) → viết ô TODO `seo` → `tinh.py` → `__dang` → `__quanTri` + `__headTinh` (metatitle/mô tả/head 1 lần) → Claude tự chạy `trang-tinh.py` qua máy Mac. Thao chỉ: trả lời 3 câu, nhân bản trang, up og:image.
- Bài SEO: `tools/seo/seo-tinh.py` — đoạn chung + bảng giá tự sinh từ data; chữ riêng của tỉnh nằm trong `seo` của data (h2, tom_tat, mo_dau, gia_h3, gia_intro, nhan_nhom, ghi_chu_gia, phuong, faq, faq_ha_tang, ket). Lâm Đồng sinh lại khớp từng byte.
- Vì sao chọn + quy trình 3 bước: `templates/tinh/build_khung.py` theo `thong_tin.lap` (trong_ngay | 24h | hen_lich) + `thong_tin.vung_chu`.
- Cloud không tải được fptwifishop.vn: tải /bang-gia-fpt trên Mac (curl) → Google Ads/tam/bgf.html → stage sang cloud. CSV tên cũ đã nằm trong repo: `data/convert_legacy_2025_simple.csv` (MIT, vietnamadminunits).

## Đã chốt
- Schema head và câu FAQ của trang tỉnh: Thao duyệt sẵn (05/12) → sinh xong thì dán luôn, không cần hỏi lại.
- 1 trang TP.HCM `/lap-mang-fpt-ho-chi-minh`, ô chọn phường gồm TP.HCM cũ + Bình Dương cũ + Vũng Tàu cũ (không làm trang Bình Dương riêng). Mẫu URL cố định `/lap-mang-fpt-{tinh}`.
- Trang nhân bản từ /lap-mang-fpt trong Light, giữ các module chung, chỉ thay module khác. Làm 1 module/lần.
- Giá ghi thẳng vào từng trang, KHÔNG tải trực tiếp từ /bang-gia-fpt (Thao xác nhận lại 04/12). Thao đổi giá trên /bang-gia-fpt rồi nói "đồng bộ giá TP.HCM" → `python3 tools/dong-bo-gia.py data/tinh-ho-chi-minh.json` (báo lệch) → `--ghi` → build.py → __ghPut cop464. 04/12 14:30: 60 giá khớp, 0 lệch (chỉ Sky An Tâm 7 chưa có trên /bang-gia-fpt).
- Hàng 3 ô vùng trên ô chọn phường: TP.HCM / Bình Dương / Vũng Tàu (`vung` + `vung_mac_dinh` trong data). Mặc định ô Bình Dương (N12, Sky 195.000đ). Ô Vũng Tàu = N14. Ô TP.HCM (N9+N13+N15) khi chưa chọn phường thì ẩn số tiền, thẻ ghi "Chọn phường để xem giá" (bấm vào mở ô chọn phường). Mở danh sách thì chỉ hiện phường của ô đang chọn; gõ tìm thì tìm cả 3 vùng, chọn phường tự chuyển ô. Chọn phường thì giá theo phường, link ghi `?phuong=<slug>`; form ghi "TP. Hồ Chí Minh - <Phường>" hoặc "TP. Hồ Chí Minh - khu vực <vùng> cũ").
- Gói khu vực không bán thì ẩn. Mỗi nhóm 4 gói: Internet (Sky, F1, F2, F3) · Combo (Giga, Sky, Sky F1, Meta) · Game thủ (F-Game, Meta, Meta F1, SpeedX1) · Doanh nghiệp (Super300 Biz, Biz Plus, Internet Lux 500, Internet Lux 800 – mã `LUX 500`/`LUX 800` giá toàn quốc theo /bang-gia-fpt, Thao chọn 04/12; Lux 800 chưa có ảnh nên đầu thẻ là chữ). Sky F3 "Phù hợp nhà 1 trệt 3 lầu" và SpeedX1 ở nhóm Game thủ: Thao xác nhận đúng.
- Giao diện thẻ giống cop74 của /lap-mang-fpt, đầu thẻ là ảnh gói FPT (/Files/224/tin-tuc/bang-gia-*.webp), nhãn khuyến mãi nằm dưới ảnh.
- Khuyến mãi áp dụng mọi phường: "Trả trước 12 tháng: tặng IQ4S hoặc Play 4 + Cloud 12 tháng" (khách tự chọn camera; link /camera-fpt-iq4s, /camera-fpt-play-4), "Hoặc giảm 50K khi thanh toán trả sau". Gói Meta cũng có khuyến mãi.
- Phí hoà mạng ghi 300.000đ (Thao chốt 04/12; skill seo-viet đang ghi 299.000đ – không theo). Gói Wi-Fi 7 (SpeedX1…): 750.000đ (Thao 04/12) – đã ghi ở ghi chú cop470 và ghi chú cuối cop464 (3bb4346). Bài SEO cop450 mục "Chi phí lắp mạng…" đã thêm "(riêng gói Wi-Fi 7 SpeedX1 là 750.000đ)" + modem Wi-Fi 7 (Thao duyệt 04/12; mục này không nằm trong FAQ schema head). Chữ "Kết nối đến 100 thiết bị" của fpt.vn ở cop470 giữ nguyên, thẻ SpeedX1 cop464 "dưới 20 thiết bị" cũng giữ (Thao 04/12).
- Modem mặc định AX3000CV2, link /modem-fpt-ax3000cv2.
- Form đăng ký MỚI (ws1GeneralForm, mẫu đã chốt cop184): chỉ popup trong module giá; trường hoten, dienthoai (kiểm tra số), goicuoc = "Tên gói - giá/tháng", tinhthanh = "TP. Hồ Chí Minh - <Phường>". Không dùng form cũ w76 cho module này.
- Module Giá Wi-Fi 7 cop470 (04/12, ngay dưới cop464): mẫu khối "Các gói cước FPT Wi-Fi 7 siêu tốc độ" của fpt.vn/internet-wifi-7-xgspon, 4 gói SpeedX1 / SpeedX1 F1 / Combo SpeedX1 / Combo SpeedX1 F1 (ảnh /Files/224/tin-tuc/bang-gia-speedx1.webp, -speedx1-f1, -combo-speedx1, -combo-speedx1-f1 – Thao đã up 2 ảnh combo). Ô khu vực trên module = chỗ đang xem giá ở cop464 (bấm mở ô chọn phường); giá theo phường/vùng chọn ở cop464; nhóm thiếu giá → "Gọi báo giá" (Thạnh An: chỉ SpeedX1/F1). Nút "Tư vấn Zalo" thay "Xem chi tiết" của fpt.vn; "Đăng ký ngay" → popup ws1GeneralForm (goicuoc "Combo SpeedX1 - V.VIP - 369.000đ/tháng", tinhthanh như cop464).
- Wi-Fi 7 làm theo tỉnh (Thao chốt 04/12): làm trang tỉnh nào thì kiểm fpt.vn tỉnh đó có bán Wi-Fi 7 chưa; có thì cập nhật /bang-gia-fpt + gắn module Wi-Fi 7 vào trang tỉnh đó; chỗ không bán ghi "-" trên /bang-gia-fpt. TP.HCM 04/12: Combo SpeedX1 có ở mọi phường/xã đã kiểm (cả 8 xã trống trong bản quét 03/12 – do trang tải chưa đủ); Thạnh An không còn trong danh sách phường fpt.vn → giữ như /bang-gia-fpt.
- cop446 Sky An Tâm 7 (04/12): giữ giao diện cũ + 3 ô vùng + dòng "Đang xem giá ở", giá theo phường khách chọn ở cop464 (và ?phuong=), nút "Đăng ký ngay" → popup ws1GeneralForm (goicuoc "Sky An Tâm 7 - IQ4S (1 cam) - 205.000đ/tháng", tinhthanh như cop464). Nhóm chưa có giá → "Gọi báo giá"; TP.HCM giá khác nhau giữa các nhóm → "Chọn phường để xem giá" (bấm mở ô chọn phường cop464). Câu "Sky 195.000đ" ở ghi chú đổi theo giá Sky của phường. Hỏi đáp An Tâm nằm ở cop450 (không còn trong cop446).

## Code (repo)
- Sinh module: `python3 templates/tinh/build.py data/tinh-ho-chi-minh.json` → `modules/lap-mang-fpt-ho-chi-minh/m1-bang-gia_copN.html`
- 1 lệnh cho cả trang: `python3 tools/tinh.py <tinh> [--nguon bgf.html] [--ten-cu csv]`.
- Hero + schema head: `python3 templates/tinh/build_hero.py data/tinh-<tinh>.json` → `m0-hero_copN.html` (mẫu `templates/tinh/hero.html`; H1/nhãn mặc định theo `ten_ngan`/`ten`, đổi được bằng `hero.h1`/`hero.tag` trong data; "Chỉ từ" = giá Sky thấp nhất) + `head/lap-mang-fpt-<tinh>.html` (Service + Breadcrumb từ `mo_ta`, `khu_vuc_schema`, giá Sky thấp/cao nhất; FAQPage lấy từ `.smseo__q/.smseo__a` trong `m3-seo_copN.html`). `mo_ta` phải trùng meta description của trang. Tỉnh mới: data (+ `mo_ta`, `khu_vuc_schema`) + bài SEO m3 → build_hero.py.
- Module Wi-Fi 7: `python3 templates/tinh/build_wifi7.py data/tinh-<tinh>.json` → `m5-wifi7_copN.html` (nội dung `templates/tinh/wifi7.json`, CSS/JS `wifi7.css`/`wifi7.js` – window.wifi7Tinh; giá trong data `nhom.<N>.gia[<mã>]`, build báo lỗi nếu data chưa có giá). dong-bo-gia.py so cả 4 mã Wi-Fi 7; gói chỉ có giá toàn quốc trên /bang-gia-fpt thì ghi giá đó cho từng nhóm (nhóm ghi "-" thì bỏ), giống cách /bang-gia-fpt hiển thị.
- Module An Tâm: `python3 templates/tinh/build_antam.py data/tinh-ho-chi-minh.json` → `m2-an-tam_copN.html` (nội dung `templates/tinh/antam.json`, giá trong data `nhom.<N>.gia["SKY AN TAM 7" | "SKY AN TAM 7 2CAM"]`; dong-bo-gia.py so cả 2 mã này nếu /bang-gia-fpt có thẻ cùng data-code).
- Thẻ gói/ảnh/khuyến mãi: `templates/tinh/cards.json` · CSS `lmt.css` · JS `lmt.js` (window.lmtPrice) · giá + phường theo nhóm: `data/tinh-ho-chi-minh.json` (N9 ngoại thành, N13 nội thành, N15 Thạnh An, N12 Bình Dương cũ, N14 Vũng Tàu cũ).
- Font Awesome: `<head>` của Light đã nạp sẵn /Styles/fontawesome/all.min.css (cùng file với link mitmmarketing, đã so md5). Trang TP.HCM không còn link FA nào trong module (04/12, icon vẫn hiện). Module tỉnh mới KHÔNG đưa link FA vào.
- Trang tỉnh chưa chạy Ads → chữ theo hướng SEO (Thao 04/12). Không dùng "Tổng đài" cho số 0933 000 870 (đó không phải tổng đài FPT) → ghi "hotline"/"Gọi 0933 000 870"; hero nhãn "Đăng ký Internet FPT • <Tỉnh>", nút "GỌI 0933 000 870" (mẫu hero.html đã đổi); footer + popup Gọi ghi "Hotline tư vấn" (Thao chọn 04/12). Còn "TỔNG ĐÀI 24/7" ở menu cop16 dùng chung – không đụng.
- Footer cop458: `templates/tinh/footer_copN.html` (dùng chung, địa chỉ văn phòng giống mọi tỉnh).
- Module An Tâm có tên tỉnh: lấy `ten_ngan` trong data (vd "Hồ Chí Minh"), thiếu thì dùng `ten`.
- Dán (05/12): dùng `__dang([...], SHA)` — tự tìm module theo class, chọn bằng JS, lưu 1 lần, kiểm live (đã thử trên Đồng Nai). Cách cũ: chọn module xong gọi `__ghPut` NGAY (đừng `__get` trước). `__ghPut` giờ tự so trang thật (`o.live`); `live:false` = lần dán không ăn (gặp 04/12 ở lần dán thứ 3 cùng phiên) → tải lại trình sửa, chọn lại module, dán lại.
- Lấy code module từ trang thật vào repo (không qua chat): `python3 tools/lay-module.py <slug> copXXX <file_copN.html>` (bỏ class --js-*, style="" do trình sửa lưu).
- Ô chọn phường tìm được theo tên cũ: gõ "quận 7", "f12 gò vấp", "p. tân thuận", "tp thủ đức"… ra phường mới kèm dòng "Trước đây: …"; không thấy thì hiện dòng Gọi/Zalo. Bảng tên cũ `ten_cu` trong `data/tinh-<tinh>.json`, sinh bằng `python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<tinh>.json "<Tỉnh mới>"` (CSV từ repo github tranngocminhhieu/vietnamadminunits, MIT). Làm tỉnh khác: chạy ten-cu.py trước build.py.
- Dán vào Light bằng trình duyệt Claude: mở EditViewLight?url=<trang>, nạp tools/light-tools.js (fetch raw GitHub theo SHA + eval), bấm chọn module rồi `__ghPut('copXXX', path, SHA40)`. `__add()` thêm freecustom ở CUỐI trang; đổi thứ tự: `__move('copMoi','copDungSau')` (gọi API vị trí /Light1NoSession/ChangeModulePosition, không cần kéo thả).
- Bé AI cop459 lấy giá từ thẻ gói đang hiện ở cop464 (`data-value` của `.bai__pkg` = `data-code` thẻ `.lmt__card`): có giá → hiện giá + "Giá tại <khu vực>"; ô TP.HCM chưa chọn phường → câu `pricewait`; khu vực không bán gói → câu `pricecall` (2 câu sửa được trong khối dữ liệu Bé AI). Vũng Tàu cũ nhà 2 lầu → Sky F2 không bán → giữ câu "Gọi báo giá" (Thao chốt 04/12). Trang không có bảng giá thì dùng giá ghi trong Bé AI.
- 3 form cop459/460/461 lấy tỉnh/phường từ dòng "Đang xem giá ở" của bảng giá (`.lmt .lmt__where-name`) lúc mở form → trường `tinhthanh`. Trang không có bảng giá thì để trống.

## Trạng thái trang /lap-mang-fpt-ho-chi-minh (04/12 14:00)
- Thứ tự: menu cop16, cop466 banner, cop465 hero H1, cop464 bảng giá, cop470 Wi-Fi 7, cop446 Sky An Tâm 7, cop449 quy trình 3 bước, cop450 bài SEO, cop452 form "Để lại số", cop453 vì sao chọn, cop455 popup IP FPT (Ads), cop456 popup Zalo chào, cop457 GA4 cuộn nhanh, cop469 Thiết bị & camera, cop458 footer, cop459 Bé AI, cop460 popup Zalo, cop461 popup Gọi, cop467 nút gọi nổi (`templates/tinh/nut-goi-noi_copN.html`), cop468 thanh dưới mobile (`templates/tinh/thanh-duoi-mobile_copN.html`). Muốn chọn cop467/cop468 trong trình sửa: bấm vào chính nút nổi / chuyển trình sửa sang màn điện thoại.
- Nhóm giá fpt.vn không theo "nội/ngoại thành": Q5, Q6, Q8, Gò Vấp, Bình Tân ở nhóm Sky 205k; Q10, Q11 ở nhóm 265k; Tân Phú, TP Thủ Đức, Cần Giờ chia 2 nhóm. Vũng Tàu cũ không bán Sky F2/F3.
- Mobile: Light tự dựng trang landing rộng 445px rồi thu nhỏ (meta viewport thứ 2) – của nền tảng, không phải lỗi module.

## Trang /lap-mang-fpt-dong-nai (05/12)
- Nhân bản từ TP.HCM, cop471–489 (cùng thứ tự TP.HCM: 471 banner, 472 hero, 473 bảng giá, 474 Wi-Fi 7, 475 An Tâm, 476 quy trình, 477 SEO, 478 Để lại số, 479 vì sao chọn, 483 thiết bị, 484 footer, 485 Bé AI, 486/487 popup Zalo/Gọi, 488/489 nút nổi/thanh mobile). Data `data/tinh-dong-nai.json`: 2 vùng N6 Đồng Nai cũ / N6B Bình Phước cũ (cùng giá).

## Trang /lap-mang-fpt-lam-dong (05/12)
- Nhân bản từ TP.HCM, cop490–508. Data `data/tinh-lam-dong.json`: 3 vùng Lâm Đồng cũ (N26+N27) / Bình Thuận cũ (N26B+N27B, ma_bgf N26/N27) / Đắk Nông cũ (N28); N27/N27B = 11 phường Sky 200k. `thong_tin` ghi câu trả lời phiếu hỏi.
- Không cam kết lắp trong ngày → hero H1 riêng (`hero.h1`), quy trình 3 bước bản riêng (`modules/lap-mang-fpt-lam-dong/quy-trinh_copN.html`), vì sao chọn ô "Theo phường". Wi-Fi 7 + An Tâm 7: Gọi báo giá; SpeedX1 ở bảng giá: Gọi báo giá.
- Thao làm: metatitle (đang "Lap mang wifi fpt lam dong", không dấu), meta description = `mo_ta` trong data, og:image.

## Trang /lap-mang-fpt-tay-ninh (05/12)
- Nhân bản từ Lâm Đồng, cop509–527 (510 hero, 511 bảng giá, 512 Wi-Fi 7, 513 An Tâm, 514 quy trình, 515 SEO, 516 Để lại số, 517 vì sao chọn). Dán bằng __dang (8/8 live) + schema head (Service, Breadcrumb, FAQPage 9 câu).
- Data `data/tinh-tay-ninh.json`: 2 vùng Tây Ninh cũ (N11+N16) / Long An cũ (N11B+N16B, ma_bgf N11/N16), mặc định Tây Ninh cũ, cùng giá. N16 = 6 phường Sky 200k (Tân Ninh, Long Hoa, Trảng Bàng / Tân An, Khánh Hậu, Long An). Tên cũ: ten-cu.py lọc theo `tinh_cu` của nhóm (bỏ "Phường 4" lẫn giữa TP Tây Ninh và TP Tân An). Ô Img (og:image) trong form Sửa đang chứa chữ "Light1Category/ManageCategory" (sai, do nhân bản) → Thao chọn ảnh lại.
- Phiếu hỏi 05/12: lắp trong ngày hoặc 24h tuỳ nơi; phường/xã có trong bảng giá = đã có hạ tầng (vẫn khảo sát); chung cư ít, trả trước 6 tháng; SpeedX1/Wi-Fi 7/An Tâm 7: Gọi báo giá. Sky F2/F3 fpt.vn không bán → ẩn.
- `trang-tinh.py tay-ninh` 05/12 10:20: 19/19 module khớp, title + description khớp, FAQ 9/9; còn thiếu og:image (Thao).

## Trang /lap-mang-fpt-can-tho (05/12, làm theo quy trình mới)
- Nhân bản từ Tây Ninh, cop528–546 (529 hero … 536 vì sao chọn). 3 vùng Cần Thơ cũ (N19, 32) / Sóc Trăng cũ (N19B, 43) / Hậu Giang cũ (N19C, 28), cùng giá, Sky 195k. Lắp: trong ngày hoặc 24h, hỗ trợ trong ngày nếu khách cần. FAQ riêng Claude viết (giá 3 vùng, cần gấp trong ngày, chung cư).
- Tên trang tạm "Lăp mang fpt can tho" → Claude thay bằng metatitle (`__headTinh` ghiDe). `trang-tinh.py`: 19/19 khớp, title + mô tả khớp, FAQ 9/9; còn og:image.
- tao-data: tỉnh cũ của phường/xã xét theo xã cũ nhập nguyên (bỏ qua xã cũ bị chia tách trùng tên) — Cần Thơ có 14 phường/xã như vậy.

## Việc tiếp theo
1. Ảnh Internet Lux 800: CHỜ Thao up ảnh (vd /Files/224/tin-tuc/bang-gia-lux-800.webp) rồi gửi đường dẫn → thêm `img` vào thẻ `LUX 800` trong cards.json → build.py → dán cop464. (/bang-gia-fpt cũng chưa có ảnh Lux 800; thẻ Lux 500 ở đó ghi cao 380, ảnh thật 528×426.)
2. Cách kiểm "fpt.vn có bán Wi-Fi 7" cho tỉnh khác – CHỜ Thao xác nhận. Dữ liệu 04/12: trang /internet-wifi-7-xgspon, trang chi tiết gói và trang đăng ký (checkout) của fpt.vn hiện đủ 4 gói cùng giá ở MỌI nơi (thử Cà Mau vẫn nhận đơn); chỉ danh sách /internet/ca-nhan đổi theo phường: có Combo SpeedX1 V.VIP ở TP.HCM, không có ở Cà Mau; SpeedX1, SpeedX1 F1, Combo SpeedX1 F1 không hiện ở /internet/ca-nhan nơi nào (kể cả TP.HCM). /bang-gia-fpt đang để SpeedX1/F1 "Giá toàn quốc".
3. Đã có 4 trang tỉnh: làm khối "Khu vực khác" (link chéo các trang tỉnh).
4. Thao tự làm: Metatitle "Lắp Mạng FPT Hồ Chí Minh – Giá Theo Phường, Lắp Trong Ngày"; ảnh đại diện JPG 1200×630 → ô Img trong Sửa trang. Gửi thử 1 form Zalo/Gọi/Bé AI sau khi chọn phường để xem mail có dòng tinhthanh.
