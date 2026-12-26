# QUY TRÌNH CẬP NHẬT GIÁ /bang-gia-fpt (API, từ 02/12/2026)

Thao gửi giá / ảnh / cấu hình (chat / ảnh / Excel / câu ngắn) → Claude mở trình sửa EditViewLight?url=bang-gia-fpt (trình duyệt Claude), nạp light-tools, gọi lệnh, đưa bảng trước→sau, rồi `await __bgfSave()`.
Chỉ đổi đúng ô được gọi – phần Thao sửa tay giữ nguyên.

## ⚠️ SAU MỖI LẦN `__bgfSave()` (Claude TỰ làm, không chờ Thao nhắc)
Giá trên /bang-gia-fpt đổi → mọi trang có giá phải theo: 34 trang tỉnh, /lap-mang-fpt (trang chạy Ads), bảng giá chung, 4 trang gói, Wi-Fi 7, /dang-ky-online, /bao-gia-internet-fpt, khuyến mãi, trang chủ, bài tin tức. 1 lệnh lo hết:
1. Mac: `bash bai.sh gia` (6 giây) → tải `tam/bgf.html`, `lfp.html`, `lmf.html`, in tỉnh nào lệch. "KHÔNG LỆCH" → dừng.
2. Đưa 3 file vào phiên làm việc → `python3 tools/dong-bo-tat-ca.py --nguon bgf.html --play lfp.html --lmf lmf.html` (~15 giây, repo phải sạch): ghi data, sinh lại mọi trang + bài, đẩy 1 lần, in lệnh dán. Trang chỉ đổi code thì báo riêng, không phải dán.
3. Tab `EditViewLight?url=thu-repo`: chạy `__dangNhieu(…)` in sẵn, lặp `__dangCho()` tới khi `xong:true`; có `__headNhieu` thì chạy tiếp. Tab ManageProduct?type=blog: `__baiDanNhieu(…)`.
4. Mac: `bash bai.sh lech` → còn dòng CU là chưa dán, LA là ai đó sửa tay trên web (đọc trước khi đè).
Ô giá Thao muốn giữ khác bảng giá: `data/dong-bo-giu.json` (`tinh`), khối khoan dán (`khoi`), bài không dán (`bai`).
Kết thúc: báo Thao trang nào đã dán, nơi nào "không đổi", nhắc kiểm giá trên mẫu quảng cáo.

## Nạp công cụ (mỗi lần mở trình sửa)
c=await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/light-tools.js')).text(); localStorage.setItem('__lt',c); eval(c)

## Sao lưu (trước MỌI lần sửa)
`__bgfBk()` → lưu html + giá + tỉnh vào localStorage `__bgf_bk_<ngày><chữ>` (tự lấy chữ kế tiếp), trả {key}. Ghi key vào KE_HOACH.

## Kiểm chéo API (rút kinh nghiệm 10/12 – N57 sai)
- API có thể lệch trang fpt.vn: N57 (24 phường BD cũ) API 265k, trang 195k; Giga lẻ Vũng Tàu API còn giá cũ dù ngưng bán.
- Nhóm MỚI tách hoặc giá nhảy lớn (≥ 20k) → trước khi lưu, kiểm 2 điểm trên trang fpt.vn/internet/ca-nhan bằng `__qg` (SHA 18291dd): `await __qg.start('<Tỉnh>')`, `__qg.run({pages:['ca-nhan'],wards:[...]})` (không trả Promise → chờ ~10s/điểm), đọc `__qg.groups()`. Lệch → theo trang, không theo API.
- Trang ca-nhan KHÔNG hiện Giga lẻ, Sky F2 → Giga lẻ hỏi Thao (đang bán dạng combo là chính).
- Gọi API tay: `data` là mảng; tỉnh/phường dùng `.text`, `.id`; giá gói ở `x.price.price`. HCM province_id 8.

## Ô trống khác "-"
Nhóm phường/xã riêng: ô TRỐNG = lấy giá nhóm tỉnh (vd Vũng Tàu sẽ hiện Giga N9). Gói không bán → luôn `'-'`.

