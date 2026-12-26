# GIAO DIỆN CHUNG – phông chữ, chân trang, thanh gọi, tìm kiếm, chính sách (26/12/2026)

| Phần | Sửa ở | Lên web |
|---|---|---|
| Phông chữ: chỉ Poppins, 2 file nén 22 KB trong `anh/phong/` (đọc từ jsDelivr) | `head/_phong-chu.html` | `/Light1Domain/ManageClientCode`, ô HeadCode, đoạn đầu tiên (id `ftPhong`). Bản cũ: localStorage `__headcode_bak_26_12`. Chữ trong khối tự code luôn ép về Poppins, trừ thẻ `<i>` và class `fa-` (icon) |
| Chân trang 4 cột link | `templates/chan-trang/` → `python3 templates/chan-trang/build.py` | Lệnh in ra khi chạy: 19 chỗ dán (cop290 trang chủ = 365 trang, cop14 = 7 trang, còn lại footer riêng) |
| Thanh Gọi / Zalo / Đăng ký trên điện thoại | `templates/menu/thanh.js` (nằm trong menu cop1155) | Dán menu ở trang chủ. Trang đã có thanh riêng (`-mbar`, `cop0-gcrbar`) thì thanh này tự ẩn; trang không hiện: mảng OFF |
| Trang /tim-kiem (noindex, cop1204) | `templates/tim-kiem/`; chữ, từ khoá từng trang: `CHINH` trong `tools/tim_kiem.py` | Dữ liệu `data/tim-kiem.json` tự sinh khi bai.py, lp.py đẩy, trang tự đọc bản mới, không phải dán. Thử: `python3 tools/tim_kiem.py thu "<từ khoá>"` |
| 3 trang chính sách | Chữ: `chinh-sach/<slug>.txt` → `python3 templates/chinh-sach/build.py` (số tiền lấy từ data/chung.json) | cop1201 /chinh-sach-thanh-toan, cop1202 /chinh-sach-lap-dat-bao-hanh, cop1203 /chinh-sach-bao-mat |
| Sửa vài chữ, vài dòng CSS trong khối chỉ có trên Light | `tools/va.js` (`__va`, tự kiểm lại trang thật) | Danh sách đã làm 26/12: `backup/va-26-12-2026.json` (20 trang) |

## Thao đã chốt 26/12, đừng đề xuất lại
- GIỮ các dòng chữ dưới chân trang (tên khối tính năng: popup, GA4…): bỏ đi thì không bật, cập nhật được tính năng phụ.
- GIỮ các nút nội bộ ở /dang-ky-online: Thao dùng.
- Nút bấm và form (màu, cỡ, bo góc mỗi nơi một kiểu): sửa riêng, để sau.
- Bỏ "10.000+ khách hàng" ở mọi nơi.
- WiFi 7 không còn tặng Box: đã bỏ SpeedX2 PRO ở /fpt-doanh-nghiep (cop225–cop228 gồm form chọn gói, schema). /bang-gia-fpt (bảng gốc) còn SpeedX2 PRO, SpeedX10 PRO ghi tặng Box → chờ Thao.
- /ngoai-hang-anh là trang cũ → 301 về /lap-dat-fpt-play.
- Ảnh nhà khách ở /dang-ky-lap-mang-fpt: che địa chỉ → thay bằng `/Files/224/ky-thuat-vien-fpt-lap-dat-tai-nha.jpg`.

## Đã làm 26/12
- Trang chủ: ảnh đầu trang mới (Light vẽ), dòng hotline không bị cắt trên điện thoại, "phí lắp đặt" → "phí hoà mạng".
- /lap-dat-fpt-play: banner "Ra mắt 01/4" → `/Files/224/banner-combo-internet-truyen-hinh-modem-wifi.jpg`. Đổi ảnh khối mẫu Light không cần bấm: POST `/Home/EditAdsModelByID` {ID: data-id của ảnh, data: "Files/224/x.jpg", dataName: "img"} rồi `/Light1Ads/HandleClearCacheByUrls` {savingIDs: "adsID-<ID>", pageUrl}. Ảnh thứ 2 còn ghi "FPT An Tâm từ 195K" → chờ Thao.
- 34 tỉnh + /lap-mang-fpt: nút Nhận tư vấn đủ chữ trên điện thoại, thẻ WiFi 7 hiện hết quyền lợi, khoảng cách tên khu vực.
- /tin-tuc: ảnh bìa hiện trọn, không cắt chữ.
- Dán xong 56 trang (34 tỉnh, 19 chân trang…), dò lại 384 trang trong sitemap: đủ menu, chân trang, phông mới, 0 lỗi (trừ /fcitizen dùng menu riêng).
- 301 thêm 22 dòng: link chết trong bài cũ, /search + /all → /tim-kiem, trang bảo mật cũ → /chinh-sach-bao-mat.

## Chờ Thao trả lời (26/12)
- Xoá hẳn 4 ảnh gốc còn thông tin cá nhân trong kho Light? Ảnh thứ 2 ở /lap-dat-fpt-play ("FPT An Tâm từ 195K")? SpeedX2 PRO, SpeedX10 PRO ở /bang-gia-fpt?
- Câu dưới form "không chia sẻ cho bên thứ ba" lệch với trang bảo mật (có nêu FPT Telecom, Google) → sửa cùng đợt nút + form.

## Còn lại
- Nút + form (đợt sau). Trang so sánh gói, đánh giá khách thật, trang 404 riêng (Light phải mở), cỡ chữ điện thoại (Light thu nhỏ mọi trang còn 88%, trừ trang chủ).
