# TIN TỨC fptwifishop.vn – tóm tắt (cập nhật 25/12/2026)

---- COPY VÀO CHAT MỚI ----
kết nối repo, đọc tin-tuc/QUY_TAC.md, chọn bài cũ viết lại hôm nay
(bài mới: kết nối repo, đọc tin-tuc/QUY_TAC.md, viết bài: <từ khoá>)
---- HẾT ----
Gắn thư mục Mac: "viet bai tin tuc". Không đọc lại chat cũ, không đọc CONG_CU_LIGHT.md, NHAT_KY.md.

## File
- `QUY_TAC.md` quy trình + văn phong · `QUY_TAC_THEM.md` gộp bài, đổi giá, lỗi Light (mở khi cần) · `ANH_LIGHT.md` tạo ảnh (chỉ mở khi vẽ; mẫu: `bai.py anh-mau`) · `NHAT_KY.md` việc đã xong, tên bản sao lưu để hoàn tác
- `danh-sach.json` tiêu đề, trạng thái từng bài · `can-index.csv` + Google Sheet index (id 12oCRWRv9R9LMg-X6suxZ9jYgbRbo_DFvrvf-qpl_d78): mỗi lần đăng/sửa thêm dòng ở cả 2, Thao ghi ngày đã index
- `trang-con-box-f1.md` tra trước khi sửa bài; sửa xong xoá dòng
- Sự thật Thao đã chốt: `data/chung.json` (`su_that_bai_viet`, `khach_dang_dung`, `xem_tren_tivi`…). Điểm giao dịch: `data/phong-giao-dich.json`, thẻ `{PHONG_GIAO_DICH:all}`
- Đổi giá: `dong-bo-tat-ca.py` (QUY_TAC_THEM mục Đổi giá). /goi-cuoc-fpt-gia-re sinh bằng `tools/build-gia-re.py`

## Mục tiêu
- 10.000 nhấp/tháng từ Google tự nhiên, không backlink (Thao 18/12). Mỗi ngày 2–3 bài cũ, Claude đề xuất, Thao chọn, gửi dàn ý trước khi viết.
- Chọn bài: `bash bai.sh cu 1` → `gsc_chon_bai` (1 bảng theo hiển thị); thêm `gsc_co_hoi`, `gsc_tut` khi cần. Bài 0 hiển thị → xét gộp 301.
- Đề tài mới: cụm từ bot 247 Thao gửi hằng ngày, truy vấn khách cũ bị phủ định ở Ads.

## Đã viết lại, CHỜ so Search Console trước/sau (`gsc_so_sanh`), đừng sửa lại trước ngày này
- 07/01/2027 (mốc 17/12): phi-lap-dat-mang-fpt, chi-phi-lap-dat-internet-wifi-la-bao-nhieu, lap-mang-fpt-binh-duong-co-mat-phi-gi-khong, wifi-fpt-bat-dang-nhap, goi-an-tam-fpt-camera, chuyen-dia-diem-mang-fpt. Tụt rõ → bổ sung ý thiếu hoặc khôi phục (NHAT_KY)
- 08/01 (mốc 18/12): cach-tra-cuu-ma-khach-hang-fpt (đang tụt từ trước khi sửa, xem kỹ)
- 12/01 (mốc 21–22/12): sua-loi-mang-fpt-cham-…, nen-lap-mang-internet-nao-…, huong-dan-sua-loi-mang-fpt-…, doi-mat-khau-wifi-fpt, huong-dan-do-speedtest-…, Kiem-tra-mang-Fpt, camera-fpt-offline-…, huong-dan-xem-ngoai-hang-anh, xem-ngoai-hang-anh-tren-k-plus, xem-ngoai-hang-anh-tren-dien-thoai, tong-dai-fpt-thu-dau-mot-…, cach-tach-song-wifi-…, goi-cuoc-fpt-gia-re, cac-goi-mang-fpt
- 13/01 (mốc 23/12): kiem-tra-ha-tang-fpt-chung-cu, 2 bài điểm giao dịch
- 14/01 (mốc 24/12): goi-fpt-wifi-6 (gộp 3 bài), so-sanh-wifi-7-va-wifi-6-fpt (trước đó chưa index), bảo trì Hi FPT, đèn modem, Hi FPT là gì, đóng tiền mạng FPT, tra cứu hóa đơn FPT, xem Ngoại hạng Anh trên tivi, meta-fpt, hủy mạng FPT, tổng đài Dĩ An, WiFi quán cafe, WiFi thẻ/phòng trọ, ẩn WiFi FPT, app FPT Life, gói Ngoại hạng Anh FPT, goi-sky-fpt (từ 24/12 là landing), chon-goi-sky-f1-f2-f3-theo-so-tang, xem Ngoại hạng Anh Vũng Tàu, Hi FPT trên Zalo, lắp mạng FPT Vũng Tàu, combo-internet-truyen-hinh-fpt-play-2025-…
- 15/01 (mốc 25/12): modem-fpt-g97rg6m (bài mới, id 456851), mo-port-modem-fpt (bài mới, id 456852)