## Xem (ít token)
- __bgf('export')            → bảng giá TSV: Mã gói × Toàn quốc / N1..N12
- __bgf('export','nhom')     → mã nhóm, tên, số tỉnh
- __bgf('export','tinh')     → tỉnh, nhóm, đã duyệt (x), số phường/xã
- __bgf('export','rieng','ho-chi-minh') → giá riêng phường/xã của 1 tỉnh

## Sửa
- Giá: __bgf('set','SKY F1','N9','210k')   ('' = bỏ giá; 'all' / 'Toàn quốc' = giá toàn quốc)
- Nhiều giá 1 lần: __bgf('set',[['GIGA','N12','200000'],['SKY','N12','215k']])
- Nhóm: __bgf('group','N12','HCM xã ngoại thành')   (có thì đổi tên, chưa có thì thêm)
- Tỉnh: __bgf('province','dong-nai','N6',true)   (nhóm; true = đã duyệt, false = chưa duyệt; bỏ trống = giữ)
- Giá riêng phường/xã: __bgf('wards','ho-chi-minh','N12',['Phường Bến Cát','Xã Bàu Bàng'],'set')
  'set' = thay danh sách · 'add' = thêm · 'del' = bỏ. Tên gõ không dấu / bỏ chữ Phường/Xã vẫn nhận.
  Phường/xã đang ở giá riêng khác của tỉnh sẽ tự chuyển sang nhóm mới; giá riêng rỗng tự xoá.
  Sai tên → báo "khongThay", không sửa gì.
- Ảnh / cấu hình gói: __bgf('card','SKY',{img:'/Files/224/tin-tuc/bang-gia-sky.webp',alt:'...',feats:['dòng 1','dòng 2']})  (thêm được name, tagline, badge, unit, down, up; nhiều gói: __bgf('card',[[goi,{...}],...]))
- LƯU: chọn module (bấm vào module) → await __bgfSave(). Khi gửi Thao bảng trước–sau thì hỏi luôn "lưu lên trang không?" (lệnh lưu cần Thao đồng ý rõ ràng).   — __save() thường KHÔNG giữ thay đổi từ API (đã thử 02/12).

## Sửa code module mà GIỮ dữ liệu
await __ghSwap('cop422','modules/bang-gia-fpt/m1-bang-gia_copN.html','<SHA>',{blob:'8 ký tự',dry:1}) → bỏ dry để dán (chỉ thay <style> + <script>, tự đổi copN, tự lưu). Sau đó tải lại trình sửa.
KHÔNG dùng __ghPut cho trang này (đè mất giá Thao nhập). Bản lưu dự phòng trước khi dán: localStorage '__bgf_bak_0212' (trình duyệt Claude).

