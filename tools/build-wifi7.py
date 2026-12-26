#!/usr/bin/env python3
# /wifi-7-fpt-speedx: python3 tools/build-wifi7.py -> modules/wifi-7-fpt-speedx/{m1-dau-trang,m2-bang-gia,m3-noi-dung}_copN.html + head/wifi-7-fpt-speedx.html
# Look: hero + content = /goi-cuoc-fpt-gia-re, price cards = templates/tinh/build_wifi7.py. SpeedX1 prices = data/tinh-ho-chi-minh.json N9, SpeedX2/X10 = templates/bao-gia/them.json.
# PRO packages are left out on purpose: they only added a free FPT Play Box, which FPT stopped giving (Thao 22/12/2026).
import glob, json, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
S = 'https://fptwifishop.vn'; U = S + '/wifi-7-fpt-speedx'; OUT = 'modules/wifi-7-fpt-speedx'
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, os.path.join(R, 'tools')); sys.dont_write_bytecode = True
import ngay
rd = lambda p: open(p, encoding='utf-8').read()
N = ngay.Trang('head/wifi-7-fpt-speedx.html')
wr = lambda p, s: (N.ghi(p, s), print(p, len(s.encode())))
C = json.loads(rd('data/chung.json')); GC = C['gia_chung']
HCM = json.loads(rd('data/tinh-ho-chi-minh.json')); NH = 'N9'
P = {k: HCM['nhom'][NH]['gia'][k] for k in ('SpeedX1', 'SpeedX1 F1', 'COMBO SPEEDX1 V.VIP', 'COMBO SPEEDX1 F1 V.VIP')}
P.update({x['ma']: x['gia'] for x in json.loads(rd('templates/bao-gia/them.json'))['goi'] if x['ma'] in ('SpeedX2', 'SpeedX10')})
assert len(P) == 6 and all(P.values())
d = lambda n: format(n, ',').replace(',', '.') + 'đ'
g = lambda k: d(P[k])
PHI = C['phi_hoa_mang_wifi7']; ONL = GC['Giảm thanh toán online']; BOX = GC['FPT Play Box']
TIT = 'WiFi 7 FPT 2026: giá gói SpeedX, modem và cách đăng ký'
DES = 'Giá WiFi 7 FPT từ %s/tháng: gói SpeedX1, SpeedX2, SpeedX10 tốc độ 1 - 10 Gbps, kèm modem WiFi 7. Xem thiết bị, phí hoà mạng và cách chọn gói.' % g('SpeedX1')
ANH = '/Files/224/phu-nu-lam-viec-modem-wifi.jpg'; ANH2 = '/Files/224/hai-thiet-bi-wifi-fpt-ke-go.jpg'
G34 = [n['gia'] for f in sorted(glob.glob('data/tinh-*.json')) for n in json.loads(rd(f))['nhom'].values()]


def rg(k):
    v = [max(x[k], C['gia_san'].get(k, 0)) for x in G34 if x.get(k)]
    return d(min(v)) if min(v) == max(v) else d(min(v)) + ' – ' + d(max(v))


def sub1(s, pat, new):
    s, n = re.subn(pat, lambda m: new, s, flags=re.S); assert n == 1, (n, pat); return s


