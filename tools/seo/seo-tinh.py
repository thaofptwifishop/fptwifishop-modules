#!/usr/bin/env python3
# python3 tools/seo/seo-tinh.py data/tinh-<tinh>.json -> modules/lap-mang-fpt-<tinh>/m3-seo_copN.html
# Common sections are written here; province text comes from data["seo"]; price table from data["nhom"]/["vung"].
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = json.load(open(sys.argv[1], encoding='utf-8'))
S = D['seo']
TT = D.get('thong_tin', {})
TINH = D.get('ten_ngan') or D['ten']
LAP = TT.get('lap') or ('trong_ngay' if TT.get('lap_trong_ngay') else 'hen_lich')
src = open(os.path.join(R, 'modules/lap-mang-fpt-dong-nai/m3-seo_copN.html'), encoding='utf-8').read()
STYLE = src[src.find('<style>'):src.find('</style>') + 8]
SCRIPT = src[src.find('<script'):]
TEL = '<a class="smseo__link ws1Link" href="tel:0933000870">0933 000 870</a>'


def money(n):
    return '{:,}'.format(n).replace(',', '.') + 'đ'


def gia(m):
    ma, _, g = m.group(1).partition('@')
    v = D['nhom'][g or D['mac_dinh']]['gia'].get(ma)
    if not v:
        sys.exit('seo-tinh: khong co gia %s o nhom %s' % (ma, g or D['mac_dinh']))
    return money(v)


def chenh(m):
    ma, _, g = m.group(1).partition('@')
    G = D['nhom']
    return money(G[g]['gia'][ma] - G[D['mac_dinh']]['gia'][ma])


def t(s):
    s = re.sub(r'\{CHENH:([^}]+)\}', chenh, s)
    return re.sub(r'\{GIA:([^}]+)\}', gia, s.replace('{TEL}', TEL).replace('{TINH}', TINH))


def h3(s): return '<h3 class="smseo__subtitle ws1Name">%s</h3>' % t(s)
def p(s): return '<p class="smseo__text">%s</p>' % t(s)
def faq(q, a): return '<div class="smseo__faq"><h4 class="smseo__q ws1Name">%s</h4><p class="smseo__a">%s</p></div>' % (t(q), t(a))


ROWS = [('SKY', 'Internet Sky', 'Nhà trệt, phòng trọ, ít thiết bị'),
        ('SKY F1', 'Internet Sky F1', 'Nhà 1 trệt 1 lầu, kèm 1 thiết bị WiFi Mesh'),
        ('SKY F2', 'Internet Sky F2', 'Nhà 1 trệt 2 lầu, kèm 2 thiết bị WiFi Mesh'),
        ('COMBO SKY V.VIP', 'Combo Sky V.VIP', 'Internet kèm truyền hình FPT Play cho cả nhà'),
        ('COMBO SKY F1 V.VIP', 'Combo Sky F1 V.VIP', 'Combo truyền hình, kèm 1 thiết bị WiFi Mesh'),
        ('FGAME', 'F-Game', 'Nhà có người chơi game online')]
NN = S.get('nhan_nhom', {})


def cell(v, ma):
    G = D['nhom']
    base = G[v['gia']]['gia'].get(ma)
    if not base:
        return 'Chưa áp dụng'
    extra = []
    for g in v['nhom']:
        x = G[g]['gia'].get(ma)
        if g != v['gia'] and x and x != base:
            extra.append('%s ở %s' % (money(x), NN.get(g, G[g]['ten'])))
    return money(base) + (' (%s)' % '; '.join(extra) if extra else '')


