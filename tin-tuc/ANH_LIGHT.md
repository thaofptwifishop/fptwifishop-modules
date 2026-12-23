# ẢNH BẰNG LIGHT – cách làm + prompt mẫu (thử 20 ảnh, cùng Thao 23/12/2026)

## Các bước
1. Chọn mẫu gần nhất ở dưới, đổi cảnh theo bài. Không viết câu ngắn chung chung.
2. `python3 tools/bai.py anh <<'E'` + prompt + `E`. Dòng đầu tuỳ chọn: `khung: 16:9` (mặc định 3:2; có 1:1, 2:3, 9:16, 3:1), `mau: /Files/224/...` (ảnh thiết bị thật, nhiều ảnh thì nhiều dòng). Gõ `{KTV}` / `{KD}` / `{KH}` ở chỗ tả kỹ thuật viên / nhân viên kinh doanh / khách.
3. Chạy lệnh in ra ở tab ManageProduct?type=blog → `await __anhCho()` lặp tới `xong:true` (~25 giây). Không cần bài nháp.
4. XEM ảnh, phóng to soát dấu từng chữ. Sai thì sửa prompt đúng chỗ sai rồi vẽ lại.
5. Gắn vào bài: `bai.py sua` → bài chưa có ảnh ở đó: `@n+ ![alt](src WxH)`; thay ảnh cũ: xoá ảnh cũ `@41x` rồi `@40+` ảnh mới (không dùng `@n=` trên khối có ảnh). `__baiDang` báo "web co 1 anh chua co trong repo" và đúng là ảnh vừa bỏ → chạy với `{boAnh:true}`.
6. Ảnh đại diện (Zalo, Facebook, danh sách tin): khung 16:9, nạp `tools/doi-chu.js` ở tab ManageProduct?type=blog → `await __dc.anh('<id>','/Files/224/x.jpg')` → `loi:{}` là xong.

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

## Prompt mẫu đã ra đúng

### Nhân viên kinh doanh tư vấn khách nữ, modem AX3000CV2 thật
Ảnh: /Files/224/nhan-vien-tu-van-goi-mang-modem-fpt.jpg · Hợp với: bài gói cước, đăng ký, trang đích · `mau: /Files/224/Modemaccesspoint/modem-fpt-ax3000cv2.webp`

Ảnh chụp thật, ánh sáng ban ngày tự nhiên, màu trung tính. Phòng khách nhà Việt Nam gọn gàng. Bên trái, một nhân viên kinh doanh nam người Việt khoảng 28 tuổi ngồi trên ghế, tay cầm máy tính bảng nghiêng về phía khách, đang giới thiệu gói mạng. {KD} Bên phải, khách ngồi nghe, nhìn vào máy tính bảng, mỉm cười nhẹ. {KH} Trên bàn gỗ ở giữa, phía trước, đặt đúng 1 chiếc modem lấy theo ảnh đính kèm (ảnh đính kèm chụp 3 góc của cùng một máy, chỉ vẽ 1 chiếc dựng đứng, quay mặt hông hẹp có chữ FPT hơi chéo về phía máy ảnh), giữ nguyên hình dáng và lỗ thoáng khí, không ăng-ten, không dây. Màn hình máy tính bảng không đọc được chữ. Không ai nhìn vào máy ảnh. Không chữ nào khác trong ảnh, không biểu tượng.

### Ảnh đại diện có chữ + khách nữ ký với kỹ thuật viên
Ảnh: /Files/224/khach-hang-ky-may-tinh-bang-2.jpg · Hợp với: ảnh đại diện bài thủ tục · `khung: 16:9`

Ảnh bìa bài viết khung ngang. Bên trái, chiếm một nửa khung, trên nền trắng: dòng tiêu đề chữ xanh đậm, không nghiêng, rất to "Lắp mạng FPT cần gì?", bên dưới dòng nhỏ hơn màu cam "Thủ tục đơn giản tại nhà". Bên phải: ảnh chụp thật trong phòng khách sáng, khách ngồi sofa dùng ngón tay ký lên máy tính bảng, một kỹ thuật viên nam người Việt đứng cạnh cầm giữ máy tính bảng. {KH} {KTV} Màn hình nghiêng, không đọc được chữ. Mọi chữ cách mép ảnh ít nhất 10%. Chỉ có đúng 2 dòng chữ trên, không số điện thoại, không logo.

