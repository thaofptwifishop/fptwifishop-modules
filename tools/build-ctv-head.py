#!/usr/bin/env python3
# head/cong-tac-vien.html : breadcrumb + FAQPage + an footer cu cop14. Sua cau hoi o day thi sua ca module cop12.
import json
B='https://fptwifishop.vn'; U=B+'/cong-tac-vien'
F=[("Affiliate FPT Telecom là gì?","Affiliate FPT Telecom là chương trình tiếp thị liên kết giới thiệu dịch vụ Internet và Truyền hình FPT. Bạn chỉ cần chia sẻ link đăng ký dịch vụ tới khách hàng có nhu cầu. Khi khách hàng đăng ký và lắp đặt thành công, bạn sẽ nhận được hoa hồng theo chính sách của chương trình."),
("Tôi có cần kinh nghiệm bán hàng để tham gia không?","Không. Bất kỳ ai cũng có thể tham gia chương trình Affiliate FPT Telecom. Bạn chỉ cần tạo link giới thiệu và chia sẻ tới bạn bè, cộng đồng hoặc trên các kênh mạng xã hội."),
("Tham gia Affiliate cùng FPT Telecom có mất phí không?","Không. Chương trình Affiliate FPT Telecom hoàn toàn miễn phí tham gia. Bạn không cần đóng phí hay đặt cọc để trở thành cộng tác viên."),
("Đăng ký Affiliate cần chuẩn bị gì, bao lâu được duyệt?","Bạn cần CCCD, tài khoản ngân hàng chính chủ và kênh mạng xã hội hoặc website của mình để chia sẻ link. FPT xét duyệt hồ sơ tối đa 48 giờ làm việc và báo kết quả qua email."),
("Khi nào tôi sẽ nhận được hoa hồng?","FPT Telecom sẽ chi trả hoa hồng cho các đối tác vào ngày 10–15 hằng tháng. Hoa hồng được chuyển trực tiếp theo thông tin ngân hàng mà đối tác đã đăng ký. Mức tối thiểu để thanh toán là 200.000đ, chưa đủ thì được cộng dồn sang kỳ tiếp theo."),
("Hoa hồng được ghi nhận như thế nào?","Hoa hồng sẽ được ghi nhận khi khách hàng đăng ký và thanh toán dịch vụ thông qua link Affiliate mà bạn chia sẻ. Khi đơn hàng được xác nhận lắp đặt thành công, đơn đó sẽ được tính là đơn hàng hợp lệ và bạn sẽ nhận được hoa hồng theo chính sách của chương trình."),
("Vì sao hệ thống không hiển thị đơn hàng?","Hệ thống sẽ hiển thị đơn hàng khi có khách hàng đăng ký và thanh toán dịch vụ thông qua link Affiliate mà bạn chia sẻ. Khi đơn hàng được xác nhận lắp đặt thành công, đơn hàng sẽ được hiển thị trên hệ thống.")]
J=lambda o:'<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>\n'
C="https://schema.org"
s=J([{"@context":C,"@type":"WebPage","@id":U+"#webpage","url":U,"name":"Tuyển cộng tác viên FPT Telecom","inLanguage":"vi","isPartOf":{"@id":B+"/#website"},"about":{"@id":B+"/#organization"},"breadcrumb":{"@id":U+"#breadcrumb"}},
{"@context":C,"@type":"BreadcrumbList","@id":U+"#breadcrumb","itemListElement":[{"@type":"ListItem","position":1,"name":"Trang chủ","item":B+"/"},{"@type":"ListItem","position":2,"name":"Cộng tác viên FPT","item":U}]}])
s+=J({"@context":C,"@type":"FAQPage","@id":U+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in F]})
s+='<style>section[data-id="1076997"][data-id]{display:none}</style>\n'
open('head/cong-tac-vien.html','w').write(s)
