# FORM ĐĂNG KÝ TRANG /cong-tac-vien – đã dán 15/12/2026, CHỜ THAO GỬI THỬ

- Trang landing-84200, module cop10 (data-id 1076594). Code: `modules/cong-tac-vien/form_copN.html`. Dán lại: `__dang([['modules/cong-tac-vien/form_copN.html','cop10']],SHA)`.
- Bản cũ: Mac `viet bai tin tuc/tam/backup-ctv-cop10-15-12.html`.
- Form ws1GeneralForm, 3 trường gửi đi: hoten, dienthoai, goicuoc = "ĐĂNG KÝ CỘNG TÁC VIÊN | Nghề nghiệp: … | Địa chỉ: …" (gộp vào goicuoc vì tên này đã biết ra mail; ô trống thì bỏ qua).
- Thao chốt: bắt buộc họ tên + SĐT, hai ô còn lại tuỳ khách; GIỮ nút Zalo (zalo.me/thaodd3) cạnh nút gửi. Nút ở cop8, cop9 vẫn trỏ Zalo như cũ.
- Font: trang không nạp Montserrat (máy Thao có bản nghiêng nên thấy chữ nghiêng) → form dùng Arial.

## Còn lại – mail CHƯA về (15/12, Thao gửi thử 15:18)
- Lượt đó tới /thank-you nhưng `/Light1FormData/Index` (kể cả "Trống hoặc nghi bot") không có → Light không lưu, không phải lỗi hộp mail.
- Đã loại trừ: form gọi đúng POST `/Light1FormData/InsertIntoFormDataJS`, dữ liệu cùng cấu trúc với form Cà Mau, script Light chạy đủ ở cả 2 trang.
- Nghi (chưa chứng minh): mỗi lượt gửi kèm mã kiểm tra người thật (trường `variable`, lấy từ chuột / phím / chạm); thiếu mã máy chủ vẫn trả "Ok" → vẫn sang /thank-you mà không lưu.
- Chờ Thao gửi lại bằng điện thoại, số chưa dùng thử bao giờ → xem `/Light1FormData/Index?loc=all&q=cong-tac-vien`. Vẫn không có → gửi tiếp 1 lượt ở /khuyen-mai-lap-mang-fpt để so, rồi hỏi bên Light.
- Mail về đủ → xoá file này + dòng trong BAT_DAU.md.