### Kỹ thuật viên đúng đồng phục, lắp modem
Ảnh: /Files/224/ky-thuat-vien-lap-modem-wifi.jpg · Hợp với: Trang đích, trang tỉnh, bài lắp mạng

Ảnh phóng sự chụp bằng máy ảnh ống kính 35mm, ánh sáng tự nhiên từ cửa sổ, màu trung tính. Phòng khách nhà ống Việt Nam bình thường, nền gạch men, có quạt đứng và tủ gỗ. Một kỹ thuật viên nam người Việt khoảng 30 tuổi ngồi xổm cạnh kệ tivi, quay mặt nghiêng về phía máy ảnh, thấy rõ phần ngực áo, hai tay đang đặt một modem WiFi màu trắng lên kệ. {KTV} Bên cạnh trên sàn có túi đồ nghề màu đen và một cuộn dây mạng màu trắng. Chủ nhà nữ trung niên đứng phía sau bên trái nhìn xuống. Không ai nhìn vào máy ảnh. Không chữ, không biểu tượng sóng WiFi, không hiệu ứng ánh sáng.

### Khách ký trên máy tính bảng
Ảnh: /Files/224/khach-hang-ky-may-tinh-bang.jpg · Hợp với: Bài thủ tục, hợp đồng, bước cuối khi lắp

Ảnh phóng sự chụp thật, ánh sáng ban ngày tự nhiên, màu trung tính. Phòng khách gia đình Việt Nam bình thường. Một kỹ thuật viên nam người Việt khoảng 30 tuổi đứng bên phải, hai tay cầm máy tính bảng đưa về phía khách; một khách hàng nam trung niên mặc áo thun xám ngồi trên ghế bên trái, dùng ngón tay ký lên màn hình máy tính bảng. Màn hình nghiêng, không đọc được chữ. {KTV} Hậu cảnh hơi mờ có tivi và một modem WiFi trắng trên kệ. Không ai nhìn vào máy ảnh. Không chữ trong ảnh.

### 4 bước lắp mạng theo quy trình thật
Ảnh: /Files/224/bon-buoc-lap-mang-fpt.jpg · Hợp với: Bài hướng dẫn đăng ký

Ảnh hướng dẫn dạng 4 thẻ bằng nhau xếp thành một hàng ngang trên nền trắng, giữa các thẻ có mũi tên nhỏ, mỗi thẻ có số thứ tự trong hình tròn cam, một hình minh hoạ đơn giản và một dòng chữ xanh đậm to bên dưới. Tiêu đề phía trên, chữ cam đậm: "4 bước lắp mạng FPT". Thẻ 1: hình điện thoại đang gọi, chữ "Gọi chọn gói cước". Thẻ 2: hình phong bì gửi đi kèm biểu tượng người, ngôi nhà, điện thoại, chữ "Gửi họ tên, địa chỉ, số điện thoại". Thẻ 3: hình kỹ thuật viên đứng cạnh modem trắng, chữ "Lắp tại nhà". Thẻ 4: hình bàn tay ký trên máy tính bảng, chữ "Ký hợp đồng". Kỹ thuật viên ở thẻ 3 mặc: {KTV} Không đội mũ. Chỉ có đúng 5 dòng chữ trên và các số 1 đến 4. Chừa lề trắng quanh ảnh. Không thêm chữ, không số điện thoại.

### Màn hình đúng việc đang hướng dẫn
Ảnh: /Files/224/cai-dat-fpt-play-tren-tivi-2.jpg · Hợp với: Bài hướng dẫn FPT Play, Hi FPT

Ảnh chụp thật, góc nhìn từ sau vai một người ngồi trên sofa, tay phải cầm điều khiển tivi màu đen chĩa về phía tivi. Tivi 55 inch treo tường chiếm hơn nửa khung hình, nhìn chính diện, rõ nét. Màn hình tivi hiện trang chi tiết một ứng dụng trong kho ứng dụng: góc trái là biểu tượng ứng dụng hình vuông bo góc màu cam có hình tam giác phát trắng, bên cạnh ghi tên ứng dụng "FPT Play", bên dưới là nút màu cam ghi "Cài đặt" đang được chọn, có viền sáng; phía dưới cùng là một hàng 4 khung ảnh xem trước chỉ gồm phong cảnh: núi, biển, thành phố ban đêm, sân cỏ trống. Phòng khách buổi tối, đèn vàng nhẹ, hậu cảnh hơi mờ. Trong ảnh chỉ có đúng 2 chỗ có chữ: "FPT Play" và "Cài đặt". Không nhân vật phim, không nhân vật hoạt hình, không tiêu đề, không khung chữ đè lên ảnh.

