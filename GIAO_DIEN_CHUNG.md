# GIAO DIỆN CHUNG – nút + form, phông chữ, chân trang, thanh gọi, tìm kiếm, chính sách (27/12/2026)

| Phần | Sửa ở | Lên web |
|---|---|---|
| **Nút bấm + form** (màu, cỡ, bo góc, ô nhập, popup) của mọi trang và bài | `templates/nut-form/`: `nhom.json` = class nào giữ vai trò nào, `nut-form.css` = hình dáng từng vai trò → `python3 templates/nut-form/build.py` → `head/_nut-form.html` | HeadCode, thẻ `ftNut` ngay sau phông chữ. Đẩy repo rồi mở tab `EditViewLight?url=thu-repo`, nạp `tools/light-tools.js` + `tools/head-chung.js` → `await __headChung('head/_nut-form.html',SHA)`: tự lưu bản cũ, đọc lại, sai thì tự trả bản cũ. Gỡ hẳn: thêm `{bo:1}` |
| **Ghi việc khách làm ở popup Gọi / Zalo vào log Light** (mở, đóng, gõ số dở, gõ chính số hotline, gọi thẳng, gửi số) | `head/_ket-qua-popup.html` (1 thẻ `<script id="ftKetQua">`, bên trong không có dấu `<`, không ghi chú `//`) | HeadCode, thẻ `ftKetQua` ngay sau phông chữ: `await __headChung('head/_ket-qua-popup.html',SHA)`, gỡ thêm `{bo:1}`. Nhãn chỉ được ghi khi có trong ô "Đường link có chứa" ở `/Light1LogTraffic/ViewTrafficLog` (xem CONG_CU_LIGHT.md). Đổi class `clp`, `zlp`, `--js-popup-open` thì sửa cả file này |
| **Gửi số khách dự phòng về bot 247** (Light có lúc không lưu số khách gửi) | `head/_so-du-phong.html` (thẻ `<script id="ftSoDuPhong">`, không có dấu `<`, không ghi chú `//`): khách bấm nút gửi của form, popup bất kỳ thì gửi thêm 1 bản cùng các ô đó về Web app của bot, và ghi lại Light trả lời gì. Không đụng việc gửi của Light | HeadCode, thẻ `ftSoDuPhong`: `await __headChung('head/_so-du-phong.html',SHA)`, gỡ thêm `{bo:1}`. Phần nhận: `SoDuPhong.gs` trên Mac `bot canh bao 247`. Form mới dùng đúng class `ws1GeneralForm`, `ws1GeneralFormSendBtn`, ô `data-formname="phone"` hoặc `"dienthoai"` thì tự có |
| Phông chữ: chỉ Poppins, 2 file nén 22 KB trong `anh/phong/` (đọc từ jsDelivr) | `head/_phong-chu.html` | `/Light1Domain/ManageClientCode`, ô HeadCode, đoạn đầu tiên (id `ftPhong`). Bản cũ: localStorage `__headcode_bak_26_12`. Chữ trong khối tự code luôn ép về Poppins, trừ thẻ `<i>` và class `fa-` (icon) |
| Chân trang 4 cột link | `templates/chan-trang/` → `python3 templates/chan-trang/build.py` | Lệnh in ra khi chạy: 19 chỗ dán (cop290 trang chủ = 365 trang, cop14 = 7 trang, còn lại footer riêng) |
| Thanh Gọi / Zalo / Đăng ký trên điện thoại | `templates/menu/thanh.js` (nằm trong menu cop1155) | Dán menu ở trang chủ. Trang đã có thanh riêng (`-mbar`, `cop0-gcrbar`) thì thanh này tự ẩn; trang không hiện: mảng OFF |
| Trang /tim-kiem (noindex, cop1204) | `templates/tim-kiem/`; chữ, từ khoá từng trang: `CHINH` trong `tools/tim_kiem.py` | Dữ liệu `data/tim-kiem.json` tự sinh khi bai.py, lp.py đẩy, trang tự đọc bản mới, không phải dán. Thử: `python3 tools/tim_kiem.py thu "<từ khoá>"` |
| 3 trang chính sách | Chữ: `chinh-sach/<slug>.txt` → `python3 templates/chinh-sach/build.py` (số tiền lấy từ data/chung.json) | cop1201 /chinh-sach-thanh-toan, cop1202 /chinh-sach-lap-dat-bao-hanh, cop1203 /chinh-sach-bao-mat |
| Sửa vài chữ, vài dòng CSS trong khối chỉ có trên Light | `tools/va.js` (`__va`, tự kiểm lại trang thật) | Danh sách đã làm 26/12: `backup/va-26-12-2026.json` (20 trang) |

