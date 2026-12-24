# ẢNH BẰNG LIGHT – cách làm (thử 20 ảnh, cùng Thao 23/12/2026). Mẫu ở ANH_MAU.md, KHÔNG đọc cả file đó

## Các bước
1. `python3 tools/bai.py anh-mau` (17 mẫu) → `anh-mau <số>` in mẫu gần nhất, đổi cảnh theo bài. Ảnh bìa: mẫu 2, 9, 14, 17. Không viết câu ngắn chung chung.
2. `python3 tools/bai.py anh <<'E'` + prompt + `E`. Dòng đầu tuỳ chọn: `khung: 16:9` (mặc định 3:2; có 1:1, 2:3, 9:16, 3:1), `mau: /Files/224/...` (ảnh thiết bị thật, nhiều ảnh thì nhiều dòng). Vẽ nhiều ảnh 1 lần (tối đa 6): ngăn các prompt bằng dòng `===`, mỗi ảnh có `khung:`/`mau:` riêng. Gõ `{KTV}` / `{KD}` / `{KH}` ở chỗ tả kỹ thuật viên / nhân viên kinh doanh / khách.
3. Chạy lệnh in ra ở tab ManageProduct?type=blog → `await __anhCho()` lặp tới `het:true` (~25 giây/ảnh, vẽ lần lượt, KHÔNG tải lại trang). Ảnh `so:` nào có `err` thì vẽ lại riêng ảnh đó, ảnh khác vẫn dùng được. Không cần bài nháp.
4. XEM ảnh, phóng to soát dấu từng chữ. Sai thì sửa prompt đúng chỗ sai rồi vẽ lại.
5. Gắn vào bài: `bai.py sua` → bài chưa có ảnh ở đó: `@n+ ![alt](src WxH)`; thay ảnh cũ: xoá ảnh cũ `@41x` rồi `@40+` ảnh mới (không dùng `@n=` trên khối có ảnh). `__baiDang` báo "web co 1 anh chua co trong repo" và đúng là ảnh vừa bỏ → chạy với `{boAnh:true}`.
6. Ảnh đại diện (Zalo, Facebook, danh sách tin): khung 16:9 → bài sắp dán thì `bai.py sua <slug>` với dòng `img: /Files/224/x.jpg`, `__baiDang` tự gắn cùng lúc dán. Chỉ đổi ảnh đại diện, không dán bài: nạp `tools/doi-chu.js` ở tab ManageProduct?type=blog → `await __dc.anh('<id>','/Files/224/x.jpg')` → `loi:{}` là xong.

**Thao 23/12: bài đang viết hoặc đang sửa thì LÀM LUÔN ảnh, gồm ảnh đại diện, ảnh cũ sai số điện thoại / sai đồng phục / khuyến mãi cũ; không hỏi trước, làm xong báo.** Chưa rõ sự thật (giá, chính sách, thủ tục) thì vẫn hỏi. Không làm hàng loạt bài khác.

