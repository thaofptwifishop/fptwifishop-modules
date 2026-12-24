# CÔNG CỤ CỦA LIGHT – đọc file này, KHÔNG dò lại bảng công cụ (15/12/2026)

Trạng thái: ✅ đã thử · 👁 mới đọc giao diện, chưa chạy · ❌ không cần cho trang mình.

## Trình sửa: EditViewLight?url=<slug>
- Trang nằm trong iframe `.ws1LightMainFrame`. Bảng sửa module `#ws1editeditor`, bảng sửa chữ `#lightsupport` (đổi qua lại Alt+A).
- Chọn module bằng `__sel('copN')` (tools/light-tools.js), không bấm chuột.
- Thử nút mà không ghi: chặn fetch + XHR khác GET ở CẢ 2 cửa sổ (trang ngoài + iframe), xong phải tải lại trang, không thì anh Thảo bấm LƯU ở tab đó sẽ không ăn.

| Nút | Dùng để | Lưu |
|---|---|---|
| ✅ Cho module này cùng xuất hiện nơi khác (Alt+R) | Module dùng chung | Có nút LƯU riêng |
| ✅ Ẩn Module theo màn hình | Ẩn trên điện thoại / máy tính; phải chọn màn hình trước, "từ màn nhỏ hơn" không nhận mức 445 | **GHI NGAY** |
| ✅ Ghim Module | Dính khi cuộn | **GHI NGAY** |
| ✅ Xóa Module này | Không hoàn tác → sao lưu vào `backup/` trước | **GHI NGAY** |
| ✅ Chèn code vào module | `__ghPut` / `__dang` đã dùng nút này | theo light-tools |
| ✅ Lề trong, căn chữ, độ rộng, ẩn phần | CSS riêng theo từng màn hình, nằm ở `#styleModule`, tách khỏi code module | Chờ LƯU |
| ✅ Hiệu ứng | Chạy được; KHÔNG dùng loại lặp liên tục (từng treo điện thoại) | Chờ LƯU |
| 👁 Xóa kiểu dáng (CSS) | Gỡ phần chỉnh tay | chưa rõ |
| 👁 Lấy / Dán (Tên, ảnh, mô tả), Lấy dữ liệu từ kho, Biến thành Popup, Thêm trường / cụm | Chưa thấy cần: module tự code đã có popup + form | chưa rõ |
| ❌ Nén ảnh ≤250kb | Ảnh nặng nhất trang Cà Mau 85KB | |
| ❌ Kiểm tra 15–20 quy tắc SEO | Chỉ chấm đoạn đang chọn, không chấm cả trang | |

## Module dùng chung
- Trang gán: `/Light1Ads/AddShareModule?adsID=<data-id module>&categoryID=<id trang>` → "Không gán" → "Có gán" → LƯU. KHÔNG bấm các nút đỏ "Chia sẻ nhanh / Hủy chia sẻ toàn bộ".
- Ghi: POST `/Light1Ads/UpdateModuleShared` {adsID, moduleSharedID: ",landing-<id>,landing-<id>,"} – là cả danh sách, phải đọc danh sách cũ rồi nối thêm, đừng ghi đè.
- Thứ tự làm: sao lưu bản cũ → gán → kiểm trang thật → xoá bản cũ (chỉ cho lệnh xoá đi qua khi đúng data-id) → kiểm lại.
- Vị trí (`data-position`) đi theo module, giống nhau ở mọi trang. Nhân bản trang KHÔNG mang theo module chung.
- Đang dùng chung: bảng giá cop59 (1091341, gốc ở internet-wifi-ca-nhan) 3 trang, xem KE_HOACH_TRANG_GIA_CU.md bước 3; menu cop1155 (1203138, gốc ở trang chủ, xem templates/menu/TOM_TAT.md); footer cop290 (1192274, gốc ở trang chủ) 439 mục; banner cop566 (1194369, gốc ở Cà Mau) → An Giang. ĐỪNG xoá bản gốc.
- Gom được tiếp (giống hệt, cùng vị trí ở 34 tỉnh): popup IP FPT, Zalo chào, GA4 cuộn nhanh, Thiết bị & camera, Bé AI, popup Zalo, popup Gọi, nút nổi, thanh mobile.
- Trang đang hiện module mà KHÔNG có trong `.mn1StringProductID` = trang GỐC → không "bỏ gán" được, xoá là mất ở mọi trang. Trước khi xoá module: danh sách này phải rỗng. Muốn bỏ ở riêng trang gốc: ẩn bằng CSS `section[data-id="…"][data-id]{display:none}` trong Mã Code Riêng.
- 16/12: /lap-mang-fpt ẩn 2 module chung 380196 ("Lý do vì sao Đăng Ký Internet FPT") + 380216 ("ĐĂNG KÝ WIFI FPT") bằng CSS nằm TRONG cop1098 (`tools/build-lmf-geo.py`), trang khác vẫn hiện. Hiện lại: bỏ dòng `section[data-id="380196"]…` → sinh lại → dán cop1098.
- 16/12: /lap-mang-fpt ẩn bong bóng chữ của Bé AI (cop219 `.bai__hello`) trên mobile ≤767px, cũng bằng CSS trong cop1098; robot và desktop giữ nguyên.
- 16/12: /lap-mang-fpt nút nhanh tới gói (cop222, `modules/lap-mang-fpt/nut-nhanh_copN.html`): mobile 2 cột x 3 hàng, hết kéo ngang. Bản cũ: `backup/lap-mang-fpt-cop222-nut-nhanh-truoc-16-12.html`.
- Muốn bỏ module cũ mà chưa xoá: dán khung rỗng (input ẩn + 1 div) vào module đó, còn khôi phục được.
- Sửa nhiều module 1 lượt bằng `__patch`: chờ ~1,2s giữa các module + kiểm trang thật (15/12: 1 module không ăn).
- Dán nhiều trang chạy nền (✅ 15/12, 34 trang ~10 phút): tab mẹ PHẢI mở `EditViewLight?url=thu-repo`, mỗi trang 1 iframe EditViewLight + `contentWindow.eval(light-tools)` → `__dang`. Tab mẹ là trang thường thì JS module tưởng đang ở trang khách → lưu cứng giá khuyến mãi vào HTML (kiểm: HTML trang thật không được có `fkm-add`).
- 23/12: dán 3 khối × 34 tỉnh (~25 phút): thỉnh thoảng 1 khối không ăn (khối đó giữ bản cũ) → chỉ dán lại khối có `live:false`, lần 2 là được. Trước khi dán so bản live với SHA cũ để không ghi đè chỗ sửa tay.
- Nút "Xóa Module này" gửi POST `/Home/SetDeleteModule` {ID, type:"undefined"} (✅ 15/12).
- 👁 Ô "Tự động chia sẻ Module này khi thêm trang mới": có thể gắn vào MỌI loại trang mới → thử trước khi bật.

