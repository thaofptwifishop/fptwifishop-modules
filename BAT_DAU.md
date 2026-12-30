# BẮT ĐẦU – mỗi việc 1 chỗ (Thao chốt 08/12/2026, cập nhật 26/12)

Mở chat mới: gắn đúng thư mục ở cột "Gắn", dán câu mở chat. Không cần đọc lại chat cũ.

| Việc | Tài liệu ở đâu | Gắn | Câu mở chat |
|---|---|---|---|
| Soi Ads (gồm soi click tặc: gclid/IP lấy từ Google Sheet của bot, link ở TOM_TAT) | Mac `Google Ads/TOM_TAT.md` | CHỈ thư mục "Google Ads" | đọc TOM_TAT.md, check hôm nay |
| Sửa code bot chặn click | Mac `bot canh bao 247/TOM_TAT.md` | "bot canh bao 247" | đọc TOM_TAT.md |
| **Viết / sửa tin tức** | repo `tin-tuc/QUY_TAC.md`; việc chờ ở `tin-tuc/TOM_TAT.md` | repo + "viet bai tin tuc" | kết nối repo, đọc tin-tuc/QUY_TAC.md, viết bài: <từ khoá> |
| **Bài hướng dẫn modem** (AC1000C V2, AX3000GZ V2/V3, BE6500C…) | repo `tin-tuc/BAI_MODEM.md` | repo + "viet bai tin tuc" | kết nối repo, đọc tin-tuc/BAI_MODEM.md, làm bài modem: <mã máy> |
| **Làm / sửa ladypage** (gồm trang gói Sky, Meta, F-Game, Giga, đa phiên) | repo `LADYPAGE.md` | repo + "viet bai tin tuc" | kết nối repo, đọc LADYPAGE.md, làm ladypage: <chủ đề> |
| **Đổi giá xong, đưa ra mọi trang** | repo `bang-gia/QUY_TRINH_GIA.md` mục đầu | repo + "viet bai tin tuc" | kết nối repo, đồng bộ giá |
| Web có khớp repo không, còn trang, bài nào chưa dán | Mac: `bash bai.sh lech` (~30 giây) | repo + "viet bai tin tuc" | kết nối repo, chạy bai.sh lech |
| Bảng giá /bang-gia-fpt | repo `bang-gia/TOM_TAT.md` | repo + "viet bai tin tuc" | khối COPY trong file |
| Giá tỉnh /lap-mang-fpt-<tinh> | repo `templates/tinh/TOM_TAT.md` | repo + "viet bai tin tuc" | khối COPY trong file |
| **Điểm giao dịch FPT** (/diem-giao-dich-fpt, module trang tỉnh, đồng bộ văn phòng) | repo `DIEM_GIAO_DICH.md` | repo + "viet bai tin tuc" | khối COPY trong file |
| Menu đầu trang | repo `templates/menu/TOM_TAT.md` | repo | kết nối repo, làm tiếp menu đầu trang |
| Nút bấm + form (màu, cỡ), phông chữ, chân trang, thanh gọi/Zalo, trang tìm kiếm, trang chính sách; kiểm chuyển đổi của form | repo `GIAO_DIEN_CHUNG.md` | repo | kết nối repo, đọc GIAO_DIEN_CHUNG.md, sửa <phần> |
| Trang còn giá cũ | repo `KE_HOACH_TRANG_GIA_CU.md` | repo + "viet bai tin tuc" | kết nối repo, đọc KE_HOACH_TRANG_GIA_CU.md |
| Trang tính chi phí /dang-ky-online | repo `TRANG_RIENG.md` mục cùng tên | repo | kết nối repo, làm tiếp /dang-ky-online |
| Trang tạo báo giá /bao-gia-internet-fpt | repo `TRANG_RIENG.md` mục cùng tên | repo | kết nối repo, làm tiếp /bao-gia-internet-fpt |
| Sửa lỗi SEO toàn site | repo `CONG_CU_LIGHT.md` mục "Sửa lỗi SEO" | repo | kết nối repo, khám SEO bằng tools/seo/tat-ca.js |
| Tạo ảnh bằng Light (bài, trang) | repo `tin-tuc/ANH_LIGHT.md` | repo | kết nối repo, đọc tin-tuc/ANH_LIGHT.md, tạo ảnh cho <bài/trang> |
| Trang riêng khác (/cong-tac-vien, cảm ơn, /lien-he, /wifi-7-fpt-speedx, /gioi-thieu, /tin-tuc) | repo `TRANG_RIENG.md` mục cùng tên | repo | kết nối repo, đọc TRANG_RIENG.md mục <trang> |