## QUÉT GIÁ TRÊN MAC – Thao tự chạy (từ 13/12, cách CHÍNH)
Thư mục Mac: `Desktop/viet bai tin tuc/quet-gia/` (bản sao `tools/quet-gia.js` + `tools/quet-gia-bo-qua.json`). Node có sẵn trên Mac.
- Thao: mở Terminal → `cd ~/Desktop/"viet bai tin tuc"/quet-gia` → `node quet-gia.js "Phú Thọ"` (nhiều tỉnh: thêm tên; cả 34 tỉnh: `node quet-gia.js --tat-ca`, ~1,5–2 giờ). Ngắt giữa chừng → chạy lại lệnh, quét tiếp. Xong nhắn "đã quét xong".
- Kết quả: `ket-qua-gia/<tinh>.json` (đủ giá mọi phường), `<tinh>.truoc.json` (lần trước), `ket-qua-gia/BAO-CAO.txt` (chỉ chỗ lệch với /bang-gia-fpt + đổi so với lần trước).
- Claude: CHỈ đọc BAO-CAO.txt (qua thư mục Mac). Dòng ⚠ → kiểm trước bằng 1 lệnh trên Mac: `bash bai.sh soi "Tỉnh" "phường, xã" "MÃ GÓI, MÃ GÓI"` (giá bảng | fpt.vn | link AM, vài dòng, không mở trình duyệt; bỏ trống phường = 1 nơi đại diện mỗi nhóm, bỏ trống gói = chỉ in gói lệch). Chỉ mở trang fpt.vn khi 2 giá vẫn khác nhau. Cần danh sách phường để sửa nhóm → đọc <tinh>.json bằng script nhỏ, không in cả file. Rồi __bgf như cũ → bảng trước/sau → Thao đồng ý → __bgfSave → đồng bộ giá.
- Lệch đã biết, không báo lại: `quet-gia-bo-qua.json` ({tinh, goi hoặc "*", api?, phuong?, ghi_chu}). Claude thêm khi Thao chốt "theo trang, bỏ qua". Sửa script → nhớ chép lại bản mới vào thư mục Mac.
  - Từ 13/12: quy tắc theo phường/gói phải GHIM giá API (`api`: số, hoặc {gói: giá} cho goi "*") → API đổi giá thì báo lệch lại. `loai`: thuong | triple | ca-hai (mặc định thuong; quet-triple chỉ dùng triple/ca-hai). Báo cáo ghi "bo qua theo quy tac: #n …: số dòng" và cuối báo cáo liệt kê quy tắc KHÔNG trúng dòng nào → xem lại, xoá nếu hết cần. Quy tắc bang_trong (Sky An Tâm 7, Giga lẻ) không ghim: ô bảng trống, giá API không dùng.
- Tuỳ chọn: `--bao-cao` (làm lại báo cáo, không quét), `--lai` (quét lại từ đầu), `--song 2` (số lần gọi cùng lúc, 1–4), `--nguon bgf.html`.
- Gói Triple: `node quet-triple.js "Tỉnh"` / `--tat-ca` (tự lấy CSRF + cookie từ fpt.vn/shop, SaleTeamId 31 = giá AM) → `ket-qua-gia/<tinh>.triple.json` + `BAO-CAO-TRIPLE.txt`. Thử 13/12: Quảng Ninh khớp; HCM lệch N15 Triple Giga F1 250→260. api-triple-fptvn.js (trình duyệt) chỉ còn dự phòng.

## QUÉT BẰNG API TRONG TRÌNH DUYỆT (09/12 – dự phòng)
Trình duyệt Claude mở https://fpt.vn/internet/ca-nhan, nạp: c=await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/api-gia-fptvn.js')).text(); eval(c)
1. `await __ag.run('Tên tỉnh như fpt.vn')` → chạy nền, MỌI phường + xã (không cần xã mẫu), nghỉ 1s/lần, tự thử lại, checkpoint localStorage `__ag_<Tỉnh>` (dừng giữa chừng → run lại quét tiếp).
2. Chờ ≈ số phường/xã × 1,2 giây (148 ≈ 3 phút) → `s=__ag.status(); s.busy?s:[s.xong,s.loi,__ag.bang()]` (1 lệnh, bảng gọn, nhóm 2+ chỉ in gói khác nhóm 1).
3. Gửi Thao duyệt → __bgf như cũ. Data repo: `__ag.data()` (gọn: giá theo nhóm + mã phường).
- API: POST apis.fpt.vn/ecp/public/v1/locations/provinces/list `{}`, …/wards/list `{location_id,page_size:1000}`, …/v1.1/packages/list `{location:{province_id,ward_id},page_size:100}` (KHÔNG truyền package_ids – sẽ thiếu Meta, Combo Sky F1). Header client-id: fptvn.
- Mã gói API → mã /bang-gia-fpt ở bảng MAP trong script. Gói có dấu "+" = API có nhưng /bang-gia-fpt chưa có cột (Meta F2, Combo SpeedX2/X10, Combo Lux 800, An Tâm 7) – chỉ để tham khảo.
- SKY F3 thường KHÔNG có trong API → script suy `~` = giá Sky F3 An Tâm 7 − (Sky F2 An Tâm 7 − Sky F2). Kiểm 09/12: Phú Thọ ~245, Quảng Ninh ~255 = đúng giá quét trang dang-ky-wifi.
- Kiểm 09/12: Phú Thọ 148/148, Quảng Ninh 54/54 khớp giá đã duyệt N46/N43. API có "Combo Meta F1 V.VIP (có box)" 359k (trước đây ẩn vì trang ca-nhan không hiện) → hỏi Thao. Quảng Ninh: 3 xã Bình Liêu, Hoành Mô, Lục Hồn có Giga 190k / Giga F1 210k (quét mẫu cũ bỏ sót).
- File Excel ChatGPT (fpt_prices_all_wards, 09/12): đủ 3.277 phường/xã nhưng thiếu tên phường + thiếu Meta, Combo Sky F1, Giga F1… → không dùng.

