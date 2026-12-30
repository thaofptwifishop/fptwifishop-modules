# LADYPAGE – làm trang landing từ chữ gọn (26/12/2026)

Mở chat mới, gắn repo + thư mục "viet bai tin tuc", dán:
```
kết nối repo, đọc LADYPAGE.md, làm ladypage: <chủ đề hoặc từ khoá> (mẫu: <link nếu có>)
```
Claude chỉ gõ CHỮ. Code, giá, schema, form, bảng tính tiền do công cụ sinh, giao diện giống 4 trang gói đã duyệt (/goi-sky-fpt). Không gõ HTML, không bấm tay trên Light.

## Quy trình
1. **Gom dữ liệu 1 lượt** (gọi song song): `python3 tools/lp.py y "<từ khoá>"` (trang trùng ≥75% → báo Thao, sửa trang cũ thay vì làm mới; link; sự thật đã chốt) · `gsc_tim("<từ khoá>", days=365)` · `kw_luong` · Mac `bash bai.sh top <trang mẫu> <2–3 trang top>`. Trang mẫu: chỉ học thứ tự khối và ý, không chép câu, ảnh.
2. **Gửi Thao 1 tin**: thứ tự khối, ý chính từng khối, gói đưa giá, ảnh đầu trang, TẤT CẢ câu hỏi sự thật. Thao trả lời mới viết; sự thật mới ghi ngay `data/chung.json`.
3. **Viết**: `python3 tools/lp.py viet <<'E'` … `E` (sai chỗ nào báo đúng dòng đó, không ghi gì). Sửa: sửa thẳng `ladypage/<slug>.txt` → `lp.py dung <slug>`. LOI phải hết; NHAC: sửa, hoặc biết rõ vì sao để yên.
4. **Xem**: `python3 tools/lp.py xem <slug>` → 2 hình (điện thoại, máy tính) + kiểm ở 5 khổ màn hình (tràn ngang, chữ cắt, nút nhỏ, chữ nhạt, neo chết, khuyến mãi hết hạn còn hiện). Tự đọc lại như khách rồi gửi Thao hình duyệt.
5. **Lên web**: `python3 tools/lp.py xong <slug>` → in 1 lệnh LIGHT:
   - Trang mới: `__lp.thu` (thử, không ghi gì) đạt rồi mới `__lp.tao` (~2 phút, tự tạo trang noindex, gán menu + footer, thêm khối, sắp thứ tự, dán, kiểm) → `lp.py ghi <slug> '<json>'`. Lỗi giữa chừng: sửa rồi chạy lại y lệnh, việc đã làm không làm lại.
   - Trang có rồi: chỉ dán đúng khối đã đổi. Xong: `lp.py ghi <slug> ok`.
6. Thao xem trang + gửi thử form → `lp.py mo <slug>` (index + sitemap) → gửi Thao link lập chỉ mục, thêm dòng Google Sheet index, xin duyệt 1–3 link từ bài/trang nhiều hiển thị về trang mới, thêm vào menu nếu cần (`templates/menu/TOM_TAT.md`).

Hoàn tác: chữ cũ ở git (`git log -- ladypage/<slug>.txt`) → `lp.py xong`. Danh sách gán, sitemap cũ: localStorage `__shareBak_<ads>_<slug>`, `__smBak_811_lp_<slug>`.
Đang có trang nào, còn nợ việc gì: `python3 tools/lp.py ds`. Web có khớp repo không: Mac `bash bai.sh lech`.

## Cú pháp (xem cả trang mẫu: `lp.py mau`, `lp.py mau meta-fpt`)
```
url: /slug
title: 50–60 ký tự, có từ khoá
desc: 140–160 ký tự, có từ khoá
kw: từ khoá chính
img: /Files/224/x.jpg 1536x1024 | alt | chú thích dưới ảnh      (ảnh đã có trong kho Light)
dich-vu: Gói Sky FPT       (tuỳ chọn: tên ngắn cho schema + thanh điều hướng, mặc định = từ khoá)
ads: 1                     (tuỳ chọn: trang chạy quảng cáo → chặn thêm chữ Google Ads cấm)
---
# H1
Mở đầu 1–3 câu, câu đầu trả lời thẳng.
gia: SKY | tuỳ khu vực     (tuỳ chọn: "Từ 195.000đ/tháng, tuỳ khu vực"; "= SKY" thì bỏ chữ Từ)
nut: Chữ nút -> /duong-dan (tuỳ chọn, mặc định: Tính giá & đăng ký)
- tối đa 4 ý chính

== <khối> …
```
Trong chữ: `**đậm**` · `[chữ](/link)` · `§` = 0933 000 870 bấm gọi · `{MIN:MÃ}` `{MAX:MÃ}` giá thấp nhất/cao nhất 34 tỉnh · `{GIA:MÃ@tinh[/nhóm]}` · `{PHI}` phí hoà mạng (`{PHI:MÃ}` cho gói Wi-Fi 7, doanh nghiệp) · `{BOX}` giá FPT Play Box. Không gõ số tiền gói, không gõ khuyến mãi: công cụ chặn, giá tự đổi khi đồng bộ.