def table():
    V = D.get('vung') or [{'ten': TINH, 'nhom': list(D['nhom']), 'gia': D['mac_dinh']}]
    rows = [r for r in ROWS if any(D['nhom'][g]['gia'].get(r[0]) for g in D['nhom'])]
    cols = []
    for v in V:
        vals = [cell(v, r[0]) for r in rows]
        for c in cols:
            if c[1] == vals:
                c[0].append(v['ten'])
                break
        else:
            cols.append(([v['ten']], vals))
    head = ''.join('<th class="smseo__th">%s</th>' % ', '.join(c[0]) for c in cols)
    tr = ''.join('<tr class="smseo__tr"><td class="smseo__td">%s</td><td class="smseo__tdwide">%s</td>%s</tr>' % (
        r[1], r[2], ''.join('<td class="smseo__td">%s</td>' % c[1][i] for c in cols)) for i, r in enumerate(rows))
    return ('<div class="smseo__tablewrap"><div class="lp1-lighteditor__ex__table le1tblcontent"><table class="smseo__table le1tbl crle1tbl"><thead><tr class="smseo__tr">'
            '<th class="smseo__th">Gói cước</th><th class="smseo__thwide">Phù hợp</th>%s'
            '</tr></thead><tbody>%s</tbody></table></div></div>') % (head, tr)


THOI_GIAN = {
    'hen_lich': 'Thời gian lắp tuỳ địa chỉ: nhân viên FPT kiểm tra hạ tầng cáp quang tại nơi cần lắp rồi hẹn lịch với anh/chị. Nhà cách xa tuyến cáp cần kéo dây dài, hoặc khu vực chưa có hạ tầng, sẽ lâu hơn; em báo rõ ngay từ lúc kiểm tra, không hứa suông. Cần mạng gấp thì nói rõ khi gọi để em xếp lịch sớm nhất có thể.',
    '24h': 'Phần lớn địa chỉ ở {TINH} có mạng ngay trong ngày hoặc trong vòng 24 giờ sau khi đăng ký, tuỳ khu vực: nhân viên FPT kiểm tra hạ tầng cáp quang tại nơi cần lắp rồi hẹn giờ với anh/chị. Nhà cách xa tuyến cáp cần kéo dây dài sẽ lâu hơn; em báo rõ ngay từ lúc kiểm tra, không hứa suông. Cần mạng gấp thì nói rõ khi gọi để em ưu tiên xếp lịch trong ngày.',
    'trong_ngay': 'Đa số địa chỉ ở {TINH} có mạng ngay trong ngày đăng ký: nhân viên FPT kiểm tra hạ tầng cáp quang tại nơi cần lắp rồi hẹn giờ với anh/chị. Nhà cách xa tuyến cáp cần kéo dây dài sẽ lâu hơn; em báo rõ ngay từ lúc kiểm tra, không hứa suông.',
}
AN_TAM = ('Gói Sky An Tâm 7 tặng camera ở {TINH} giá bao nhiêu?',
          'Gói Sky An Tâm 7 ở {TINH} hiện báo giá theo từng địa chỉ. Anh/chị gọi hoặc nhắn Zalo {TEL} để em báo giá đúng khu vực. Nếu muốn trả trước, gói Internet Sky lẻ trả trước 12 tháng cũng được tặng camera IQ4S hoặc Play 4 kèm Cloud 12 tháng.')
FAQ_CHUNG = [
    ('Địa chỉ của tôi ở {TINH} đã có hạ tầng mạng FPT chưa?', S.get('faq_ha_tang',
     'Anh/chị gọi hoặc nhắn Zalo {TEL}, báo địa chỉ cụ thể để em kiểm tra hạ tầng cáp quang FPT trước khi đăng ký. Có hạ tầng thì em báo giá và hẹn lịch lắp; chưa có thì em báo rõ, không nhận đơn rồi để anh/chị chờ.')),
    ('Căn cước công dân còn ghi địa chỉ cũ thì đăng ký mạng FPT được không?',
     'Được. CCCD ghi địa chỉ theo huyện, xã cũ hay theo phường, xã mới sau sáp nhập đều đăng ký bình thường, không cần làm lại CCCD trước. Anh/chị chỉ cần báo đúng địa chỉ nơi cần lắp mạng để em kiểm tra hạ tầng.'),
    ('Nhà thuê, phòng trọ có lắp mạng FPT được không?',
     'Được. Người thuê nhà đứng tên hợp đồng bằng CCCD của mình, không cần giấy tờ nhà. Vì kỹ thuật cần đi dây cáp quang vào nhà, anh/chị nên báo trước với chủ nhà để thống nhất vị trí đi dây và đặt modem.'),
    AN_TAM,
    ('Nên chọn camera ngoài trời IQ4S hay camera trong nhà Play 4?',
     'IQ4S là camera ngoài trời, phù hợp quan sát cổng, sân, mặt tiền cửa hàng, homestay. Play 4 là camera trong nhà, phù hợp trông trẻ nhỏ, người lớn tuổi, phòng khách. Nhà cần quan sát nhiều vị trí thì chọn gói từ 2 cam.'),
    ('Sau khi lắp, mạng có sự cố thì báo ở đâu?',
     'Báo sự cố nhanh nhất trên ứng dụng Hi FPT hoặc tổng đài kỹ thuật FPT 1900 6600. Anh/chị cũng có thể nhắn Zalo {TEL}, em hỗ trợ chuyển yêu cầu và theo dõi đến khi xử lý xong.'),
]
if TT.get('an_tam_7', 'Gọi báo giá') != 'Gọi báo giá':
    sys.exit('seo-tinh: An Tam 7 co gia -> them cau FAQ An Tam vao data seo.faq_an_tam')