# m1 hero
t = rd('modules/goi-cuoc-fpt-gia-re/dau-trang_copN.html')
t = sub1(t, r'(?<=<span class="cop0-gcrb__tag">).*?(?=</span>)', 'Giá cập nhật 12/2026 • XGS-PON')
t = sub1(t, r'(?<=<h1 class="cop0-gcrb__title">).*?(?=</h1>)', 'WiFi 7 FPT: giá gói SpeedX và modem đi kèm')
t = sub1(t, r'(?<=<p class="cop0-gcrb__desc">).*?(?=</p>)', '<strong class="cop0-gcrb__strong">WiFi 7 FPT có giá từ %s/tháng với gói SpeedX1</strong>, tốc độ 1 Gbps cả tải xuống và tải lên, dùng cáp quang XGS-PON. Nhà cần tốc độ cao hơn có SpeedX2 (2 Gbps) và SpeedX10 (10 Gbps).' % g('SpeedX1'))
t = sub1(t, r'(?<=<span class="cop0-gcrb__price-label">).*?(?=</span>)', 'Gói WiFi 7 rẻ nhất')
t = sub1(t, r'(?<=<span class="cop0-gcrb__price-num">).*?(?=</span>)', g('SpeedX1') + '/tháng')
t = sub1(t, r'(?<=<span class="cop0-gcrb__price-note">).*?(?=</span>)', 'Phí hoà mạng %s, thanh toán online giảm %s' % (d(PHI), d(ONL)))
for a, b in (('Gói nào cũng có modem WiFi 6', 'Gói nào cũng có modem WiFi 7'), ('Không thu thêm tiền thiết bị', 'Không đặt cọc, không thu thêm tiền thiết bị'),
             ('Có thể kết nối trong ngày, tùy khu vực', 'Kiểm tra hạ tầng XGS-PON theo địa chỉ trước khi ký')):
    assert t.count(a) == 1, a; t = t.replace(a, b)
t = t.replace('/Files/224/modem-wifi-6-fpt-phong-khach-gia-dinh.jpg', ANH)
t = sub1(t, r'alt="[^"]*" width="1536" height="1024"', 'alt="Khách hàng dùng laptop cạnh modem WiFi 7 FPT BE6500C" width="1536" height="1024"')
m = re.search(r'<a class="cop0-gcrb__zalo[^>]*>.*?</a>', t, re.S); assert m
t = t.replace(m[0], '<a class="cop0-gcrb__zalo gsky-go ws1Link" href="#tinh-gia">Tính giá SpeedX1</a>')
t = t.rstrip('\n') + '\n<script>\n' + rd('templates/goi/dau-trang.js') + '</script>\n'
wr(OUT + '/m1-dau-trang_copN.html', t)

# m2 price cards
src = rd('templates/tinh/build_wifi7.py').split('\nwhere = ')
assert len(src) == 2
sys.argv = ['x', 'data/tinh-ho-chi-minh.json']
ns = {'__file__': os.path.join(R, 'templates/tinh/build_wifi7.py')}
exec(compile(src[0], 'build_wifi7', 'exec'), ns)
W = ns['W']
ns['D'].update(ten='Chưa chọn khu vực', mac_dinh=NH, slug='x'); ns['V'][:] = []; ns['VD'] = -1; ns['DEF'] = NH
for k in list(ns['G']):
    if k != NH: del ns['G'][k]
ns['G'][NH]['gia'].update(P)
ZP = 'Kèm gói ZPlay trên FPT Play'
W['the'] += [
 {'ma': 'SpeedX2', 'ten': 'Gói SpeedX2', 'down': '2 Gbps', 'up': '2 Gbps', 'img': ['/Files/224/tin-tuc/fpt-speedx2-wifi-7.jpg', 'Gói SpeedX2 FPT kèm modem và Access Point WiFi 7 BE6500C', 680, 548],
  'dt': ['Modem WiFi 7 BE6500C', 'Access Point WiFi 7 BE6500C mở rộng vùng phủ', 'Công nghệ XGS-PON tốc độ 2 Gbps', ZP, 'Phù hợp 50 thiết bị']},
 {'ma': 'SpeedX10', 'ten': 'Gói SpeedX10', 'down': '10 Gbps', 'up': '10 Gbps', 'img': ['/Files/224/tin-tuc/1755852131_fpt-speedx10-wifi-7.jpg', 'Gói SpeedX10 FPT kèm modem BE12000Z và Access Point BE15000Z', 680, 548],
  'dt': ['Modem WiFi 7 BE12000Z', 'Access Point WiFi 7 BE15000Z mở rộng vùng phủ', 'Công nghệ XGS-PON tốc độ 10 Gbps', ZP, 'Phù hợp 90 thiết bị']}]
