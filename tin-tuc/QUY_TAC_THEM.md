# Quy tắc tin tức – phần ít dùng (tách từ QUY_TAC.md 24/12). Chỉ mở mục cần

## Gộp bài
GỘP BÀI (Thao duyệt bài nào gộp về bài nào): `python3 tools/bai.py gop <bài giữ> <bài cũ> […]` → chạy lệnh Light in ra: `__gop.thu` (xem trước, không ghi) → `__gop.chay()` (301 → gỡ 2 sitemap → bỏ danh mục → đổi link + bài liên quan, tự sao lưu, tự kiểm) → `bai.py gop --ghi …` (sửa repo + NHAT_KY). 301 chưa chạy thì tự dừng, chưa đụng gì khác; chạy lại được. Viết xong bài giữ rồi mới gộp.
   `gop` chặn tới khi ghi chú `soat` của bài giữ có dòng `gop: /bai-cu` (đã đưa cụm 365 ngày của bài cũ vào).

## Đổi giá
- Cả trang lẫn bài: 1 lệnh, xem `bang-gia/QUY_TRINH_GIA.md` mục đầu. Bài dán bằng `await __baiDanNhieu([slug...], SHA)` in sẵn (trang tải lại giữa các bài, chạy lại `__baiDanNhieu()` đến khi `xong`). Bài Thao bảo giữ giá cũ: `data/dong-bo-giu.json` mục `bai`.

## Xem Search Console (chỉ xem; "Yêu cầu lập chỉ mục" Thao bấm tay)
- Lệnh: `gsc_chon_bai` (chọn bài viết lại), `gsc_bai`, `gsc_nhieu_bai` (tổng nhiều bài 1 lần), `gsc_tim`, `gsc_so_sanh(urls, ngày sửa)`, `gsc_co_hoi` (cụm vị trí 5–20), `gsc_index` (≤20 bài). Số liệu trễ 3 ngày.
- MCP không có trong chat (app Claude trên Mac chưa mở) → `python3 tools/bai.py gsc <slug>` rồi mở bằng trình duyệt app Claude (tài khoản thaofptwifishop).
- `bai.py gsc-so <slug>` (tuỳ chọn, dán nguyên kết quả gsc_bai để dò hết cụm): THIEU = chữ khách gõ không còn trong bài → thêm vào tiêu đề, H2/H3 hoặc FAQ; CHI TRONG THAN = cụm có lượt nhấp thì đưa lên tiêu đề/H2. HANG THAP (hạng >15 hoặc ít hiển thị) gom theo chữ còn thiếu: nhóm hợp bài, nhiều hiển thị → thêm 1 H3/FAQ. Cụm không hợp bài hoặc vô nghĩa ("1 năm thì sao") → bỏ qua, không nhồi.
- Ý cũ không có cụm nào → được cắt. Google ẩn cụm ít người tìm → ý còn phân vân thì hỏi Thao.
- "khong co dong nao"/hiển thị ~0 → `gsc_index` xem đã index chưa; chưa index → xét gộp vào bài khác thay vì viết lại.
- Chọn đề tài: `kw_y_tuong` tự gộp biến thể và bỏ cụm đã có bài (đầu kết quả ghi cụm bị bỏ → trang nào); xem cả cụm bị bỏ thì `chi_chua_co_bai=false`.
- Bài MỚI: đã có trang vị trí ≤20 → sửa trang đó, không viết bài mới. Không có dữ liệu là bình thường → dùng danh sách bot 247.
- Repo công khai: không chép số liệu Search Console lên đây, chỉ báo trong chat.
- Sau ~3 tuần: `gsc_so_sanh`.

## Bài nào sửa trong repo mà chưa dán lên web
Mac: `bash bai.sh lech bai` (~10 giây): CU = web còn bản cũ (in sẵn lệnh dán), LA = có câu ai đó gõ tay trên web, in câu đó ra → đưa vào repo bằng `bai.py sua` trước rồi mới dán.

## Bài cũ chưa có trong repo (chạy trên Mac, thư mục "viet bai tin tuc")
- Chọn bài: `bash bai.sh cu 1` (chấm lại, ~20 giây) → MCP `gsc_chon_bai` = 1 bảng: hiển thị, vị trí, cụm lớn nhất, điểm lỗi + danh sách 0 hiển thị để xét gộp. Chưa có `gsc_chon_bai` (Thao chưa chạy `cai-dat.sh`) → `bash bai.sh cu 15` + `gsc_nhieu_bai`.
- Đọc: `bash bai.sh xem <slug> dan-y` trước, rồi chỉ đọc đoạn cần (`20-45` hoặc `"chữ cần tìm"`).
- Viết lại cả bài → `bai.py viet`. Chỉ sửa vài câu → `bash bai.sh tai <slug>`, stage, `bai.py nhap <file>` → `bai.py sua` → `bai.py xong --nho <slug>` (bài cũ chưa đạt chuẩn: chỉ chặn LỖI MỚI so với bản lúc nhập, lỗi cũ để dành khi viết lại; vd thêm link ngược).
- Vài câu ở NHIỀU bài: `tools/doi-chu.js` + `tools/doi-cau.js`.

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
