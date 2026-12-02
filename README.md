# fptwifishop-modules
Module Light cho fptwifishop.vn

- `modules/<slug>/` – module (copN), dán bằng `__ghPut`
- `head/<slug>.html` – schema/head, dán bằng `__headFile`
- `tools/light-tools.js` – công cụ chạy trên trình duyệt
- `tools/lint.js` – kiểm lỗi trước khi dán: `node tools/lint.js` (GitHub Actions tự chạy mỗi lần push)
- `tools/gen.js` – sinh trang từ dữ liệu: `node tools/gen.js data/<slug>.json` → `modules/<slug>/` + `head/<slug>.html`
  - mẫu: `templates/<loại>/` (m*.html có `{{BODY}}`, `shared.json` = danh mục thiết bị, nút nhanh, FAQ chung)
  - sửa CSS/khung → sửa mẫu, sinh lại mọi trang cùng loại; sửa nội dung 1 trang → sửa `data/<slug>.json`
