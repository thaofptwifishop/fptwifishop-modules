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
- Đang dùng chung: footer cop290 (1192274, gốc ở trang chủ) 34 tỉnh; banner cop566 (1194369, gốc ở Cà Mau) → An Giang. ĐỪNG xoá bản gốc.
- Gom được tiếp (giống hệt, cùng vị trí ở 34 tỉnh): popup IP FPT, Zalo chào, GA4 cuộn nhanh, Thiết bị & camera, Bé AI, popup Zalo, popup Gọi, nút nổi, thanh mobile.
- 👁 Ô "Tự động chia sẻ Module này khi thêm trang mới": có thể gắn vào MỌI loại trang mới → thử trước khi bật.

## Trang quản trị
| Trang | Ghi chú |
|---|---|
| 👁 `/Light1ScanSEO/ManageScanSEO` | Quét lỗi SEO cả website (link hỏng, H1, ảnh nặng, ALT, ngoài sitemap). Kết quả đang có là lần quét 14/10/2026 = cũ, phải quét lại mới dùng |
| ✅ `/Light1Sitemap/CreateSiteMap` | 2 sitemap: sitemap.xml (id 811), sitemap-thang-12.xml (id 863). Cách làm: mục "Sitemap + noindex" bên dưới |
| 👁 `/Light1Redirect/ManageRedirect` | Chuyển hướng: URL gốc → trỏ đến |
| 👁 `/Light1PostToOther/HubPostOther` | Tự đăng bài lên Facebook, cần đăng nhập Facebook + Light duyệt lần đầu |
| ❌ `/Light1SchemaMarkup/ViewSchemaMarkup` | Mình đã có schema riêng ở head |
| ❌ `/Light1SetUp/GeneralSetUp` | Affiliate, email form, tin đăng – không liên quan làm trang |

## Sitemap + noindex (✅ 15/12)
- Thêm/gỡ trang: `/Light1Sitemap/AddPageToSitemap?sitemapID=<811|863>&categoryID=0` hiện đủ trang đang có → bấm `.mn1AddPageToSitemapBtn` ở dòng của trang → kiểm `.mn1StringPageID` (danh sách "landing-<id>,productlist-<id>") mất/thêm đúng trang → LƯU (`.mn1SaveAddPageToSitemap`). Trang chủ có nút riêng `.mn1AddHomePageToSitemap` (ghi ngay).
- Noindex: `/Light1Category/ManageCategory?type=landing&name=<tên>` (danh mục sản phẩm: type=productlist) → Sửa → `#Robots` = noindex,follow → Cập nhật. Đổi xong so lại title: tên có `<br>` cuối thì Light chèn chữ "<br>" vào title (gặp ở backup-2, đã sửa).
- Đã gỡ 14 trang: backup, backup-2, 05-5-25-trang-chu, coppy-bang-gia-binh-duong, demo-module, test, wifi, thank-you (8 trang này đổi noindex); thu-repo, thu-nghiem-dang-ky-form-moi, hi-phone-demo, bang-gia-fpt, mo-hinh-nha (vốn noindex); camera-fpt (đã chuyển hướng). Thêm trang chủ vào sitemap-thang-12.
- Chờ Thao quyết: vong-xoay, vong-xoay-moi (ít nội dung); landing cũ internet-gia-dinh, internet-gia-dinh-tang-mesh, lap-wifi-binh-duong, dang-ky-wifi-fpt, ca-nhan, gia-dinh, internet-truyen-hinh, internet-cho-game-thu; mo-hinh-nha có mở index không. Xem số liệu Google trước: 5 trang dang-ky-lap-mang-fpt-<kien-giang|dong-thap|soc-trang|tien-giang|can-tho>.

Biết thêm gì về công cụ Light → sửa thẳng vào file này, không ghi chỗ khác.
