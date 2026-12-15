# fptwifishop-modules
Module Light cho fptwifishop.vn

- `modules/<slug>/` – module (copN), dán bằng `__ghPut`
- `head/<slug>.html` – schema/head, dán bằng `__headFile`
- `tools/light-tools.js` – công cụ chạy trên trình duyệt
- `tools/lay-module.py <slug> copXXX <file>` – lấy code 1 module từ trang thật vào repo
- `tools/lint.js` – kiểm lỗi trước khi dán: `node tools/lint.js` (GitHub Actions tự chạy mỗi lần push)
- `tools/quet-gia-fptvn.js` – quét giá fpt.vn theo từng phường/xã (chạy trên trang fpt.vn/internet/ca-nhan trong trình duyệt của Claude): `__qg.start('Đồng Nai')` → `__qg.run({wards:__qg.mau()})` (mẫu 2 phường + 2 xã; quét cả tỉnh `__qg.run()` chỉ cho TP.HCM cũ / Hà Nội) → `__qg.status()` / `__qg.loi()` / `__qg.groups()` / `__qg.json()`. Đọc 2 trang: /internet/ca-nhan (đa số gói) + /dang-ky-wifi (Sky F3, Combo Sky F1). Mã gói trả về giống `__bgf`. Kết quả lưu `data/gia-fptvn-<tinh>-<ngay>.json`
- `tools/gen.js` – sinh trang từ dữ liệu: `node tools/gen.js data/<slug>.json` → `modules/<slug>/` + `head/<slug>.html`
  - mẫu: `templates/<loại>/` (m*.html có `{{BODY}}`, `shared.json` = danh mục thiết bị, nút nhanh, FAQ chung)
  - sửa CSS/khung → sửa mẫu, sinh lại mọi trang cùng loại; sửa nội dung 1 trang → sửa `data/<slug>.json`

- Trang tỉnh mới: `python3 tools/tao-data.py <tinh> --nguon bgf.html --lap ...` dựng data (nhóm giá + vùng tỉnh cũ, CSV `data/convert_legacy_2025_simple.csv`) + bản nháp SEO (`tools/seo/nhap-seo.py`); light-tools `__headTinh` dán head + metatitle/mô tả
- Trang tỉnh: 1 lệnh sinh cả trang `python3 tools/tinh.py <tinh> [--nguon bgf.html] [--ten-cu csv]` (bài SEO `tools/seo/seo-tinh.py` đọc `seo` trong data; vì sao chọn/quy trình `templates/tinh/build_khung.py`); phiếu hỏi + quy trình `templates/tinh/HOI_TINH.md`; kiểm trang thật (chạy trên Mac): `python3 tools/trang-tinh.py <tinh>`; dán không bấm chuột: `__dang([...], SHA)` trong light-tools
- Trang tỉnh `/lap-mang-fpt-<tinh>`: `python3 templates/tinh/build.py data/tinh-<tinh>.json` → `modules/lap-mang-fpt-<tinh>/m1-bang-gia_copN.html` (bảng giá chọn phường + popup form ws1GeneralForm mẫu đã chốt; thẻ gói ở `templates/tinh/cards.json`)
  - Gói Sky An Tâm 7 tặng camera: `python3 templates/tinh/build_antam.py data/tinh-<tinh>.json` → `m2-an-tam_copN.html` (nội dung `templates/tinh/antam.json`, giá theo nhóm trong data, theo phường ở module bảng giá)
  - Hero H1 + schema head: `python3 templates/tinh/build_hero.py data/tinh-<tinh>.json` → `m0-hero_copN.html` + `head/lap-mang-fpt-<tinh>.html` (cần `mo_ta`, `khu_vuc_schema` trong data; FAQPage đọc từ bài SEO `m3-seo_copN.html`)
  - Gói Wi-Fi 7 (mẫu fpt.vn/internet-wifi-7-xgspon): `python3 templates/tinh/build_wifi7.py data/tinh-<tinh>.json` → `m5-wifi7_copN.html` (nội dung `templates/tinh/wifi7.json`; giá theo nhóm trong data, chạy `dong-bo-gia.py --ghi` trước; chỉ gắn ở tỉnh đã kiểm fpt.vn có bán)
  - Quy trình 3 bước: `templates/tinh/quy-trinh_copN.html` (dùng chung, dán thẳng)
  - Hàng "Thiết bị & camera" trước footer: `templates/tinh/thiet-bi_copN.html` (dùng chung, dán thẳng)
  - Form "Để lại số": `python3 templates/tinh/build_dls.py data/tinh-<tinh>.json` → `m4-de-lai-so_copN.html` (mẫu `templates/tinh/dls.*`; danh sách phường đọc từ module bảng giá trên cùng trang)
  - Đồng bộ giá từ /bang-gia-fpt: `python3 tools/dong-bo-gia.py data/tinh-<tinh>.json` (chỉ báo lệch) → thêm `--ghi` để cập nhật data (+ cards.json cho gói giá chung) → `build.py` → dán module bảng giá
  - Tìm phường theo tên cũ: `python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<tinh>.json "<Tỉnh mới>"` ghi `ten_cu` vào data (chạy trước build.py)

- Giá theo vị trí trên /lap-mang-fpt (cop1098): mã Google Ads `cq_loc` TP.HCM nằm sẵn trong module (`data/geo-phuong-hcm.json`); mã tỉnh khác trang tải `data/geo-vn.json` (jsDelivr, ghim SHA). Sau khi đổi giá/phường bất kỳ tỉnh: `python3 tools/build-geo-vn.py` → commit → `python3 tools/build-lmf-geo.py` → commit + push → `__dang([['modules/lap-mang-fpt/gia-theo-phuong_copN.html','cop1098']], SHA)`

- Bảng giá chung 34 tỉnh (trang không thuộc tỉnh nào): `bash tools/gia-chung.sh` → `modules/gia-chung/bang-gia_copN.html`, dán cop59 ở /internet-wifi-ca-nhan

## Dùng chung
- `data/chung.json` – sự thật đã chốt (phí hoà mạng, hotline, khuyến mãi, modem…) + mẫu chữ sai; `node tools/check-chung.js <file|thư mục>` báo chữ lệch (check-bai.js, tinh.py tự gọi)

## Tin tức
- Bài có giá: nguồn `tin-tuc/nguon/<slug>.html` với `{GIA:<MÃ>@<tinh>[/<phuong>]}`, `{BANG_GIA:<tinh>:<nhom>[:<phuong>]}` → `python3 tools/build-bai.py [slug]` → `tin-tuc/bai/<slug>.html`
- Danh sách mọi trang: `data/trang.json` ← `bash tools/lay-trang.sh > trang-quet.tsv` (chạy trên Mac) → `python3 tools/trang.py tao trang-quet.tsv`; kiểm trùng chủ đề: `python3 tools/trang.py kiem "<từ khoá>"`.
- Đồng bộ giá (mọi tỉnh + mọi bài): `python3 tools/dong-bo-tat-ca.py --nguon bgf.html --play lfp.html --lmf lmf.html` → in danh sách trang/bài cần dán lại
- `tin-tuc/QUY_TAC.md` – quy tắc viết bài; `tin-tuc/danh-sach.json` – tiêu đề, mô tả, URL từng bài; `tin-tuc/bai/<slug>.html` – nội dung dán vào Light
- `node tools/check-bai.js [file]` – chấm bài (không tham số: chấm hết)
- `node tools/lighthouse.js <báo cáo 1> [báo cáo 2]` – tóm tắt báo cáo Lighthouse, so lỗi giữa 2 lần