W['title'] = 'Bảng giá các gói WiFi 7 FPT'
W['sub'] = '6 gói Internet WiFi 7 XGS-PON, tốc độ tải xuống và tải lên bằng nhau'
W['note'] = ('Giá áp dụng tại TP.HCM. Combo SpeedX1 và SpeedX2, SpeedX10 chỉ có ở một số khu vực. Phí hoà mạng gói WiFi 7: %s. '
             'Gọi hoặc nhắn Zalo 0933 000 870 để kiểm tra hạ tầng và báo giá tại địa chỉ của bạn.') % d(PHI)
tail = src[1].split("dst = 'modules/lap-mang-fpt")[0]
exec(compile('where = ' + tail, 'build_wifi7_tail', 'exec'), ns)
o = ns['out']
o = sub1(o, r'<div class="wf7__loc" role="button".*?</div>', '')
X = '.w1-freecustom-copN '
css = ('@media only screen and (min-width:1101px){%s.wf7__card{width:31.9%%}%s.wf7__name{min-height:0}%s.wf7__feats{max-height:none}}' % (X, X, X))
assert o.count('</style>') == 1; o = o.replace('</style>', css + '\n</style>')
wr(OUT + '/m2-bang-gia_copN.html', o)

# m3 content
b = lambda x: '<strong class="cop0-gcr__strong">%s</strong>' % x
a = lambda u, x: '<a class="cop0-gcr__link ws1Link" href="%s%s">%s</a>' % (S, u, x)
h2 = lambda x: '<h2 class="cop0-gcr__h2">%s</h2>' % x
p = lambda x: '<p class="cop0-gcr__p">%s</p>' % x
note = lambda x: '<p class="cop0-gcr__note">%s</p>' % x
ds = lambda xs, k='ul': '<%s class="cop0-gcr__list">%s</%s>' % (k, ''.join('<li class="cop0-gcr__li">%s</li>' % x for x in xs), k)


def bang(head, rows, gia=-1):
    th = ''.join('<th class="cop0-gcr__th">%s</th>' % x for x in head)
    tr = ''.join('<tr class="cop0-gcr__tr">%s</tr>' % ''.join('<td class="cop0-gcr__td%s">%s</td>' % ('-price' if j == gia else '', x) for j, x in enumerate(r)) for r in rows)
    return '<div class="cop0-gcr__tablewrap"><table class="cop0-gcr__table"><thead class="cop0-gcr__thead"><tr class="cop0-gcr__tr">%s</tr></thead><tbody class="cop0-gcr__tbody">%s</tbody></table></div>' % (th, tr)


