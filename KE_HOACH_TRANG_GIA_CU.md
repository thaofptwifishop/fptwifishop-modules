# TRANG CÒN GIÁ CŨ – đề xuất 15/12/2026 (Thao duyệt thứ tự 15/12)

Giá tự đổi theo khu vực: /lap-mang-fpt (cop1098), 34 trang tỉnh. Các trang dưới đây giá gõ tay, không đổi theo khu vực.

## Nhóm 1 – giao diện cũ, giá sai
| Trang | Sai | Đề xuất |
|---|---|---|
| khuyen-mai-lap-mang-fpt (CÓ TRONG MENU) | Combo Sky/Giga 230k (nay 239k/220k), gói Combo Giải trí+, Super250 | Làm lại thành trang FTEL30 |
| khuyen-mai-wifi | "ưu đãi tháng 6", Combo Thể thao 269/369k | 301 → khuyen-mai-lap-mang-fpt |
| fpt-dong-nai | "Tháng 10-2025", Sky 205k (nay 195k), "miễn 100% phí lắp" | 301 → lap-mang-fpt-dong-nai |
| lap-dat-internet-fpt | Giga 180k, Sky 190k, Sky F1 210k | 301 → lap-mang-fpt |
| tong-dai-lap-mang-fpt-vung-tau | Sky 219k, Giga 209k | ✅ 24/12 đã 301 → lap-mang-fpt-vung-tau (Thao duyệt) |
| lap-dat-camera-fpt | camera 600k (nay 500k), GigaEyes3/SkyEyes3 | 301 → fpt-camera |
| ngoai-hang-anh | Combo thể thao 269–399k (nay Combo V.VIP 220/239/339k đã có NHA) | ✅ 26/12 đã 301 → lap-dat-fpt-play, gỡ 2 sitemap |
| wifi-7-fpt-speedx | giá đúng, tốc độ ghi sai (300 Mb/300 Gpbs), thiếu SpeedX1 | Làm lại bằng mẫu m5-wifi7 |
| danh-muc-san-pham | Giga 180k, Sky 200k, Meta 305k | 301 → trang chủ |
| gioi-thieu (w49-service-cop5) | "chỉ từ 175.000đ", "FTP TELECOM" | Sửa module, bỏ giá |

## Nhóm 2 – giao diện mới, giá gõ tay
| Trang | Lệch |
|---|---|
| internet-wifi-ca-nhan (menu) | F-Game 225k chỉ đúng vài khu vực; trang "cá nhân" mà không có thẻ Sky/F1/F2 |
| internet-wifi-cho-game-thu (menu) | F-Game 225k (nơi khác 230–315k), Meta 330k (nơi khác 250–350k) |
| dang-ky-lap-mang-fpt | F-Game như trên |
| dang-ky-lap-mang-fpt-<kien-giang, dong-thap, soc-trang, tien-giang, can-tho> | ĐÃ SỬA 15/12: F-Game 265k (thẻ, gợi ý gói, bảng, FAQ); giá các gói đều đúng |
| goi-cuoc-fpt-gia-re | Ghi "tháng 10/2026", "giá Bình Dương" trong schema |

Đề xuất: 1 bảng giá chung chọn tỉnh/phường (lấy lõi cop1098 + thẻ gói mẫu trang tỉnh, kèm FTEL30) gắn cho các trang nhóm 2; đổi giá 1 nơi.

