#!/usr/bin/env python3
# /goi-cuoc-fpt-gia-re: python3 tools/build-gia-re.py -> modules/goi-cuoc-fpt-gia-re/{dau-trang (cop76),noi-dung (cop75)}_copN.html
# "tu ..." = lowest price over every province file, so rerun after each price sync. CSS comes from the backup copies.
import glob, html, json, re
S = 'https://fptwifishop.vn'
C = json.load(open('data/chung.json'))
G = {}
for f in glob.glob('data/tinh-*.json'):
    for n in json.load(open(f))['nhom'].values():
        if n['gia'].get('SKY') and n['gia']['SKY'] < 195000: continue  # Thao 22/12/2026: vai noi 190.000d nhung trang chung ghi tu 195.000d
        for k, v in n['gia'].items():
            if v:
                G[k] = min(v, G.get(k, v))
d = lambda n: format(n, ',').replace(',', '.') + 'đ'
g = lambda k: d(G[k])
PHI = C['phi_hoa_mang']; ONL = C['gia_chung']['Giảm thanh toán online']
BOX = C['gia_chung']['FPT Play Box']; BOX2 = C['gia_chung']['FPT Play Box lắp thêm']
TIT = 'Gói cước mạng FPT rẻ nhất 2026: giá WiFi từng khu vực'
DES = 'Gói cước mạng FPT rẻ nhất là Internet Sky, từ %s/tháng, kèm modem WiFi 6. Xem giá WiFi FPT theo tỉnh, phường, gói combo và số tiền trả khi lắp mới.' % g('SKY')
ANH = '/Files/224/modem-wifi-6-fpt-phong-khach-gia-dinh.jpg'  # 1536x1024, khong ghi gia
IN = '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">'

def css(cop):
    t = open('backup/goi-cuoc-fpt-gia-re-%s-truoc-22-12.html' % cop).read()
    return re.search(r'<style>.*?</style>', t, re.S).group(0)

def b(x): return '<strong class="cop0-gcr__strong">%s</strong>' % x
def a(u, x): return '<a class="cop0-gcr__link ws1Link" href="%s%s">%s</a>' % (S, u, x)
def h2(x): return '<h2 class="cop0-gcr__h2">%s</h2>' % x
def p(x): return '<p class="cop0-gcr__p">%s</p>' % x
def note(x): return '<p class="cop0-gcr__note">%s</p>' % x
def ds(xs, t='ul'): return '<%s class="cop0-gcr__list">%s</%s>' % (t, ''.join('<li class="cop0-gcr__li">%s</li>' % x for x in xs), t)
def bang(head, rows, gia):
    th = ''.join('<th class="cop0-gcr__th">%s</th>' % x for x in head)
    tr = ''.join('<tr class="cop0-gcr__%s">%s</tr>' % ('row-hot' if i == 0 else 'tr', ''.join('<td class="cop0-gcr__td%s">%s</td>' % ('-price' if j == gia else '', x) for j, x in enumerate(r))) for i, r in enumerate(rows))
    return '<div class="cop0-gcr__tablewrap"><table class="cop0-gcr__table"><thead class="cop0-gcr__thead"><tr class="cop0-gcr__tr">%s</tr></thead><tbody class="cop0-gcr__tbody">%s</tbody></table></div>' % (th, tr)
def the(i, tag, ten, k, txt):
    return '<div class="cop0-gcr__card ws1adsitem" data-itemposition="%d"><span class="cop0-gcr__card-tag">%s</span><p class="cop0-gcr__card-name ws1Name">%s</p><p class="cop0-gcr__card-price">từ %s/tháng</p><p class="cop0-gcr__card-text">%s</p></div>' % (i, tag, ten, g(k), txt)