## Trang quản trị
| Trang | Ghi chú |
|---|---|
| ✅ `/Light1ScanSEO/ManageScanSEO` | Quét lỗi SEO cả website. Chi tiết: `DetailScanSEO?type=` notFound, redirect, allLinkEx, missH1, multiH1, missH2, missH3, shortTitle, specialCharacter, missMetaDes, sizeImg, errorImg, specialCharachterImg, altImg, exImg, notInSiteMap, noIndex, noSchema. Bộ quét hiểu nhầm link bắt đầu bằng `//` thành link nội bộ → báo 404 giả. Thao bấm quét lại 21/12 (lần trước 14/10) |
| ✅ `/Light1Domain/ManageClientCode` | Mã nhúng toàn trang: textarea HeadCode, BodyCode, FooterCode, MetaTag. Nút `.mn1SubmitClientCode` hỏi `confirm("Bạn chắc chắn không?")`, trình duyệt app tự đóng hộp → phải gán `window.confirm` trả true cho đúng câu đó rồi mới bấm. 21/12: bỏ khối `<noscript>` ảnh Histats (`//sstatic1…0.gif`, 375 lỗi 404 giả); JS Histats vẫn chạy. Bản cũ: localStorage `__headcode_bak_21_12` trên trình duyệt trong app |
| ✅ `/Light1Sitemap/CreateSiteMap` | 2 sitemap: sitemap.xml (id 811), sitemap-thang-12.xml (id 863). Cách làm: mục "Sitemap + noindex" bên dưới |
| ✅ `/Light1Redirect/ManageRedirect` | Điền `.mn1OriginSource` (slug cũ, không có /) + `.mn1OriginTo` → `.mn1RedirectBtn`; trang tự tải lại sau khi thêm. Chuyển hướng được cả khi trang cũ còn tồn tại |
| 👁 `/Light1PostToOther/HubPostOther` | Tự đăng bài lên Facebook, cần đăng nhập Facebook + Light duyệt lần đầu |
| ❌ `/Light1SchemaMarkup/ViewSchemaMarkup` | Mình đã có schema riêng ở head |
| ❌ `/Light1SetUp/GeneralSetUp` | Affiliate, email form, tin đăng – không liên quan làm trang |

## Sitemap + noindex (✅ 15/12)
- **✅ 23/12: Search Console chỉ có `sitemap.xml` (811); `sitemap-thang-12.xml` (863) chưa từng được gửi.** Đã gộp 108 trang chỉ có ở 863 vào 811 → 811 đủ 408 trang, có cả /bao-gia-internet-fpt (trước bị sót ở cả hai). Từ nay trang/bài MỚI luôn thêm vào **811**; gỡ trang thì gỡ ở cả hai. Bản cũ: localStorage `__smBak_811_23_12_gop`, `__smBak_863_23_12_baogia`. `lastmod` Light tự ghi khi lưu bài, không cần sửa tay. robots.txt chưa có dòng `Sitemap:` (chưa thấy chỗ sửa trong Light).
- Thêm/gỡ trang: `/Light1Sitemap/AddPageToSitemap?sitemapID=<811|863>&categoryID=0` hiện đủ trang đang có → bấm `.mn1AddPageToSitemapBtn` ở dòng của trang → kiểm `.mn1StringPageID` (danh sách "landing-<id>,productlist-<id>") mất/thêm đúng trang → LƯU (`.mn1SaveAddPageToSitemap`). Nút LƯU hiện `confirm` "Bạn có muốn lưu toàn bộ thay đổi?" mà trình duyệt app tự đóng → không ghi gì; gán `window.confirm` trả true đúng cho câu này trước khi bấm, rồi tải lại trang đếm lại (23/12). Trang chủ có nút riêng `.mn1AddHomePageToSitemap` (ghi ngay).
- Đợt 3 (17/12): gỡ 5 trang nhóm phí lắp đặt đã 301 (811: 5 trang, 863: 3 trang).
- Noindex: `/Light1Category/ManageCategory?type=landing&name=<tên>` (danh mục sản phẩm: type=productlist) → Sửa → `#Robots` = noindex,follow → Cập nhật. Đổi xong so lại title: tên có `<br>` cuối thì Light chèn chữ "<br>" vào title (gặp ở backup-2, đã sửa).
- Đã gỡ 14 trang: backup, backup-2, 05-5-25-trang-chu, coppy-bang-gia-binh-duong, demo-module, test, wifi, thank-you (8 trang này đổi noindex); thu-repo, thu-nghiem-dang-ky-form-moi, hi-phone-demo, bang-gia-fpt, mo-hinh-nha (vốn noindex); camera-fpt (đã chuyển hướng). Thêm trang chủ vào sitemap-thang-12.
- Đợt 2 (15/12): gỡ thêm 10 trang khỏi cả 2 sitemap. Noindex: vong-xoay, vong-xoay-moi (Thao dùng nội bộ), internet-gia-dinh, internet-gia-dinh-tang-mesh, lap-wifi-binh-duong, dang-ky-wifi-fpt. Chuyển hướng: ca-nhan → internet-wifi-ca-nhan, internet-cho-game-thu → internet-wifi-cho-game-thu, internet-truyen-hinh → lap-dat-fpt-play, gia-dinh → lap-mang-fpt. Còn 341 + 235 trang.
- Bài tin tức (blog) noindex: `/Light1Product/ManageProduct?type=blog&categoryID=0&take=100&name=<tên>` → `.mn1UpdateProductBtn` → `select[name=Robots]` → `.mn1SubmitCreateBtn`. Bài có code: kiểm ô `Sub` gửi đi giống hệt bản cũ.
- Chờ Thao quyết: mo-hinh-nha có cho lên Google không. Xem số liệu Google trước: 5 trang dang-ky-lap-mang-fpt-<kien-giang|dong-thap|soc-trang|tien-giang|can-tho>.

## Form gửi mail (✅ 15/12)
- Form CTV: `modules/cong-tac-vien/form_copN.html`, trang /cong-tac-vien cop10. Mail có dòng goicuoc = "ĐĂNG KÝ CỘNG TÁC VIÊN | Nghề nghiệp: … | Địa chỉ: …". Thao gửi thử bằng điện thoại 15:34: lưu đủ, mail về.
- "Không thấy mail" → xem trước `/Light1FormData/Index?loc=all&q=<slug>`: có dòng = lỗi phía mail; không có = Light không lưu.
- Sang được /thank-you KHÔNG có nghĩa là đã lưu: 15:18 gửi thử trên máy tính sang /thank-you mà không lưu, 15:34 gửi bằng điện thoại cùng mạng thì lưu. Nghi bộ lọc bot của Light (mỗi lượt kèm mã người thật lấy từ chuột/phím/chạm), chưa chứng minh. Thử form: dùng điện thoại, gõ tay.

## Trang /cong-tac-vien (22/12)
- Mức hoa hồng, điều kiện: đối chiếu fpt.vn/doi-tac (Internet 300k, Combo 400k, FPT Play 100k; tối thiểu chi trả 200k; duyệt tối đa 48 giờ làm việc). Camera lẻ KHÔNG ghi số: fpt.vn tự ghi lệch (170k và 10% giá trị đơn).
- ✅ 22/12: cop13 thêm dòng FPT Play, cop12 thêm 1 câu hỏi + mức tối thiểu, cop9 bước 2; footer chung cop290 gán `landing-84200`; schema `head/cong-tac-vien.html` (sinh bằng `python3 tools/build-ctv-head.py`).
- ✅ 22/12 (Thao duyệt) bài /tuyen-cong-tac-vien-kinh-doanh-fpt-toan-quoc: "3–15 triệu/tháng" → hoa hồng 300.000đ/400.000đ mỗi đơn (cả schema), bỏ 5 sao "200+ đánh giá", nút → /cong-tac-vien. Bài -hcm, -dong-nai, -binh-duong 301 về bài này + gỡ 2 sitemap (`__smBak_<id>_22_12_ctv`, HTML cũ `__gopBak_<slug>`, bài gốc `__ctvBaiGoc_247582_22_12`). JobPosting trong bài đã gia hạn đến 30/06/2027 (Thao duyệt 22/12), gần hạn thì hỏi Thao gia hạn tiếp.
- Footer cũ cop14 (1076997) GỐC ở trang này và dùng chung 7 trang landing khác → chỉ ẩn bằng CSS trong Mã Code Riêng, ĐỪNG xoá.
- Bản cũ: localStorage `__ctvBak_22_12`, `__share1192274_22_12_ctv` trên trình duyệt trong app.
- `__edit` nhiều module liền 1 lượt bị lẫn code (cop13 sang cop12) → mỗi module 1 lần tải trình sửa rồi `__save`.