## Làm tiếp
- Trang gói Sky dạng landing đã xong 24/12 (`CONG_CU_LIGHT.md` mục "Trang gói cước dạng landing"). Đủ 4 gói Sky, Meta, F-Game, Giga (/giga-fpt).
- /lap-mang-fpt-cho-sinh-vien-2026-goi-re-tu-195kthang gần trùng bài WiFi thẻ/phòng trọ → xem số liệu rồi đề xuất giữ hay gộp
- Sau 12/01: xét gộp /vi-sao-speedtest-sai-… vào bài đo speedtest
- Dự bị viết lại: /wifi-manh-nhung-tiktoknetflix-van-lag-…
- Bài hướng dẫn modem/AP (/huong-dan-su-dung-…): để SAU; khi sửa GIỮ TOÀN BỘ nội dung, các bước, ảnh (Thao 22/12)
- Bài mới còn trống: modem G97RG3 (590), DNS FPT (170–320), AC1000C
- Từ truy vấn Ads 23/12 (chưa kiểm trùng): chặn kết nối WiFi FPT · DNS FPT miền Nam · thiết lập WiFi FPT · app quản lý internet FPT · nâng cấp WiFi FPT
- FTEL30 hết 31/01/2027 → check-bai/check-chung tự cảnh báo bài còn nhắc
- Không thêm `baseSalary` vào JobPosting bài CTV (không có lương cơ bản)

- /so-sanh-wifi-7-va-wifi-6-fpt: Thao sẽ gửi ảnh đo tốc độ SpeedX1 thật → chèn dưới mục modem hoặc FAQ "nhanh hơn bao nhiêu"
- WiFi 7: xem /wifi-7-la-gi-… và /dang-ky-fpt-wifi-7-… (đều chưa index 24/12) → viết lại hay gộp

## Còn chờ Thao
1. Xoá trong kho Light 3 ảnh hoá đơn lộ thông tin khách: tin-tuc/tai-hoa-don-dien-tu-fpt-buoc-1.jpg, -buoc-2.jpg, tai-hoa-don-dien-tu-fpt-email-buoc-2 (cả bản -nen). KHÔNG dùng lại. Ảnh vẽ hỏng 22/12: tên ở NHAT_KY
2. Bài khuyến mãi cũ /khuyen-mai-fpt-thang-6-2026, /khuyen-mai-fpt-thang-7-2026, /fpt-internet-bac-tan-uyen-…-thang-6-2025 → gộp hay ẩn?
3. /doi-ten-wifi-fpt trùng /cach-doi-ten-wifi-fpt-bang-dien-thoai-… → giữ hay gộp?
4. /hi-fpt là bài "theo dõi tiến trình hỗ trợ" → có cần gộp vào bài Hi FPT không?
5. 48 bài cũ có giá gõ tay trong tiêu đề → chọn bài chuyển sang thẻ giá
6. /chan-nguoi-la… chưa có nguồn trong repo (chỉ có HTML, 6 ảnh) → `bai.sh tai` + `bai.py nhap` khi cần sửa
7. Skill seo-viet ghi phí hoà mạng 299.000đ (đúng 300.000đ) → Thao sửa skill
8. Để sau: đếm bài nào ra khách từ tab KhachDeLai của bot
9. Cổng LAN AX3000CV2: Thao nói 1000 Mbps, trang sản phẩm ghi Fast Ethernet (100 Mbps) → chờ đo thật, bài /goi-fpt-wifi-6 tạm không ghi tốc độ
10. /goi-fpt-wifi-6: Thao gửi sau ảnh thật (tem mã modem hoặc màn hình liên quan, che thông tin khách) → chèn mục Nâng cấp, đổi modem
11. Bài mở port: duyệt câu link về từ AX3000HV2 và bài đăng nhập modem; thêm câu cảnh báo đổi mật khẩu vào /huong-dan-su-dung-ax1800gz-3000gz?
