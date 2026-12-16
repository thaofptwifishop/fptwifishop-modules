# Quy tắc viết tin tức fptwifishop.vn

Bài là hướng dẫn, không phải trang bán hàng. Xưng "bạn". Bản gốc kỹ năng: Mac `viet bai tin tuc/ky-nang-chuan-bai-fptwifishop-v2.txt`.

## Quy trình (Claude làm hết, kể cả tạo bài trên Light)
0. Thao chốt 08/12: TRƯỚC khi viết, gửi Thao dàn ý + các ý cần anh xác nhận (sự thật chưa chắc, 1–2 kinh nghiệm thực tế anh bổ sung) → Thao trả lời mới viết. Site không dùng backlink, chỉ index thủ công → bài lên top nhờ chất lượng + chủ đề + link nội bộ.
1. `python3 tools/bai.py moi <slug> "<title>" "<desc>" "<keyword>"` → khung `nguon/<slug>.html` + danh-sach.json + kiểm trùng (≥80% → báo Thao trước) + gợi ý link.
2. Viết trong `nguon/<slug>.html`. Chỗ ảnh `<!-- ẢNH n -->`; báo Thao số ảnh (ô "Yêu cầu về ảnh" để trống).
3. `python3 tools/bai.py xong <slug>` → build + check-bai + commit + push, in SHA và lệnh Light. Lưu `bai/<slug>.html` vào Mac `viet bai tin tuc`. Gửi tiêu đề + mô tả trong chat.
4. Light (trình duyệt trong app, trang `/Light1Product/ManageProduct?type=blog&categoryID=0&take=100&nameSort=createDateDESC`), nạp light-tools theo SHA: `eval(await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/light-tools.js')).text())`
   - Bài mới: `await __baiTao(slug, SHA)` (danh mục Tin tức) → ~8s sau `await __baiKiem(slug, {title, desc})`.
   - Bài mới tạo xong: gán `blog-<id>` cho footer (adsID 1192274) + cột phải (adsID 1209583) qua `/Light1Ads/UpdateModuleShared` (đọc danh sách cũ rồi nối thêm, xem CONG_CU_LIGHT.md).
   - Bài đã có: `await __baiDan(slug, SHA)` (tự sao lưu; hoàn tác: mở Sửa → `__baiUndo(slug)`). Bài cũ ngoài 100 dòng: thêm `&name=<1 từ trong tên>`.
   - Đủ `live, h1ok, titleOk, desc, faqSchema` = true là xong. Không chụp màn hình/bấm chuột trừ khi báo lỗi.
5. Thao tạo ảnh trên Light xong: `await __baiAnh(slug, SHA)` → `python3 tools/them-anh.py <slug> '<JSON>'` → `bai.py xong` → `__baiDan` (ảnh có width/height).
6. Lighthouse: `node tools/lighthouse.js <file>` (không mở file báo cáo).

Sửa bài Light AI có sẵn: Mac curl trang về `tam/` → stage → `python3 tools/lay-bai.py <file>` → check-bai xem "Tên lạ" (hỏi Thao, đúng thì thêm `data/tu-da-chot.json`) → sửa → bước 3–4.