## QUÉT GÓI TRIPLE TẶNG CAM (từ 11/12) – tools/api-triple-fptvn.js
Gói Triple (Internet + FPT Play V.VIP + 1 Camera + Cloud An Tâm 7) KHÔNG có trong API apis.fpt.vn ở trên. Giá lấy theo link AM fpt.vn/sale/thaodd3-16.
Trình duyệt Claude mở 1 trang fpt.vn/shop/... (cần CSRF của trang), nạp: c=await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/api-triple-fptvn.js')).text(); eval(c)
1. `await __tr.tinh()` xem tên/id tỉnh (id hệ selfservice: HCM 8 gồm cả BD cũ #65 + BR-VT cũ #64). Muốn lấy danh sách gói mới: mở /dang-ky-wifi qua link AM → `__tr.slugs()`.
2. `await __tr.run('Tên tỉnh')` → nền, mọi phường/xã × mọi gói, 0,3s/lần, checkpoint localStorage `__tr_<Tỉnh>`. HCM 167 × 4 ≈ 6 phút.
3. `__tr.status()` → xong thì `__tr.bang()`; data repo `__tr.data()` → data/gia-fptvn-triple-<tinh>-<dd-mm>.json.
- API: POST fpt.vn/shop/api/selfservice/package/get-by-route `{SaleTeamId, LocationId, DistrictId, WardId, BuildingId:0, RouteName:<slug>}`; phường: …/v2/location/get-district `{LocationId}`.
- SaleTeamId 31 = giá AM (khớp trang). Mặc định web 29 → cao hơn 25k (chính sách khác). Giá 0 / "-" = gói không bán ở phường đó.

## (CŨ) Ít token khi quét (rút kinh nghiệm 09/12, lô 4 tỉnh)
- Chạy 2 lượt, không để dang-ky-wifi quét mọi điểm (chậm gấp đôi, gây "lỗi city" giả):
  1) `__qg.run({pages:['ca-nhan'],wards:W})` (W = mọi phường + xã mẫu)
  2) xong thì `__qg.run({pages:['dang-ky-wifi'],wards:W.slice(0,3)})` (Combo Sky F1, Sky F3 lấy từ trang này).
- Xã mẫu: `__qg.mau()` chỉ ra 2 xã, có khi cùng 1 tỉnh cũ (Gia Lai) → tỉnh sáp nhập tự thêm 2 xã của tỉnh cũ kia ngay lượt đầu.
- Chờ: ~15 giây/điểm/trang → `sleep` 1 lần đủ lâu (vd 16 điểm ≈ 4–5 phút) rồi mới hỏi status, không hỏi dồn.
- Đọc kết quả 1 lệnh: `s=__qg.status(); s.busy?s:{loi:__qg.loi().filter(x=>!/chưa quét/.test(x)),g:__qg.groups()}` (KHÔNG in __qg.loi() thô: ~180 dòng "chưa quét").
- Nhóm chỉ khác vì thiếu gói + có "lỗi city" ở dang-ky-wifi = lỗi đọc → coi như cùng giá, không quét lại.
- Lưu data repo: KHÔNG in __qg.json() ra chat (11–14 KB/tỉnh). Lưu localStorage `__qg_<tinh>`, file repo viết gọn bằng python từ bảng groups (giá + danh sách phường).
- `__qg.start` báo "no location dialog" → `__qg.stop()`, tải lại trang, nạp lại script rồi start (đừng chạy run khi start lỗi – nó quét lại tỉnh cũ).
- Lưu /bang-gia-fpt: in bảng kiểm chỉ các cột nhóm mới (cắt cột theo chỉ số), không in cả export 37 cột. Chọn module trước __bgfSave: click thật vào vùng module bên phải (vd toạ độ 760,140 khung 800 rộng), tránh khung Quản trị bảng giá bên trái.
- Lô 4 tỉnh ≈ 1 giờ quét → gần ngưỡng fpt.vn chặn; quét nối tiếp, mỗi lô nghỉ ~30 phút.

