# Quy tắc viết tin tức fptwifishop.vn

Bài là hướng dẫn, không phải trang bán hàng. Xưng "bạn". Bản gốc kỹ năng: Mac `viet bai tin tuc/ky-nang-chuan-bai-fptwifishop-v2.txt`.

## Quy trình (Claude làm hết, kể cả tạo bài trên Light) — bản 24/12, dùng CHỮ GỌN, không gõ/đọc HTML
Mục tiêu: bài hữu ích hơn trang đang top, không phải dài hơn. Không ai hứa được thứ hạng; đo bằng `gsc_so_sanh` sau 3 tuần (`bai.py hen` báo bài nào tới hạn).
Việc ít gặp (bài cũ chưa có trong repo, xem Search Console chi tiết, gộp, đổi giá, lỗi Light) → `QUY_TAC_THEM.md`, chỉ mở đúng mục cần.

1. **Gom dữ liệu: 2 lượt** (Thao 26/12: gộp lệnh để đỡ token, KHÔNG bớt bước kiểm).
   Lượt 1, gọi song song:
   - `python3 tools/bai.py y "<từ khoá>"` → trùng chủ đề ≥75% thì báo Thao trước; in luôn link nên đặt và sự thật Thao đã chốt (viết theo, đừng hỏi lại).
   - MCP `gsc_gom(tu_khoa, bai=<slug bài cũ>, cum_them=[…])` → cụm khách gõ 365 ngày, trang của mình + index, cụm của bài cũ, lượng tìm, ý tưởng. `cum_them` (tối đa 9): cách gọi khác + "nâng cấp/đổi/giá/lắp đặt" + mã máy. Đọc dòng CẢNH BÁO trước: trang khác của mình vị trí ≤20 → sửa trang đó, không viết mới; cụm chính không ai tìm → đề xuất đổi hướng. Phần báo LỖI thì tra lại bằng lệnh lẻ, không coi là 0.
     Chưa có `gsc_gom` (Thao chưa chạy `cai-dat.sh`) → `gsc_tim` theo query + page, `gsc_bai`, `gsc_index`, `kw_luong`; LUÔN days=365 (24/12: xem 90 ngày bỏ sót cụm 247 hiển thị).
   - Firecrawl `firecrawl_search` từ khoá chính: location Vietnam, sources web, limit 6, `domainTools:false, highlights:false, enrichment:false` (chỉ lấy địa chỉ).
   Lượt 2, Mac: `bash bai.sh so <slug mình> <3–4 url top, có fpt.vn>` → chủ đề, thuật ngữ mình thiếu + điểm riêng của mình. Bài mới chưa có trang: `bash bai.sh top <url>…`. Bỏ web lậu, Facebook, Shopee, hãng khác. Chỉ học ý, KHÔNG chép câu, bố cục, ảnh. Cần số liệu gốc (báo cáo, chính sách) thì mở đúng trang nguồn để đối chiếu.
2. **Gửi Thao 1 tin**: dàn ý, cụm nhắm/bỏ, điểm sẽ hơn bài top, ảnh dự kiến, và TẤT CẢ câu hỏi sự thật (có mất phí không, bao nhiêu, có phải ký lại không, máy nào…). Hỏi đủ 1 lần, đừng để câu mơ hồ rồi hỏi sau. Thao trả lời mới viết; sự thật mới ghi ngay `data/chung.json`.
3. **Viết**: `python3 tools/bai.py viet <<'E'` … `E` (bài mới và bài cũ viết lại, giữ nguyên `url`). Sửa: `bai.py sua <slug>`, chỉ gõ khối cần đổi.
4. **Ảnh**: tự hỏi 4 câu, câu nào "có" mới làm:
   - Khách phải nhìn mới làm được (nút, màn hình, cổng cắm)? → ảnh chụp màn hình, ảnh máy THẬT. Không có thì xin Thao, không vẽ.
   - Nhắc máy cụ thể? → `/Files/224/Modemaccesspoint/modem-fpt-<mã>.webp`.
   - Khó hình dung bằng chữ (sóng theo tầng, so sánh)? → sơ đồ hoặc bảng HTML.
   - Bỏ ảnh đi khách có thiệt gì không? Không → thôi, trừ 1 ảnh đại diện.
   Vẽ bằng Light: đọc `ANH_LIGHT.md`, làm luôn không hỏi (Thao 23/12). Ảnh xong rồi mới đăng, dán 1 lần.
