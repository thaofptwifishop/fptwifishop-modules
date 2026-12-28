# CÔNG CỤ CỦA LIGHT – nút, trang quản trị, cách ghi. KHÔNG dò lại bảng công cụ

Chuyện của riêng từng trang (id, quyết định của Thao, bản sao lưu): `TRANG_RIENG.md`. Tạo / sửa trang landing: `LADYPAGE.md`, không làm tay theo file này.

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
- **Dán nhiều trang: `await __dangNhieu([[slug,[file|[file,cop]]]],SHA)` rồi lặp `await __dangCho()`** (✅ 26/12: 11 trang, 16 khối ~4 phút; tự dán lại khối không ăn; mỗi khối có dấu `data-ban` để biết đang chạy bản nào; schema: `__headNhieu`; trang, bài nào cũ hơn repo: Mac `bash bai.sh lech`). Cách làm bên trong (✅ 15/12, 34 trang ~10 phút): tab mẹ PHẢI mở `EditViewLight?url=thu-repo`, mỗi trang 1 iframe EditViewLight + `contentWindow.eval(light-tools)` → `__dang`. Tab mẹ là trang thường thì JS module tưởng đang ở trang khách → lưu cứng giá khuyến mãi vào HTML (kiểm: HTML trang thật không được có `fkm-add`).
- 23/12: dán 3 khối × 34 tỉnh (~25 phút): thỉnh thoảng 1 khối không ăn (khối đó giữ bản cũ) → chỉ dán lại khối có `live:false`, lần 2 là được. Trước khi dán so bản live với SHA cũ để không ghi đè chỗ sửa tay.
- Nút "Xóa Module này" gửi POST `/Home/SetDeleteModule` {ID, type:"undefined"} (✅ 15/12).
- 👁 Ô "Tự động chia sẻ Module này khi thêm trang mới": có thể gắn vào MỌI loại trang mới → thử trước khi bật.

- ⚠️ 26/12: Light gộp code module về 1 dòng khi lưu → KHÔNG để ghi chú `//` trong `<script>` (nuốt hết phần sau, `__ghPut` vẫn báo live:true).

## Trang quản trị
| Trang | Ghi chú |
|---|---|
| ✅ `/Light1ScanSEO/ManageScanSEO` | Quét lỗi SEO cả website. Chi tiết: `DetailScanSEO?type=` notFound, redirect, allLinkEx, missH1, multiH1, missH2, missH3, shortTitle, specialCharacter, missMetaDes, sizeImg, errorImg, specialCharachterImg, altImg, exImg, notInSiteMap, noIndex, noSchema. Bộ quét hiểu nhầm link bắt đầu bằng `//` thành link nội bộ → báo 404 giả. Thao bấm quét lại 21/12 (lần trước 14/10) |
| ✅ `/Light1Domain/ManageClientCode` | Mã nhúng toàn trang: textarea HeadCode, BodyCode, FooterCode, MetaTag. Nút `.mn1SubmitClientCode` hỏi `confirm("Bạn chắc chắn không?")`, trình duyệt app tự đóng hộp → phải gán `window.confirm` trả true cho đúng câu đó rồi mới bấm. 21/12: bỏ khối `<noscript>` ảnh Histats (`//sstatic1…0.gif`, 375 lỗi 404 giả); JS Histats vẫn chạy. Bản cũ: localStorage `__headcode_bak_21_12` trên trình duyệt trong app. 26/12: đoạn đầu HeadCode là phông chữ (GIAO_DIEN_CHUNG.md), bản cũ `__headcode_bak_26_12`. Từ 27/12 ghi bằng `__headChung` (`tools/head-chung.js`), không sửa tay ô này: Tag Manager và mã chống click tặc cũng nằm trong đó |
| ✅ `/Light1LogTraffic/ViewTrafficLog` | Log lượt truy cập. Ô "Đường link có chứa" (`.mn1TrafficLogConversionValue`, nút Lưu chỉ gửi ô này): khách bấm link có chứa từ khoá nào thì log ghi từ khoá đó, khớp nhiều thì lấy từ khoá đứng SAU trong danh sách. 28/12: `tel;zalo` + 14 nhãn popup `goi_`/`zalo_` + `mo`, `dong`, `go_so`, `hotline`, `thang`, `hotline_thang`, `gui_so`, giữ đúng thứ tự đó; đừng xoá, mã `ftKetQua` cần. Đọc danh sách đang chạy không cần đăng nhập: `/Light1LogTraffic/GetConVersionSetJS`. Đổi danh sách thì sửa cả `KM_` trong Ma.gs của bot 247 (bot kiểm mỗi ngày). Light chỉ gửi log lúc khách rời hoặc ẩn trang (visibilitychange, pagehide, beforeunload) và mã của họ là module chạy sau, nên mã muốn chen vào phải nằm ở HeadCode |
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