## Trang cảm ơn (16/12)
- /thank-you: cop1162, sinh bằng `python3 tools/build-cam-on.py`. 7h–23h (giờ VN) hiện "gọi lại trong vòng 5 phút", ngoài giờ hiện "liên hệ lại vào lúc 7h sáng"; đổi giờ ở OPEN/CLOSE trong file đó. Banner X3 (379588) + chữ cũ (379567) ẩn bằng CSS trong module, chưa xoá.
- /cam-on-ctv: trang 95902, cop1163, noindex; form /cong-tac-vien (cop10) chuyển về đây. Slug trang cảm ơn khác KHÔNG được chứa "thank-you": GTM bắn chuyển đổi Form cho mọi URL có chữ đó. KHÔNG đổi slug /thank-you.
- Tạo trang trống (✅): ManageCategory?type=landing → điền `#Url`, `__meta({ten})`, `#Robots` → `.mn1SubmitCreateBtnText` (trang tự tải lại) → `__add` + `__dang` → gán menu cop1155.

## Trang /lien-he (16/12)
- cop1164, sinh bằng `python3 tools/build-lien-he.py` (kèm `head/lien-he.html`). 3 ô: lắp mới 0933 000 870 · đang dùng FPT 1900 6600 + /hi-fpt · CTV. Không có form. Footer chung cop290.
- 16/12: đã xoá 5 module cũ 380585, 380591, 380906, 380887, 380896 (Thao duyệt); bản sao `backup/lien-he-5-module-cu-16-12.html`.
- og:image (✅ 16/12): ảnh JPG 1200×630 → repo `anh/og/` → /Light1File/Home ô `.mn1UploadImgBtn` qua DataTransfer → form Sửa ô `#Img` = `Files/224/<tên>.jpg` (KHÔNG có / đầu) → `__head(nội dung cũ)` để lưu. /lien-he: lien-he-fpt-telecom.jpg (ChatGPT vẽ).
- og:image chung (✅ 16/12): `anh/og/lap-mang-fpt-telecom.jpg` (= Files/224/lap-mang-fpt-telecom.jpg) cho /lap-mang-fpt + 30 trang tỉnh. Ảnh riêng: Hà Nội (Thao đặt, giữ), TP.HCM `anh/og/lap-mang-fpt-ho-chi-minh.jpg` (ChatGPT vẽ nền, Claude ghép logo + số), Đồng Nai `anh/og/lap-mang-fpt-dong-nai.jpg` (ChatGPT làm trọn từ ảnh thật + file logo + file bản đồ ranh giới), Cần Thơ `anh/og/lap-mang-fpt-can-tho.jpg` (cách như Đồng Nai).
- Ảnh riêng từng tỉnh: Thao đưa ChatGPT ảnh thật khu dân cư + logo-fpt.png + bản đồ (`tools/ban-do.py`) → lưu Mac `anh-chatgpt/` → Claude soát số/logo/dấu, nén 1200×630, gắn.
- LÔ 30 TỈNH (chờ Thao làm ảnh, 16/12): bản đồ + prompt ở Mac `viet bai tin tuc/lam-anh-34-tinh/` (prompt-cac-tinh.html, sinh bằng `tools/prompt-anh-tinh.py`). Thao lưu ảnh `anh-chatgpt/<tinh>.png` → Claude xem từng ảnh (số, logo, dấu, đúng tỉnh) → nén `convert -resize 1200x630^ -gravity center -extent 1200x630 -quality 82 -strip` thành `anh/og/lap-mang-fpt-<tinh>.jpg` → push → up kho Light 1 lần nhiều file → `tools/og-lo.js` (`__ogLo`; bản gộp CHƯA chạy thật, thử 1 tỉnh trước). Đà Nẵng, Khánh Hòa: KHÔNG dùng bản đồ (dữ liệu thiếu Hoàng Sa, Trường Sa).
- ⚠️ Form Sửa (ManageCategory): sau khi đã ghi vào ô Mã Code Riêng (`__head`), bấm Sửa trang khác mà KHÔNG tải lại → ô này giữ nguyên code trang trước, lưu là dán nhầm schema (16/12 Điện Biên dính An Giang, đã khôi phục). Mỗi trang = 1 lần tải mới (hoặc 1 iframe mới), và so code trong form với HTML trang thật trước khi lưu. Lọc `name=lap-mang-fpt` hiện đủ các trang trong 1 danh sách.
- Giờ hỗ trợ thống nhất 7h – 23h, ngoài giờ nhắn Zalo (Thao chốt 16/12): footer chung cop290 + 9 footer riêng (lap-mang-fpt cop107, fpt-camera cop245, camera-fpt-iq4s cop276, camera-fpt-play-4 cop261, fpt-doanh-nghiep cop229, lap-dat-fpt-play cop214, modem-access-point-fpt cop394, modem-fpt-ax3000cv2 cop405, modem-fpt-ax3000hv2 cop417).

- Kho ảnh Light tự đổi tên khi tải lên: dấu cách → `-` (`HI FPT.jpg` → `hi-fpt.jpg`, `thiet ke mang .jpg` → `thiet-ke-mang-.jpg`), chữ có dấu lưu dạng tách dấu (NFD) → link phải ghi `Go%CC%81i`. Ảnh 404 trong bài: thử tên đã đổi trước khi kết luận mất ảnh (21/12 sửa 3 bài như vậy).
- Ảnh đại diện người đánh giá ở mẫu blog (`w47-blogdetail__first__review`) mặc định `/Uploads/noimage1.jpg` = file Light không có (404) → lỗi phía Light, không sửa được ở mình.

- Sitemap ghi thẳng (✅ 21/12): POST `/Light1Sitemap/SavePageToSiteMapJS` {ID: 811|863, stringPageID: cả danh sách ",loai-id,…,"} – đọc `.mn1StringPageID` ở AddPageToSitemap trước rồi nối/bớt, ĐỪNG ghi đè. Bài viết = `blog-<id>`; mã từng dòng ở `tr[data-id][data-type]`.

