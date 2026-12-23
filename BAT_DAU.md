# BẮT ĐẦU – 5 việc, mỗi việc 1 chỗ (Thao chốt 08/12/2026)

Mở chat mới: gắn đúng thư mục ở cột "Gắn", dán câu mở chat. Không cần đọc lại chat cũ.

| Việc | Tài liệu ở đâu | Gắn | Câu mở chat |
|---|---|---|---|
| Soi Ads (gồm soi click tặc: gclid/IP lấy từ Google Sheet của bot, link ở TOM_TAT) | Mac `Google Ads/TOM_TAT.md` | CHỈ thư mục "Google Ads" | đọc TOM_TAT.md, check hôm nay |
| Sửa code bot chặn click | Mac `bot canh bao 247/TOM_TAT.md` | "bot canh bao 247" | đọc TOM_TAT.md |
| Bảng giá /bang-gia-fpt | repo `bang-gia/TOM_TAT.md` | repo + "viet bai tin tuc" | khối COPY trong file |
| Giá tỉnh /lap-mang-fpt-<tinh> | repo `templates/tinh/TOM_TAT.md` | repo + "viet bai tin tuc" | khối COPY trong file |
| Menu đầu trang | repo `templates/menu/TOM_TAT.md` | repo | kết nối repo, làm tiếp menu đầu trang |
| Trang còn giá cũ | repo `KE_HOACH_TRANG_GIA_CU.md` | repo + "viet bai tin tuc" | kết nối repo, đọc KE_HOACH_TRANG_GIA_CU.md |
| Trang tính chi phí /dang-ky-online | repo `CONG_CU_LIGHT.md` mục "Trang /dang-ky-online" | repo | kết nối repo, làm tiếp /dang-ky-online |
| Trang tạo báo giá /bao-gia-internet-fpt | repo `CONG_CU_LIGHT.md` mục "Trang /bao-gia-internet-fpt" | repo | kết nối repo, làm tiếp /bao-gia-internet-fpt |
| Sửa lỗi SEO toàn site | repo `CONG_CU_LIGHT.md` mục "Sửa lỗi SEO" | repo | kết nối repo, khám SEO bằng tools/seo/tat-ca.js |
| Tin tức | repo `tin-tuc/TOM_TAT.md` | repo + "viet bai tin tuc" | khối COPY trong file |

## ⏰ VIỆC CHỜ – Claude NHẮC Thao khi mở chat mới (ghi 23/12/2026)
**Sửa chữ "Giảm 30% cước 3 tháng đầu" (FTEL30)** – sai với khách đăng ký từ tháng 12. Đúng: chỉ giảm cước tháng 11, 12, 1 (đăng ký tháng 12 giảm 2 tháng, tháng 1 giảm 1 tháng). Luật ở `data/chung.json` → `thang_duoc_giam`. Khuyến mãi hết 31/01/2027. Thao bảo sửa sau, hỏi Thao câu chữ thay trước khi làm.
- [ ] Bảng giá trang chủ (cop284, `__kmPut`), /lap-mang-fpt (cop1098), 34 trang tỉnh (m1): ✅ code xong 23/12, nhãn Thao duyệt "Giảm 30% cước đến hết 31/01/2027", CHƯA dán lên Light
- [ ] /khuyen-mai-lap-mang-fpt: m1-hero, m2-combo, m4-faq (`templates/khuyen-mai/`)
- [ ] Tin tức: khuyen-mai-fpt-giam-30-cuoc-3-thang-dau-den-31012027 (giữ link), goi-cuoc-fpt-uu-dai-lap-wifi-nhanh-gia-re, wifi-fpt-gia-bao-nhieu
- [ ] /bao-gia-internet-fpt: ✅ code xong 23/12 (tháng giảm theo ngày lắp, nút không giảm 30%, trả trước 3 tháng, F1/F2/F3 không trả sau), CHƯA dán lên Light
- [ ] Google Ads: kiểm mẫu quảng cáo + tài sản khuyến mãi (chưa mở xem)
- [ ] /dang-ky-online: ✅ code sửa thêm 23/12 (3 việc dưới), CHƯA dán lên Light. Thao chốt 23/12:
  - [x] Combo Sky F1 CÓ giảm 30% → đã thêm tay vào `data/km-ftel30.json` (60 nhóm). Quét lại km-ftel30 thì phải thêm lại
  - [x] Trả trước 3, 6 tháng lắp giữa tháng: tháng lắp chỉ giảm theo số ngày dùng (30% cước tháng ÷ số ngày × ngày dùng)
  - [ ] Trả sau không áp dụng F1, F2, F3 (Thao 23/12): 2 trang tính đã đúng; các trang khác còn cho trả sau → rà, sửa
  - [x] 23/12 đã sửa /fpt-camera (7 module + schema), /camera-fpt-play-4, /camera-fpt-iq4s: bảo hành 24 tháng, miễn phí lắp + 5m dây LAN/camera. Bản cũ: localStorage `__modBak_<slug>_<cop>_23_12`, `__headBak_fpt-camera`
  - [ ] Để sau (Thao 23/12): trang con các camera khác (Dome, Bullet...) còn ghi "phí lắp đặt theo khu vực" trong form → hỏi Thao chính sách từng dòng rồi sửa
  - [ ] Camera cho khách doanh nghiệp: triển khai sau
  - [x] Triple Giga F1, SpeedX1 F1 được trả trước 3 tháng; 3 gói Wi-Fi 7 không giảm 30% (trang đã đúng)
  - [ ] Đổi sang "App xem truyền hình FPT Play gói V.VIP" (box bán thêm 550k): ✅ code xong 2 trang tính, 34 trang tỉnh (m1, m5, m6), /lap-mang-fpt (cop1134, cop1161), bảng giá chung cop59, CHƯA dán. Còn sửa thẳng trên Light bằng `__patch`: thẻ Combo trang chủ cop284, /lap-mang-fpt cop74, /bang-gia-fpt cop422. Triple Giga, Triple Sky đang ghi "App xem truyền hình FPT Play, gần 120 kênh" (không ghi V.VIP) → hỏi Thao
  - [x] /bao-gia-internet-fpt: thêm nút không giảm 30% + trả trước 3 tháng

## Quy tắc chung
- Cần dùng nút/trang quản trị nào của Light: đọc `CONG_CU_LIGHT.md`, không dò lại bảng công cụ.
- **Repo này CÔNG KHAI** (light-tools tải code qua raw GitHub nên không khoá được). KHÔNG đưa lên repo: số liệu/chiến lược Google Ads, IP click tặc, sheet bot (có SĐT khách), token, mật khẩu. Hai việc Ads + chặn click ở lại thư mục Mac.
- Danh sách chiến dịch + ID: chỉ ở Mac `Google Ads/TOM_TAT.md` mục 2.
- Sự thật chung (phí hoà mạng, hotline, khuyến mãi, modem): `data/chung.json`. Giá: /bang-gia-fpt → `data/tinh-<tinh>.json`.
- File tải tạm (bgf.html, sitemap…): Mac `viet bai tin tuc/tam/`.
- Mỗi TOM_TAT ≤ ~6 KB: việc xong → xoá khỏi TOM_TAT, ghi 1 dòng NHAT_KY (hoặc KE_HOACH với bảng giá). Claude nhắc làm gọn cuối buổi.
- `KE_HOACH_CHUNG.md`: kế hoạch gom dùng chung – đã xong 05/12, chỉ để tra cứu.