FAQ = [
 ('WiFi 7 FPT giá bao nhiêu một tháng?', 'Gói SpeedX1 giá %s/tháng, SpeedX1 F1 giá %s/tháng ở mọi tỉnh có bán. Tại TP.HCM, SpeedX2 giá %s/tháng, SpeedX10 giá %s/tháng. Phí hoà mạng gói WiFi 7 là %s, đóng một lần.' % (g('SpeedX1'), g('SpeedX1 F1'), g('SpeedX2'), g('SpeedX10'), d(PHI))),
 ('Điện thoại không hỗ trợ WiFi 7 có dùng được không?', 'Dùng được bình thường. Modem WiFi 7 vẫn phát sóng cho điện thoại, laptop chuẩn cũ. Chỉ thiết bị hỗ trợ WiFi 7 mới dùng được các tính năng mới.'),
 ('Gói SpeedX10 có đạt 10 Gbps trên điện thoại không?', 'Không. 10 Gbps là tốc độ đường truyền của gói. Tốc độ đo được còn tùy cổng mạng, chuẩn WiFi của thiết bị và khoảng cách tới modem.'),
 ('Gói WiFi 7 FPT có được tặng FPT Play Box không?', 'Hiện không còn tặng FPT Play Box. Lắp mới thêm box %s. Tivi thông minh cài được ứng dụng FPT Play thì không cần box.' % d(BOX)),
 ('Nên lắp SpeedX1 hay Meta?', 'Hai gói cùng tốc độ 1 Gbps tải xuống và tải lên. Có máy hỗ trợ WiFi 7 hoặc nhà nhiều thiết bị thì chọn SpeedX1. Thiết bị vẫn là WiFi 6 trở xuống thì Meta đủ dùng, phí hoà mạng cũng thấp hơn (%s so với %s).' % (d(C['phi_hoa_mang']), d(PHI))),
 ('Tỉnh nào lắp được WiFi 7 FPT?', 'Gói WiFi 7 cần hạ tầng XGS-PON tại địa chỉ lắp đặt nên chưa có ở mọi nơi. Gọi hoặc nhắn Zalo 0933 000 870, gửi địa chỉ để kiểm tra trước.'),
 ('Đang dùng mạng FPT muốn đổi sang WiFi 7 thì làm sao?', 'Khách đang dùng mạng FPT liên hệ tổng đài 1900 6600 hoặc ứng dụng Hi FPT để kiểm tra và đổi gói.'),
]
M = {'SpeedX1': '1 modem WiFi 7 BE6500C', 'SpeedX1 F1': '1 modem + 1 Access Point WiFi 7'}
body = ''.join([
 h2('So sánh các gói WiFi 7 FPT SpeedX'),
 p('Các gói khác nhau ở tốc độ, số thiết bị phát sóng và có truyền hình hay không.'),
 bang(['Gói cước', 'Tải xuống / Tải lên', 'Giá/tháng', 'Đi kèm', 'Hợp với'], [
  [b('SpeedX1'), '1 / 1 Gbps', g('SpeedX1'), M['SpeedX1'], 'Căn hộ, nhà trệt'],
  [b('SpeedX1 F1'), '1 / 1 Gbps', g('SpeedX1 F1'), M['SpeedX1 F1'], 'Nhà nhiều tầng'],
  [b('Combo SpeedX1 V.VIP'), '1 / 1 Gbps', g('COMBO SPEEDX1 V.VIP'), '1 modem WiFi 7, FPT Play V.VIP', 'Nhà có tivi'],
  [b('Combo SpeedX1 F1 V.VIP'), '1 / 1 Gbps', g('COMBO SPEEDX1 F1 V.VIP'), '1 modem + 1 Access Point WiFi 7, FPT Play V.VIP', 'Nhà nhiều tầng, có tivi'],
  [b('SpeedX2'), '2 / 2 Gbps', g('SpeedX2'), 'Modem + Access Point BE6500C', 'Khoảng 50 thiết bị'],
  [b('SpeedX10'), '10 / 10 Gbps', g('SpeedX10'), 'Modem BE12000Z + Access Point BE15000Z', 'Khoảng 90 thiết bị']], 2),
 note('Giá SpeedX2, SpeedX10 tại TP.HCM. SpeedX1, SpeedX1 F1 đồng giá các tỉnh. Combo SpeedX1 hiện chỉ có ở Hà Nội và TP.HCM, chưa có ở Bình Dương, Vũng Tàu cũ.'),
 h2('SpeedX1 hay gói Meta, Sky?'),
 p('SpeedX1 và Meta cùng tốc độ 1 Gbps hai chiều. Khác nhau ở modem: SpeedX1 dùng WiFi 7, Meta và Sky dùng WiFi 6.'),
 bang(['Tiêu chí', 'Sky', 'Meta', 'SpeedX1'], [
  [b('Giá mỗi tháng'), rg('SKY'), rg('META'), rg('SpeedX1')],
  [b('Phí hoà mạng'), d(C['phi_hoa_mang']), d(C['phi_hoa_mang']), d(PHI)],
  [b('Tải xuống / Tải lên'), '1 Gbps / 300 Mbps', '1 / 1 Gbps', '1 / 1 Gbps'],
  [b('Modem'), 'WiFi 6', 'WiFi 6', 'WiFi 7'],
  [b('Bản thêm thiết bị cho lầu'), 'Sky F1 ' + rg('SKY F1'), 'Meta F1 ' + rg('META F1'), 'SpeedX1 F1 ' + rg('SpeedX1 F1')],
  [b('Hợp với'), 'Xem phim, học online', 'Livestream, gửi file nặng', 'Có máy hỗ trợ WiFi 7, nhà nhiều thiết bị']]),
 ds([b('Chọn SpeedX1') + ' khi bạn có điện thoại, laptop đời mới hỗ trợ WiFi 7 hoặc nhà nhiều thiết bị dùng cùng lúc.',
     b('Chọn ') + a('/meta-fpt', 'gói Meta') + ' khi cần tải lên nhanh mà thiết bị vẫn là WiFi 6 trở xuống.',
     b('Chọn ') + a('/goi-sky-fpt', 'gói Sky') + ' khi chủ yếu xem phim, lướt web và muốn cước nhẹ.']),
 note('Giá tuỳ khu vực, đã gồm VAT. Gói Meta lẻ không bán ở mọi nơi.'),
 h2('Lắp WiFi 7 FPT lần đầu trả bao nhiêu tiền?'),
 p('Chọn trả sau, khi lắp bạn chỉ đóng phí hoà mạng, cước tháng đầu tính theo số ngày dùng.'),
 ds([b('Phí hoà mạng:') + ' %s, thanh toán online giảm %s.' % (d(PHI), d(ONL)),
     b('Trả trước 12 tháng:') + ' tặng thêm 1 tháng cước.',
     b('Công lắp:') + ' miễn phí, không đặt cọc.',
     b('Ngày đóng cước:') + ' trước ngày 12 hằng tháng.']),
 p('Muốn biết đúng số tiền ở phường của bạn, xem bảng tính giá SpeedX1 phía trên.'),
 h2('Modem WiFi 7 FPT đi kèm từng gói'),
 p('FPT cho mượn thiết bị trong thời gian dùng mạng, bạn không phải mua modem.'),
 ds([b('BE6500C:') + ' dùng cho SpeedX1 và SpeedX2.',
     b('BE12000Z:') + ' modem của gói SpeedX10.',
     b('BE15000Z:') + ' Access Point của gói SpeedX10, đặt ở tầng hoặc phòng xa modem.']),
 '<figure class="cop0-gcr__fig ws1Img" data-name="img" style="background-image:url(\'%s\')"><img class="cop0-gcr__img" src="%s" alt="Modem và Access Point WiFi 7 FPT BE6500C của gói SpeedX1 F1" width="1536" height="1024" loading="lazy"></figure>' % (ANH2, ANH2),
 note('Gói SpeedX1 F1 có 1 modem và 1 Access Point WiFi 7 BE6500C.'),
 h2('WiFi 7 khác gì WiFi 6?'),
 p('WiFi 7 (IEEE 802.11be) truyền nhiều dữ liệu hơn và chịu tải tốt hơn khi nhà có nhiều thiết bị cùng dùng.'),
 bang(['Tiêu chí của chuẩn', 'WiFi 6', 'WiFi 7'], [
  ['Độ rộng kênh tối đa', '160 MHz', '320 MHz'], ['Điều chế', '1024-QAM', '4096-QAM'], ['Dùng nhiều băng tần cùng lúc (MLO)', 'Không', 'Có']]),
 note('Đây là mức tối đa của chuẩn. Tốc độ thật tùy modem, thiết bị của bạn và khoảng cách.'),
 p('Gói SpeedX chạy trên cáp quang XGS-PON, tốc độ danh nghĩa 10 Gbps cả hai chiều, nên tải lên nhanh ngang tải xuống. Đọc thêm bài ' + a('/so-sanh-wifi-7-va-wifi-6-fpt', 'so sánh WiFi 7 và WiFi 6 FPT') + '.'),
 h2('Nên chọn gói WiFi 7 FPT nào?'),
 ds([b('Căn hộ, nhà trệt:') + ' SpeedX1.', b('Nhà nhiều tầng:') + ' SpeedX1 F1, có thêm Access Point cho tầng trên.',
     b('Có tivi, xem Ngoại hạng Anh:') + ' Combo SpeedX1 V.VIP.', b('Văn phòng, livestream, truyền file lớn:') + ' SpeedX2 hoặc SpeedX10.']),
 p('Nhà chỉ lướt web, xem phim thì ' + a('/goi-cuoc-fpt-gia-re', 'các gói WiFi 6 giá rẻ hơn') + ' đã đủ dùng.'),
 h2('Cách đăng ký WiFi 7 FPT'),
 ds(['Gọi hoặc nhắn Zalo 0933 000 870, gửi địa chỉ lắp đặt.', 'Nhân viên kiểm tra hạ tầng XGS-PON và báo tổng chi phí.', 'Ký hợp đồng điện tử, kỹ thuật viên FPT đến lắp modem WiFi 7.'], 'ol'),
 h2('Câu hỏi thường gặp về WiFi 7 FPT')] +
 ['<div class="cop0-gcr__faq-item ws1adsitem" data-itemposition="%d"><h3 class="cop0-gcr__faq-q">%s</h3><p class="cop0-gcr__faq-a">%s</p></div>' % (i, q, x) for i, (q, x) in enumerate(FAQ, 1)] +
 ['<div class="cop0-gcr__cta"><p class="cop0-gcr__cta-title">Kiểm tra nhà bạn lắp được WiFi 7 chưa</p><p class="cop0-gcr__cta-text">Gửi địa chỉ qua Hotline/Zalo 0933 000 870, nhân viên FPT Telecom kiểm tra hạ tầng và báo giá.</p><div class="cop0-gcr__cta-actions"><a class="cop0-gcr__btn ws1Link" href="tel:0933000870">Gọi 0933 000 870</a><a class="cop0-gcr__zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="noopener">Nhắn Zalo</a></div></div>'])