## Văn phong
- Thao 09/12: quy tắc dưới đây không cứng cho mọi bài. Bài nào thấy quy tắc làm bài kém đi (vd top 0 cần đoạn trả lời 2 câu dưới H2) → hỏi Thao, anh duyệt thì làm khác.
- Câu ≤20 chữ. Đoạn ≤2 câu, ≤40 chữ. Mở bài ≤50 chữ, câu đầu trả lời thẳng tiêu đề.
- Dưới H2: 1 câu rồi danh sách/bảng/thẻ giá; sau đó không tóm tắt lại. 5–7 H2, tổng ≤1.500 chữ.
- FAQ: H2 "Câu hỏi thường gặp" → 4–5 H3, trả lời 25–50 chữ (build tự thêm schema FAQPage). Kết luận ≤3 câu.
- In đậm ≤1 chỗ/đoạn, không in đậm từ khoá. Bảng ≤4 cột.
- 1–2 hộp Lưu ý `<p style="background:#FFF4E5;border-left:4px solid #F26F21;padding:10px 14px;border-radius:6px;"><strong>Lưu ý:</strong> …</p>`; ≤1 hộp Mẹo (nền #EAF4FF, viền #0A5DAA).
- Cấm: "Trong bài viết này", "Hãy cùng tìm hiểu", "Trước khi…" đầu câu, "một cách nhanh chóng/hiệu quả", "đóng vai trò quan trọng", "Nhìn chung", "Tóm lại".

## SEO
- Tiêu đề 50–60 ký tự, từ khoá đầu. Mô tả 150–160 ký tự, có từ khoá.
- Từ khoá ở câu đầu, ≥2 H2, ≥1 H3, alt 1 ảnh. Viết đúng FPT, WiFi, Hi FPT, FPT Play.
- 3–5 link nội bộ, bắt buộc /lap-mang-fpt; chọn bằng `trang.py lien-ket`. Đăng xong: đề xuất 1–2 bài cũ cùng chủ đề thêm 1 câu link VỀ bài mới (Thao duyệt câu trước khi dán). Trang có thật mà thiếu: `trang.py them <url> <loai> "<tiêu đề>"`.

## Giá (không gõ số — check-bai báo LỖI; giá tự đổi khi chạy đồng bộ)
- Gói có giá cụ thể → ưu tiên THẺ GIÁ (Thao 08/12): `{THE_GOI:<tinh>:<MÃ>,<MÃ>[:<phuong>]}` — mã trong templates/tinh/cards.json (vd `COMBO GIGA V.VIP,COMBO SKY V.VIP`, `SKY,SKY F1`), tự kèm ghi chú "Giá áp dụng khu vực tỉnh; nội thành TP.HCM, Hà Nội gọi báo giá". Wi-Fi 7: `{THE_WIFI7:<tinh>}`; tặng camera: `{THE_ANTAM:<tinh>}`.
- Giá trong câu: `{GIA:<MÃ>@<tinh>[/<phuong>]}`. Bảng nhiều gói: `{BANG_GIA:<tinh>:<nhom>[:<phuong>]}` (internet | combo | game | doanh-nghiep).
- Giá app FPT Play, box, cước cộng camera: `{GIA:V.VIP 1@chung}`, `{GIA:FPT Play Box@chung}`, `{GIA:Camera trả sau@chung}` (data/chung.json gia_chung).
- Không ghi giá sau giảm ("chỉ còn…"), không nói giá khuyến mãi "mãi mãi".
- Đổi giá: Mac curl `/bang-gia-fpt` → `tam/bgf.html` và `/lap-dat-fpt-play` → `tam/lfp.html`, `/lap-mang-fpt` → `tam/lmf.html`, stage → `python3 tools/dong-bo-tat-ca.py --nguon bgf.html --play lfp.html --lmf lmf.html` → commit + push → `await __baiDanNhieu([slug...], SHA)` (lệnh in sẵn danh sách; trang tải lại giữa các bài, chạy lại `__baiDanNhieu()` đến khi `xong`).

## Sự thật (data/chung.json — sửa ở đó trước)
- Phí hoà mạng 300.000đ (luôn ghi 300.000đ, kể cả trang nào ghi 299.000đ), Wi-Fi 7: 750.000đ; công lắp miễn phí; không đặt cọc, cước trả sau theo tháng; gói Internet có modem WiFi 6.
- Camera: trả trước 12 tháng tặng camera; trả sau tặng camera tuỳ khu vực, cước +`{GIA:Camera trả sau@chung}`/tháng, chỉ Combo Giga V.VIP và Combo Sky V.VIP.
- Không bịa giá, khuyến mãi, tốc độ, địa chỉ, mật khẩu mặc định, tính năng app → hỏi Thao. Không tên/chức danh cá nhân, không nhắc website khác, không gắn tỉnh (trừ bài khu vực).
- Lắp mới: `<a href="tel:0933000870">0933 000 870</a>` (gọi/Zalo, "Hotline tư vấn", không gọi là tổng đài) đúng 2 lần ngoài thẻ giá: giữa bài + kết luận.
- Khách đang dùng FPT (báo hỏng, cài đặt modem, chuyển địa điểm, hợp đồng, hoá đơn): tổng đài 1900 6600 hoặc app Hi FPT. 0933 chỉ cho lắp mới, nâng gói, hỏi giá.
- Thao 16/12, áp dụng khi viết MỚI hoặc VIẾT LẠI: không hẹn giờ phản hồi ("liên hệ trong 30 phút", "15–30 phút"), không hẹn giờ xử lý sự cố ("trong 25–55 phút"), không "cài giúp miễn phí", không "nhanh hơn tổng đài"; không dùng lời khen của khách kiểu "có sự cố cứ nhắn Zalo anh".
- Soi trang đang chạy so với chung.json: Mac `SHA=<sha> bash soi-su-that.sh [/duong-dan ...]` (tải từ repo tools/).

## Lỗi Light đã gặp
- Ảnh chèn trên Light có thể bị bọc trong `<h2>` → ảnh phải nằm trong `<p>`.
- Light không tạo danh sách đánh số thật. Ngày hiện kiểu Mỹ. Ảnh "Tin mới nhất" thiếu width/height.

## Kinh nghiệm (08/12 – bài đăng ký FPT Play, xem VTVcab)
- Đề tài từ cụm từ tìm kiếm (bot 247): hỏi kênh/tính năng → soi ảnh danh sách kênh `/Files/224/danh-sach-kenh-fpt-play-22-10-2026.webp` trước. Không có → viết thật "chưa có" + cách khác + dẫn về FPT Play/combo; báo Thao duyệt câu trả lời trước khi đăng.
- Ảnh thật có sẵn trên web (danh sách kênh, ảnh trang đích) → chèn thẳng với width/height thật, không đặt ô ẢNH ở đó.
- Số ô `<!-- ẢNH n -->` = số ảnh Thao định tạo (thường 1). Bài không tạo ảnh Light → xoá ô trước khi dán lại.
- Từ khoá dài (4–5 chữ) đặt nguyên văn vào 2 H2 + 1 H3 ngay khi viết, đỡ sửa lại.
- Không chắc tên mục trong app (FPT Play, VTVcab ON…) → viết chung "mục mua gói", "làm theo hướng dẫn trên app", không bịa tên nút.
- `bai.py xong` commit mọi thay đổi trong tin-tuc → nhiều bài chung 1 SHA, dán 1 lần bằng `__baiDanNhieu`.