### Modem thật đặt vào cảnh mới
Ảnh: /Files/224/modem-hai-ang-ten-ke-go.jpg · Hợp với: Bài về modem, trang thiết bị, trang đích · `mau: /Files/224/Modemaccesspoint/modem-fpt-ax3000hv2.webp`

Dùng đúng chiếc modem trong ảnh đính kèm, giữ nguyên hình dáng, tỉ lệ, hai ăng-ten, mặt lưới thoáng khí, vị trí chữ và dãy đèn trên mặt máy, không vẽ thêm hay sửa chi tiết nào của modem. Đặt modem nằm trên kệ gỗ màu nâu sáng trong phòng khách nhà Việt Nam, góc chụp hơi từ trên xuống giống góc của ảnh gốc, modem ở giữa, chiếm khoảng 45% chiều ngang, rõ nét. Hậu cảnh mờ: sofa xám, cửa sổ ánh sáng ban ngày. Có bóng đổ nhẹ tự nhiên dưới modem. Không thêm chữ nào ngoài chữ đã có sẵn trên modem, không biểu tượng sóng WiFi.

### Nền đầu trang, chừa chỗ cho chữ
Ảnh: /Files/224/gia-dinh-viet-nam-sofa-tuong-trong.jpg · Hợp với: Đầu trang đích, trang tỉnh · `khung: 16:9`

Ảnh chụp thật làm nền đầu trang web, khung ngang. Gia đình Việt Nam 4 người (bố, mẹ, một bé gái khoảng 8 tuổi, một bé trai khoảng 5 tuổi) ngồi trên sofa màu be ở 1/3 bên phải khung hình, bố dùng laptop, mẹ cầm điện thoại. 1/2 bên trái khung hình là mảng tường trơn màu kem sáng, để trống hoàn toàn cho phần chữ của trang web, không treo tranh, không đồ vật. Ánh sáng ban ngày dịu. Tuyệt đối không có chữ, không số, không logo, không biểu tượng trong ảnh.

### Ảnh bìa, lần 2
Ảnh: /Files/224/xu-ly-wifi-chap-chon-buoi-toi.jpg · Hợp với: Ảnh đại diện bài viết · `khung: 16:9`

Ảnh bìa bài viết khung ngang. Bên trái, chiếm một nửa khung, trên nền trắng: dòng tiêu đề chữ xanh đậm, không nghiêng, rất to "WiFi chập chờn buổi tối?", bên dưới dòng nhỏ hơn màu cam "5 cách tự xử lý tại nhà". Bên phải: ảnh chụp thật nhìn từ sau vai một người đàn ông Việt Nam ngồi bàn làm việc tại nhà buổi tối; màn hình laptop quay về phía máy ảnh, trên màn hình là trang web trắng có vòng tròn tải ở giữa; một tay chống đầu; đèn bàn sáng vàng. Mọi chữ cách mép ảnh ít nhất 10%. Chỉ có đúng 2 dòng chữ trên, không số điện thoại, không logo.

### So sánh đúng và sai
Ảnh: /Files/224/so-sanh-modem-wifi-vi-tri.jpg · Hợp với: Bài mẹo WiFi

Hình minh hoạ phẳng (flat), nét gọn, nền trắng, chia đúng 2 ô bằng nhau trái và phải, có đường kẻ dọc ở giữa. Ô TRÁI: modem WiFi trắng bị nhét trong tủ gỗ đóng kín ở góc phòng, sóng yếu chỉ 1 vạch màu đỏ, phía trên có dấu X đỏ và dòng chữ "Đặt trong tủ kín". Ô PHẢI: modem WiFi trắng đặt trên kệ cao, thoáng, giữa phòng, sóng mạnh 3 vạch màu xanh lá, phía trên có dấu tích xanh và dòng chữ "Đặt trên kệ cao, thoáng". Hai phòng vẽ cùng kiểu, cùng góc nhìn để dễ so sánh. Chỉ có đúng 2 dòng chữ trên, không thêm chữ nào khác, không logo.

### Sơ đồ nhà 3 tầng có nhãn
Ảnh: /Files/224/nha-ong-ba-tang-modem-mesh.jpg · Hợp với: Bài Mesh, trang thiết bị · `khung: 2:3`

