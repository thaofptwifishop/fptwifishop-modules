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
| Tạo ảnh bằng Light (bài, trang) | repo `tin-tuc/ANH_LIGHT.md` | repo | kết nối repo, đọc tin-tuc/ANH_LIGHT.md, tạo ảnh cho <bài/trang> |
| Trang gói cước (đủ Sky, Meta, F-Game, Giga) | repo `CONG_CU_LIGHT.md` mục "Trang gói cước dạng landing" | repo + "viet bai tin tuc" | kết nối repo, đọc CONG_CU_LIGHT.md mục "Trang gói cước dạng landing", sửa trang gói <Sky/Meta/F-Game/Giga> |
| Tin tức | repo `tin-tuc/TOM_TAT.md` | repo + "viet bai tin tuc" | khối COPY trong file |

## ⏰ VIỆC CHỜ – Claude NHẮC Thao khi mở chat mới (ghi 23/12/2026)
**FTEL30**: chỉ giảm cước tháng 11, 12, 1 (luật ở `data/chung.json` → `thang_duoc_giam`), hết 31/01/2027. ✅ 23/12 đã sửa hết trên web, dò 491 trang không còn "3 tháng đầu". Câu Thao duyệt: "Giảm 30% cước tháng 12/2026 và tháng 1/2027 cho khách đăng ký mới gói Combo. Đăng ký tháng 1 được giảm cước tháng 1."
- [ ] Google Ads: kiểm mẫu quảng cáo + tài sản khuyến mãi còn "3 tháng đầu" không (chưa mở xem)
- [ ] **Thao hẹn làm 25/12**: cho các chỗ còn lại của FTEL30 tự ẩn. Hết 31/01/2027. Tự ẩn sẵn: bảng giá mọi trang, /dang-ky-online, /bao-gia-internet-fpt, hero /khuyen-mai-lap-mang-fpt, trang gói Sky, Meta. KHÔNG tự ẩn được, phải sửa tay 01/02/2027: title + mô tả + hỏi đáp (cop1159) của /khuyen-mai-lap-mang-fpt; 3 bài /goi-cuoc-fpt-uu-dai-lap-wifi-nhanh-gia-re, /khuyen-mai-fpt-giam-30-cuoc-3-thang-dau-den-31012027, /wifi-fpt-gia-bao-nhieu
- [ ] Hỏi Thao: bài khuyến mãi + bài gói cước ưu đãi ghi Combo Camera, Triple Camera cũng giảm 30%, nhưng bảng giá và /dang-ky-online không giảm Triple → bên nào đúng
- [ ] Trả sau không áp dụng F1, F2, F3 (Thao 23/12): 2 trang tính đã đúng; các trang khác còn cho trả sau → rà, sửa
- [ ] Chưa đổi "App xem truyền hình FPT Play gói V.VIP" (box bán thêm 550k): /wifi-7-fpt-speedx, /goi-cuoc-fpt-gia-re, Bé AI, bài SEO; ảnh thẻ Combo còn in "Internet - Truyền hình"
- [ ] Để sau: trang con các camera khác (Dome, Bullet...) còn ghi "phí lắp đặt theo khu vực" trong form → hỏi Thao chính sách từng dòng rồi sửa
- [ ] Để sau: camera cho khách doanh nghiệp
- Lưu ý: Combo Sky F1 thêm tay vào `data/km-ftel30.json` (60 nhóm) → quét lại thì phải thêm lại. Bản cũ trên Light: `__bgf_bk_20261223a`, `__modBak_bang-gia-fpt_cop422_23_12`, `__metaBak_khuyen-mai_23_12`, camera `__modBak_<slug>_<cop>_23_12`.

## Quy tắc chung
- Cần dùng nút/trang quản trị nào của Light: đọc `CONG_CU_LIGHT.md`, không dò lại bảng công cụ.
- **Repo này CÔNG KHAI** (light-tools tải code qua raw GitHub nên không khoá được). KHÔNG đưa lên repo: số liệu/chiến lược Google Ads, IP click tặc, sheet bot (có SĐT khách), token, mật khẩu. Hai việc Ads + chặn click ở lại thư mục Mac.
- Danh sách chiến dịch + ID: chỉ ở Mac `Google Ads/TOM_TAT.md` mục 2.
- Sự thật chung (phí hoà mạng, hotline, khuyến mãi, modem): `data/chung.json`. Giá: /bang-gia-fpt → `data/tinh-<tinh>.json`.
- File tải tạm (bgf.html, sitemap…): Mac `viet bai tin tuc/tam/`.
- Mỗi TOM_TAT ≤ ~6 KB: việc xong → xoá khỏi TOM_TAT, ghi 1 dòng NHAT_KY (hoặc KE_HOACH với bảng giá). Claude nhắc làm gọn cuối buổi.
- `KE_HOACH_CHUNG.md`: kế hoạch gom dùng chung – đã xong 05/12, chỉ để tra cứu.