## Sửa lỗi SEO toàn site (21/12) – `tools/seo/`
- **LÀM NHANH (22/12): dùng `tools/seo/tat-ca.js`, không soi từng mục nữa.** Mở tab ManageProduct?type=blog → nạp (dòng mẫu ở đầu file) → `__seo.kham()` → chờ ~2 phút → `JSON.stringify(__seo.tom())`. Có lỗi thì `__seo.sua()` (đọc `__sua.xem('mota')` trước), `__seo.nenAnh()`. Trang (landing, danh mục): `__trang.sua([{slug,title,des,robots,ten,anh}])`.
- KHÔNG tin số của bảng quét Light: 22/12 nó báo 108 trang thiếu H1, 132 ngoài sitemap, 111 thiếu schema; đọc trang thật thì gần như đủ hết (chỉ sai ở trang cũ/trang thử). `quet.js` đọc trang thật, đã lọc lỗi giả.
- ✅ 22/12: link 301 trong bài (27) + bài liên quan 301 (51 bài) → trang đích; mô tả dài/dính HTML (54 bài); og:image hỏng (`https://fptwifishop.vn/`, `#`) ở ~150 bài + 14 trang → ảnh thật (ô Img KHÔNG có / đầu); nén 140 ảnh 109 MB → 18 MB (`Files/224/<tên>-nen.jpg`, ảnh gốc còn trong kho, ảnh danh sách kênh giữ nguyên); H1 /cong-tac-vien, /ngoai-hang-anh; noindex home-1, home-2, demo-tinh-nang; 3 link tải app hỏng.
- Để nguyên: /tin-tuc 2 H1 (1 cái thuộc mẫu Light đang ẩn); ALT ở module mẫu Light của trang (Light chưa cho chèn).
- ✅ 22/12 (Thao duyệt, giá cũ sai) 301 + gỡ 2 sitemap: /lap-dat-internet-fpt → /lap-mang-fpt, /lap-dat-camera-fpt + /danh-muc-san-pham → /fpt-camera, /fpt-dong-nai → /lap-mang-fpt-dong-nai, /khuyen-mai-wifi → /khuyen-mai-lap-mang-fpt. Danh mục cũ CHƯA xoá trong Light. Sitemap cũ: localStorage `__smBak_<id>_22_12_trangcu`.
- `quet.js`: `__quet.chay()` quét trực tiếp 433 trang trong sitemap (≈3 phút, chạy nền, đọc `window.__qk`): H1≠1, ảnh 404, thiếu ALT, mô tả <70/>170, title <20. Dùng thay kết quả quét của Light.
- `h1.js` (nạp doi-chu.js trước): H1 trong thân bài → bỏ nếu trùng tiêu đề và đứng đầu bài (cop1168 vốn đã ẩn), rỗng → bỏ, còn lại → H2. ✅ 21/12: 194 bài; + 20 bài có thẻ HTML trong ô Tên/Title (sinh H1 rỗng) đã đổi thành chữ thuần. 368/368 bài còn đúng 1 H1. Bản cũ: localStorage `__soBak_<id>`, `__tenGoc_<id>_21_12`.
- `alt.js`: ALT = tiêu đề mục gần nhất phía trên ảnh. ✅ 21/12: 44 ảnh / 26 bài.
- ✅ 21/12 sitemap-thang-12: thêm 51 bài mới (11–12/2026); gỡ 2 trang đã 301 (hotline-fpt-internet, tong-dai-fpt-mien-phi-…) khỏi cả 2 sitemap. ✅ 21/12 thue-phong-tro-binh-duong, sua-dien-thoai-binh-long-binh-phuoc (bài thử tính năng): noindex + bỏ danh mục (parentID rỗng) → hết hiện ở /tin-tuc, /meo-thu-thuat; trang vẫn mở được. Danh mục cũ: 27441, 93137.
- ✅ 21/12 mô tả mới cho 11 bài (Thao duyệt).
- Báo lỗi giả của bộ quét: ảnh mẫu blog src="/#" (không ALT), `url(null)` ở vài trang tỉnh, ảnh đại diện người đánh giá noimage1.

Biết thêm gì về công cụ Light → sửa thẳng vào file này, không ghi chỗ khác.

## Trang /wifi-7-fpt-speedx (22/12)
- Sinh bằng `python3 tools/build-wifi7.py` (3 module + `head/wifi-7-fpt-speedx.html`). cop1177 đầu trang (vị trí 5), cop1178 bảng giá 6 gói (6), cop1179 nội dung + hỏi đáp (8). Trang landing-44651; đã gán menu cop1155, footer cop290. Từ khoá chính "wifi 7 fpt" (trước đó trang 0 hiển thị trên Google trong 90 ngày).
- Giá SpeedX1 lấy nhóm N9 TP.HCM, SpeedX2/X10 lấy `templates/bao-gia/them.json`. Đổi giá Wi-Fi 7 → chạy lại file này rồi dán cop1178, cop1179, cop1177, head (dong-bo-geo.sh CHƯA tự gọi).
- ✅ 24/12 (Thao chọn nâng cấp trang này thay vì làm trang SpeedX1 riêng): thêm cop1200 bảng tính giá SpeedX1 (data-id 1226834, vị trí 7, `tinh-gia_copN.html`, build-wifi7.py tự sinh), phần so sánh SpeedX1 với Sky, Meta ở cop1179 (giá lấy 34 tỉnh), ảnh mới theo modem BE6500C thật: `/Files/224/phu-nu-lam-viec-modem-wifi.jpg` (đầu trang, og), `/Files/224/hai-thiet-bi-wifi-fpt-ke-go.jpg` (SpeedX1 F1). Đổi giá → dán cả cop1200. ✅ Thao gửi thử form ok, đã yêu cầu index (24/12). Bản cũ: localStorage `__pageBak_wifi-7-fpt-speedx_24_12`, `__headBak_wifi-7-fpt-speedx`, `__imgBak_wifi-7-fpt-speedx`.
- Thao 22/12: gói Wi-Fi 7 không còn tặng FPT Play Box → bỏ SpeedX2 Pro, SpeedX10 Pro (chỉ khác ở box).
- ✅ 22/12 (Thao duyệt) đã xoá 8 module cũ 565025 565028 565038 565049 565041 565045 565047 565048. Bản cũ: Mac `viet bai tin tuc/tam/wifi7-cu-22-12/trang.html`.
- Trang AddShareModule KHÔNG trả `.mn1StringProductID` với module chưa từng gán (rỗng khác với không có ô) → trước khi xoá module cũ: quét data-id trên mọi trang (sitemap + ManageCategory + ManageProduct), 463 trang ~2 phút.
- `__suaMo` bấm dòng ĐẦU của danh sách → lọc `name=` phải ra đúng 1 dòng (tên danh mục ở đây là "WiFi 7 FPT SpeedX").

## Trang /gioi-thieu (21/12)
- cop1174 (vị trí 12, trước footer chung cop290), sinh bằng `python3 tools/build-gioi-thieu.py` (kèm `head/gioi-thieu.html` AboutPage). Xưng "kênh đăng ký trực tuyến dịch vụ FPT Telecom" (Thao chốt). Không ghi giá, không tên/chức danh Thao. Ảnh chính: tin-tuc/"Văn phòng FPT Hiện Đại.jpg" (link dạng NFD). Title/mô tả ở ô `.mn1InputMetaTitle`/`.mn1InputMetaDes` (giữ tên danh mục "Giới thiệu"), og:image lap-mang-fpt-telecom.jpg.
- ✅ 21/12 (Thao duyệt) đã xoá 4 module cũ 379818, 379817, 379821, 379825 (không trang nào khác dùng). Bản cũ: localStorage `__gtCu_<id>_21_12` trên trình duyệt trong app. Dòng CSS ẩn trong cop1174 giờ thừa, vô hại.