Hình minh hoạ nhà ống Việt Nam 3 tầng cắt dọc nhìn thấy bên trong, nền trắng, nét gọn, màu cam và xanh dương. Tầng 1 (dưới cùng): phòng khách, có đúng 1 modem trắng 4 ăng-ten trên kệ, nhãn "Modem chính". Tầng 2: phòng ngủ, có đúng 1 bộ Mesh trắng hình trụ thấp, nhãn "Mesh 1". Tầng 3: phòng làm việc, có đúng 1 bộ Mesh trắng y hệt, nhãn "Mesh 2". Một đường dây LAN màu xanh dương chạy dọc tường bên trái nối modem lên Mesh 1 rồi lên Mesh 2, nhãn "Dây LAN". Mỗi thiết bị có sóng WiFi nhỏ màu cam. Tổng cộng chỉ 3 thiết bị phát sóng. Chỉ có đúng 4 nhãn chữ trên, không tiêu đề, không logo.

### Bảng 4 hàng, lần 2
Ảnh: /Files/224/bang-huong-dan-xu-ly-wifi-cham.jpg · Hợp với: Ảnh chia sẻ Zalo, Facebook

Bảng thông tin nền trắng, chữ xanh đậm, kẻ ô rõ ràng, 2 cột và đúng 4 hàng nội dung, chữ to dễ đọc trên điện thoại, chừa lề trắng 6% quanh bảng. Tiêu đề trên cùng: "WiFi chậm: nên làm gì?". Đầu cột nền cam chữ trắng: "Dấu hiệu" | "Nên làm". Hàng 1: "Chậm vào buổi tối" | "Chuyển sang sóng 5GHz". Hàng 2: "Đèn LOS nháy đỏ" | "Gọi 1900 6600, bấm phím 2". Hàng 3: "Yếu ở tầng trên" | "Gắn thêm Mesh WiFi". Hàng 4: "Treo sau nhiều ngày" | "Rút nguồn 30 giây rồi cắm lại". Chép đúng từng chữ, đúng dấu tiếng Việt. Không thêm chữ khác, không logo.

### Modem thật + thao tác rút nguồn (dây khuất sau máy)
Ảnh: /Files/224/modem-trang-rut-phich-cam.jpg · Hợp với: bài xử lý lỗi, khởi động lại modem · `mau: /Files/224/Modemaccesspoint/modem-fpt-ax3000gz-v3.webp` · chữ nhỏ cạnh đèn, mã QR có thể sai → không dùng để chỉ tên đèn

Ảnh chụp thật, ánh sáng ban ngày. Dùng đúng chiếc modem trong ảnh đính kèm, giữ nguyên hình dáng, màu trắng, hai ăng-ten xoè hai bên và chữ trên mặt máy, không vẽ thêm hay sửa chi tiết. Modem dựng đứng trên kệ tivi gỗ trong phòng khách nhà Việt Nam, nhìn chính diện mặt trước. Ở bên phải, một bàn tay đang rút phích cắm nguồn màu đen khỏi ổ điện trên tường. Sợi dây nguồn đi khuất ra phía sau lưng modem, không thấy chỗ cắm vào máy, không có dây nào cắm vào cạnh hông hay mặt trước modem. Hậu cảnh gọn, hơi mờ. Không thêm chữ nào ngoài chữ có sẵn trên modem, không biểu tượng.

### Ảnh đại diện: khách nữ đón kỹ thuật viên
Ảnh: /Files/224/dang-ky-lap-mang-fpt-tai-nha.jpg · `khung: 16:9`

Ảnh bìa bài viết khung ngang. Bên trái, chiếm một nửa khung, trên nền trắng: dòng tiêu đề chữ xanh đậm, không nghiêng, rất to, xếp 2 hàng "Đăng ký lắp mạng FPT tại nhà", bên dưới dòng nhỏ hơn màu cam "4 bước, chỉ cần CCCD". Bên phải: ảnh chụp thật trong phòng khách nhà Việt Nam sáng sủa, khách đứng ở cửa phòng khách mỉm cười chào, một kỹ thuật viên nam người Việt khoảng 30 tuổi bước vào, một tay xách túi đồ nghề màu đen, tay kia ôm một cuộn dây mạng màu trắng. {KH} {KTV} Không ai nhìn vào máy ảnh. Mọi chữ cách mép ảnh ít nhất 12%. Chỉ có đúng 2 dòng chữ trên, không số điện thoại, không logo.

### Khách nữ gọi tư vấn, con học laptop
Ảnh: /Files/224/me-goi-tu-van-lap-mang.jpg · `mau: /Files/224/Modemaccesspoint/modem-fpt-ax3000cv2.webp`