| Khối | Viết thế nào |
|---|---|
| `== tinh-gia sky \| gói Sky FPT` | Bảng tính tiền theo phường + form đăng ký (mail + Telegram). Nhiều dòng gói: `sky,meta,fgame`; thêm gói Triple: `giga tri`. Dòng: giga sky meta fgame wifi7 dn. Mỗi trang 1 khối |
| `== so-sanh` | `## H2`, mô tả, `{KM}` (dòng giảm 30%, tự ẩn khi hết đợt), bảng `\| Phiên bản \| … \|` rồi `\| SKY F1 = Sky F1 \| … \|` (cột giá + nút tự thêm; `- = Tên` = chưa có giá, gọi hỏi; `MÃ = Tên -> /trang` = dẫn sang trang khác), dòng ghi chú. Được nhiều `##` trong 1 khối |
| `== ai-chon` | `## H2` + đúng 2 cột `### …`, mỗi cột gạch đầu dòng (kèm link được) |
| `== dong-tien SKY \| Sky` | `## H2` + ghi chú. Bảng đóng bao nhiêu khi lắp tự tính theo đúng luật của gói: bản F1–F3 không có trả sau, gói doanh nghiệp không có trả trước 3 tháng, phí hoà mạng và camera tặng theo dòng gói (`SKY=330000` nếu muốn lấy giá khác) |
| `== buoc` | `## H2`, mô tả, 2–6 dòng `1. Việc :: mô tả` |
| `== the` | `## H2`, mô tả, 2–6 thẻ `### Tên thẻ` + đoạn văn hoặc gạch đầu dòng |
| `== chu` (`== chu nen` = nền cam nhạt) | Đoạn văn, danh sách, bảng, ảnh, `!` Lưu ý, `?` Mẹo: cú pháp như bài tin tức |
| `== hoi-dap` | `## H2`, 4–8 cặp `### Câu hỏi?` + trả lời 20–60 chữ, dòng cuối `hoi: Câu mời gọi?`. Schema tự sinh |
| `== diem-giao-dich` | Mọi điểm giao dịch FPT theo tỉnh + ô tìm kiếm, lấy từ `data/phong-giao-dich.json`. `## H2`, mô tả; `{SO}` số điểm, `{NGAY}` ngày cập nhật; dòng `chu:` = ghi chú dưới danh sách. Mẫu: `ladypage/diem-giao-dich-fpt.txt` |
| `== tep <tên>` | Khối tự viết code: file `ladypage/<slug>.<tên>.html` theo luật Light (copN), dùng khi 8 khối trên không đủ. Thao duyệt mẫu trước. Thẻ gói có `data-offer="<mã>"` thì giá vào schema; nút đầu trang trỏ `#id` trong khối được. Mẫu ở /goi-da-phien-fpt: thẻ giá có ảnh + form tính tiền + popup đăng ký `.the-gia.html` (nút nào trỏ `#dang-ky-da-phien` cũng mở popup), sơ đồ đấu nối + thẻ thiết bị `.dau-noi.html` |

Thứ tự hay dùng: đầu trang → tinh-gia → so-sanh → ai-chon → dong-tien → buoc → hoi-dap.
Giao diện khối ở `templates/goi/<khối>.css|js`; sửa ở đó là đổi MỌI trang (`lp.py sinh` + `lech` để biết phải dán đâu). Khối mới thêm 26/12, Thao chưa xem trên web thật: buoc, the, chu, bảng tính nhiều dòng gói.

## Lỗi hay gặp
- Thanh dưới điện thoại hiện "Xem giá" và đưa khách sang /lap-mang-fpt: trang không có khối tinh-gia. Gắn thêm class `tch-form` cho khung form của trang → nút đổi thành "Đăng ký".
- "đang chuyển hướng": địa chỉ có dòng 301 cũ → xoá ở `/Light1Redirect/ManageRedirect`, rồi xoá đệm (CONG_CU_LIGHT.md, "Xoá 1 dòng 301").
- "đã có trang …": địa chỉ đang là bài/trang khác → hỏi Thao đổi địa chỉ bài cũ hay chọn địa chỉ khác.
- Ảnh: Light vẽ (`tin-tuc/ANH_LIGHT.md`, khung 3:2) hoặc ảnh thật; máy cụ thể phải là ảnh thật. Ảnh Light vẽ 140–200 KB: tải về, lưu WebP rộng 1000–1200px (~45 KB) vào `anh/trang/<tên có từ khoá>.webp`, đẩy repo rồi `__upAnh` (tools/up-anh.js).
- Light xoá khoảng trắng giữa 2 thẻ: đặt dấu cách vào TRONG thẻ (`<strong>Chữ: </strong><span>`).
- http 5xx: Light quá tải, chờ ~4 phút chạy lại.
- Sửa công cụ chạy trên trình duyệt (light-tools.js, lp.js, seo/trang.js): chạy `python3 tools/thu-light.py` (máy chủ Light giả) trước khi đẩy.