FAQ = [
 ('Gói cước mạng FPT rẻ nhất hiện nay là gói nào?', 'Internet Sky là gói rẻ nhất, từ %s/tháng tùy khu vực, tải xuống tới 1 Gbps, tải lên 300 Mbps. Muốn có truyền hình, gói rẻ nhất là Combo Giga V.VIP, từ %s/tháng.' % (g('SKY'), g('COMBO GIGA V.VIP'))),
 ('Gói Internet Giga của FPT còn bán không?', 'Gói Internet Giga lẻ đã ngừng bán. Nhà chỉ cần Internet thì chọn Internet Sky, từ %s/tháng. Muốn có thêm truyền hình, bạn chọn Combo Giga V.VIP, từ %s/tháng.' % (g('SKY'), g('COMBO GIGA V.VIP'))),
 ('Lắp gói WiFi FPT rẻ nhất lần đầu trả bao nhiêu?', 'Chọn trả sau, bạn đóng phí hoà mạng %s khi lắp, thanh toán online giảm %s. Cước tháng đầu tính từ ngày dùng được đến hết tháng, đóng trước ngày 12 tháng sau.' % (d(PHI), d(ONL))),
 ('Gói F1, F2 khác gì gói thường?', 'Gói F1 kèm 1 thiết bị WiFi Mesh, gói F2 kèm 2 thiết bị để phủ sóng phòng xa modem. Hai gói này trả trước từ 3 tháng cước.'),
 ('Đăng ký combo có được tặng FPT Play Box không?', 'Hiện không còn tặng FPT Play Box. Lắp mới thêm box %s, khách đang dùng lắp thêm box %s. Tivi thông minh cài được app FPT Play thì không cần box.' % (d(BOX), d(BOX2))),
 ('Gói FPT giá rẻ có modem WiFi không?', 'Có. Gói rẻ nhất cũng có modem WiFi 6, không thu thêm tiền. Modem là thiết bị FPT cho mượn, được đổi khi lỗi và trả lại khi ngừng dùng.'),
 ('Đây có phải gói SIM di động FPT không?', 'Không. Trang này nói về Internet cáp quang FPT lắp tại nhà. Gói data SIM di động FPT là dịch vụ khác, có giá và điều kiện riêng.'),
]
UP3, UP1 = '1 Gbps / 300 Mbps', '1 Gbps / 1 Gbps'
goi = [('Internet Sky', 'SKY', UP3, 'Modem WiFi 6'), ('Combo Giga V.VIP', 'COMBO GIGA V.VIP', '300 Mbps / 300 Mbps', 'Modem WiFi 6, FPT Play V.VIP'),
 ('Internet Sky F1', 'SKY F1', UP3, 'Modem WiFi 6 + 1 WiFi Mesh'), ('F-Game', 'FGAME', UP3, 'Modem WiFi 6, tối ưu chơi game'),
 ('Combo Sky V.VIP', 'COMBO SKY V.VIP', UP3, 'Modem WiFi 6, FPT Play V.VIP'), ('Internet Sky F2', 'SKY F2', UP3, 'Modem WiFi 6 + 2 WiFi Mesh'),
 ('Internet Meta F1', 'META F1', UP1, 'Modem WiFi 6 + 1 WiFi Mesh'), ('Combo Meta V.VIP', 'COMBO META V.VIP', UP1, 'Modem WiFi 6, FPT Play V.VIP')]