## Trang /tin-tuc (16/12)
- Danh mục bloglist-27441, danh sách gốc w16-bloglist cop0 (379533, 50 bài/trang, 165 bài). KHÔNG sửa module gốc: kiểu dáng ghi đè bằng CSS trong cop1165 (`modules/tin-tuc/dau-trang_copN.html`, data-id 1204816, đứng ngay trên danh sách). Muốn về giao diện cũ: ẩn/xoá cop1165. Sao lưu HTML cũ: Mac `viet bai tin tuc/tam/tin-tuc-cu-16-12/`.
- ✅ Khối 1: đầu trang + thẻ "Mới nhất" (chỉ trang 1, dùng :has) + danh sách hàng ngang; bài không có ảnh đại diện hiện logo FPT.
- ✅ Khối 2: cột phải cop1166 (`modules/tin-tuc/cot-phai_copN.html`, data-id 1204817), từ 992px đứng cạnh danh sách bằng grid trên `.light-main:has(.tts)`, bám khi cuộn (Light đặt sẵn section height:fit-content → phải height:auto thì sticky mới chạy và dừng trước footer); nhỏ hơn thì xuống dưới danh sách. Không ghi giá.
- ✅ Bỏ gán bảng giá cũ 385671 khỏi bloglist-27441. Danh sách còn 24 trang: lúc lưu Light tự bỏ 8 mã blog đã xoá (151455 151425 151447 151424 151449 151450 151446 151448).
- Nút LƯU ở trang gán gọi thêm `/Light1Ads/InsertAutoShareModuleJS` (tự động chia sẻ) trước UpdateModuleShared → gửi thẳng UpdateModuleShared bằng FormData để không đụng cài đặt đó.
- ✅ Khối 3: nút lọc 6 nhóm cop1167 (data-id 1204818), sinh bằng `python3 tools/build-tin-tuc-loc.py`. Bấm nút mới tải các trang ?page=N, xếp nhóm theo từ khoá trong TIÊU ĐỀ (mảng RULES, xét từ trên xuống), 15 bài rồi "Xem thêm". Link thẳng: `/tin-tuc?chuyen-muc=<khuyen-mai|huong-dan|truyen-hinh|camera|doanh-nghiep|khu-vuc>`. Số bài ghi sẵn (TABS) tính ngày 16/12, tự cập nhật khi khách bấm lọc. Bài không khớp nhóm nào chỉ nằm ở "Tất cả" (6 bài). Trong trình sửa Light nút lọc không chạy.
- ✅ Khối 4: footer chung cop290 gán thêm bloglist-27441 (37 trang). Title/mô tả: ManageCategory?type=bloglist → Sửa → `.mn1InputMetaTitle`, `.mn1InputMetaDes` (KHÔNG đổi tên danh mục "Tin tức"); og:image ô `#Img` = Files/224/lap-mang-fpt-telecom.jpg.
- ✅ 16/12 Bảng giá cũ 385671 (w67-pricingplan-1-cop19): đã bỏ gán hết (gửi `moduleSharedID` = ",") rồi XOÁ hẳn ở trang gốc blog-151501 (Thao duyệt). Sao lưu: Mac `viet bai tin tuc/tam/bang-gia-385671-cu-16-12/` (`module-385671.html` + HTML 24 trang).
- ✅ 16/12 Footer chung cop290 (1192274) đã gán đủ 368 bài viết + 16 sản phẩm camera, cart, checkout, search, danh-muc-san-pham (425 mục). BÀI VIẾT MỚI phải gán thêm `blog-<id>`.
- ✅ 16/12 /internet-wifi-ca-nhan (landing-85385): gán cop290; form "ĐĂNG KÝ NGAY" w76 (1091347) đổi vị trí 1999 → 11 để đứng trước footer (13). Trang chưa có footer trước đó.
- ✅ 16/12 Gán cop290 cho nốt 13 trang: internet-wifi-cho-game-thu (form w76 1999 → 11), gioi-thieu, meo-thu-thuat (bloglist-93137), wifi-7-fpt-speedx, khuyen-mai-wifi, lap-dat-internet-fpt, lap-dat-camera-fpt (đánh lại vị trí 0–12), phi-hoa-mang-la-gi, fpt-dong-nai, ngoai-hang-anh, tong-dai-lap-mang-fpt-vung-tau, thank-you, cam-on-ctv. Dò lại: 368/368 bài viết + mọi trang trong sitemap đều có footer (chung hoặc riêng). Chỉ còn trang thử/sao lưu/nội bộ (noindex) không có.
- Trang có module CHUNG đứng sau vị trí 13 (380196:27, 380216:29, 673230:2000 – đổi vị trí là đổi cả /lap-mang-fpt) → không đổi vị trí, thêm `<style id="ft-cuoi">` ở cuối Mã Code Riêng (light-main grid + footer order:9). Đang dùng ở 4 trang: phi-hoa-mang-la-gi, fpt-dong-nai, ngoai-hang-anh, tong-dai-lap-mang-fpt-vung-tau.
- ✅ 16/12 Chuyển hướng 16 trang sản phẩm camera cũ: camera-iq4s → camera-fpt-iq4s, camera-play-4 → camera-fpt-play-4, 14 trang còn lại → fpt-camera; gỡ 6 trang khỏi sitemap 811.
- ✅ 16/12 Cột phải TRONG từng bài viết: cop1168 (data-id 1209583, vị trí 12, gốc ở blog-442838 /tong-dai-fpt-lam-viec-may-gio), sinh bằng `python3 tools/build-tin-tuc-cot-bai.py` → `modules/tin-tuc/cot-bai-viet_copN.html`. 3 khối: ô liên hệ (bài hướng dẫn/sửa lỗi/tổng đài → 1900 6600 + Hi FPT; còn lại → xem giá + 0933), bài cùng chủ đề (BAI, 9 nhóm), gói cước & dịch vụ. Nhóm bài xét theo ĐƯỜNG DẪN (RULES). Cột cũ chỉ ẩn bằng CSS. Đã gán 368/368 bài. BÀI VIẾT MỚI: gán `blog-<id>` cho CẢ footer 1192274 và cột phải 1209583. ĐỪNG xoá ở bài gốc. Sao lưu: Mac `tam/cot-phai-bai-viet-cu-16-12/`.
- ✅ 16/12 cop1168 kèm sửa tràn ngang điện thoại cho 368 bài (bảng rộng vuốt trong khung, link dài, iframe). Quét 368 bài ở 390px: hết tràn.
- ✅ 16/12 cop1168 kèm phần đầu 368 bài (hàm `heading`): bỏ 5 sao + "0 Bình chọn", ngày giờ kiểu VN (07/05/2026 09:08), nút Facebook chia sẻ bài, nút YouTube → Zalo (điện thoại mở bảng chia sẻ của máy, máy tính chép link). HTML gốc của mẫu 379534 không đổi; trong trình sửa Light vẫn thấy ngày kiểu cũ + YouTube. Về như cũ: dán lại bản ở commit 82e19d4.
- ✅ 16/12 cop1168 hàm `layout`: tiêu đề to, thân bài Poppins + căn trái, khung Nội dung chính mới (điện thoại thu gọn sẵn), ẩn H1 trùng trong bài, gắn link nút `#`. Đã bật mọi bài (Thao duyệt). Thử kiểu mới trên 1 bài: `THU='<data-productid>'` trong tools/build-tin-tuc-cot-bai.py. Bản trước: commit 4bff654. Không nạp phông đậm (Thao chốt: nặng trang, Windows vẫn thấy đậm).
- ✅ 16/12 Footer cop290 đổi phông Montserrat → Poppins (trang không tải Montserrat → máy có cài sẵn hiện chữ nghiêng, máy khác hiện Arial). Các footer RIÊNG (cop107 /lap-mang-fpt và các trang dịch vụ) còn Montserrat, chưa đổi.
- ✅ 16/12 (Thao duyệt) Sửa 59 bài còn mời gọi 0933 để hỗ trợ kỹ thuật: báo hỏng, cài modem, chuyển địa điểm, hợp đồng, hoá đơn → 1900 6600 / app Hi FPT; lắp mới, nâng gói, hỏi giá → giữ 0933; bỏ "30 phút", "cài giúp miễn phí", "nhanh hơn tổng đài". Sửa cả schema FAQ + mô tả + link nút bấm. Danh sách câu: `tools/doi-cau-0933-ky-thuat.js` (`__E` lượt 1, `__E2` lượt 2). HTML cũ: Mac `tam/doi-0933-ky-thuat-16-12/` (57 bài; 322081 + 318311 ở localStorage `__soGoc_<id>` trên trình duyệt trong app).
- ✅ Ảnh đại diện (22/12): hết bài thiếu ảnh; đã gắn 8 ảnh riêng (6 ảnh Light mới, Thao: "dùng tạm"). Còn 22 bài dùng chung `lap-mang-fpt-telecom.jpg`, 4 bài Ngoại hạng Anh dùng `banner-nen.jpg`: KHÔNG làm hàng loạt, khi nào viết lại bài/trang nào thì tạo ảnh bài đó (Thao 22/12). ~9.000–11.000 điểm A.I/ảnh. Gắn: `__dc.moi[id]={sub,des,metaDes,img}` → `__dc.ghi()`.
- ✅ 22/12 (Thao duyệt) bỏ 13 bài đã 301 khỏi danh mục Tin tức (parentID rỗng), còn 152 bài; danh sách cũ: localStorage `__dmBak_22_12_bai301`. Từ nay gộp 301 bài nào thì bỏ danh mục bài đó luôn.
- VIỆC RIÊNG, chưa làm: vài mô tả cũ dính chữ "Meta Description:"; 6 bài chưa thuộc nhóm lọc nào, chờ Thao xếp.