Ảnh chụp thật, ánh sáng ban ngày tự nhiên, màu ấm nhẹ. Phòng khách gia đình Việt Nam sáng sủa, gọn gàng. Ở giữa, khách ngồi trên sofa, một tay áp điện thoại lên tai đang gọi điện tư vấn, mỉm cười, mắt nhìn sang con. {KH} Bên cạnh, một bé trai khoảng 8 tuổi mặc áo thun xanh dương đang học trên laptop, laptop quay lưng về phía máy ảnh. Phía trước, trên bàn gỗ bên trái, đặt đúng 1 chiếc modem lấy theo ảnh đính kèm (ảnh đính kèm chụp 3 góc của cùng một máy, chỉ vẽ 1 chiếc dựng đứng, quay mặt hông hẹp có chữ FPT hơi chéo về phía máy ảnh), giữ nguyên hình dáng và lỗ thoáng khí, không ăng-ten, không dây. Hậu cảnh hơi mờ có tivi đang tắt và chậu cây. Không ai nhìn vào máy ảnh. Không chữ nào khác trong ảnh, không số điện thoại, không biểu tượng, không logo trên laptop.

### Gia đình 4 người dùng Internet, modem 2 ăng-ten
Ảnh: /Files/224/gia-dinh-su-dung-mang-wifi.jpg · `mau: /Files/224/Modemaccesspoint/modem-fpt-ax3000gz-v3.webp`

Ảnh chụp thật, ánh sáng ban ngày tự nhiên, màu ấm nhẹ. Phòng khách nhà Việt Nam sáng sủa, gọn gàng, nhìn chính diện. Một gia đình Việt Nam 4 người quây quần trên sofa màu be: người mẹ khoảng 32 tuổi, xinh tươi tự nhiên, tóc đen buộc thấp, áo len mỏng màu xanh nhạt kín đáo, ngồi giữa cầm máy tính bảng; bé gái khoảng 8 tuổi mặc áo vàng nhạt ngồi cạnh mẹ cùng nhìn vào máy tính bảng; bố khoảng 35 tuổi mặc áo sơ mi trắng ngồi bên phải dùng laptop, laptop quay lưng về phía máy ảnh; bé trai khoảng 5 tuổi mặc áo sọc ngồi cạnh bố. Cả nhà cười tự nhiên. Phía trước, trên bàn gỗ thấp bên trái, dựng đứng chiếc modem lấy đúng theo ảnh đính kèm, giữ nguyên hình dáng, màu trắng, hai ăng-ten xoè hai bên và chữ trên mặt máy, không vẽ thêm hay sửa chi tiết, không thấy dây cắm. Hậu cảnh hơi mờ có kệ gỗ và cây xanh. Không ai nhìn vào máy ảnh. Không thêm chữ nào ngoài chữ có sẵn trên modem, không số điện thoại, không biểu tượng, không logo trên laptop.

### Ảnh đại diện: nhân viên áo cam có logo FPT tư vấn tại quầy
Ảnh: /Files/224/diem-giao-dich-fpt-binh-duong-2.jpg · `khung: 16:9` · Hợp với: bài điểm giao dịch, tổng đài, tư vấn · thêm logo vào ảnh đã có: `mau:` ảnh gốc + `mau:` logo, prompt "Dùng ảnh đính kèm thứ nhất làm gốc, giữ nguyên… Chỉ thay đổi một chỗ: thêm logo FPT theo ảnh đính kèm thứ hai lên ngực trái áo cam"

Ảnh bìa bài viết khung ngang. Bên trái, chiếm một nửa khung, trên nền trắng: dòng tiêu đề chữ xanh đậm, không nghiêng, rất to, xếp 2 hàng "Điểm giao dịch FPT Bình Dương", bên dưới dòng nhỏ hơn màu cam "8 địa chỉ và giờ mở cửa". Bên phải: ảnh chụp thật trong một văn phòng giao dịch sáng sủa, khách ngồi trước quầy màu trắng, một nhân viên kinh doanh nam người Việt khoảng 28 tuổi ngồi sau quầy đang tư vấn, mỉm cười nhẹ. {KH} {KD} Tường phía sau màu xám nhạt để trơn, có một chậu cây xanh, không bảng hiệu, không màn hình. Không ai nhìn vào máy ảnh. Mọi chữ cách mép ảnh ít nhất 12%. Chỉ có đúng 2 dòng chữ trên, không số điện thoại, không logo nào khác ngoài logo trên áo.
