# Phiếu hỏi trước khi làm trang tỉnh mới (3 câu)

Thao trả lời ngắn cạnh số câu. Tỉnh nào khác mặc định thì ghi thêm.

1. Vùng mặc định trên ô chọn phường? (tỉnh sáp nhập: chọn 1 tỉnh cũ; mặc định = tỉnh cũ cùng tên tỉnh mới)
2. Lắp: trong ngày / trong ngày hoặc 24h / hẹn lịch (không cam kết)?
3. FAQ riêng: có câu nào khách tỉnh này hay hỏi không? (không có thì Claude tự viết, lồng ghép tên phường/xã của các vùng)

## Mặc định (không hỏi lại, đã chốt)
- Gói chưa có giá ở tỉnh (SpeedX1…): "Gọi báo giá". Gói fpt.vn không bán (giá "-"): ẩn.
- Wi-Fi 7: giữ module, "Gọi báo giá". Sky An Tâm 7: "Gọi báo giá" (Thao chốt lại 10/12 dù /bang-gia-fpt đã có giá theo nhóm → dong-bo-gia báo lệch An Tâm thì bỏ qua, không --ghi).
- Hạ tầng: phường/xã có trong bảng giá FPT = đã có hạ tầng, vẫn liên hệ khảo sát.
- Chung cư: trả trước 6 tháng. CCCD địa chỉ cũ hay mới đều được.
- Phí hoà mạng 300.000đ (Wi-Fi 7: 750.000đ); 0933 000 870 = "Hotline tư vấn"; khuyến mãi trả trước 12T tặng IQ4S hoặc Play 4 + Cloud, trả sau giảm 50K (trừ F1, F2, F3); modem AX3000CV2; chữ theo hướng SEO; schema + FAQ sinh xong dán luôn.
- Metatitle + mô tả: Claude điền vào form Sửa nếu ô đang trống (`metatitle`, `mo_ta` trong data). Thao chỉ up og:image (JPG 1200×630, ô Img).

## Quy trình 1 tỉnh (sau khi có phiếu)
1. Nhân bản trang: Claude tự làm được (thử 05/12, 5 trang Đà Nẵng/Huế/Khánh Hoà/Quảng Ngãi/Quảng Trị từ Vĩnh Long id 94947). Trang quản trị /Light1Category/ManageCategory?type=landing: kiểm `/lap-mang-fpt-<tinh>` đang 404 → JS: `window.confirm=()=>true`, bỏ tick mọi `.ws1CopyLandingCheckInput`, tick ô "Nhân bản" của `tr[data-id="<id trang nguồn>"]`, điền tên vào CẢ `.mn1NameDiv` (innerText) và `#Name`, điền `#Url` = slug, phát input/change → bấm CHUỘT THẬT nút "THÊM MỚI" (`.mn1SubmitCreateBtnText`, JS click không ăn) → chờ ~10s, trang tự tải lại, dòng mới lên đầu bảng. Kiểm: trang mới 200, số `<section` bằng trang nguồn. Tên tạm "Lắp mạng FPT <Tỉnh>" được `__headTinh` thay bằng metatitle. Trang nhân bản hiện nội dung tỉnh nguồn cho tới khi dán module → làm data + dán sớm.
2. Tải /bang-gia-fpt trên Mac (device_bash: `curl -s "https://fptwifishop.vn/bang-gia-fpt?t=$(date +%s)" -o "$HOME/mnt/Google Ads/tam/bgf.html"`) → stage sang cloud.
3. `python3 tools/tao-data.py <tinh> --nguon bgf.html --lap trong_ngay|24h|hen_lich [--mac-dinh "Tỉnh X"]` → data có sẵn nhóm giá, vùng tỉnh cũ, mo_ta, metatitle, tên cũ (`ten-cu.py`) và BẢN NHÁP bài SEO (`tools/seo/nhap-seo.py`, khoá `_nhap`). Huế: mã /bang-gia-fpt `thua-thien-hue`, trang `hue` (bảng BGF_MA).
4. Claude đọc lại bản nháp `seo`: sửa cho tự nhiên, thêm chi tiết thật của tỉnh/FAQ Thao gửi, XOÁ khoá `_nhap` (tinh.py không chạy khi còn `_nhap`). Giá trong chữ luôn viết `{GIA:MÃ}` / `{GIA:MÃ@NHÓM}` / `{CHENH:MÃ@NHÓM}` — không gõ số (seo-tinh.py cảnh báo nếu có).
5. `python3 tools/tinh.py <tinh> --nguon bgf.html` → tên cũ (lọc theo tỉnh cũ), đồng bộ giá, 8 module, bài SEO, head, lint. Commit + push.
6. Dán: trình sửa Light, nạp light-tools theo SHA, `__dang(['m0-hero','m1-bang-gia','m5-wifi7','m2-an-tam','quy-trinh','m3-seo','m4-de-lai-so','vi-sao-chon'], SHA)`. Rồi `__quanTri()` → (trang quản trị, nạp lại light-tools) `__headTinh('<tinh>', SHA)` = mở Sửa + điền metatitle/mô tả (trang mới thì ghi đè tên tạm) + dán head + lưu.
7. Kiểm (Claude tự chạy qua máy Mac): device_bash `cd $HOME && rm -rf kt && git clone -q --depth 1 https://github.com/thaofptwifishop/fptwifishop-modules kt && cd kt && python3 tools/trang-tinh.py <tinh>` — mọi dòng "khop", không còn tên tỉnh khác, schema đủ, og:image (chờ Thao).

