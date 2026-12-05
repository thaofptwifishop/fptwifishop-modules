import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(R, 'modules/lap-mang-fpt-dong-nai/m3-seo_copN.html'), encoding='utf-8').read()
STYLE = src[src.find('<style>'):src.find('</style>') + 8]
SCRIPT = src[src.find('<script'):]
TEL = '<a class="smseo__link ws1Link" href="tel:0933000870">0933 000 870</a>'


def h3(t): return '<h3 class="smseo__subtitle ws1Name">%s</h3>' % t
def p(t): return '<p class="smseo__text">%s</p>' % t.replace('{TEL}', TEL)
def faq(q, a): return '<div class="smseo__faq"><h4 class="smseo__q ws1Name">%s</h4><p class="smseo__a">%s</p></div>' % (q, a.replace('{TEL}', TEL))


def table(rows):
    tr = ''.join('<tr class="smseo__tr"><td class="smseo__td">%s</td><td class="smseo__tdwide">%s</td><td class="smseo__td">%s</td><td class="smseo__td">%s</td></tr>' % r for r in rows)
    return ('<div class="smseo__tablewrap"><div class="lp1-lighteditor__ex__table le1tblcontent"><table class="smseo__table le1tbl crle1tbl"><thead><tr class="smseo__tr">'
            '<th class="smseo__th">Gói cước</th><th class="smseo__thwide">Phù hợp</th><th class="smseo__th">Lâm Đồng cũ, Bình Thuận cũ</th><th class="smseo__th">Đắk Nông cũ</th>'
            '</tr></thead><tbody>%s</tbody></table></div></div>') % tr


