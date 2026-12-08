# Quy tắc viết tin tức fptwifishop.vn

Bản gốc đầy đủ (kỹ năng dán vào Light): Mac `Desktop/viet bai tin tuc/ky-nang-chuan-bai-fptwifishop-v2.txt`.
Bài là hướng dẫn, không phải trang bán hàng. Xưng "bạn". Mỗi bài 1 file HTML, dán nguyên khối vào nội dung Light.

## Quy trình
0. Chọn đề tài: `python3 tools/trang.py kiem "<từ khoá>"` → có trang ≥80% trùng thì báo Thao trước (sửa bài cũ / đặt link qua lại thay vì viết mới). check-bai.js cũng tự nhắc.
1. Thêm bài vào `danh-sach.json` (file, title, desc, keyword, url, status).
2. Viết `bai/<slug>.html`. Chỗ ảnh để `<!-- ẢNH n -->`; báo Thao số ảnh cho Light tự tạo, ô "Yêu cầu về ảnh" để trống.
3. `node tools/check-bai.js tin-tuc/bai/<slug>.html` → sửa hết LỖI, xem NHẮC.
4. Báo cáo Lighthouse: `node tools/lighthouse.js <file1> [file2]`. Không đọc file báo cáo trực tiếp.
5. Commit + push. Luôn lưu thêm file HTML vào Mac `~/Desktop/viet bai tin tuc/` (device_bash/device_commit_files; chưa gắn thư mục thì nhắc Thao gắn). Tiêu đề + mô tả gửi riêng trong chat.

## Sửa bài Thao viết bằng Light AI (có ảnh sẵn)
1. Mac: `curl -s https://fptwifishop.vn/<slug> -o "~/Desktop/viet bai tin tuc/tam/<slug>.html"` → stage → `python3 tools/lay-bai.py <file>` → `tin-tuc/nguon/<slug>.html` đúng nội dung Light (ảnh, ALT giữ nguyên) + dòng trong danh-sach.json.
2. `node tools/check-bai.js tin-tuc/nguon/<slug>.html`: xem "Tên lạ" (AI hay tự thêm tên gói/thiết bị/tính năng) và "Tên gói combo thiếu chữ Combo" → bỏ hoặc hỏi Thao; đúng thì thêm `data/tu-da-chot.json`.
3. Sửa theo quy tắc dưới, chèn giá bằng thẻ, ghi title/desc/keyword mới vào danh-sach.json → build → check → dán (`__baiDan` tự đổi cả Tên bài, Tiêu đề SEO, Mô tả theo danh-sach.json).

## Văn phong
- Câu ≤20 chữ, 1 ý. Đoạn ≤2 câu, ≤40 chữ. Mở bài ≤50 chữ, câu đầu trả lời thẳng tiêu đề.
- Dưới H2: 1 câu rồi vào danh sách/bảng. Sau bảng/danh sách không viết đoạn tóm tắt.
- 5–7 H2. FAQ: H2 "Câu hỏi thường gặp" → thẳng H3, 4–5 câu, mỗi trả lời 25–50 chữ. Kết luận ≤3 câu. Tổng ≤1.500 chữ.
- In đậm ≤1 chỗ/đoạn, không in đậm từ khoá. Bảng ≤4 cột.
- 1–2 hộp Lưu ý: `<p style="background:#FFF4E5;border-left:4px solid #F26F21;padding:10px 14px;border-radius:6px;"><strong>Lưu ý:</strong> …</p>`
- ≤1 hộp Mẹo: `<p style="background:#EAF4FF;border-left:4px solid #0A5DAA;padding:10px 14px;border-radius:6px;"><strong>Mẹo:</strong> …</p>`
- Cấm: "Trong bài viết này", "Hãy cùng tìm hiểu", "Trước khi…" đầu câu, "một cách nhanh chóng/hiệu quả", "đóng vai trò quan trọng", "Nhìn chung", "Tóm lại".

## SEO
- Tiêu đề 50–60 ký tự, từ khoá đầu. Mô tả 150–160 ký tự, có từ khoá.
- Từ khoá: câu đầu, ≥2 H2, ≥1 H3, alt 1 ảnh. Luôn có dấu; viết đúng FPT, WiFi, Hi FPT, FPT Play.
- 3–5 link nội bộ, bắt buộc /lap-mang-fpt. Còn lại chọn bằng `python3 tools/trang.py lien-ket "<từ khoá>" [url bài]` (trang trong `data/trang.json`, bỏ noindex/rác). check-bai báo link không có trong trang.json hoặc tới trang noindex; trang có thật mà thiếu (sitemap sót) thì `trang.py them <url> <loai> "<tiêu đề>"`.