goi.sort(key=lambda x: G[x[1]])
VD = 225000
body = ''.join([
 h2('3 gói WiFi FPT giá rẻ đáng chọn nhất'),
 p('Mỗi gói dưới đây rẻ nhất cho một nhu cầu. Giá "từ" là mức thấp nhất theo khu vực, giá nhà bạn xem ở bảng phía trên.'),
 '<div class="cop0-gcr__cards">', the(1, 'Rẻ nhất', 'Internet Sky', 'SKY', 'Tải xuống 1 Gbps, tải lên 300 Mbps. Hợp phòng trọ, gia đình nhỏ không cần truyền hình.'),
 the(2, 'Rẻ nhất có truyền hình', 'Combo Giga V.VIP', 'COMBO GIGA V.VIP', 'Internet 300/300 Mbps kèm FPT Play, xem Ngoại hạng Anh. Hợp nhà ít thiết bị, có tivi.'),
 the(3, 'Đáng tiền cho gia đình', 'Combo Sky V.VIP', 'COMBO SKY V.VIP', 'Internet 1 Gbps kèm FPT Play, xem Ngoại hạng Anh. Hợp nhà nhiều thiết bị, có tivi.'), '</div>',
 p('Chưa biết gói nào hợp? Gọi hoặc nhắn Zalo ' + b('0933 000 870') + ' để được tư vấn theo nhu cầu.'),
 h2('Các gói cước WiFi FPT 2026 xếp theo giá'),
 bang(['Gói cước', 'Tải xuống / Tải lên', 'Giá/tháng', 'Đi kèm'], [[b(t), u, 'từ ' + g(k), e] for t, k, u, e in goi], 2),
 note('Nội thành TP.HCM và Hà Nội có giá cao hơn, bạn chọn đúng phường ở bảng giá phía trên hoặc gọi 0933 000 870.'),
 h2('Lắp gói mạng FPT rẻ nhất phải trả bao nhiêu tiền?'),
 p('Số tiền lần đầu tùy bạn chọn trả sau hay trả trước.'),
 bang(['Hình thức', 'Số tiền khi lắp', 'Cước sau đó'], [
  [b('Trả sau'), 'Phí hoà mạng ' + d(PHI), 'Đóng hằng tháng, trước ngày 12'],
  [b('Gói F1, F2'), 'Phí hoà mạng + từ 3 tháng cước', 'Đóng tiếp khi hết kỳ trả trước'],
  [b('Trả trước 12 tháng'), 'Phí hoà mạng + 12 tháng cước', 'Được tặng thêm 1 tháng cước']], -1),
 ds([b('Giảm phí hoà mạng:') + ' thanh toán online giảm ' + d(ONL) + '.',
     b('Ví dụ gói F1:') + ' giá %s/tháng, trả trước 3 tháng thì lần đầu là %s.' % (d(VD), d(PHI + 3 * VD)),
     b('Tặng camera:') + ' trả trước 12 tháng gói Internet Sky hoặc Combo, tặng 1 camera và Cloud 12 tháng.',
     b('Công lắp đặt:') + ' miễn phí, không đặt cọc.']),
 h2('Gói Internet lẻ hay combo truyền hình rẻ hơn?'),
 p('Nhà không xem tivi thì Internet Sky rẻ nhất. Nhà có tivi nên chọn combo để có thêm truyền hình trong cùng hợp đồng.'),
 ds([b('Combo có gì thêm:') + ' FPT Play V.VIP, xem đủ các trận Ngoại hạng Anh.',
     b('Tivi thông minh:') + ' cài app FPT Play là xem được.',
     b('Tivi thường:') + ' cần thêm FPT Play Box, %s khi lắp mới, %s nếu bạn đang dùng mạng FPT.' % (d(BOX), d(BOX2))]),
 p('So sánh kỹ hơn ở bài ' + a('/cac-goi-mang-fpt', 'phân biệt gói Sky, Meta, F-Game') + '.'),
 '<figure class="cop0-gcr__figure" style="background-image:url(\'%s/Files/224/tin-tuc/Combo_sky_vvip.jpg\')"><img class="cop0-gcr__img" src="%s/Files/224/tin-tuc/Combo_sky_vvip.jpg" alt="Gói Combo Sky V.VIP Internet và truyền hình FPT" loading="lazy"></figure>' % (S, S),
 '<p class="cop0-gcr__caption">Combo Sky V.VIP: Internet 1 Gbps kèm truyền hình FPT Play</p>',
 h2('Cách chọn gói WiFi FPT giá rẻ mà không trả thừa'),
 ds([b('Nhà nhỏ, phòng trọ:') + ' Internet Sky là đủ dùng.',
     b('Nhà nhiều tầng:') + ' chọn F1 hoặc F2 để có thêm WiFi Mesh. Xem ' + a('/goi-sky-f1-f2-f3-fpt-khac-gi-nhau', 'gói Sky F1, F2, F3 khác nhau thế nào') + '.',
     b('Livestream, gửi file nặng:') + ' chọn gói Meta, tải lên 1 Gbps.',
     b('Có tivi:') + ' đăng ký combo ngay từ đầu.'], 'ol'),
 h2('Đăng ký gói cước FPT giá rẻ thế nào?'),
 ds(['Gọi hoặc nhắn Zalo 0933 000 870, cho biết địa chỉ lắp đặt.', 'Nhân viên kiểm tra hạ tầng, báo giá đúng khu vực và tổng chi phí.', 'Ký hợp đồng điện tử với FPT Telecom, kỹ thuật viên đến lắp. Nhiều nơi lắp được trong ngày, tùy hạ tầng.'], 'ol'),
 p('Bạn cũng có thể xem ' + a('/lap-mang-fpt', 'trang đăng ký lắp mạng FPT') + ' hoặc ' + a('/phi-lap-dat-mang-fpt', 'chi tiết phí lắp đặt') + '.'),
 h2('Câu hỏi thường gặp về gói cước FPT giá rẻ')] +
 ['<div class="cop0-gcr__faq-item ws1adsitem" data-itemposition="%d"><h3 class="cop0-gcr__faq-q">%s</h3><p class="cop0-gcr__faq-a">%s</p></div>' % (i, q, t) for i, (q, t) in enumerate(FAQ, 1)] +
 ['<div class="cop0-gcr__cta"><p class="cop0-gcr__cta-title">Đăng ký gói cước FPT giá rẻ</p><p class="cop0-gcr__cta-text">Nhân viên FPT Telecom báo rõ tổng chi phí trước khi ký. Hotline/Zalo 0933 000 870.</p><div class="cop0-gcr__cta-actions"><a class="cop0-gcr__btn ws1Link" href="tel:0933000870">Gọi 0933 000 870</a><a class="cop0-gcr__zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="noopener">Nhắn Zalo</a></div></div>'])