5. **TỰ SOÁT** (Thao 24/12, chặn nếu chưa đạt): `bai.py chot <slug> <<'E'` + TẤT CẢ ghi chú 1 lần. ĐẠT thì tự đẩy bản nháp, in sẵn lệnh Mac `so`. Sửa xong chạy lại `bai.py chot <slug> </dev/null`; ghi thêm loại nào chỉ thay loại đó, không mất loại khác. Chỉ muốn xem lỗi, chưa đẩy: `bai.py soat`.
   ```
   cụm | lượt tìm/tháng | hiển thị 12 tháng | vị trí          (10–20 cụm đáng giá nhất, "-" = không rõ)
   cụm | … | … | … | bo: lý do                                (đã có trang khác lo, không hợp bài)
   hon: chữ có thật trong bài mà trang top không có           (≥2 dòng)
   anh: lý do                                                 (đã đủ ảnh, tắt nhắc ảnh)
   gop: /bai-cu                                               (đã xem gsc_bai 365 ngày của bài sắp gộp)
   top: <url> <url> <url>                                     (trang top để so bản cuối, như bước 1)
   that: 7,12-15 | nguồn                                      (số khối; nguồn = khoá data/chung.json, Thao dd/mm, bang-gia, /trang-của-mình)
   ```
   LOI phải sửa. NHAC: sửa, hoặc biết rõ vì sao để yên. Rồi tự đọc lại 1 lượt như khách: câu đầu trả lời chưa, có câu nào đọc xong vẫn phải gọi hỏi, có chỗ nào 2 đoạn nói ngược nhau?
6. **KIỂM TRƯỚC KHI ĐĂNG** (Thao 24/12, bắt buộc, `xong` chặn):
   - **Sự thật**: `soat` liệt kê mọi câu có giá, quà, điều kiện, số thiết bị… Mở đúng nguồn đọc lại từng câu rồi mới ghi `that:`. Không có nguồn → hỏi Thao, không đoán. Sửa câu nào thì câu đó phải kiểm lại. Quà và khuyến mãi: đủ mọi trường hợp chưa (Triple, trả trước 12 tháng, trả sau, gói F1)?
   - **So bản cuối**: chạy lệnh Mac `so` mà `chot` in ra (tự lưu bài về Mac). Còn mục đáng có thì `sua` rồi `chot` lại. Đủ rồi: `bai.py chot <slug> <mã ở cuối kết quả>` → kiểm lại hết, in lệnh LIGHT. Sửa bài sau đó thì mã hết hạn, phải so lại.
   - **Từ khoá**: xét cả cụm rộng (mục "Chỉ chung 1 chữ chính" của `gsc_gom`, hoặc `gsc_tim` bỏ bớt chữ), không chỉ cụm chính.
   - Đăng xong xem trang thật 1 lượt ở khổ điện thoại (bảng, ảnh, thẻ giá).
7. Dán bài: chạy dòng in sẵn trong tab /Light1Product/ManageProduct?type=blog, MỖI BÀI 1 LỆNH (~2–5 giây, trang không tải lại) → `{xong:true, id}`. `__baiDang` tự tạo mới/dán lại, gắn ảnh đại diện (dòng `img:`), sao lưu, kiểm, gán footer + cột phải; bài mới tự vào sitemap 811. Không chụp màn hình trừ khi báo lỗi. Xem trước không ghi: thêm `,{dry:true}`. Báo "ảnh chưa có trong repo" → bước 4, hoặc `{boAnh:true}` nếu Thao đồng ý bỏ ảnh cũ.
   Chỉ đổi link cũng dán bằng `__baiDang` (24/12: so cả link). Báo "http 5…" = Light quá tải, chờ ~4 phút chạy lại.
8. `bai.py dang <slug> <id> "<việc>" <mới|sửa lớn|sửa nhỏ> "<1 dòng nhật ký>"` → trạng thái + can-index.csv + NHAT_KY.md. Claude TỰ ghi dòng vào Google Sheet index (id ở TOM_TAT, tab Untitled, ngày kiểu 24/12/2026, URL kiểu /slug; Thao 24/12), 1 bài sửa nhiều lần trong ngày chỉ 1 dòng. Gửi Thao link để bấm lập chỉ mục (có giới hạn mỗi ngày → nhiều bài thì xếp thứ tự ưu tiên).
9. Link về: chọn 1–3 bài cùng chủ đề đang NHIỀU hiển thị nhất, xin Thao duyệt 1 câu link về bài mới.
10. Nhật ký đã ghi ở bước 8; bỏ bài khỏi TOM_TAT mục Làm tiếp; ngày so Search Console máy tự nhớ (`bai.py hen`). Gộp bài → `QUY_TAC_THEM.md`.
Hoàn tác trên Light: `await __baiUndo(slug)` (cùng tab). Lighthouse: `node tools/lighthouse.js <file>`.