## Quét giá fpt.vn tự động (từ 03/12/2026) – tools/quet-gia-fptvn.js
Thao nói "quét giá tỉnh X" → Claude:
1. Mở fpt.vn/internet/ca-nhan (trình duyệt Claude), nạp script theo SHA:
   c=await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/<SHA>/tools/quet-gia-fptvn.js  (bản chạy được: 18291dd)')).text(); eval(c)
2. await __qg.start('Tên tỉnh đúng như trên fpt.vn') → số phường/xã
3. __qg.run() chạy nền (dừng: __qg.stop(); quét lại mà đọc trống/ít gói hơn thì giữ kết quả cũ – từ 18291dd) (~15 giây/phường cho cả 2 trang; tự thử lại 3 lần phường lỗi/thiếu gói). Theo dõi: __qg.status()
4. Xong: __qg.loi() (còn lỗi thì kiểm tay), __qg.groups() → bảng nhóm giá + danh sách phường mỗi nhóm
5. Gửi Thao bảng nhóm để duyệt → tạo/sửa nhóm trên /bang-gia-fpt bằng __bgf (nhóm đông nhất = giá tỉnh, nhóm khác = giá riêng phường/xã) → sao lưu trước → __bgfSave
6. Lưu __qg.json() vào repo data/gia-fptvn-<tinh>-<ngay>.json
Lưu ý: script dựa vào giao diện fpt.vn – fpt.vn đổi giao diện thì phải sửa script. Không có API giá; script chọn phường trên trang rồi đọc giá khách thấy.
- Giới hạn fpt.vn (03/12 14:30): sau ~1 giờ quét liên tục (~400 lần tải trang), trang /internet/ca-nhan ngừng hiện giá cho MỌI phường (kể cả phường trước đó chạy được), trang /dang-ky-wifi vẫn chạy. Có thể fpt.vn tạm chặn. Script nay nghỉ 2 giây giữa mỗi phường và tự dừng khi 4 phường liền không có giá. Mỗi lần nên quét 1 tỉnh rồi nghỉ.
- QUY TẮC GIÁ (Thao chốt 03/12 14:17, sửa 03/12 15:00 sau Tây Ninh): chỉ TP.HCM cũ có giá khác theo phường nội/ngoại thành. Các tỉnh khác: XÃ cùng 1 giá → quét mẫu 2 xã; PHƯỜNG có thể khác nhau (Tây Ninh: 6/14 phường SKY 200k thay vì 190k) → QUÉT ĐỦ MỌI PHƯỜNG. Lệnh: __qg.run({wards:[...__qg.wards.map(w=>w.name||w).filter(n=>/^Phường/.test(n)), ...__qg.mau().filter(n=>!/^Phường/.test(n))]}). Nhóm đông nhất = giá tỉnh, nhóm khác = giá riêng phường. HÀ NỘI: kiểm kỹ cả xã – làm sau.