## Quy tắc
- Mỗi bài: 1 ảnh đại diện có chữ + 1–2 ảnh trong bài (Thao chốt 23/12). Ảnh trong bài mặc định sạch, không chữ; tuỳ trường hợp được có chữ, như ảnh hướng dẫn, các bước, so sánh.
- Khách hàng trong ảnh: ưu tiên khách NỮ, dùng `{KH}` (Thao 23/12).
- Nhân viên kinh doanh, tư vấn mặc áo cam: dùng `{KD}`, áo có logo FPT ở ngực trái (Thao 23/12) → luôn đính `mau: /Files/224/Album/01/logo-fpt2023mau.png`, vẽ xong phóng to soát logo. Cuối prompt ghi "không logo nào khác ngoài logo trên áo". Không lẫn với áo kỹ thuật viên.
- Kỹ thuật viên phải đúng đồng phục: luôn dùng `{KTV}`. Kỹ thuật viên không mặc áo cam, không mũ, không tự thêm logo.
- Thiết bị FPT: đính ảnh thật bằng `mau:` (ảnh ở /modem-access-point-fpt: `/Files/224/Modemaccesspoint/modem-fpt-<mã>.webp`), dặn "giữ nguyên, không vẽ thêm hay sửa chi tiết".
- Modem mẫu chung (Thao 23/12): `modem-fpt-ax3000cv2.webp` (đứng, không ăng-ten; ảnh gốc chụp 3 góc → dặn "chỉ 1 chiếc, góc mặt trước") hoặc `modem-fpt-ax3000gz-v3.webp` (2 ăng-ten).
- App FPT Play: đính biểu tượng thật bằng `mau:` (App Store id 646297996, artworkUrl512: vuông bo góc cam, tam giác trắng). Ảnh dùng lại được: `/Files/224/cai-dat-fpt-play-dien-thoai.jpg`, `/Files/224/cai-dat-fpt-play-tren-tivi-2.jpg` (23/12).
- KHÔNG để Light vẽ cổng cắm, nút reset, dây vào máy: hay sai. Cần chỉ cổng thì dùng ảnh chụp thật; dây thì dặn đi khuất ra sau máy.
- Chữ trên ảnh: để trong ngoặc kép, ghi "Chỉ có đúng N dòng chữ". Từ 11 dòng ngắn trở xuống đúng, 15 dòng sai 1 dấu ("Nghẽn" → "Nghển").
- Tả rõ màn hình, khung phim hiện gì. Bỏ trống thì Light tự bịa (đã từng ra nhân vật hoạt hình có bản quyền).
- Có màn hình laptop/điện thoại: nói rõ màn hình quay về đâu, chụp từ sau vai (nếu không hình bị vẽ lên mặt lưng máy).
- Không giá, khuyến mãi, người nổi tiếng, cầu thủ, logo giải đấu/hãng khác. Người trong ảnh là A.I vẽ: không ghi là nhân viên hay khách thật.
- Bảng nhiều dòng trong bài: dùng bảng HTML, không dùng ảnh.
- Lệnh đã tự TẮT: vẽ theo nội dung bài (gây lẫn chữ), tìm thông tin trên mạng (tốn 19.371 thay vì 13.361 điểm), kỹ năng "Chuẩn bài fptwifishop". 3:2 ~13.400 điểm, 16:9 ~10.900, có ảnh mẫu ~14.200.

## Quy trình lắp mạng thật (Thao 23/12)
Gọi chọn gói cước → gửi họ tên, địa chỉ, số điện thoại → lắp tại nhà → ký hợp đồng.

## Khung prompt
[Loại ảnh: ảnh chụp thật / hình minh hoạ phẳng]. [Góc nhìn: từ sau vai, chính diện, cận cảnh]. [Ai, ở đâu, đang làm gì]. [Vật chính nằm chỗ nào, chiếm bao nhiêu khung hình]. [Trên màn hình hiện đúng những gì]. [Ánh sáng, hậu cảnh]. Trong ảnh chỉ có đúng [số] dòng chữ: "[dòng 1]", "[dòng 2]". Không thêm chữ nào khác, không logo, không nhân vật hoạt hình, không người nổi tiếng, không giá.

## {KTV} – đồng phục kỹ thuật viên FPT
Đồng phục kỹ thuật viên: áo sơ mi bảo hộ dài tay cài nút, thân áo và hai tay áo màu xanh tím than đậm, phần vai và ngực trên màu xám nhạt, một sọc ngang màu cam rộng khoảng 2 cm chạy ngang ngực đúng chỗ giáp giữa phần xám và phần xanh, cổ áo màu xanh tím than, hai túi ngực có nắp nằm ngay dưới sọc cam; quần dài cùng màu xanh tím than. Áo trơn, không chữ, không logo.

## {KD} – nhân viên kinh doanh FPT
Trang phục nhân viên: áo thun có cổ ngắn tay màu cam trơn, quần tây đen, không mũ. Ngực trái áo có đúng 1 logo FPT nhỏ, chép y nguyên hình dáng, màu sắc và chữ của logo trong ảnh đính kèm (3 khối nghiêng xanh dương, cam, xanh lá, chữ F, P, T màu trắng), có viền trắng mảnh ôm sát quanh cả 3 khối để nổi trên nền áo cam, bỏ ký hiệu chữ R tròn. Ngoài logo đó áo không có chữ nào khác.

## {KH} – khách hàng
Khách hàng là một phụ nữ Việt Nam khoảng 30 tuổi, gương mặt xinh tươi tự nhiên, tóc đen dài ngang vai, áo sơ mi màu kem kín đáo.