## Đồng bộ giá
`dong-bo-gia.py` nay báo thêm 2 CẢNH BÁO: gói có trên /bang-gia-fpt nhưng trang tỉnh không có thẻ, và phường/xã đổi nhóm (--ghi không sửa 2 phần này → hỏi Thao). Lệch An Tâm 7 bỏ qua.

## Ít token (rút kinh nghiệm 09/12, lô 4 trang)
- Hỏi phiếu 3 câu cho cả lô bằng 1 câu hỏi chọn (vùng mặc định / lắp / FAQ), không hỏi từng tỉnh.
- bgf.html: device_bash curl vào `viet bai tin tuc/tam/` → stage → cp. Cần gắn thư mục "viet bai tin tuc" từ đầu.
- Đọc bản nháp seo: chỉ in các ô tom_tat, mo_dau, phuong, faq, ket (không in cả file data). Sửa bằng python replace/insert, không viết lại cả ô.
- `tinh.py`: chạy cả lô 1 lệnh, chỉ `tail` mỗi tỉnh; warning lint của trang khác (ho-chi-minh, modem) là cũ, bỏ qua.
- Nhân bản: nguồn Vĩnh Long 94947; mỗi trang 3 bước (hàm __prep JS → find "Thêm mới" lấy ref → click ref thật → chờ 12s). Hàm __prep mất sau mỗi lần trang tải lại → gộp định nghĩa + gọi trong 1 lệnh. Kiểm cả lô 1 lệnh: status + số `<section` = 21.
- `__dang` quá 45s → luôn chạy nền: `setTimeout(async()=>{window.__r=await __dang([...],SHA)},4000)`, chờ ~75s, đọc `JSON.stringify(__r).slice(-120)` (chỉ cần allLive). Module nào live:false → dán lại riêng `[['m1-bang-gia','copNNN']]`.
- `__headTinh`: mở thẳng `ManageCategory?type=landing&name=<Lắp mạng FPT Tỉnh>` (lọc còn 1 dòng), chạy nền như trên, chờ 30s. Lỗi og:image + "img no alt w68-menu" là bình thường (chờ Thao).
- `__headTinh`: lọc theo tên có thể ra 2 dòng (Phú Thọ → thêm Cần Thơ) → xoá dòng thừa khỏi DOM (`tr[data-id]`) rồi mới chạy.
- Kiểm cuối: `trang-tinh.py <tinh> | grep -iv "khop\|chung, khong"` cho cả lô trong 1 lệnh device_bash.
