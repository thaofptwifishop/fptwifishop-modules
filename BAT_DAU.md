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

## Quy tắc chung
- Cần dùng nút/trang quản trị nào của Light: đọc `CONG_CU_LIGHT.md`, không dò lại bảng công cụ.
- **Repo này CÔNG KHAI** (light-tools tải code qua raw GitHub nên không khoá được). KHÔNG đưa lên repo: số liệu/chiến lược Google Ads, IP click tặc, sheet bot (có SĐT khách), token, mật khẩu. Hai việc Ads + chặn click ở lại thư mục Mac.
- Danh sách chiến dịch + ID: chỉ ở Mac `Google Ads/TOM_TAT.md` mục 2.
- Sự thật chung (phí hoà mạng, hotline, khuyến mãi, modem): `data/chung.json`. Giá: /bang-gia-fpt → `data/tinh-<tinh>.json`.
- File tải tạm (bgf.html, sitemap…): Mac `viet bai tin tuc/tam/`.
- Mỗi TOM_TAT ≤ ~6 KB: việc xong → xoá khỏi TOM_TAT, ghi 1 dòng NHAT_KY (hoặc KE_HOACH với bảng giá). Claude nhắc làm gọn cuối buổi.
- `KE_HOACH_CHUNG.md`: kế hoạch gom dùng chung – đã xong 05/12, chỉ để tra cứu.