## ⏰ VIỆC CHỜ – Claude NHẮC Thao khi mở chat mới (cập nhật 26/12/2026)
**FTEL30**: chỉ giảm cước tháng 11, 12, 1 (luật ở `data/chung.json` → `thang_duoc_giam`), hết 31/01/2027. ✅ 23/12 đã sửa hết trên web, dò 491 trang không còn "3 tháng đầu". Câu Thao duyệt: "Giảm 30% cước tháng 12/2026 và tháng 1/2027 cho khách đăng ký mới gói Combo. Đăng ký tháng 1 được giảm cước tháng 1."
- [ ] Google Ads: 27/12 đã kiểm, một số mẫu đang chạy còn "3 tháng đầu" → sửa ở chat Ads (chi tiết: Mac `Google Ads/TOM_TAT.md` mục 4A.7)
- ✅ 26/12 tự ẩn sau 31/01/2027 ở mọi trang: chữ thay vào nằm ở `data/het-han.json`, chạy trong menu cop1155 (banner 30K FGold /lap-mang-fpt + 34 tỉnh, /khuyen-mai-lap-mang-fpt, 4 bài, thẻ ở /tin-tuc). Gia hạn: đổi `den` trong `data/chung.json` → sinh lại, dán lại menu + bảng giá.
- [ ] Khoảng 01/02/2027 (không gấp): sửa hẳn title + mô tả trong Light của /khuyen-mai-lap-mang-fpt, /khuyen-mai-fpt-giam-30-…, /goi-cuoc-fpt-uu-dai-… (bản gốc còn chữ cũ, link gửi Zalo/Facebook đọc bản gốc); Thao sẽ gửi banner mới gần tới ngày (26/12) → cuối tháng 1 nhắc, thay ở /lap-mang-fpt (máy tính 1920x717, điện thoại 750x471) + 34 tỉnh (1920x717)
- [ ] Chưa đổi "App xem truyền hình FPT Play gói V.VIP" (box bán thêm 550k): /goi-cuoc-fpt-gia-re, Bé AI, bài SEO; ảnh thẻ Combo còn in "Internet - Truyền hình"
- [ ] Để sau: trang con các camera khác (Dome, Bullet...) còn ghi "phí lắp đặt theo khu vực" trong form → hỏi Thao chính sách từng dòng rồi sửa
- [ ] Để sau: camera cho khách doanh nghiệp
- Lưu ý: Combo Sky F1 thêm tay vào `data/km-ftel30.json` (60 nhóm) → quét lại thì phải thêm lại. Bản cũ trên Light: `__bgf_bk_20261223a`, `__modBak_bang-gia-fpt_cop422_23_12`, `__metaBak_khuyen-mai_23_12`, camera `__modBak_<slug>_<cop>_23_12`.

## Quy tắc chung
- Sửa công cụ, mẫu, data xong: `python3 tools/kiem.py` phải ĐẠT rồi mới đẩy (GitHub cũng tự chạy lại). Sửa file chạy trong trình duyệt (light-tools.js, lp.js, seo/trang.js): thêm `python3 tools/thu-light.py`.
- Cần dùng nút/trang quản trị nào của Light: đọc `CONG_CU_LIGHT.md`, không dò lại bảng công cụ.
- **Repo này CÔNG KHAI** (light-tools tải code qua raw GitHub nên không khoá được). KHÔNG đưa lên repo: số liệu/chiến lược Google Ads, IP click tặc, sheet bot (có SĐT khách), token, mật khẩu. Hai việc Ads + chặn click ở lại thư mục Mac.
- Danh sách chiến dịch + ID: chỉ ở Mac `Google Ads/TOM_TAT.md` mục 2.
- Sự thật chung (phí hoà mạng, hotline, khuyến mãi, modem): `data/chung.json`. Giá: /bang-gia-fpt → `data/tinh-<tinh>.json`.
- File tải tạm (bgf.html, sitemap…): Mac `viet bai tin tuc/tam/`.
- Quyết định giá của Thao mà máy phải nhớ (ô nào giữ, khối nào khoan dán): `data/dong-bo-giu.json`.
- Mỗi TOM_TAT ≤ ~6 KB: việc xong → xoá khỏi TOM_TAT, ghi 1 dòng NHAT_KY (hoặc KE_HOACH với bảng giá). Claude nhắc làm gọn cuối buổi.
- `KE_HOACH_CHUNG.md`: kế hoạch gom dùng chung – đã xong 05/12, chỉ để tra cứu.
