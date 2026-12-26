# fptwifishop-modules
Module Light cho fptwifishop.vn. Làm việc gì, đọc file nào: `BAT_DAU.md`. File này chỉ là bản đồ repo.

## Kiểm và đẩy
- `python3 tools/kiem.py [nhanh]` – kiểm cả repo trước khi đẩy: cú pháp, JSON, lint, chữ gọn, mọi bài, ladypage, luật trả trước/sau, sinh lại mọi trang rồi so (`nhanh` = bỏ bước cuối). GitHub Actions tự chạy mỗi lần đẩy
- `node tools/lint.js [file]` – lỗi code module · `node tools/check-chung.js <file|thư mục>` – chữ lệch với `data/chung.json`
- `python3 tools/web-lech.py` (Mac: `bash bai.sh lech`) – trang và bài đang chạy so với repo: OK / CU (chưa dán, in lệnh) / LA (sửa tay trên web, đọc trước khi đè) / GIU (chờ Thao)
- `python3 tools/thu-light.py` – chạy thử light-tools.js, lp.js, seo/trang.js trên máy chủ Light giả

## Dán lên web (tab EditViewLight?url=thu-repo, không bấm chuột)
- `tools/light-tools.js`: `__dangNhieu([[slug,[[file,cop]…]]…],SHA)` + `__dangCho()` nhiều trang 1 lệnh · `__headNhieu([[slug,file]…],SHA)` schema head · `__dang([...],SHA)` 1 trang · `__ghSwap` chỉ thay style + script (/bang-gia-fpt) · bài tin: `__baiDang`, `__baiDanNhieu`
- `tools/va.js` sửa vài chữ, vài dòng CSS trong khối chỉ có trên Light (`__va`) · `__r301([[cũ,mới]…])` chuyển hướng (light-tools.js)
- `tools/lp.js` tạo trang landing mới · `tools/seo/trang.js` đổi title, mô tả, robots nhiều trang
- `modules/<slug>/` code module (viết `copN`, máy tự đổi khi dán) · `head/<slug>.html` schema
- `tools/lay-module.py <slug> copXXX <file>` – lấy code 1 module từ trang thật vào repo

## Dữ liệu chung (sửa ở đây, đừng sửa trong trang)
- `data/chung.json` sự thật đã chốt (phí hoà mạng, hotline, khuyến mãi, modem, giá sàn…) + mẫu chữ sai · `data/tinh-<tinh>.json` giá từng tỉnh · `data/dong-bo-giu.json` quyết định giữ giá / khoan dán của Thao · `data/km-ftel30.json` nhóm được giảm 30%
- `data/trang.json` mọi trang của site ← `bash tools/lay-trang.sh > trang-quet.tsv` (Mac) → `python3 tools/trang.py tao trang-quet.tsv`; trùng chủ đề: `python3 tools/trang.py kiem "<từ khoá>"` · `data/ladypage.json` id, khối, robots trang landing
- `tools/ngay.py` – `dateModified` chỉ đổi khi chữ hoặc giá đổi; phân biệt đổi chữ/giá với đổi code

## Đổi giá
1 lệnh cho mọi trang + bài: `bang-gia/QUY_TRINH_GIA.md` mục đầu (`bash bai.sh gia` → `python3 tools/dong-bo-tat-ca.py …`). Chỉ sửa data, khuyến mãi (không từ /bang-gia-fpt): `python3 tools/dong-bo-trang.py` (`--thu` = xem trước).
- Quét giá fpt.vn: Mac `quet-gia/` (`tools/quet-gia.js`, `quet-triple.js`; soi nhanh vài phường: `bash bai.sh soi`, `quet-ftel30.js`, `quet-km.js`), cách dùng `bang-gia/QUY_TRINH_GIA.md`

## Ladypage
`LADYPAGE.md`. Chữ ở `ladypage/<slug>.txt` → `python3 tools/lp.py` (viet, xem, xong, ghi, mo) → `modules/<slug>/` + `head/<slug>.html`. Khối: `tools/lp_khoi.py` + `templates/goi/`. Xem thử + kiểm giao diện 5 khổ màn hình cho mọi trang trong repo: `python3 tools/xem-thu.py <slug>`.

## Trang tỉnh /lap-mang-fpt-<tinh>
`templates/tinh/TOM_TAT.md`. 1 lệnh sinh cả trang: `python3 tools/tinh.py <tinh> [--nguon bgf.html] [--ten-cu csv]`; kiểm trang thật (Mac): `python3 tools/trang-tinh.py <tinh>`; tỉnh mới: `python3 tools/tao-data.py <tinh> --nguon bgf.html --lap …` (phiếu hỏi `HOI_TINH.md`).
- m0-hero + head `build_hero.py` (cần `mo_ta`, `khu_vuc_schema`; FAQPage đọc từ `m3-seo`) · m1-bang-gia `build.py` (thẻ gói `cards.json`) · m2-an-tam `build_antam.py` (`antam.json`) · m3-seo `tools/seo/seo-tinh.py` (`seo` trong data) · m4-de-lai-so `build_dls.py` (`dls.*`, phường đọc từ m1) · m5-wifi7 `build_wifi7.py` (`wifi7.json`, chỉ gắn tỉnh fpt.vn có bán) · m6-triple `build_antam.py --cfg triple.json` · dùng chung, dán thẳng: `quy-trinh_copN.html`, `thiet-bi_copN.html`
- Tìm phường theo tên cũ: `python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<tinh>.json "<Tỉnh mới>"` ghi `ten_cu` (chạy trước build.py)
- Giá theo vị trí ở /lap-mang-fpt (cop1098): mã Google Ads `cq_loc` TP.HCM nằm sẵn trong module (`data/geo-phuong-hcm.json`), tỉnh khác tải `data/geo-vn.json` (jsDelivr, ghim SHA ở `data/geo-vn.sha`)
- Bảng giá chung 34 tỉnh: `templates/gia-chung/build.py` → cop59 ở /internet-wifi-ca-nhan (4 trang dùng chung)

## Trang sản phẩm
`node tools/gen.js data/<slug>.json` → `modules/<slug>/` + `head/<slug>.html`; mẫu `templates/<loại>/` (m*.html có `{{BODY}}`, `shared.json` = danh mục thiết bị, nút nhanh, FAQ chung). Sửa khung → sửa mẫu, sinh lại; sửa nội dung → sửa `data/<slug>.json`.

## Tin tức
`tin-tuc/QUY_TAC.md`, làm bằng `python3 tools/bai.py` (chữ gọn). Nguồn `tin-tuc/nguon/<slug>.html` (thẻ giá `{GIA:…}`, `{THE_GOI:…}`, `{BANG_GIA:…}`) → `python3 tools/build-bai.py [slug]` → `tin-tuc/bai/<slug>.html`; tiêu đề, mô tả `tin-tuc/danh-sach.json`.
- `node tools/check-bai.js [file]` chấm bài · `node tools/lighthouse.js <báo cáo 1> [báo cáo 2]` tóm tắt báo cáo Lighthouse