body = ''.join([
    '<h2 class="smseo__title ws1Name">Lắp mạng FPT Lâm Đồng: bảng giá theo phường, xã và cách đăng ký</h2>',
    '<div class="smseo__answer"><p class="smseo__answer-text ws1Des"><strong>Tóm tắt nhanh:</strong> Lắp mạng FPT ở Lâm Đồng (gồm cả Bình Thuận cũ và Đắk Nông cũ) có gói Internet Sky từ 190.000đ/tháng, Combo Sky V.VIP 239.000đ/tháng. Giá khác nhau giữa 3 vùng và ở một số phường trung tâm, nên cần chọn đúng phường, xã để xem giá. Khi đăng ký chỉ đóng phí hoà mạng 300.000đ, công lắp đặt không tính phí, không đặt cọc, có modem WiFi 6. Gọi hoặc nhắn Zalo 0933 000 870 để kiểm tra hạ tầng và hẹn lịch lắp.</p></div>',
    p('Từ 01/07/2025, tỉnh Lâm Đồng sáp nhập cùng tỉnh Bình Thuận và tỉnh Đắk Nông, giữ tên Lâm Đồng. Khách ở Đà Lạt, Bảo Lộc, Đức Trọng hay Phan Thiết, La Gi, Gia Nghĩa thường hỏi giá cước FPT ở vùng mình có khác vùng khác không, phường mới của mình là phường nào. Bài này tổng hợp giá từng gói theo vùng, chi phí ban đầu, thủ tục và cách chọn gói, để anh/chị nắm rõ trước khi đăng ký lắp mạng FPT Lâm Đồng.'),
    h3('Giá lắp mạng FPT ở Lâm Đồng, Bình Thuận cũ và Đắk Nông cũ khác nhau thế nào?'),
    p('Lâm Đồng cũ và Bình Thuận cũ dùng chung một bảng giá; Đắk Nông cũ có bảng giá riêng. Bảng dưới là cước tháng của các gói phổ biến theo bảng giá FPT Telecom hiện tại:'),
    table([
        ('Internet Sky', 'Nhà trệt, phòng trọ, ít thiết bị', '190.000đ (200.000đ ở 11 phường trung tâm)', '200.000đ'),
        ('Internet Sky F1', 'Nhà 1 trệt 1 lầu, kèm 1 thiết bị WiFi Mesh', '220.000đ', '210.000đ'),
        ('Internet Sky F2', 'Nhà 1 trệt 2 lầu, kèm 2 thiết bị WiFi Mesh', 'Chưa áp dụng', '230.000đ'),
        ('Combo Sky V.VIP', 'Internet kèm truyền hình FPT Play cho cả nhà', '239.000đ', '239.000đ'),
        ('Combo Sky F1 V.VIP', 'Combo truyền hình, kèm 1 thiết bị WiFi Mesh', '259.000đ', '249.000đ'),
        ('F-Game', 'Nhà có người chơi game online', '250.000đ', '240.000đ'),
    ]),
    '<p class="smseo__note">Giá cập nhật 12/2026 theo bảng giá FPT Telecom, có thể thay đổi theo chương trình từng thời điểm. 11 phường có giá Sky 200.000đ: Xuân Hương, Cam Ly, Lâm Viên (Đà Lạt), Phường 1 Bảo Lộc, B\'Lao, Phan Thiết, Phú Thuỷ, Hàm Thắng, Bình Thuận, Tiến Thành, La Gi. Gói Sky An Tâm 7 tặng camera và gói Wi-Fi 7 SpeedX1 ở Lâm Đồng hiện báo giá theo từng địa chỉ. Chọn đúng phường, xã ở bảng giá phía trên để xem đủ các gói tại địa chỉ của anh/chị.</p>',
    h3('Sau sáp nhập, tìm phường, xã của mình ở đâu?'),
    p('Lâm Đồng hiện có 124 đơn vị hành chính cấp xã, gồm 20 phường, 103 xã và đặc khu Phú Quý. Trên bảng giá phía trên, ô Lâm Đồng gồm các phường, xã thuộc TP. Đà Lạt, TP. Bảo Lộc và các huyện Lạc Dương, Đơn Dương, Đức Trọng, Lâm Hà, Đam Rông, Di Linh, Bảo Lâm, Đạ Huoai cũ. Ô Bình Thuận gồm TP. Phan Thiết, thị xã La Gi và các huyện Tuy Phong, Bắc Bình, Hàm Thuận Bắc, Hàm Thuận Nam, Hàm Tân, Tánh Linh, Đức Linh cũ. Ô Đắk Nông gồm TP. Gia Nghĩa và các huyện Cư Jút, Đắk Mil, Krông Nô, Đắk Song, Đắk R\'Lấp, Đắk Glong, Tuy Đức cũ.'),
    p('Ô chọn phường nhận cả tên cũ: gõ "Đà Lạt" sẽ ra các phường Xuân Hương, Cam Ly, Lâm Viên, Xuân Trường, Lang Biang; gõ "Phan Thiết" sẽ ra các phường Phan Thiết, Mũi Né, Phú Thuỷ, Hàm Thắng…; gõ "Gia Nghĩa" sẽ ra các phường Bắc, Nam, Đông Gia Nghĩa. Không tìm thấy địa chỉ thì gọi hoặc nhắn Zalo {TEL}, em tra giúp.'),
    h3('Chi phí lắp mạng FPT ở Lâm Đồng gồm những khoản nào?'),
    p('Lúc đăng ký chỉ có một khoản: <strong>phí hoà mạng 300.000đ</strong>. Công lắp đặt không tính phí, không đặt cọc. Modem WiFi 6 AX3000CV2 được trang bị kèm các gói internet gia đình; các gói F1, F2 có thêm thiết bị WiFi Mesh để phủ sóng nhà nhiều tầng.'),
    p('Cước hằng tháng là cước trả sau: tháng đầu chỉ tính theo số ngày thực tế đã dùng, từ tháng sau đóng tròn tháng theo gói đã chọn.'),
    '<p class="smseo__text">Ưu đãi đang áp dụng: trả trước 12 tháng được tặng camera <a class="smseo__tlink ws1Link" href="/camera-fpt-iq4s">IQ4S</a> hoặc <a class="smseo__tlink ws1Link" href="/camera-fpt-play-4">Play 4</a> kèm Cloud 12 tháng, hoặc giảm 50K khi thanh toán trả sau. Ưu đãi theo chương trình từng thời điểm, gọi %s để xác nhận.</p>' % TEL,
    h3('Lắp mạng FPT ở Lâm Đồng bao lâu thì có mạng?'),
    p('Thời gian lắp tuỳ địa chỉ: nhân viên FPT kiểm tra hạ tầng cáp quang tại nơi cần lắp rồi hẹn lịch với anh/chị. Nhà cách xa tuyến cáp cần kéo dây dài, hoặc khu vực chưa có hạ tầng, sẽ lâu hơn; em báo rõ ngay từ lúc kiểm tra, không hứa suông. Cần mạng gấp thì nói rõ khi gọi để em xếp lịch sớm nhất có thể.'),
    h3('Đăng ký mạng FPT ở Lâm Đồng cần giấy tờ gì, gồm mấy bước?'),
    p('Cá nhân, hộ gia đình chỉ cần căn cước công dân (CCCD) của người đứng tên hợp đồng. Người đứng tên không bắt buộc là chủ nhà, và CCCD còn ghi địa chỉ cũ vẫn đăng ký bình thường. Công ty, cửa hàng, homestay, quán cafe chuẩn bị thêm ảnh chụp giấy phép kinh doanh. Quy trình gồm 4 bước:'),
    '<ol class="smseo__steps">'
    '<li class="smseo__step"><strong>Liên hệ đăng ký:</strong> gọi hoặc nhắn Zalo 0933 000 870, hoặc bấm "Đăng ký ngay" ở bảng giá phía trên. Anh/chị báo địa chỉ cần lắp và nhu cầu sử dụng (bao nhiêu người, nhà mấy tầng, có xem truyền hình hay chơi game không).</li>'
    '<li class="smseo__step"><strong>Kiểm tra hạ tầng và chọn gói:</strong> em kiểm tra địa chỉ đã có hạ tầng cáp quang FPT chưa, báo giá đúng gói và ưu đãi đang áp dụng. Anh/chị đồng ý gói nào thì em lên hợp đồng gói đó, không ép gói cao.</li>'
    '<li class="smseo__step"><strong>Kỹ thuật FPT đến lắp đặt:</strong> nhân viên kỹ thuật kéo dây cáp quang vào nhà, cài modem WiFi 6 (và thiết bị WiFi Mesh nếu gói có Mesh), cấu hình tên wifi, mật khẩu và kiểm tra kết nối trước khi bàn giao.</li>'
    '<li class="smseo__step"><strong>Dùng mạng và quản lý qua Hi FPT:</strong> anh/chị dùng mạng ngay sau khi bàn giao. Hợp đồng, hoá đơn, đổi mật khẩu wifi và báo sự cố đều làm được trên ứng dụng Hi FPT.</li></ol>',
    h3('Nên chọn gói nào cho nhà ở Lâm Đồng?'),
    p('Nhà trệt, phòng trọ dùng <strong>Internet Sky</strong> là đủ; nhà 1 trệt 1 lầu chọn <strong>Internet Sky F1</strong> kèm 1 thiết bị WiFi Mesh để tầng nào cũng có sóng. Nhà có người xem bóng đá, phim, truyền hình thì Combo Sky V.VIP (239.000đ/tháng) đã gồm FPT Play có Ngoại hạng Anh 2026/27. Game thủ chọn F-Game; homestay, quán cafe, cửa hàng cần upload nhiều chọn dòng Meta có tốc độ tải lên 1 Gbps.'),
    h3('Đăng ký mạng FPT qua kênh nào để yên tâm?'),
    p('fptwifishop.vn là kênh tư vấn và đăng ký dịch vụ FPT Telecom do em trực tiếp phụ trách. Hợp đồng ký với FPT Telecom (Công ty Cổ phần Viễn thông FPT), nên sau khi lắp, anh/chị tự tra cứu được hợp đồng và lịch sử thanh toán trên ứng dụng Hi FPT.'),
    p('Một điểm quan trọng: mọi khoản thanh toán chỉ thực hiện qua ứng dụng Hi FPT hoặc mã QR có đơn vị nhận là FPT Telecom. Không thanh toán qua số tài khoản cá nhân của bất kỳ ai. Hỗ trợ đăng ký qua hotline và Zalo {TEL}, email Thaodd3@fpt.com.'),
    h3('Câu hỏi thường gặp khi lắp mạng FPT ở Lâm Đồng'),
    faq('Giá mạng FPT ở Bình Thuận cũ và Đắk Nông cũ có giống Lâm Đồng cũ không?',
        'Bình Thuận cũ giống Lâm Đồng cũ: Internet Sky 190.000đ/tháng (200.000đ ở 11 phường trung tâm), Sky F1 220.000đ/tháng, Combo Sky V.VIP 239.000đ/tháng. Đắk Nông cũ có giá riêng: Internet Sky 200.000đ/tháng, Sky F1 210.000đ/tháng, Sky F2 230.000đ/tháng. Chọn phường, xã ở bảng giá phía trên để xem đủ các gói tại địa chỉ của anh/chị.'),
    faq('Vì sao Đà Lạt, Bảo Lộc, Phan Thiết có phường giá Sky 200.000đ?',
        'Theo bảng giá FPT Telecom, 11 phường trung tâm gồm Xuân Hương, Cam Ly, Lâm Viên (Đà Lạt), Phường 1 Bảo Lộc, B\'Lao, Phan Thiết, Phú Thuỷ, Hàm Thắng, Bình Thuận, Tiến Thành và La Gi áp dụng giá Internet Sky 200.000đ/tháng; các gói khác giữ nguyên giá. Phường, xã còn lại ở Lâm Đồng cũ và Bình Thuận cũ là 190.000đ/tháng.'),
    faq('Địa chỉ của tôi ở Lâm Đồng đã có hạ tầng mạng FPT chưa?',
        'Anh/chị gọi hoặc nhắn Zalo {TEL}, báo địa chỉ cụ thể để em kiểm tra hạ tầng cáp quang FPT trước khi đăng ký. Có hạ tầng thì em báo giá và hẹn lịch lắp; chưa có thì em báo rõ, không nhận đơn rồi để anh/chị chờ.'),
    faq('Căn cước công dân còn ghi địa chỉ cũ thì đăng ký mạng FPT được không?',
        'Được. CCCD ghi địa chỉ theo huyện, xã cũ hay theo phường, xã mới sau sáp nhập đều đăng ký bình thường, không cần làm lại CCCD trước. Anh/chị chỉ cần báo đúng địa chỉ nơi cần lắp mạng để em kiểm tra hạ tầng.'),
    faq('Nhà thuê, phòng trọ có lắp mạng FPT được không?',
        'Được. Người thuê nhà đứng tên hợp đồng bằng CCCD của mình, không cần giấy tờ nhà. Vì kỹ thuật cần đi dây cáp quang vào nhà, anh/chị nên báo trước với chủ nhà để thống nhất vị trí đi dây và đặt modem.'),
    faq('Gói Sky An Tâm 7 tặng camera ở Lâm Đồng giá bao nhiêu?',
        'Gói Sky An Tâm 7 ở Lâm Đồng hiện báo giá theo từng địa chỉ. Anh/chị gọi hoặc nhắn Zalo {TEL} để em báo giá đúng khu vực. Nếu muốn trả trước, gói Internet Sky lẻ trả trước 12 tháng cũng được tặng camera IQ4S hoặc Play 4 kèm Cloud 12 tháng.'),
    faq('Nên chọn camera ngoài trời IQ4S hay camera trong nhà Play 4?',
        'IQ4S là camera ngoài trời, phù hợp quan sát cổng, sân, mặt tiền cửa hàng, homestay. Play 4 là camera trong nhà, phù hợp trông trẻ nhỏ, người lớn tuổi, phòng khách. Nhà cần quan sát nhiều vị trí thì chọn gói từ 2 cam.'),
    faq('Sau khi lắp, mạng có sự cố thì báo ở đâu?',
        'Báo sự cố nhanh nhất trên ứng dụng Hi FPT hoặc tổng đài kỹ thuật FPT 1900 6600. Anh/chị cũng có thể nhắn Zalo {TEL}, em hỗ trợ chuyển yêu cầu và theo dõi đến khi xử lý xong.'),
    '<p class="smseo__text smseo__text--end">Cần lắp mạng FPT ở Lâm Đồng, từ Đà Lạt, Bảo Lộc, Đức Trọng đến Phan Thiết, La Gi, Gia Nghĩa: gọi hoặc nhắn Zalo %s để kiểm tra hạ tầng và được báo giá đúng địa chỉ, tư vấn miễn phí.</p>' % TEL,
])

out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">'
       '<div class="smseo"><div class="smseo__container ws1DefaultWidth"><div class="smseo__wrap"><div class="smseo__box">'
       + body + '</div><div class="smseo__fade"></div></div><div class="smseo__more"><button type="button" class="smseo__btn" aria-expanded="false">Xem thêm ▾</button></div></div></div>'
       + STYLE + SCRIPT)
open(os.path.join(R, 'modules/lap-mang-fpt-lam-dong/m3-seo_copN.html'), 'w', encoding='utf-8').write(out)
print('m3-seo', len(out))