## Gộp bài + dán bài không mở form (24/12)
- `tools/gop-bai.js` (`__gop.thu/chay/cho`), lệnh in bằng `bai.py gop`. Cần `light-tools.js` + `doi-chu.js` (`__dc.v>=2`). Trạng thái: ✅ xem trước trên web thật; ✅ phần ghi mới thử với máy chủ GIẢ LẬP → lần gộp thật đầu tiên phải đọc kỹ kết quả.
- `__baiDang` ghi thẳng `UpdateProduct` (✅ thử ghi + hoàn tác trên /nhap-tao-anh, ~2 giây). Bài MỚI: tạo trong iframe ẩn (✅ thử tới bước điền form, CHƯA bấm tạo thật).
- `__smSua(thêm[],bỏ[],nhãn)`: sửa sitemap 811 + 863, thêm chỉ vào 811, đọc lại để kiểm; nhãn `null` = chỉ xem.

## Đổi chữ hàng loạt (✅ 16/12)
- Đổi số điện thoại, câu chữ trong nhiều bài: `tools/doi-chu.js` (nạp ở tab ManageProduct?type=blog): `__dc.tim` → `__dc.thu` → `__dc.ghi`; dò toàn site (485 trang): `__dc.quet(/re/)`. Không mở từng bài, không in HTML ra chat.
- Đổi CÂU theo danh sách, mỗi bài một kiểu: nạp `doi-chu.js` rồi `tools/doi-cau.js` → `__dc.tai()` → `__dcau.thu({id:["cũ => mới"]})` (giữ thẻ HTML, báo câu không khớp / link lệch / schema hỏng) → `__dc.ghi()`. Câu trong schema FAQ hay khác câu trên trang → phải dò riêng.
- Ghi bài: POST `/Light1Product/UpdateProduct`; form của Light KHÔNG gửi bài liên quan → công cụ gửi kèm `ProductRelateID`. GetOneProductJSON = đọc 1 bài.
- Module mẫu Light (không phải freecustom): chữ lưu qua LƯU; link `tel:` của module tĩnh lưu riêng: POST `/Home/EditAdsModelLinkID` {ID, link, targetLink, rel} → `/Light1Ads/HandleClearCacheByUrls` {savingIDs:"adsID-<id>", pageUrl}. Đổi chữ số điện thoại thì nhớ đổi cả link.
- ✅ 16/12 Đổi hết 0828 479 111 + 0832 701 701 (đã ngưng): 51 bài, mẫu sản phẩm 379532 (16 trang camera), form 380177, /lap-dat-camera-fpt, /05-5-25-trang-chu, mô tả /fpt-dong-nai, schema /phi-hoa-mang-la-gi. Đăng ký/tư vấn → 0933 000 870, kỹ thuật → 1900 6600. HTML cũ: Mac `viet bai tin tuc/tam/doi-so-dien-thoai-16-12/`.
- ✅ 16/12 19 bài tổng đài/báo hỏng: báo hỏng → 1900 6600, 0933 000 870 chỉ cho đăng ký mới + nâng cấp. Viết bài mới giữ đúng cách chia này.
- CHỜ THAO: bảng giá cũ 407244 (w67-pricingplan-1-cop22, Giga 180k…) còn ở 1 bài /dang-ky-lap-mang-fpt-binh-duong-tang-wifi-6-fpt-play-box-lap-trong-24h → xoá?
- Chuyển hướng nhiều trang 1 lượt: mỗi trang 1 iframe ẩn ManageRedirect, điền 2 ô, bấm nút, chờ ~2s, kiểm `fetch().redirected`. Nút hiện hộp `confirm` mà trình duyệt app tự đóng → không ghi gì; phải gán `window.confirm` trả true đúng cho câu "thêm chuyển hướng" ngay trước khi bấm (17/12).

## Trang /dang-ky-online (22/12)
- Trang tính chi phí + form, mẫu fptisp.net/dang-ky-online. Sinh bằng `python3 tools/build-dang-ky-online.py` (mẫu + cây gói ở `templates/dang-ky-online/`). Phí hoà mạng, giảm online lấy `data/chung.json`; giá `data/tinh-*.json`; FTEL30 tự hết hạn.
- Đổi giá: `dong-bo-geo.sh` tự gọi `tools/dang-ky-online.sh`, có đổi thì in lệnh dán.
- Link tính sẵn gửi khách: chọn xong copy địa chỉ trên trình duyệt (`?tinh=&phuong=&goi=&tra=sau|t3|t6|t12`, thêm `&km=0` = không áp dụng giảm 30%, `&cam=1` = nhận camera tặng khi trả trước 12 tháng, mặc định tắt). Tab Camera: `?goi=camera&p4=1&iq4s=2&cloud=7|15|30&day=<mét LAN mua thêm>&mang=chua` (giá ở `goi.json` → `camera`). Nút "Xem chi tiết từng khoản" mở tab mới: cùng trang + `&ngay=YYYY-MM-DD&xem=chi-tiet` (không phải trang Light riêng); có nút lưu thành ảnh JPG (html2canvas 1.4.1, chỉ tải khi bấm). Ảnh + link từng thiết bị: `goi.json` → `thiet_bi` cột 4, 5. Trả sau ẩn ở gói F1, F2, F3 (`payOf`).
- 23/12: thêm trả trước 3 tháng (chỉ gói F1, F2, không quà) + lựa chọn "Khuyến mãi: Giảm 30% / Không áp dụng"; số tháng giảm tính theo tháng lắp đến hết tháng 1 (Thao 23/12) (hiện khi gói đang có FTEL30, trừ trả trước 12 tháng).
- ✅ 22/12 đã gắn link: menu cop1155 (mục Internet → "Tính chi phí online"), trang chủ cop283 (`.tch-internet__calc`, dưới "Xem chi tiết bảng giá Internet"), /phi-lap-dat-mang-fpt, dưới bảng giá 34 trang tỉnh (`.lmt__calc-link`, `?tinh=<slug>`). Giữ noindex (tiêu đề gần trùng /lap-mang-fpt). KHÔNG gắn vào bảng giá /lap-mang-fpt, không đổi nút "Đăng ký ngay". Chờ: ~05/01/2027 xem GA4 có ai bấm + gửi form rồi mới tính /lap-mang-fpt, /khuyen-mai-lap-mang-fpt, /lien-he.
- 23/12: nút nhỏ cuối trang "Đã đăng ký kéo xong" (Thao dùng riêng): chọn đúng gói + phường trước, bấm nút → popup tên, số hợp đồng, SĐT, ngày lắp → bản chi tiết gói cước + lịch đóng tiền + QR Zalo bảo trì; nút lưu ảnh, copy tin nhắn. Thông tin khách chỉ nằm trong bộ nhớ trang (KHÔNG đưa vào link, form, localStorage). Code: `popOpen`, `popGo`, `who`, `care`, `ownFacts` trong `dko.js`; CSS `own.css`; QR `qr-zalo.txt`. Thao chốt 23/12: trả trước tính theo NGÀY (lắp 23/12 + 3 tháng = hết 23/03; đóng tiếp nối từ 24/03, hoặc chuyển trả sau: tháng 4 đóng cước phần còn lại của tháng 3) → `prepaid`, `ownPays`; mọi hỗ trợ về Zalo 0933; khối quà giới thiệu `refer` (1 tháng cước theo gói cao hơn giữa 2 người, tối đa 500.000đ, Thao 23/12; quà riêng của tư vấn viên, không ghi là chương trình FPT, chỉ có trong bản gửi khách). 2 ảnh: đầy đủ gần vuông (`dko__sheet--js-own`, xếp lại trong `onclone`) + rút gọn chữ to cho khách lớn tuổi (`mini`, `miniPays`, khối `.dko__mini` ẩn trên trang).
- 23/12: nút nhỏ thứ 2 "Khách cũ" (khách gọi bảo trì qua Ads, không phải khách mình ký): cùng popup, thêm tiền cước (gõ 239 → 239.000, bỏ trống được) + ngày thanh toán; ra 1 ảnh + tin nhắn, KHÔNG ghi gói cước, có quà giới thiệu như khách mới (Thao 23/12). Code: `oldCard`, `oldText`, `popOld`.
- Lưu ý dán: mỗi lần tải trình sửa chỉ mở ô code 1 lần; gọi `__get` rồi `__put`/`__patch` thì lượt sau không ăn (22/12).
- Trang id 96569, module cop1175 (data-id 1215230); đã gán menu cop1155 + footer cop290. Danh sách gán cũ: localStorage `__shareBak_<adsID>_22_12`.
- `__dang` báo live:false ở trang này là báo giả (Light gộp khoảng trắng + trình sửa lưu kèm phần JS đã vẽ), so code đã khớp.
- ✅ 22/12 Thao gửi thử form: mail + Telegram về đủ.