css3 = re.search(r'<style>.*?</style>', rd('modules/goi-cuoc-fpt-gia-re/noi-dung_copN.html'), re.S).group(0)
css3 = css3.replace('</style>', X + '.cop0-gcr__fig{width:100%;max-width:72rem;margin:2rem auto 1rem;border-radius:1.6rem;overflow:hidden;background-size:cover;background-position:center;aspect-ratio:3/2}' + X + '.cop0-gcr__img{display:block;width:100%;height:100%;object-fit:cover}</style>')
wr(OUT + '/m3-noi-dung_copN.html', '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">' + css3 + '<div class="cop0-gcr">' + body + '</div>\n')

ORG = {'@type': 'Organization', 'name': 'FPT WiFi Shop', 'url': S}
NAME = {c['ma']: c['ten'] for c in W['the']}
ld = {'@context': 'https://schema.org', '@graph': [
 {'@type': 'WebPage', '@id': U + '#webpage', 'url': U, 'name': TIT, 'description': DES, 'inLanguage': 'vi-VN', 'primaryImageOfPage': S + ANH, 'dateModified': 'NGAY', 'publisher': ORG},
 {'@type': 'Service', '@id': U + '#service', 'name': 'Internet WiFi 7 FPT SpeedX', 'serviceType': 'Internet cáp quang XGS-PON', 'areaServed': {'@type': 'Country', 'name': 'Việt Nam'}, 'provider': dict(ORG, telephone='+84933000870'),
  'offers': [{'@type': 'Offer', 'name': NAME[k], 'price': str(v), 'priceCurrency': 'VND', 'url': U} for k, v in P.items()]},
 {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate([('Trang chủ', S), ('WiFi 7 FPT', U)], 1)]},
 {'@type': 'FAQPage', '@id': U + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in FAQ]}]}
TG = OUT + '/tinh-gia_copN.html'; cu = ngay.doc(TG)
subprocess.run([sys.executable, 'tools/build-goi-tinh-gia.py', 'wifi-7-fpt-speedx', 'wifi7', 'gói SpeedX1'], check=True)
N.xem(TG, cu, ngay.doc(TG))
N.ghi_head('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')
print(len(TIT), TIT); print(len(DES), DES)
