# Quy tắc viết tin tức fptwifishop.vn

Bài là hướng dẫn, không phải trang bán hàng. Xưng "bạn". Bản gốc kỹ năng: Mac `viet bai tin tuc/ky-nang-chuan-bai-fptwifishop-v2.txt`.

## Quy trình (Claude làm hết, kể cả tạo bài trên Light) — 17/12 dùng CHỮ GỌN, không gõ/đọc HTML
00. Search Console (Thao 17/12, bắt buộc cho bài mới VÀ bài cũ viết lại), dùng MCP `search-console` (Mac): bài cũ → `gsc_bai(slug, limit=200)` + `gsc_index([slug])`; bài mới → `gsc_tim("<từ khoá>")` và thêm `theo="page"`. Gửi cụm từ kèm dàn ý cho Thao. Viết xong, TRƯỚC `xong`: `bai.py gsc-so <slug> <<'E'` + dán nguyên kết quả `gsc_bai` → xử lý dòng THIEU, xem nhóm HANG THAP. Bài vừa `viet` mà chưa `gsc-so` thì `xong` tự chặn (bài mới: dán cả kết quả "không có cụm nào").
0. `python3 tools/bai.py y "<từ khoá>"` → trùng chủ đề + link gợi ý (≥80% → báo Thao trước).
0b. XEM TOP (Thao 22/12, bài mới VÀ bài cũ viết lại, làm TRƯỚC dàn ý): Firecrawl `firecrawl_search` từ khoá chính (location Vietnam, sources web, domainTools false) → lấy DÀN Ý bằng Mac `bash bai.sh top <slug mình> <url> <url> <url fpt.vn>` (chỉ in H2/H3 + số chữ, không tải nội dung ra chat; bỏ web lậu, Facebook, hãng khác). Cần soi kỹ 1 mục mới đọc trang đó; trang báo "KHONG doc duoc" → `firecrawl_scrape`. Gửi Thao bảng: họ có gì mình thiếu / mình có gì họ không có / sự thật lệch với bài mình. Chỉ học ý và cách trình bày, KHÔNG chép câu, bố cục, ảnh. Giá, khuyến mãi luôn theo data/chung.json, không theo web khác. Thứ hạng Firecrawl chỉ gần đúng → vị trí thật xem Search Console.
1. Gửi Thao dàn ý + ý cần xác nhận (sự thật chưa chắc, 1–2 kinh nghiệm thực tế). Thao trả lời mới viết.
2. `python3 tools/bai.py viet <<'E'` … `E` → tự ra HTML, danh-sach.json, build, chấm. Dùng cho bài mới VÀ bài cũ viết lại (giữ nguyên `url`).
3. Sửa theo chấm bài/Thao: `bai.py sua <slug>` (chỉ gõ khối cần đổi). KHÔNG viết lại cả bài, KHÔNG mở file HTML.
4. `bai.py xong <slug> [slug…]` → in sẵn lệnh LIGHT + lệnh MAC. Gửi tiêu đề + mô tả trong chat.
5. LIGHT: chạy dòng in sẵn trong tab ManageProduct?type=blog, MỖI BÀI 1 LỆNH (~2–5 giây, trang không tải lại) → `{xong:true, id}`. `__baiDang` tự tạo mới/dán lại, gắn ảnh đại diện (dòng `img:`), sao lưu, kiểm, gán footer + cột phải; bài mới tự vào sitemap 811. Không chụp màn hình trừ khi báo lỗi. Xem trước không ghi: thêm `,{dry:true}`. Báo "ảnh chưa có trong repo" → bước 7, hoặc `{boAnh:true}` nếu Thao đồng ý bỏ ảnh cũ.
   Chỉ đổi link cũng dán bằng `__baiDang` (24/12: so cả link). Báo "http 5…" = Light quá tải, chờ ~4 phút chạy lại.
6. `bai.py dang <slug> <id> "<việc>" <mới|sửa lớn|sửa nhỏ>` → trạng thái + can-index.csv; thêm dòng in ra vào Google Sheet index.
   Bài MỚI: `__baiDang` đã thêm vào `sitemap.xml` (id 811), xem ô `sitemap` trong kết quả. Bài cũ viết lại: ngày sửa trong sitemap tự đổi.