tay = sorted(set(re.findall(r'\d{2,3}\.000đ', json.dumps(S, ensure_ascii=False))) - {'300.000đ', '750.000đ'})
if tay:
    print('CANH BAO seo con gia go tay (doi gia se khong cap nhat):', ', '.join(tay))
if '_nhap' in S:
    sys.exit('seo-tinh: data seo con "_nhap" (ban nhap tu dong) -> doc lai, sua, xoa khoa "_nhap" roi chay lai')

body = ''.join([
    '<h2 class="smseo__title ws1Name">%s</h2>' % t(S['h2']),
    '<div class="smseo__answer"><p class="smseo__answer-text ws1Des"><strong>Tóm tắt nhanh:</strong> %s</p></div>' % t(S['tom_tat']),
    p(S['mo_dau']),
    h3(S['gia_h3']),
    p(S['gia_intro']),
    table(),
    '<p class="smseo__note">%s</p>' % t(S['ghi_chu_gia']),
    ''.join(h3(x) if i == 0 else p(x) for i, x in enumerate(S['phuong'])),
    h3('Chi phí lắp mạng FPT ở {TINH} gồm những khoản nào?'),
    p('Lúc đăng ký chỉ có một khoản: <strong>phí hoà mạng 300.000đ</strong>. Công lắp đặt không tính phí, không đặt cọc. Modem WiFi 6 AX3000CV2 được trang bị kèm các gói internet gia đình; các gói F1, F2 có thêm thiết bị WiFi Mesh để phủ sóng nhà nhiều tầng.'),
    p('Cước hằng tháng là cước trả sau: tháng đầu chỉ tính theo số ngày thực tế đã dùng, từ tháng sau đóng tròn tháng theo gói đã chọn.'),
    '<p class="smseo__text">Ưu đãi đang áp dụng: trả trước 12 tháng được tặng camera <a class="smseo__tlink ws1Link" href="/camera-fpt-iq4s">IQ4S</a> hoặc <a class="smseo__tlink ws1Link" href="/camera-fpt-play-4">Play 4</a> kèm Cloud 12 tháng, hoặc giảm 50K khi thanh toán trả sau (trừ gói F1, F2, F3). Ưu đãi theo chương trình từng thời điểm, gọi %s để xác nhận.</p>' % TEL,
    h3('Lắp mạng FPT ở {TINH} bao lâu thì có mạng?'),
    p(S.get('thoi_gian', THOI_GIAN[LAP])),
    h3('Đăng ký mạng FPT ở {TINH} cần giấy tờ gì, gồm mấy bước?'),
    p('Cá nhân, hộ gia đình chỉ cần căn cước công dân (CCCD) của người đứng tên hợp đồng. Người đứng tên không bắt buộc là chủ nhà, và CCCD còn ghi địa chỉ cũ vẫn đăng ký bình thường. Công ty, cửa hàng, homestay, quán cafe chuẩn bị thêm ảnh chụp giấy phép kinh doanh. Quy trình gồm 4 bước:'),
    '<ol class="smseo__steps">'
    '<li class="smseo__step"><strong>Liên hệ đăng ký:</strong> gọi hoặc nhắn Zalo 0933 000 870, hoặc bấm "Đăng ký ngay" ở bảng giá phía trên. Anh/chị báo địa chỉ cần lắp và nhu cầu sử dụng (bao nhiêu người, nhà mấy tầng, có xem truyền hình hay chơi game không).</li>'
    '<li class="smseo__step"><strong>Kiểm tra hạ tầng và chọn gói:</strong> em kiểm tra địa chỉ đã có hạ tầng cáp quang FPT chưa, báo giá đúng gói và ưu đãi đang áp dụng. Anh/chị đồng ý gói nào thì em lên hợp đồng gói đó, không ép gói cao.</li>'
    '<li class="smseo__step"><strong>Kỹ thuật FPT đến lắp đặt:</strong> nhân viên kỹ thuật kéo dây cáp quang vào nhà, cài modem WiFi 6 (và thiết bị WiFi Mesh nếu gói có Mesh), cấu hình tên wifi, mật khẩu và kiểm tra kết nối trước khi bàn giao.</li>'
    '<li class="smseo__step"><strong>Dùng mạng và quản lý qua Hi FPT:</strong> anh/chị dùng mạng ngay sau khi bàn giao. Hợp đồng, hoá đơn, đổi mật khẩu wifi và báo sự cố đều làm được trên ứng dụng Hi FPT.</li></ol>',
    h3('Nên chọn gói nào cho nhà ở {TINH}?'),
    p(S.get('chon_goi', 'Nhà trệt, phòng trọ dùng <strong>Internet Sky</strong> là đủ; nhà 1 trệt 1 lầu chọn <strong>Internet Sky F1</strong> kèm 1 thiết bị WiFi Mesh để tầng nào cũng có sóng. Nhà có người xem bóng đá, phim, truyền hình thì Combo Sky V.VIP ({GIA:COMBO SKY V.VIP}/tháng) đã gồm FPT Play có Ngoại hạng Anh 2026/27. Game thủ chọn F-Game; homestay, quán cafe, cửa hàng cần upload nhiều chọn dòng Meta có tốc độ tải lên 1 Gbps.')),
    h3('Đăng ký mạng FPT qua kênh nào để yên tâm?'),
    p('fptwifishop.vn là kênh tư vấn và đăng ký dịch vụ FPT Telecom do em trực tiếp phụ trách. Hợp đồng ký với FPT Telecom (Công ty Cổ phần Viễn thông FPT), nên sau khi lắp, anh/chị tự tra cứu được hợp đồng và lịch sử thanh toán trên ứng dụng Hi FPT.'),
    p('Một điểm quan trọng: mọi khoản thanh toán chỉ thực hiện qua ứng dụng Hi FPT hoặc mã QR có đơn vị nhận là FPT Telecom. Không thanh toán qua số tài khoản cá nhân của bất kỳ ai. Hỗ trợ đăng ký qua hotline và Zalo {TEL}, email Thaodd3@fpt.com.'),
    h3('Câu hỏi thường gặp khi lắp mạng FPT ở {TINH}'),
    ''.join(faq(q, a) for q, a in [tuple(x) for x in S['faq']] + FAQ_CHUNG),
    '<p class="smseo__text smseo__text--end">%s</p>' % t(S['ket']),
])

out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">'
       '<div class="smseo"><div class="smseo__container ws1DefaultWidth"><div class="smseo__wrap"><div class="smseo__box">'
       + body + '</div><div class="smseo__fade"></div></div><div class="smseo__more"><button type="button" class="smseo__btn" aria-expanded="false">Xem thêm ▾</button></div></div></div>'
       + STYLE + SCRIPT)
dst = os.path.join(R, 'modules/lap-mang-fpt-%s/m3-seo_copN.html' % D['slug'])
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w', encoding='utf-8').write(out)
print('m3-seo', len(out), 'faq', len(S['faq']) + len(FAQ_CHUNG))