### Link riêng từng CTV (phương án 22/12, Thao: chưa gấp, CHƯA làm)
- `?ctv=<mã>&tinh=<slug>`; mã ghi đầu ô goicuoc ("CTV CT01 | …") nên mail/Telegram có sẵn; hiện "Mã giới thiệu" cạnh nút Gọi/Zalo; nhớ 30 ngày trên máy khách. Tên + SĐT CTV chỉ để ở Notion. `save()` hiện đã giữ nguyên tham số ctv khi đổi gói.
- Chờ Thao: hoa hồng tự trả hay ghi nhận trên hệ thống FPT; khách mở 2 link thì tính ai; có hiện mã cho khách không.

## Trang /bao-gia-internet-fpt (22/12)
- Khách, nhân viên tự tạo báo giá (1–4 gói) → tải Excel (ExcelJS từ jsDelivr, dự phòng cdnjs, chỉ tải khi bấm) hoặc PDF (pdfmake 0.2.20, tải thẳng, tự giảm cỡ chữ cho vừa 1 trang A4). Sinh bằng `python3 tools/build-bao-gia.py` (mẫu `templates/bao-gia/`); giá, phường, code chọn phường dùng chung với /dang-ky-online.
- iPhone/iPad: Safari mở PDF thay vì lưu → dùng bảng Chia sẻ (`navigator.share`), không có thì tải kiểu octet-stream. Android + máy tính tải thẳng.
- Nút "Xem trước ở tab mới" (`openTab`): báo giá hoàn chỉnh + 4 nút Excel, PDF, Gọi, Zalo.
- Hình thức thanh toán chọn được nhiều (trả sau, 3, 6, 12 tháng chung 1 file); link `?tra=t12.t6.t3.sau`, `&km=0` = không giảm 30%. Gói không có hình thức đó hiện "Không áp dụng" (`payOf`, giống /dang-ky-online). Ô ngày dự kiến lắp dùng để tính tháng, số ngày được giảm (`offOf`, sửa thì sửa cả `dko.js`).
- Gói thêm ngoài cây /dang-ky-online (Super500–800, SpeedX2/X10): `templates/bao-gia/them.json`, cập nhật giá bằng `--nguon bgf.html`. KHÔNG có gói Triple (phí camera 400k). SpeedX2/X10 chỉ hiện ở TP.HCM.
- Đổi giá: `dong-bo-geo.sh` tự gọi `tools/bao-gia.sh`, có đổi thì in lệnh dán.
- Thao chốt: người báo giá mặc định Đỗ Đức Thảo + 0933 + mail, sửa được (nhớ trên máy); dòng cuối "Báo giá được tạo từ trang fptwifishop.vn vào ngày… Liên hệ…". Mặc định tắt quà camera.
- Trang id 96678, module cop1176 (data-id 1220167), index,follow; đã gán menu cop1155 + footer cop290. Danh sách gán cũ: localStorage `__shareBak_<adsID>_22_12_baogia`. `__dang` báo live:false là báo giả (như /dang-ky-online).
- ✅ 22/12 đã gắn link: menu cop1155 (mục Internet → "Tạo báo giá"), /fpt-doanh-nghiep cop226 (nút `.dnp-table__quotelink` dưới bảng so sánh, sửa thẳng trên Light; bản cũ: localStorage `__modBak_cop226_22_12`).
- (22/12) Light báo 502 khi ghi bài (UpdateProduct) lúc máy chủ quá tải: bài giữ nguyên bản cũ, chờ ~4 phút ghi lại là được. Đừng quét cả sitemap song song với `__dc.tai()`.