- Sitemap ghi thẳng (✅ 21/12): POST `/Light1Sitemap/SavePageToSiteMapJS` {ID: 811|863, stringPageID: cả danh sách ",loai-id,…,"} – đọc `.mn1StringPageID` ở AddPageToSitemap trước rồi nối/bớt, ĐỪNG ghi đè. Bài viết = `blog-<id>`; mã từng dòng ở `tr[data-id][data-type]`.
- **Xoá 1 dòng 301 (24/12)**: Light vẫn chuyển hướng theo bộ nhớ đệm, thêm lại dòng đó cũng bị bỏ qua. Xoá đệm toàn site: `fetch('/Light1NoSession/ClearCacheJS',{method:'POST'})`, chờ 8 giây là ăn.

## Form gửi mail (✅ 15/12)
- Form CTV: `modules/cong-tac-vien/form_copN.html`, trang /cong-tac-vien cop10. Mail có dòng goicuoc = "ĐĂNG KÝ CỘNG TÁC VIÊN | Nghề nghiệp: … | Địa chỉ: …". Thao gửi thử bằng điện thoại 15:34: lưu đủ, mail về.
- "Không thấy mail" → xem trước `/Light1FormData/Index?loc=all&q=<slug>`: có dòng = lỗi phía mail; không có = Light không lưu.
- Sang được /thank-you KHÔNG có nghĩa là đã lưu: 15:18 gửi thử trên máy tính sang /thank-you mà không lưu, 15:34 gửi bằng điện thoại cùng mạng thì lưu. Nghi bộ lọc bot của Light (mỗi lượt kèm mã người thật lấy từ chuột/phím/chạm), chưa chứng minh. Thử form: dùng điện thoại, gõ tay.

## Ảnh, og:image, form Sửa
- og:image (✅ 16/12): ảnh JPG 1200×630 → repo `anh/og/` → /Light1File/Home ô `.mn1UploadImgBtn` qua DataTransfer → form Sửa ô `#Img` = `Files/224/<tên>.jpg` (KHÔNG có / đầu) → `__head(nội dung cũ)` để lưu. /lien-he: lien-he-fpt-telecom.jpg (ChatGPT vẽ).
- og:image chung (✅ 16/12): `anh/og/lap-mang-fpt-telecom.jpg` (= Files/224/lap-mang-fpt-telecom.jpg) cho /lap-mang-fpt + 30 trang tỉnh. Ảnh riêng: Hà Nội (Thao đặt, giữ), TP.HCM `anh/og/lap-mang-fpt-ho-chi-minh.jpg` (ChatGPT vẽ nền, Claude ghép logo + số), Đồng Nai `anh/og/lap-mang-fpt-dong-nai.jpg` (ChatGPT làm trọn từ ảnh thật + file logo + file bản đồ ranh giới), Cần Thơ `anh/og/lap-mang-fpt-can-tho.jpg` (cách như Đồng Nai).
- Kho ảnh Light tự đổi tên khi tải lên: dấu cách → `-` (`HI FPT.jpg` → `hi-fpt.jpg`, `thiet ke mang .jpg` → `thiet-ke-mang-.jpg`), chữ có dấu lưu dạng tách dấu (NFD) → link phải ghi `Go%CC%81i`. Ảnh 404 trong bài: thử tên đã đổi trước khi kết luận mất ảnh (21/12 sửa 3 bài như vậy).
- Ảnh đại diện người đánh giá ở mẫu blog (`w47-blogdetail__first__review`) mặc định `/Uploads/noimage1.jpg` = file Light không có (404) → lỗi phía Light, không sửa được ở mình.
- ⚠️ Form Sửa (ManageCategory): sau khi đã ghi vào ô Mã Code Riêng (`__head`), bấm Sửa trang khác mà KHÔNG tải lại → ô này giữ nguyên code trang trước, lưu là dán nhầm schema (16/12 Điện Biên dính An Giang, đã khôi phục). Mỗi trang = 1 lần tải mới (hoặc 1 iframe mới), và so code trong form với HTML trang thật trước khi lưu. Lọc `name=lap-mang-fpt` hiện đủ các trang trong 1 danh sách.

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
- Chuyển hướng nhiều trang 1 lượt: `await __r301([['slug-cu','slug-moi'],…])` (tools/light-tools.js, 26/12; ~6 giây/trang, tự kiểm, trang đích hỏng thì không ghi) → `__smSua([],['landing-<id>' hoặc 'blog-<id>'],nhãn)` gỡ khỏi sitemap → bỏ khỏi `data/trang.json`.