## Nội dung
- Không bịa giá, khuyến mãi, tốc độ, địa chỉ, giờ làm, mật khẩu mặc định, tính năng app. Không chắc → hỏi Thao.
- Giá gói: chỉ viết `{GIA:<MÃ>@<tinh>}` (vd `{GIA:SKY@ho-chi-minh}`, nhóm mặc định của tỉnh); bài phường khác nhóm mặc định: `{GIA:<MÃ>@<tinh>/<phuong>}` (vd `{GIA:SKY@ho-chi-minh/tan-dinh}`; tên trùng thì build báo slug cần ghi, vd `xa-thanh-an-2`). Bảng giá: `{BANG_GIA:<tinh>:<nhom>[:<phuong>]}` (nhom = internet | combo | game | doanh-nghiep) → bảng 4 cột + dòng link "Xem giá theo phường" (cột 4 lấy `phu_hop` trong templates/tinh/cards.json) ; 4 thẻ gói Wi-Fi 7 (ảnh, giá, nút Đăng ký = gọi, Tư vấn Zalo; không JS): `{THE_WIFI7:<tinh>[:<phuong>]}` ; thẻ giá combo chọn gói (ảnh từ templates/tinh/cards.json): `{THE_COMBO:<tinh>:<MÃ>,<MÃ>[:<phuong>]}` (vd `{THE_COMBO:ho-chi-minh:COMBO GIGA V.VIP,COMBO SKY V.VIP}`) — check-bai bỏ qua link trong khối thẻ; trong `tin-tuc/nguon/<slug>.html`, build `python3 tools/build-bai.py <slug>` ra `bai/`. Giá app FPT Play (V.VIP 1/2), FPT Play Box, cước cộng thêm camera trả sau: `{GIA:<MÃ>@chung}` (data/chung.json gia_chung). Không gõ số giá (check-bai.js báo LỖI). Bài không cần giá thì link /lap-mang-fpt. Không ghi giá sau giảm ("chỉ còn xxxK"); không nói giá khuyến mãi "duy trì mãi mãi".
- Không tên/chức danh cá nhân, không nhắc website khác, không gắn tỉnh (trừ bài khu vực).
- Được dùng: phí hoà mạng 300.000đ (Thao 08/12: luôn ghi 300.000đ, kể cả khi trang nào đó ghi 299.000đ), công lắp miễn phí; không đặt cọc, cước trả sau theo tháng; mọi gói Internet có modem WiFi 6.
- Camera (Thao 08/12): trả trước 12 tháng tặng camera; trả sau tặng camera tuỳ khu vực, cước +`{GIA:Camera trả sau@chung}`/tháng, chỉ Combo Giga V.VIP và Combo Sky V.VIP.
- Liên hệ lắp mới: `<a href="tel:0933000870">0933 000 870</a>` (gọi/Zalo) đúng 2 lần: giữa bài + kết luận.
- Khách đang dùng FPT (báo hỏng, nâng gói, thêm dịch vụ, chuyển địa điểm): tổng đài 1900 6600 hoặc /hi-fpt.

## Dán bài lên Light (1 lệnh, đã chạy 05/12 bài Hội Nghĩa id 246320)
1. Commit + push bài, lấy SHA đầy đủ.
2. Trình duyệt: mở `https://fptwifishop.vn/Light1Product/ManageProduct?type=blog&categoryID=0&take=100&nameSort=createDateDESC&name=<slug>`. Ô tìm kiếm lọc theo TÊN bài: nếu tên đã đổi khác slug thì `name=<1 từ trong tên>` (vd `name=SpeedX`), `__baiDan` vẫn tìm đúng dòng theo link /<slug>.
3. 1 lệnh JS: nạp light-tools theo SHA (`eval(await (await fetch(raw/<SHA>/tools/light-tools.js)).text())`) → `await __baiDan('<slug>', SHA)` — Tên bài + Tiêu đề SEO = `title`, Mô tả + Meta mô tả = `desc` trong danh-sach.json (ghi đè riêng: `{ten, tieuDeSeo, moTa}`). Kết quả `live, h1ok, titleOk, desc, faqSchema` đều true là xong; tự sao lưu bản cũ (nội dung + tên + mô tả), tự đồng ý hộp "lưu thay đổi". Bài không có trong danh sách tìm kiếm → lệnh tự tìm theo H1 rồi báo chạy lại.
- build-bai.py tự thêm schema FAQPage từ mục "Câu hỏi thường gặp" (bỏ qua nếu nguồn đã có FAQPage).
- Hoàn tác: mở form Sửa của bài → `__baiUndo('<slug>')`.
- Không chụp màn hình, không bấm chuột; chỉ xem thêm khi kết quả báo lỗi.

## Lỗi Light đã gặp
- Chèn ảnh trên Light có thể bị bọc trong `<h2>` (bài khuyến mãi 03/12) → ảnh phải nằm trong `<p>`.
- Light không tạo danh sách đánh số thật. Ngày hiện kiểu Mỹ. Ảnh "Tin mới nhất" không cache, thiếu width/height.