## QUÉT GIÁ KM FTEL30 (từ 14/12) – tools/quet-ftel30.js
Link AM fpt.vn/sale/thaodd3-21 → fpt.vn/ftel30 (giảm 30% cước 3 tháng đầu hoặc 30K FGold, đến 31/01/2027, xem data/chung.json dot_khuyen_mai).
- Mac: `cd ~/Desktop/"viet bai tin tuc"/quet-gia` → `node quet-ftel30.js "Đồng Nai"` / `--tat-ca` / `--bao-cao`. Danh sách gói tự đọc từ link `-ftel30` trên fpt.vn/ftel30.
- Cùng API get-by-route như Triple, RouteName = slug có đuôi `-ftel30`. Mỗi gói/phường: [giá gốc DataCms.price, giá 3 tháng đầu RealMonth, phí thiết bị ProductPrice]. HasPolicy=false → "khong giam".
- Kết quả `ket-qua-gia/<tinh>.ftel30.json` + `BAO-CAO-FTEL30.txt` (giá theo tỉnh, phường lệch, so với lần trước). /bang-gia-fpt chưa có cột FTEL30 → báo cáo không so với bảng.
- ⚠ = giá giảm khác giá gốc × 70% (14/12 Lai Châu: An Tâm camera 240→161 = 230×70%; giá gốc trên thẻ khác giá tính giảm).

## KHUYẾN MÃI TRÊN BẢNG GIÁ (từ 14/12) – dùng lại cho mọi đợt KM
1. Khai báo: `data/chung.json` → `dot_khuyen_mai[]` có `bang_gia` (phan_tram, so_thang, goi {mã bảng: slug fpt.vn}, nhan, ghi_chu, an_dong, tieu_de {cu, moi}, quet). Đợt mới chỉ thêm 1 mục, không sửa code.
2. Thao quét trên Mac: `node quet-km.js <MA> --tat-ca` (chỉ quét các gói trong `goi`, nhanh). FTEL30 có sẵn file quet-ftel30 → chỉ cần `node quet-km.js FTEL30 --bao-cao`.
   → `ket-qua-gia/km-<ma>.json` (nhóm giá /bang-gia-fpt nào được giảm gói nào) + `BAO-CAO-KM-<MA>.txt` (⚠ = nhóm chỉ giảm 1 phần / giá giảm ≠ giá bảng × (100−%) → mặc định KHÔNG hiện, hỏi Thao).
3. Claude chép km-<ma>.json vào `data/`, build module (`tools/km.py` gắn khối `templates/km/` vào module): /lap-mang-fpt = `python3 tools/build-lmf-geo.py` (cop1098 gọi `fptKM.run(nhóm)` mỗi khi đổi vị trí). Trang tỉnh = `templates/tinh/build.py` tự gắn (lmt render gọi `fptKM.run`) → dán `m1-bang-gia` 34 trang. Trang chủ = `python3 tools/km-trang-chu.py` → `__kmPut('cop284','modules/trang-chu/km-combo_cop284.html',SHA)` tại EditViewLight?url= (chỉ thay khối KM cuối module Combo, mặc định N12).
- Dán 34 tỉnh bằng trình duyệt: mỗi tỉnh 1 lượt (navigate → nạp light-tools → __dang chạy nền → chờ ~30s → đọc __r); gộp nhiều tỉnh 1 lượt hay bị treo 50s.
- Hiển thị: nhãn "<MA> <nhan>", giá gốc gạch, giá giảm = giá bảng × (100−%) làm tròn 100đ, ghi chú "x tháng đầu, sau đó…", ẩn dòng chứa `an_dong` (FTEL30: camera – khách chọn 1 trong 2), đổi câu tiêu đề `cu`→`moi`, thẻ không KM được chèn khoảng trống ẩn để giá thẳng hàng (máy tính).
- Ngoài khoảng `tu`–`den` (giờ VN) tự về giá thường, không cần gỡ. Không chạy trong trình sửa Light (không lưu nhầm). Hai KM cùng 1 gói → lấy đợt hết hạn sớm hơn.
- Test 14/12 (dữ liệu HCM): N12/N9/N14… giảm cả 3 Combo; N13 (43 phường nội thành) Giga không giảm, Sky 269→188,3, Meta 369→258,3; giả ngày 01/02/2027 → về giá thường.