## Quy ước nút + form (27/12)
- Mọi nút: cao 5rem, bo .8rem, chữ 1.6rem đậm. Chỉ nút GỬI trong form viết HOA, nút khác viết thường ("Đăng ký ngay").
- Màu theo việc: chính (đăng ký, gọi) cam đậm `#c2410c` chữ trắng · phụ nền trắng viền cam · Zalo trong thẻ, form: xanh nhạt; Zalo ở đầu trang, popup: xanh đậm · trên dải nền cam: nút trắng, nút thứ hai xanh than.
- Ô nhập cao 4.8rem, bo .8rem, bấm vào thì viền cam. Chưa đủ số thì nút gửi cam nhạt, bấm vào form báo thiếu.
- Khối mới: đặt class như cũ (`xxx__btn`, `xxx__send`, `xxx__input`…), CSS trong khối chỉ lo vị trí + ẩn hiện; thêm class vào `nhom.json` rồi build. Quên thì `tools/kiem.py` nhắc. `tools/xem-thu.py` đã gắn sẵn kiểu chung.
- Nút trong bài tin cũ (mỗi bài một kiểu): đổi màu chung ở mục 7 của `nut-form.css`, không mở từng bài.

## Chuyển đổi: đổi nút, form thì giữ nguyên các tên này
- Tag Manager bắt theo: trang `/thank-you` (link của nút gửi), sự kiện `call_popup_submit`, `zalo_popup_submit`, `bai_submit`, class `ws1GeneralFormSendBtn`, ô số điện thoại `data-formname="phone"` hoặc `"dienthoai"` (trừ form cộng tác viên). Không bắt theo chữ hay màu của nút.
- Tag Manager bản 14 (27/12 10:26): mọi form khách gửi kèm số điện thoại đã mã hoá; đã tắt tự lấy email, vì trước đó Google gắn email ở chân trang vào mọi chuyển đổi. Trả lại: xuất bản lại bản 13. Form mới có ô email thì đọc lại chỗ này.
- Đổi form, popup, HeadCode hay Tag Manager xong: `python3 tools/thu-chuyen-doi.py` (và `--rong 1280`): gửi thử 30 form của web thật trên bản sao, không gửi gì ra ngoài, in ra chuyển đổi nào bắn, có kèm số khách không, có dính email của web không. Chưa dán thì thêm `--chua-dan`.

## Đã làm 27/12: nút + form
- 09:13 gắn thẻ `ftNut` vào HeadCode, 09:40 bản cuối (HeadCode trước khi có thẻ: localStorage `__headcode_bak_20261227-091341`) → mọi trang và bài đổi cùng lúc. Trước đó web có ~255 kiểu nút, ~90 kiểu ô nhập.
- Chữ nút viết hoa → viết thường ở đầu trang + quy trình của 34 tỉnh, /khuyen-mai-lap-mang-fpt, và 8 trang chỉ có trên Light (`backup/va-27-12-2026.json`). Dòng "nguồn" trong mail form đổi theo: "Bấm Zalo: Nhắn Zalo".
- Câu dưới form "Để lại số" (34 tỉnh, /lap-mang-fpt): bỏ "không chia sẻ cho bên thứ ba" vì lệch trang bảo mật → "Nhân viên FPT Telecom sẽ gọi lại… Xem chính sách bảo mật".
- Gửi thử 29 form trước và sau (điện thoại + máy tính): chuyển đổi giống hệt nhau, không phải cài lại. Web thật sau khi đổi: điện thoại 30/30, máy tính 29/29 form bắn đúng. Dò lại đủ 401 trang và bài trên web thật: trang nào cũng có thẻ, 0 lỗi bố cục mới.

## Thao đã chốt 26/12, đừng đề xuất lại
- GIỮ các dòng chữ dưới chân trang (tên khối tính năng: popup, GA4…): bỏ đi thì không bật, cập nhật được tính năng phụ.
- GIỮ các nút nội bộ ở /dang-ky-online: Thao dùng.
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

## Chờ Thao trả lời
- Xoá hẳn 4 ảnh gốc còn thông tin cá nhân trong kho Light? Ảnh thứ 2 ở /lap-dat-fpt-play ("FPT An Tâm từ 195K")? Ảnh form ở bài /huong-dan-chon-goi-cuoc-wifi-phu-hop-cho-gia-dinh ghi "tặng 01, 02 tháng cước, miễn phí lắp đặt"? SpeedX2 PRO, SpeedX10 PRO ở /bang-gia-fpt?

## Còn lại
- Trang so sánh gói, đánh giá khách thật, trang 404 riêng (Light phải mở), cỡ chữ điện thoại (Light thu nhỏ mọi trang còn 88%, trừ trang chủ).
