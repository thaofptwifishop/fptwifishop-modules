# FORM ĐĂNG KÝ TRANG /cong-tac-vien – bàn giao 15/12/2026 (chưa làm)

Trang: landing-84200, sửa tại `EditViewLight?url=cong-tac-vien`. Form nằm ở module cop10 (data-id 1076594, vị trí 7).

## Vì sao form cũ không về mail (đọc code trang thật 15/12)
- cop10 tự viết: khi bấm gửi, JS chép dữ liệu sang module form gốc `.w76-ctaregister-2-cop0`, nhưng trang này KHÔNG có module đó → không có gì gửi đi.
- Khối form không có lớp bọc `ws1GeneralForm`, ô nhập không có `ws1GeneralFormInput` + `data-formname` → Light không nhận là form.

## Cách làm
- Thay ruột cop10 bằng form theo mẫu đã chốt (gửi mail được): `ws1GeneralForm` ngay trong module, nút `a.ws1GeneralFormSendBtn` href=/thank-you. Mẫu có sẵn: `templates/tinh/dls.html|css|js`, `modules/khuyen-mai-lap-mang-fpt/m5-form_copN.html`.
- Trường hiện có trên trang: họ tên, số điện thoại, nghề nghiệp, địa chỉ. Thêm 1 ô ẩn ghi nguồn "ĐĂNG KÝ CỘNG TÁC VIÊN" để phân biệt với khách lắp mạng trong mail.
- data-formname đã biết chạy: hoten, dienthoai, tinhthanh, goicuoc. Nghề nghiệp / địa chỉ: tên mới phải thử gửi thật xem mail có ra dòng đó không; không ra thì gộp vào goicuoc.
- Giữ giao diện hiện tại của cop10. Sao lưu cop10 về Mac `viet bai tin tuc/tam/` trước khi dán. Nút "đăng ký" ở cop8, cop9… kiểm có trỏ xuống form không.
- Thử gửi: THAO gửi tay (trình duyệt tự động bị Light gắn "Không đọc", không ra mail). Đừng bấm gửi thử thay.

## Hỏi Thao đầu chat mới
1. 03/10 Thao chốt đăng ký CTV qua Zalo (zalo.me/thaodd3); nay form gửi mail là chính, có giữ nút Zalo bên cạnh không?
2. Ô nào bắt buộc (đề xuất: họ tên + số điện thoại, hai ô còn lại tuỳ chọn)?