6b. Ghi sổ: chi tiết (id, bài gộp, tên bản sao lưu) 1 dòng cuối `NHAT_KY.md`; tên bài vào mục "CHỜ so Search Console" của `TOM_TAT.md`; sự thật mới Thao chốt vào `data/chung.json`. TOM_TAT giữ ≤6 KB.
7. ẢNH (Thao 23/12): đọc `tin-tuc/ANH_LIGHT.md` (các bước, quy tắc; mẫu lấy bằng `bai.py anh-mau`, không đọc ANH_MAU.md) → `bai.py anh` (cả bìa + ảnh trong bài 1 lần, ngăn bằng dòng `===`) → `await __anhCho()` → soát chữ → gắn bài + ảnh đại diện luôn, không hỏi trước (Thao 23/12), xong báo → bước 4–5. Mỗi bài 1 ảnh đại diện có chữ + 1–2 ảnh trong bài (mặc định không chữ, ảnh hướng dẫn được có chữ). Vẽ xong ảnh rồi mới đăng bài, dán 1 lần. Bài nháp /nhap-tao-anh (id 449007) không cần nữa nhưng KHÔNG xoá khi Thao chưa bảo.
   - Thao tự tạo ảnh trên web: `await __baiAnh(slug, SHA)` → `python3 tools/them-anh.py <slug> '<JSON>'` → bước 4–5.
8. GỘP BÀI (Thao duyệt bài nào gộp về bài nào): `python3 tools/bai.py gop <bài giữ> <bài cũ> […]` → chạy lệnh Light in ra: `__gop.thu` (xem trước, không ghi) → `__gop.chay()` (301 → gỡ 2 sitemap → bỏ danh mục → đổi link + bài liên quan, tự sao lưu, tự kiểm) → `bai.py gop --ghi …` (sửa repo + NHAT_KY). 301 chưa chạy thì tự dừng, chưa đụng gì khác; chạy lại được. Viết xong bài giữ rồi mới gộp.
Hoàn tác trên Light: `await __baiUndo(slug)` (cùng tab). Lighthouse: `node tools/lighthouse.js <file>`.

### Xem Search Console (chỉ xem; "Yêu cầu lập chỉ mục" Thao bấm tay)
- Lệnh: `gsc_chon_bai` (chọn bài viết lại), `gsc_bai`, `gsc_nhieu_bai` (tổng nhiều bài 1 lần), `gsc_tim`, `gsc_so_sanh(urls, ngày sửa)`, `gsc_co_hoi` (cụm vị trí 5–20), `gsc_index` (≤20 bài). Số liệu trễ 3 ngày.
- MCP không có trong chat (app Claude trên Mac chưa mở) → `python3 tools/bai.py gsc <slug>` rồi mở bằng trình duyệt app Claude (tài khoản thaofptwifishop).
- Bài CŨ, kết quả `gsc-so`: THIEU = chữ khách gõ không còn trong bài → thêm vào tiêu đề, H2/H3 hoặc FAQ; CHI TRONG THAN = cụm có lượt nhấp thì đưa lên tiêu đề/H2. HANG THAP (hạng >15 hoặc ít hiển thị) gom theo chữ còn thiếu: nhóm hợp bài, nhiều hiển thị → thêm 1 H3/FAQ. Cụm không hợp bài hoặc vô nghĩa ("1 năm thì sao") → bỏ qua, không nhồi.
- Ý cũ không có cụm nào → được cắt. Google ẩn cụm ít người tìm → ý còn phân vân thì hỏi Thao.
- "khong co dong nao"/hiển thị ~0 → `gsc_index` xem đã index chưa; chưa index → xét gộp vào bài khác thay vì viết lại.
- Chọn đề tài: `kw_y_tuong` tự gộp biến thể và bỏ cụm đã có bài (đầu kết quả ghi cụm bị bỏ → trang nào); xem cả cụm bị bỏ thì `chi_chua_co_bai=false`.
- Bài MỚI: đã có trang vị trí ≤20 → sửa trang đó, không viết bài mới. Không có dữ liệu là bình thường → dùng danh sách bot 247.
- Repo công khai: không chép số liệu Search Console lên đây, chỉ báo trong chat.
- Sau ~3 tuần: `gsc_so_sanh`.

### Bài cũ chưa có trong repo (chạy trên Mac, thư mục "viet bai tin tuc")
- Chọn bài: `bash bai.sh cu 1` (chấm lại, ~20 giây) → MCP `gsc_chon_bai` = 1 bảng: hiển thị, vị trí, cụm lớn nhất, điểm lỗi + danh sách 0 hiển thị để xét gộp. Chưa có `gsc_chon_bai` (Thao chưa chạy `cai-dat.sh`) → `bash bai.sh cu 15` + `gsc_nhieu_bai`.
- Đọc: `bash bai.sh xem <slug> dan-y` trước, rồi chỉ đọc đoạn cần (`20-45` hoặc `"chữ cần tìm"`).
- Viết lại cả bài → bước 2. Chỉ sửa vài câu → `bash bai.sh tai <slug>`, stage, `bai.py nhap <file>` → bước 3 → `bai.py xong --nho <slug>` (bài cũ chưa đạt chuẩn: chỉ chặn LỖI MỚI so với bản lúc nhập, lỗi cũ để dành khi viết lại; vd thêm link ngược).
- Vài câu ở NHIỀU bài: `tools/doi-chu.js` + `tools/doi-cau.js`.

