# Bài hướng dẫn modem – làm nhanh, ít token (đóng gói 29/12/2026 từ bài AX3000S)
Thao 29/12: được chụp giao diện từ trang giả lập đào tạo FPT, chỉ phần màn hình modem. Bài mẫu: `/huong-dan-su-dung-modem-ax3000s`.

## Các bước (1 chat = 1 máy)
1. `python3 tools/bai.py y "<mã>"` + MCP `gsc_gom` 1 lượt.
2. `python3 tools/chup-modem.py <MA>` (~2 phút; `ds` = liệt kê mã, thêm số để chụp lại riêng bài đó). Ra `/tmp/modem/<ma>/`: ảnh đánh số, `buoc.txt` (các bước trùng số trên ảnh), `xem.jpg` (mọi ảnh trên 1 tờ → chỉ mở đúng file này). Dòng `??` = bước không chụp được.
3. Soi kỹ: số có nằm đúng nút lưu (Apply, không phải Add), ô chọn có đúng giá trị ví dụ (SSID 2)? Giả lập sai thì thêm vào `SUA` trong công cụ. Sai số, ô trống, khung lệch → chụp lại bài đó. Chép ảnh vào `anh/tin-tuc/`.
4. Hỏi Thao 1 tin: địa chỉ đăng nhập, tem ở đâu, máy còn lắp mới không, ảnh máy thật. TỰ TÌM ảnh máy trên mạng trước (firecrawl_search sources images, ưu tiên fpt.vn, wifi.fpt.net), so với tem có ghi đúng mã + V2/V3 rồi mới dùng; tên gần giống có thể là máy khác hẳn (AC1000C ≠ AC1000C V2). Ảnh máy có sẵn: `/Files/224/Modemaccesspoint/modem-fpt-<mã>.webp`.
5. `python3 tools/bai.py xem huong-dan-su-dung-modem-ax3000s` làm khung → `bai.py viet`. Mục: máy là gì + cổng cắm · đăng nhập · đổi WiFi · WiFi 2.4GHz cho camera · PPPoE · nâng cao (DNS, dải IP, mở port) · FAQ · kết luận. Đổi câu chữ, không chép (soat báo giống >60%). Số bước chạy tiếp qua 2 ảnh.
6. Ảnh bìa: `bai.py anh`, prompt ở `anh-cho.json` (lần gần nhất), đổi mã máy + `mau:`.
7. `git push` → tab ManageProduct?type=blog: nạp `tools/up-anh.js`, `await __upAnh('<sha>', ['anh/tin-tuc/…'])` tải 1 lần hết ảnh lên `/Files/224/`.
8. `bai.py chot` → Mac `so` → `chot <mã>` → dán → `bai.py dang` (QUY_TAC.md bước 5–8).

## Lưu ý sự thật
- Trang giả lập đăng nhập admin/admin: KHÔNG ghi vào bài. Máy thật: tài khoản, mật khẩu in trên tem. Không đưa ảnh màn hình đăng nhập giả lập.
- PPPoE: khách gọi 1900 6600 xin tài khoản. Tên, mật khẩu, port trong ảnh là ví dụ → giữ hộp Lưu ý.
- FPT chặn sẵn port 80, 443, 25. "Lease Time 2 minute" chỉ là đề thi, công cụ đã bỏ.
- Khung xanh "trả lời nhanh" (`>>`): không dùng `địa chỉ` kiểu mã, chữ trắng nền trắng.

- Nhiều ảnh trong 1 mục: KHÔNG chèn H3 giữa các ảnh, số bước sẽ đánh lại từ 1.
- Trang nào lưu bằng nút Add (AC1000C mở port) thì ghi đúng Add, `buoc.txt` hay ghi nhầm Apply.

- BE6500C giao diện Actiontec (menu bung khi rê chuột): dùng `python3 tools/chup-be6500c.py`, thêm cảnh ở `main()`.
- BE12000Z (đã đăng 29/12): dùng `python3 tools/chup-be12000.py [cảnh]`; có thêm bật 6GHz, MLO, đủ SSID 2.4/5/6GHz.
- Sự thật máy: tự tra fpt.vn + ảnh tem trước, chỉ hỏi Thao câu nào không tra được (Thao 29/12 không muốn hỏi nhiều).

- Ảnh màn hình có logo hãng khác FPT (Actiontec, ZTE…) → XOÁ logo trước khi đăng (Thao 29/12). Bài BE6500C đã đăng thì giữ nguyên ảnh.

## Hàng đợi (lượt tìm/tháng 12/2026)
| Máy | Lệnh | Lượt tìm | Chụp thử 29/12 |
|---|---|---|---|
| AX3000GZ V2, V3 (gộp 1 bài) | AX3000GZ_V2, AX3000GZV3 | 70 + 170 | đủ; V3 bỏ qua 4 dòng mở mục, không ảnh hưởng |
Không làm: AC1000F (hướng khách đổi modem WiFi 6), BE15000Z (không có hướng dẫn). AX3000S bản AP: chưa so khác biệt với bản ONT.