## Thứ tự
1. ✅ 15/12 F-Game 5 trang miền Tây 225 → 265k. Sao lưu: Mac `viet bai tin tuc/tam/fgame-cu-15-12/`.
2. ✅ 15/12 khuyen-mai-lap-mang-fpt (landing-27446, tên danh mục vẫn là "KHUYẾN MÃI LẮP MẠNG FPT"): cop1156 đầu trang, cop1157 combo FTEL30, cop1158 chọn tỉnh, cop1159 hỏi đáp, cop1160 form, footer chung cop290. Mã: `python3 templates/khuyen-mai/build.py` → `modules/khuyen-mai-lap-mang-fpt/`. Đã xoá 15 module cũ (sao lưu HTML: Mac `viet bai tin tuc/tam/khuyen-mai-cu-15-12/trang.html`).
   - ⚠️ ĐỪNG XOÁ TRANG NÀY: là trang GỐC của 4 module chung 380177 380196 380267 380216 (đang hiện ở /lap-mang-fpt, /fpt-dong-nai, /ngoai-hang-anh, /phi-hoa-mang-la-gi…). Ở trang này chúng bị ẩn bằng CSS trong "Mã Code Riêng". Muốn bỏ hẳn: thay các module đó ở /lap-mang-fpt trước.
   - Sau 31/01/2027: đầu trang + giá giảm tự đổi; sửa tay hỏi đáp (m4), title, mô tả.
   - Còn thiếu: ảnh đầu trang, og:image, nút nổi gọi/Zalo. CHỜ THAO gửi thử form.
3. ✅ 15/12 Bảng giá chung = 1 module dùng chung cop59 (adsID 1091341, gốc ở /internet-wifi-ca-nhan, vị trí 4), gán cho internet-wifi-cho-game-thu, dang-ky-lap-mang-fpt, goi-cuoc-fpt-gia-re. Chọn 34 tỉnh + phường/xã, có FTEL30; mỗi trang mở sẵn nhóm gói riêng (`VIEW` trong build.py).
   - Mã: `templates/gia-chung/` → `modules/gia-chung/bang-gia_copN.html`; danh sách phường tải từ `data/phuong/<tinh>.json` (ghim `data/phuong.sha`). Đổi giá: `tools/dong-bo-tat-ca.py` tự sinh → dán 1 lần cop59 ở /internet-wifi-ca-nhan, 4 trang cùng đổi.
   - ⚠️ ĐỪNG XOÁ cop59 ở /internet-wifi-ca-nhan (bản gốc).
   - Gợi ý gói, hỏi đáp, đầu trang game thủ, mô tả: đổi sang "từ …" (mức thấp nhất 34 tỉnh). F-Game F1 bỏ (không tỉnh nào bán) → thay bằng Meta F1. goi-cuoc-fpt-gia-re: 10/2026 → 12/2026, bài vẫn ghi giá Bình Dương (khớp N12).
   - Bảng cũ cop67 (game thủ), cop20 (dang-ky) đã xoá 15/12 (Thao duyệt). Sao lưu 4 trang: Mac `viet bai tin tuc/tam/bang-gia-chung-cu-15-12/`.
   - ✅ 15/12 Dán lại m1-bang-gia đủ 34 trang tỉnh: FTEL30 hiện cả vùng tỉnh cũ (N19B…), tìm được phường có số ("Hà Giang 1"). Sao lưu: Mac `tam/trang-tinh-cu-15-12/`.
   - ✅ 15/12 /lap-mang-fpt cop1098 dán lại: khách Ads ngoài TP.HCM có giá FTEL30. Sky Vũng Tàu theo /bang-gia-fpt: nhóm N58 (9 phường) 205k, còn lại 195k – đã dán trang TP.HCM (m1–m6, m3 SEO, head), cop59, cop1098. Sao lưu: Mac `tam/vung-tau-cu-15-12/`.
   - ✅ 26/12 Thao chốt: Sky An Tâm giữ 205.000đ (230.000đ là gói Triple), Combo SpeedX1 ở Bình Dương, Vũng Tàu cũ "Gọi báo giá" → đã dán m5, m6 TP.HCM, cop1098 + cop1134 /lap-mang-fpt. Chạy `tinh.py ho-chi-minh` nay ra đúng bản trên web. Sky F2 305k ở N58/N59 có trên /bang-gia-fpt nhưng chưa hiện trên trang tỉnh: Thao tự xử lý sau (15/12), đừng hỏi lại.
   - CHỜ THAO: gửi thử 1 form ở bảng giá mới.
4. KẾ TIẾP – chuyển hướng 7 trang nhóm 1 + gỡ sitemap (xem số liệu Google từng trang trước).
5. ✅ 22/12 wifi-7-fpt-speedx làm lại (TRANG_RIENG.md mục cùng tên); ✅ 21/12 gioi-thieu.
- fcitizen: Thao xác nhận giá đúng 15/12, không sửa.