### Chữ gọn (1 dòng = 1 khối)
```
url: /slug
title: …
desc: …
kw: …
img: /Files/224/x.jpg   (tuỳ chọn: ảnh đại diện)
---
Đoạn văn. **đậm**, [chữ](/link), § = 0933 000 870 có link gọi
## H2          ### H3          ## FAQ = Câu hỏi thường gặp
- gạch đầu dòng                1. Bước :: mô tả
| Cột | Cột |  (dòng đầu = tiêu đề bảng)
! hộp Lưu ý    ? hộp Mẹo       >> hộp trả lời nhanh
[ẢNH 1]        ![alt](/Files/224/x.jpg 1200x630)
{THE_GOI:…}    {BANG_GIA:…}    {GIA:…}   <html> giữ nguyên
```
Lệnh sửa (số khối lấy từ `bai.py xem <slug> [dan-y|10-30|"chữ"]` hoặc từ báo lỗi chấm bài):
```
@12= nội dung mới      @12x xoá      @12-15x xoá đoạn      @12+ thêm sau khối 12 (nhiều dòng được)
~câu cũ => câu mới     (đổi mọi chỗ, cả schema; để "" sau => là xoá chữ)
title: …  desc: …  kw: …  img: …
```
Gõ sai thì không sửa gì cả. Số khối đổi sau mỗi lần thêm/xoá → gom hết vào 1 lần `sua`. "fpt", "wifi" tự thành FPT, WiFi.

## Văn phong
- Thao 09/12: quy tắc dưới đây không cứng cho mọi bài. Bài nào thấy quy tắc làm bài kém đi (vd top 0 cần đoạn trả lời 2 câu dưới H2) → hỏi Thao, anh duyệt thì làm khác.
- Câu ≤20 chữ. Đoạn ≤2 câu, ≤40 chữ. Mở bài ≤50 chữ, câu đầu trả lời thẳng tiêu đề.
- Dưới H2: 1 câu rồi danh sách/bảng/thẻ giá; sau đó không tóm tắt lại. 5–7 H2. Độ dài linh động theo nội dung (Thao 24/12 bỏ mức tối đa 1.500 chữ): đủ ý khách cần, không viết dài cho có.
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
- Bóng đá FPT Play: `giai_fpt_play` (giải, mùa, ngày hết mùa; check-bai nhắc khi hết mùa), `giai_khong_tren_fpt_play` (C1 2026/27). Gói xem: V.VIP, gói Max cũ, combo có V.VIP.
- Phí hoà mạng 300.000đ (luôn ghi 300.000đ, kể cả trang nào ghi 299.000đ), Wi-Fi 7: 750.000đ; công lắp miễn phí; không đặt cọc, cước trả sau theo tháng; gói Internet có modem WiFi 6.
- Tặng camera có 2 trường hợp (Thao 22/12): gói Triple, hoặc trả trước 12 tháng. fpt.vn ghi "trả trước từ 3 tháng" → KHÔNG theo.
- Camera: trả trước 12 tháng tặng camera; trả sau tặng camera tuỳ khu vực, cước +`{GIA:Camera trả sau@chung}`/tháng, chỉ Combo Giga V.VIP và Combo Sky V.VIP.
- Không bịa giá, khuyến mãi, tốc độ, địa chỉ, mật khẩu mặc định, tính năng app → hỏi Thao. Không tên/chức danh cá nhân, không nhắc website khác (trừ link fptplay.vn, Thao duyệt 21/12; link app chính thức trên App Store, Google Play, Microsoft Store, Thao duyệt 22/12), không gắn tỉnh (trừ bài khu vực).
- Lắp mới: `<a href="tel:0933000870">0933 000 870</a>` (gọi/Zalo, "Hotline tư vấn", không gọi là tổng đài) đúng 2 lần ngoài thẻ giá: giữa bài + kết luận.
- Khách đang dùng FPT (báo hỏng, cài đặt modem, chuyển địa điểm, hợp đồng, hoá đơn): tổng đài 1900 6600 hoặc app Hi FPT. 0933 chỉ cho lắp mới, nâng gói, hỏi giá.
- Thao 21/12: khi 1900 6600 quá tải/không gọi được, được ghi 0933 (gọi/Zalo 7h–23h) là kênh DỰ PHÒNG cho khách cũ: hướng dẫn thao tác trên Hi FPT, tạo yêu cầu trên hệ thống để CSKH gọi lại. Không hẹn giờ. 1900 6600 + Hi FPT vẫn là kênh chính.
- Phím bấm 1900 6600 (Thao 21/12): chỉ ghi phím 2 = báo hỏng/bảo trì. Không ghi phím đăng ký mới — lắp mới luôn dẫn về Hotline 0933. Cước gọi: "tính theo đầu số 1900 của nhà mạng bạn dùng".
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
