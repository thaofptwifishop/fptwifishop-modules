# TRANG CÒN GIÁ CŨ – đề xuất 15/12/2026 (Thao duyệt thứ tự 15/12)

Giá tự đổi theo khu vực: /lap-mang-fpt (cop1098), 34 trang tỉnh. Các trang dưới đây giá gõ tay, không đổi theo khu vực.

## Nhóm 1 – giao diện cũ, giá sai
| Trang | Sai | Đề xuất |
|---|---|---|
| khuyen-mai-lap-mang-fpt (CÓ TRONG MENU) | Combo Sky/Giga 230k (nay 239k/220k), gói Combo Giải trí+, Super250 | Làm lại thành trang FTEL30 |
| khuyen-mai-wifi | "ưu đãi tháng 6", Combo Thể thao 269/369k | 301 → khuyen-mai-lap-mang-fpt |
| fpt-dong-nai | "Tháng 10-2025", Sky 205k (nay 195k), "miễn 100% phí lắp" | 301 → lap-mang-fpt-dong-nai |
| lap-dat-internet-fpt | Giga 180k, Sky 190k, Sky F1 210k | 301 → lap-mang-fpt |
| tong-dai-lap-mang-fpt-vung-tau | Sky 219k, Giga 209k | 301 → lap-mang-fpt-ho-chi-minh |
| lap-dat-camera-fpt | camera 600k (nay 500k), GigaEyes3/SkyEyes3 | 301 → fpt-camera |
| ngoai-hang-anh | Combo thể thao 269–399k (nay Combo V.VIP 220/239/339k đã có NHA) | 301 → lap-dat-fpt-play |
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
2. khuyen-mai-lap-mang-fpt (landing-27446): 5 module mới ĐÃ LÊN 15/12, nằm trên cùng: cop1156 đầu trang, cop1157 combo FTEL30, cop1158 chọn tỉnh, cop1159 hỏi đáp, cop1160 form (vị trí -5 → -1). Mã: `python3 templates/khuyen-mai/build.py` → `modules/khuyen-mai-lap-mang-fpt/`. Đã điền title + mô tả. Sau 31/01/2027 đầu trang + giá giảm tự đổi; phải sửa tay: hỏi đáp (m4), title, mô tả.
   - CHỜ THAO duyệt rồi mới gỡ 19 module cũ. Sao lưu: Mac `viet bai tin tuc/tam/khuyen-mai-cu-15-12/trang.html`.
   - CHỈ XOÁ 15 module riêng: 379666 380303 380191 380881 380882 380883 380190 380193 380266 381059 380276 380884 381065 380268 381074.
   - 4 module DÙNG CHUNG với /lap-mang-fpt, /fpt-dong-nai… → KHÔNG XOÁ, chỉ bỏ gán: 380177 380196 380267 380216.
   - Gỡ xong: gán footer cop290 (adsID 1192274). Còn thiếu: ảnh đầu trang, og:image, nút nổi gọi/Zalo.
3. Bảng giá chung: cá nhân → game thủ → dang-ky-lap-mang-fpt → goi-cuoc-fpt-gia-re.
4. Chuyển hướng 7 trang nhóm 1 + gỡ sitemap (xem số liệu Google từng trang trước).
5. wifi-7-fpt-speedx (làm lại), gioi-thieu (sửa chữ).
- fcitizen: Thao xác nhận giá đúng 15/12, không sửa.