U = S + '/goi-cuoc-fpt-gia-re'
ORG = {'@type': 'Organization', 'name': 'FPT WiFi Shop', 'url': S}
ld = {'@context': 'https://schema.org', '@graph': [
 {'@type': 'Article', '@id': U + '#article', 'headline': TIT, 'description': DES, 'url': U, 'image': S + ANH, 'datePublished': '2026-10-19', 'dateModified': '2026-12-22', 'inLanguage': 'vi-VN', 'author': ORG, 'publisher': ORG},
 {'@type': 'Service', 'name': 'Gói cước Internet FPT giá rẻ', 'serviceType': 'Internet cáp quang', 'areaServed': {'@type': 'Country', 'name': 'Việt Nam'}, 'provider': dict(ORG, telephone='+84933000870', email='Thaodd3@fpt.com'),
  'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'VND', 'lowPrice': str(G['SKY']), 'highPrice': str(max(G[x[1]] for x in goi)), 'offerCount': str(len(goi))}},
 {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate([('Trang chủ', S), ('Tin tức', S + '/tin-tuc'), ('Gói cước FPT giá rẻ', U)], 1)]},
 {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t in FAQ]}]}
open('modules/goi-cuoc-fpt-gia-re/noi-dung_copN.html', 'w').write(IN + css('cop75') + '<div class="cop0-gcr">' + body + '</div><script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')

t = open('backup/goi-cuoc-fpt-gia-re-cop76-truoc-22-12.html').read()
def r(o, n):
    global t
    assert t.count(o) == 1, (t.count(o), o)
    t = t.replace(o, n)
r('Gói Cước FPT Giá Rẻ 2026 – Rẻ Nhất Từ 195.000đ/Tháng', TIT)
t, n = re.subn(r'(<p class="cop0-gcrb__desc">).*?</p>', lambda m: m.group(1) + '<strong class="cop0-gcrb__strong">Gói cước mạng FPT rẻ nhất là Internet Sky, từ %s/tháng</strong> tùy khu vực, tải xuống tới 1 Gbps, kèm modem WiFi 6. Muốn có truyền hình, gói rẻ nhất là Combo Giga V.VIP, từ %s/tháng.</p>' % (g('SKY'), g('COMBO GIGA V.VIP')), t, flags=re.S); assert n == 1
r('195.000đ/tháng</span>', 'từ %s/tháng</span>' % g('SKY'))
r('Trả lần đầu 495.000đ (phí lắp đặt 300.000đ + tháng đầu)', 'Trả sau: khi lắp chỉ đóng phí hoà mạng ' + d(PHI))
r('Tặng modem WiFi 6 ở tất cả các gói', 'Gói nào cũng có modem WiFi 6')
t = t.replace('/Files/224/tin-tuc/wifi-fpt-binh-duong-gia-195k-thang.jpeg', ANH)
r('alt="Gói cước FPT giá rẻ Internet Sky 195.000đ/tháng tại Bình Dương"', 'alt="Gói mạng FPT giá rẻ kèm modem WiFi 6 cho gia đình" width="1536" height="1024"')
t, n = re.subn(r'(\.cop0-gcrb__figure\{[^}]*?)height:(?:42|32|22)rem', r'\1height:auto;aspect-ratio:3/2', t); assert n == 3
open('modules/goi-cuoc-fpt-gia-re/dau-trang_copN.html', 'w').write(t)
print(len(TIT), TIT); print(len(DES), DES)
E = {k: G[k] for _, k, _, _ in goi}; print(E)
