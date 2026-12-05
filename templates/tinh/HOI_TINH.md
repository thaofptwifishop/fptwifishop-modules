# Phiếu hỏi trước khi làm trang tỉnh mới

Thao trả lời 1 lần (gõ ngắn cạnh số câu là được). Claude ghi câu trả lời vào `data/tinh-<tinh>.json` (khối `thong_tin`) rồi mới quét giá, sinh module, viết bài SEO.

1. Chia vùng trên ô chọn phường? (vd Đồng Nai cũ / Bình Phước cũ) — vùng mặc định là vùng nào?
2. Lắp trong ngày ở đâu? (cả tỉnh / chỉ vùng nào)
3. Khu vực chưa có hạ tầng FPT (khách phải gọi kiểm tra)? Có nhận khách đảo/xã xa không?
4. Chung cư: có hạ tầng không, trả trước bao nhiêu tháng?
5. Gói nào ghi "Gọi báo giá" thay vì giá? (vd SpeedX1)
6. Wi-Fi 7: gắn module không? Nếu gắn: hiện giá hay "Gọi báo giá"?
7. Sky An Tâm 7: hiện giá (bao nhiêu) hay "Gọi báo giá"?
8. Giấy tờ: CCCD địa chỉ cũ/mới đều được? (mặc định: được)
9. 2–3 câu FAQ riêng của tỉnh (điều khách tỉnh này hay hỏi) — không có thì Claude đề xuất, Thao duyệt.
10. Metatitle Thao đặt trong Light (để `mo_ta`/schema khớp) — và ảnh og:image đã up chưa.

Mặc định không cần hỏi lại (đã chốt): phí hoà mạng 300.000đ (Wi-Fi 7: 750.000đ); số 0933 000 870 = "Hotline tư vấn"; khuyến mãi trả trước 12T tặng IQ4S hoặc Play 4 + Cloud, trả sau giảm 50K; modem mặc định AX3000CV2; chữ theo hướng SEO (trang tỉnh chưa chạy Ads); schema + FAQ sinh xong dán luôn.

## Quy trình 1 tỉnh (sau khi có phiếu)
1. Thao nhân bản trang trong Light (từ trang tỉnh gần nhất) + đặt metatitle/mô tả.
2. Claude quét giá fpt.vn (`tools/quet-gia-fptvn.js`), dựng data, `ten-cu.py`.
3. Ghi chữ riêng của tỉnh vào `seo` trong data, rồi `python3 tools/tinh.py <tinh> --nguon bgf.html --ten-cu <csv>` (sinh hết module + bài SEO + head).
4. Dán: trình sửa Light, nạp light-tools, `__dang(['m0-hero','m1-bang-gia',...], SHA)` — tự tìm module theo class, không bấm chuột, lưu 1 lần, kiểm trang thật. Head: `__headFile`.
5. Kiểm: trên Mac `cd ~/repo && git pull -q && python3 tools/trang-tinh.py <tinh>` — mọi dòng phải "khop", không còn tên tỉnh khác, schema đủ Service + FAQPage, og:image không lỗi.