## Trang gói cước dạng landing (24/12) – ✅ xong cả 4: /goi-sky-fpt, /meta-fpt, /f-game-fpt, /giga-fpt
- Mẫu bố cục fptisp.net/internet-wifi-fpt/goi-sky-fpt, màu theo trang mình. Trang `/goi-sky-fpt` id 97415 (index, sitemap 811; tên tạm cũ /goi-sky-fpt-moi), đã có menu cop1155 + footer cop290.
- Module: ✅ cop1180 bảng tính giá (data-id 1226791, vị trí 6), sinh bằng `python3 tools/build-goi-tinh-gia.py goi-sky-fpt sky "gói Sky FPT"` (gói khác đổi 3 tham số; giá + luật tính dùng chung /dang-ky-online). Đổi giá → chạy lại rồi dán (dong-bo-geo.sh CHƯA tự gọi). `__dang` báo live:false là báo giả.
- ✅ cop1181 đầu trang (data-id 1226802, vị trí 5), sinh bằng `build-goi.py`. Ảnh: `/Files/224/hai-modem-wifi-fpt-tren-ke-go.jpg` (2 AX3000CV2 giống nhau, Thao 24/12; ảnh cũ có Mesh hình trụ là sai); dự phòng `/Files/224/me-con-doc-sach-modem-wifi-fpt.jpg` (prompt cả 2 ở `tin-tuc/anh-cho.json`, commit 19ce6dd). ✅ Thao thử form: mail + Telegram về đủ.
- ✅ cop1182 so sánh Sky/F1/F2/F3 + Combo (data-id 1226803, vị trí 7), sinh bằng `build-goi.py`; khoảng giá lấy thấp nhất – cao nhất mọi nhóm giá 34 tỉnh, đổi giá → chạy lại rồi dán. Nút "Tính giá" tự chọn gói ở cop1180. CSS chung của Light ép mọi td/th rộng 5rem + viền + overflow → bảng tự code phải đặt lại width, height, border, overflow.
- Đặt vị trí module mới: `__add` xong gán data-position rồi POST ChangeModulePosition, giữ nguyên số của menu -11, footer 13 (dùng chung); đừng để `__move` đẩy số.
- ✅ cop1183 ai nên chọn + lắp đóng bao nhiêu (data-id 1226805, vị trí 8), sinh bằng `build-goi.py` (ví dụ tính theo Sky 195.000đ).
- Combo Sky F2, F3: /bang-gia-fpt không có ở tỉnh nào (24/12), Thao nói tuỳ khu vực → chỉ ghi "gọi để kiểm tra", không ghi giá. Bài cũ /combo-sky-f2-fpt vẫn còn.
- Dòng giảm 30% ở cop1182 (`.gskc__km`) tự ẩn sau `den` của FTEL30 (data/chung.json): CSS ẩn sẵn, JS chỉ hiện trong đợt, giờ VN. Đợt mới: sửa `KM_CHU` + chạy lại.
- ✅ cop1184 hỏi đáp (data-id 1226814, vị trí 9) + `head/goi-sky-fpt.html`, sinh bằng `build-goi.py`. Đã điền Metatitle, MetaDes, Des, Img (`Files/224/...`, KHÔNG có / ở đầu, không thì og:image thành //Files). Schema đã ghi sẵn địa chỉ /goi-sky-fpt.
- Lighthouse mobile 24/12 (trước khi sửa): 100 / 94 / 96 / 69. SEO 69 chỉ do noindex. Đã sửa tương phản nút gửi khi khoá + role="main". Light trả cho Lighthouse CSS riêng `stylebase1.css` (không có font Poppins, ảnh bị ép cao 30px), khách thật nhận `stylebase.css` và ảnh hiện đúng → bỏ qua lỗi "incorrect aspect ratio", điểm tốc độ cao hơn thực tế.
- ✅ 24/12 `/giga-fpt` là landing id 97422 (index, sitemap 811): Giga lẻ ngừng bán → Combo Giga V.VIP + Triple Giga, Triple Giga F1. cop1195 đầu trang (1226829, vị trí 5), cop1196 tính giá (1226830, 6), cop1197 so sánh (1226831, 7), cop1198 ai nên chọn (1226832, 8), cop1199 hỏi đáp (1226833, 9), menu + footer chung. Ảnh `/Files/224/me-va-be-xem-tivi-modem-wifi.jpg`. ✅ Thao gửi thử form ok, đã yêu cầu lập chỉ mục (24/12). Bảng tính có gói Triple nhờ tham số thứ 4 `tri` trong `tinh_gia` của giga.json.
- Triple Giga (Thao 24/12): lắp xong chỉ đóng 300.000đ hoà mạng, camera không thu thêm.
- ✅ 24/12 301 về /giga-fpt: 4 bài Giga cũ (152312, 164366, 251363, 252305) + bài 251323 (đổi địa chỉ từ /giga-fpt sang /goi-giga-fpt-bai-cu, noindex); gỡ khỏi sitemap 811, danh mục, bài liên quan của 10 bài. Bản cũ: localStorage `__gopBak_<slug>`, `__doiUrlBak_251323`, `__soBak_<id>`, `__smBak_811_24_12_giga`, `__shareBak_<1203138|1192274>_24_12_goigiga`.
- **Xoá 1 dòng 301 (24/12)**: Light vẫn chuyển hướng theo bộ nhớ đệm, thêm lại dòng đó cũng bị bỏ qua. Xoá đệm toàn site: `fetch('/Light1NoSession/ClearCacheJS',{method:'POST'})`, chờ 8 giây là ăn.
- **Công cụ chung (24/12): `python3 tools/build-goi.py <sky|meta|fgame|giga>`** sinh cả 5 module + head; chữ ở `templates/goi/<gói>.json`, CSS/JS chung ở `templates/goi/`. Thay 4 file build-goi-dau-trang/so-sanh/ai-chon/hoi-dap (đã xoá). Gói mới: chép `meta.json`, đổi chữ. Sửa CSS chung → sinh + dán lại mọi trang gói.
- Thứ tự Thao chốt 24/12: Meta → F-Game → Giga.
- ✅ 24/12 `/meta-fpt` là landing id 97419 (index, sitemap 811): cop1185 đầu trang (1226815, vị trí 5), cop1186 tính giá (1226816, 6), cop1187 so sánh (1226817, 7), cop1188 ai nên chọn (1226818, 8), cop1189 hỏi đáp (1226819, 9), menu + footer chung. Form ở trang này CHƯA gửi thử.
- Meta F2 (Thao 24/12: nhà 3 tầng lắp Meta F2): chưa có cột giá ở /bang-gia-fpt → trang ghi "Gọi báo giá", nút gọi 0933. Trong `templates/goi/<gói>.json`, để mã gói rỗng "" = dòng không có giá.
- ✅ 24/12 bài tin id 251320: /meta-fpt → /mang-fpt-cho-livestream, viết gọn (chọn gói + đấu nối để live, bỏ giá). Bản cũ: localStorage `__doiUrlBak_251320`, Mac meta-fpt.html.
- **Tạo trang landing mới (✅ 24/12, ~10 phút, không cần Thao)**: ManageCategory?type=landing → `.mn1LabelCreateNew` → điền Name + `.mn1NameDiv`, Des + `.mn1DesCateDiv`, Url, Canonical, Img (không / đầu), Robots, Metatitle, MetaDes, Script → `.mn1SubmitCreateBtn` (trang tự tải lại). Gán menu 1203138 + footer 1192274 bằng UpdateModuleShared (Light tự bỏ mục trùng nên danh sách có thể ngắn hơn). EditViewLight → `__add()` 5 lần → ChangeModulePosition → tải lại → `__dang([[file,cop]…])`. `__check` báo "dead: #tinh-gia" là báo giả (JS cuộn).
- ✅ 24/12 `/f-game-fpt` là landing id 97420 (index, sitemap 811): cop1190 đầu trang (1226820, vị trí 5), cop1191 tính giá (1226821, 6), cop1192 so sánh (1226822, 7), cop1193 ai nên chọn (1226823, 8), cop1194 hỏi đáp (1226824, 9), menu + footer chung. Ảnh `/Files/224/phu-nu-choi-game-modem-wifi.jpg`. ✅ Thao gửi thử form ok, đã yêu cầu lập chỉ mục (24/12).
- F-Game F1, F2 (Thao 24/12: có, như Sky/Meta): chưa có giá → "Gọi báo giá". `so_sanh.goi` ô thứ 6 = link thì nút thành "Xem gói"; `head` đổi tiêu đề cột.
- ✅ 24/12 bài tin 251319: /f-game-fpt → /ultra-fast-fpt-la-gi (viết lại). 301 /internet-wifi-cho-game-thu (landing 85397, gỡ 2 sitemap) → /f-game-fpt; sửa link ở cop1155, cop1168, cop1166. Bản cũ: localStorage `__doiUrlBak_251319`, `__modBak_cop1155_24_12_fgame`, `__shareBak_<1203138|1192274>_24_12_goifgame`; Mac `tam/*-truoc-24-12.html`.
- ✅ 24/12 F-Game trả trước 12 tháng CÓ tặng camera (Thao): đã sửa `goi.json` + /dang-ky-online (cop1175), /bao-gia-internet-fpt (cop1176).
- ✅ 24/12 đổi địa chỉ: bài tin 249102 → /chon-goi-sky-f1-f2-f3-theo-so-tang; landing 97415 → /goi-sky-fpt. Đổi Url bài: `__dc.mot(id)` → sửa url + canonical trong bản sao → `__dc.bai={id:bản sao}; __dc.moi={id:{}}; __dc.ghi([id])`, rồi `__baiDang`. Bản cũ: localStorage `__doiUrlBak_249102`. 301 của /goi-sky-f1-f2-f3-fpt-khac-gi-nhau vẫn về /goi-sky-fpt.
- Sao lưu danh sách gán: localStorage `__shareBak_<1203138|1192274>_24_12_goisky`. (trang Meta: `…_24_12_goimeta`)
- Trả trước 3 tháng cho mọi gói cá nhân, kể cả Wi-Fi 7 (Thao 24/12): đã dán /dang-ky-online + /bao-gia-internet-fpt. Luật `payOf` ở 3 file dko.js, bgo.js, templates/goi/tinh-gia.js → sửa thì sửa cả 3.