Tiết kiệm token: gọi song song; không in lại cả bài (`xem <slug> "chữ"`); không chụp màn hình trừ khi đổi bố cục; không đọc trang top bằng scrape trừ khi `so` báo không đọc được; 1 chat = 1 bài; không scrape diễn đàn (Voz, Tinh tế); không `grep -r` trong thư mục Mac (file iCloud in hàng trăm dòng lỗi).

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
- gạch đầu dòng                1. Bước :: mô tả   (mỗi bước 1 khối; thêm, xoá bước thì số tự đánh lại)
| Cột | Cột |  (dòng đầu = tiêu đề bảng; trong ô: <br> xuống dòng, \| = dấu |)
`192.168.1.1` = địa chỉ, lệnh, chữ gõ y nguyên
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
Gõ sai ký hiệu thì báo đúng dòng, không ghi gì. Số khối đổi sau mỗi lần thêm/xoá → gom hết vào 1 lần `sua`. "fpt", "wifi" tự thành FPT, WiFi.

## Văn phong
- Thao 09/12: quy tắc dưới đây không cứng cho mọi bài. Bài nào thấy quy tắc làm bài kém đi (vd top 0 cần đoạn trả lời 2 câu dưới H2) → hỏi Thao, anh duyệt thì làm khác.
- Câu ≤20 chữ. Đoạn ≤2 câu, ≤40 chữ. Mở bài ≤50 chữ, câu đầu trả lời thẳng tiêu đề.
- Dưới H2: 1 câu rồi danh sách/bảng/thẻ giá; sau đó không tóm tắt lại. 5–8 H2. Độ dài linh động theo nội dung (Thao 24/12 bỏ mức tối đa 1.500 chữ): đủ ý khách cần, không viết dài cho có.
- FAQ: H2 "Câu hỏi thường gặp" → 4–5 H3, trả lời 25–50 chữ (build tự thêm schema FAQPage). Kết luận ≤3 câu.
- In đậm ≤1 chỗ/đoạn, không in đậm từ khoá. Bảng ≤4 cột.
- 1–2 hộp Lưu ý `<p style="background:#FFF4E5;border-left:4px solid #F26F21;padding:10px 14px;border-radius:6px;"><strong>Lưu ý:</strong> …</p>`; ≤1 hộp Mẹo (nền #EAF4FF, viền #0A5DAA).
- Cấm: "Trong bài viết này", "Hãy cùng tìm hiểu", "Trước khi…" đầu câu, "một cách nhanh chóng/hiệu quả", "đóng vai trò quan trọng", "Nhìn chung", "Tóm lại".

## SEO
- Tiêu đề 50–60 ký tự, từ khoá đầu. Mô tả 140–160 ký tự, có từ khoá.
- Từ khoá ở câu đầu, ≥2 H2, ≥1 H3, alt 1 ảnh. Viết đúng FPT, WiFi, Hi FPT, FPT Play.
- 3–9 link nội bộ, bắt buộc /lap-mang-fpt; chọn bằng `trang.py lien-ket`. Đăng xong: đề xuất 1–2 bài cũ cùng chủ đề thêm 1 câu link VỀ bài mới (Thao duyệt câu trước khi dán). Trang có thật mà thiếu: `trang.py them <url> <loai> "<tiêu đề>"`.

## Giá (không gõ số — check-bai báo LỖI; giá tự đổi khi chạy đồng bộ)
- Gói có giá cụ thể → ưu tiên THẺ GIÁ (Thao 08/12): `{THE_GOI:<tinh>:<MÃ>,<MÃ>[:<phuong>]}` — mã trong templates/tinh/cards.json (vd `COMBO GIGA V.VIP,COMBO SKY V.VIP`, `SKY,SKY F1`), tự kèm ghi chú "Giá áp dụng khu vực tỉnh; nội thành TP.HCM, Hà Nội gọi báo giá". Wi-Fi 7: `{THE_WIFI7:<tinh>}`; tặng camera: `{THE_ANTAM:<tinh>}`.
- Giá trong câu: `{GIA:<MÃ>@<tinh>[/<phuong>]}`. Bảng nhiều gói: `{BANG_GIA:<tinh>:<nhom>[:<phuong>]}` (internet | combo | game | doanh-nghiep).
- Giá app FPT Play, box, cước cộng camera: `{GIA:V.VIP 1@chung}`, `{GIA:FPT Play Box@chung}`, `{GIA:Camera trả sau@chung}` (data/chung.json gia_chung).
- Không ghi giá sau giảm ("chỉ còn…"), không nói giá khuyến mãi "mãi mãi".
- Đổi giá hàng loạt: `QUY_TAC_THEM.md` mục Đổi giá.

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
