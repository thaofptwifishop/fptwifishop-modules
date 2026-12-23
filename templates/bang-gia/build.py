import json, html, sys
D = json.load(open('data/gia-quet-fptisp-02-12.json'))
WARDS = json.load(open('data/phuong-xa-34-tinh.json'))
import unicodedata
def wkey(w):
    n = w.split(' ', 2)[-1] if w.startswith('Đặc khu') else w.split(' ', 1)[-1]
    return unicodedata.normalize('NFD', n.lower().replace('đ', 'dz')).encode('ascii', 'ignore')
E = html.escape
IMG = {
    'COMBO GIGA V.VIP': ('/Files/224/tin-tuc/Combo_giga_vvip.jpg', 'Combo Giga V.VIP Internet và Truyền hình FPT'),
    'COMBO SKY V.VIP': ('/Files/224/tin-tuc/Combo_sky_vvip.jpg', 'Combo Sky V.VIP Internet và Truyền hình FPT'),
    'COMBO META V.VIP': ('/Files/224/tin-tuc/Combo_meta_vvip.jpg', 'Combo Meta V.VIP Internet và Truyền hình FPT'),
    'FGAME': ('/Files/224/tin-tuc/Go\u0301i FGame.jpg', 'Gói Internet F-Game FPT cho game thủ'),
}
W6 = 'Modem WiFi 6 AX3000CV2'
W6F1 = 'Trang bị 2 thiết bị WiFi 6 AX3000CV2'
TV = ['App xem truyền hình FPT Play gói V.VIP, gần 120 kênh giải trí, thể thao', 'Xem Ngoại hạng Anh 2026/27']
SECS = [
    ('ca-nhan', 'Gói Internet cá nhân', 'Internet cá nhân', [
        ('GIGA', 'Internet Giga', '300 Mbps', '300 Mbps', [W6, 'Phù hợp 3 – 6 thiết bị']),
        ('GIGA F1', 'Internet Giga F1', '300 Mbps', '300 Mbps', [W6F1, 'Phù hợp 3 – 6 thiết bị']),
        ('SKY', 'Internet Sky', '1 Gbps', '300 Mbps', [W6, 'Phù hợp 7 – 14 thiết bị']),
        ('SKY F1', 'Internet Sky F1', '1 Gbps', '300 Mbps', [W6F1, 'Phù hợp 7 – 14 thiết bị']),
        ('SKY F2', 'Internet Sky F2', '1 Gbps', '300 Mbps', ['Modem Wi-Fi 6 + 2 thiết bị Mesh Wi-Fi 6', 'Phù hợp đến 25 thiết bị']),
        ('SKY F3', 'Internet Sky F3', '1 Gbps', '300 Mbps', ['Modem Wi-Fi 6 + 3 thiết bị Mesh Wi-Fi 6', 'Phù hợp đến 25 thiết bị']),
        ('FGAME', 'Internet F-Game', '1 Gbps', '300 Mbps', [W6, 'Tối ưu chơi game, độ trễ thấp']),
        ('FGAME F1', 'Internet F-Game F1', '1 Gbps', '300 Mbps', [W6F1, 'Tối ưu chơi game, độ trễ thấp']),
        ('META', 'Internet Meta', '1 Gbps', '1 Gbps', [W6, 'Phù hợp trên 14 thiết bị']),
        ('META F1', 'Internet Meta F1', '1 Gbps', '1 Gbps', [W6F1, 'Phù hợp trên 14 thiết bị']),
    ]),
    ('combo', 'Combo Internet + App xem truyền hình FPT Play gói V.VIP', 'Internet + App xem truyền hình FPT Play gói V.VIP', [
        ('COMBO GIGA V.VIP', 'Combo Giga - V.VIP', '300 Mbps', '300 Mbps', [W6] + TV),
        ('COMBO GIGA F1 V.VIP', 'Combo Giga F1 - V.VIP', '300 Mbps', '300 Mbps', [W6F1] + TV),
        ('COMBO SKY V.VIP', 'Combo Sky - V.VIP', '1 Gbps', '300 Mbps', [W6] + TV),
        ('COMBO SKY F1 V.VIP', 'Combo Sky F1 - V.VIP', '1 Gbps', '300 Mbps', [W6F1] + TV),
        ('COMBO META V.VIP', 'Combo Meta - V.VIP', '1 Gbps', '1 Gbps', [W6] + TV),
        ('COMBO META F1 V.VIP', 'Combo Meta F1 - V.VIP', '1 Gbps', '1 Gbps', [W6F1] + TV),
        ('COMBO SPEEDX1 V.VIP', 'Combo SpeedX1 - V.VIP', '1 Gbps', '1 Gbps', ['Trang bị Mesh WiFi 7 BE6500C'] + TV),
        ('COMBO SPEEDX1 F1 V.VIP', 'Combo SpeedX1 F1 - V.VIP', '1 Gbps', '1 Gbps', ['Trang bị 2 Mesh WiFi 7 BE6500C'] + TV),
    ]),
    ('wifi7', 'Internet WiFi 7 XGS-PON', 'Internet WiFi 7 XGS-PON', [
        ('SpeedX1', 'SpeedX1', '1 Gbps', '1 Gbps', ['Trang bị Mesh WiFi 7 BE6500C', 'Công nghệ XGS-PON tốc độ 1 Gbps', 'Phù hợp dưới 20 thiết bị']),
        ('SpeedX1 F1', 'SpeedX1 F1', '1 Gbps', '1 Gbps', ['Trang bị 2 Mesh WiFi 7 BE6500C', 'Công nghệ XGS-PON tốc độ 1 Gbps', 'Phù hợp dưới 20 thiết bị']),
        ('SpeedX2', 'SpeedX2', '2 Gbps', '2 Gbps', ['Modem + Access Point WiFi 7 BE6500C', 'Băng thông quốc tế 10 Mbps', 'Tài khoản FPT Play xem 3 thiết bị', 'Phù hợp 50 thiết bị']),
        ('SpeedX2 PRO', 'SpeedX2 PRO', '2 Gbps', '2 Gbps', ['Modem + Access Point WiFi 7 BE6500C', 'Băng thông quốc tế 10 Mbps', 'Tặng Box & FPT Play xem 5 thiết bị', 'Phù hợp 50 thiết bị']),
        ('SpeedX10', 'SpeedX10', '10 Gbps', '10 Gbps', ['Modem WiFi 7 BE12000Z + Access Point BE15000Z', 'Băng thông quốc tế 20 Mbps', 'Tài khoản FPT Play xem 3 thiết bị', 'Phù hợp 90 thiết bị']),
        ('SpeedX10 PRO', 'SpeedX10 PRO', '10 Gbps', '10 Gbps', ['Modem WiFi 7 BE12000Z + Access Point BE15000Z', 'Băng thông quốc tế 20 Mbps', 'Tặng Box & FPT Play xem 5 thiết bị', 'Phù hợp 90 thiết bị']),
    ]),
    ('doanh-nghiep', 'Internet doanh nghiệp', 'Internet doanh nghiệp', [
        ('Super 300 BIZ', 'Super 300 BIZ', '300 Mbps', '300 Mbps', ['Router Mikrotik RB760iGS + UniFi U7 Lite', 'Doanh nghiệp nhỏ', 'Phù hợp 20 thiết bị']),
        ('Super 300 BIZ Plus', 'Super 300 BIZ Plus', '300 Mbps', '300 Mbps', ['Router Mikrotik RB760iGS + UniFi U7 Lite', 'Có IP tĩnh', 'Phù hợp 20 thiết bị']),
        ('LUX 500', 'LUX 500', '500 Mbps', '500 Mbps', ['Modem WiFi 6 AX3000HV2 + Access Point AX3000C V2', 'Phủ sóng rộng', 'Phù hợp 30 thiết bị']),
        ('LUX 800', 'LUX 800', '800 Mbps', '800 Mbps', ['Modem WiFi 6 AX3000HV2 + Access Point AX3000C V2', 'Băng thông quốc tế 10 Mbps', 'Phù hợp 50 thiết bị']),
        ('Super 500 BIZ', 'Super 500 BIZ', '500 Mbps', '500 Mbps', ['Router Mikrotik RB760iGS + UniFi U7 Lite', 'Băng thông quốc tế 15 Mbps', 'Phù hợp 50 thiết bị']),
        ('Super 500 BIZ Plus', 'Super 500 BIZ Plus', '500 Mbps', '500 Mbps', ['Router Mikrotik RB760iGS + UniFi U7 Lite', 'Băng thông quốc tế 15 Mbps, có IP tĩnh', 'Phù hợp 50 thiết bị']),
        ('Super 600 BIZ', 'Super 600 BIZ', '600 Mbps', '600 Mbps', ['Router Mikrotik RB4011iGS + UniFi U7 PRO', 'Băng thông quốc tế 25 Mbps', 'Phù hợp 100 thiết bị']),
        ('Super 600 BIZ Plus', 'Super 600 BIZ Plus', '600 Mbps', '600 Mbps', ['Router Mikrotik RB4011iGS + UniFi U7 PRO', 'Băng thông quốc tế 25 Mbps, có IP tĩnh', 'Phù hợp 100 thiết bị']),
        ('Super 800 BIZ', 'Super 800 BIZ', '800 Mbps', '800 Mbps', ['Router Mikrotik RB4011iGS + UniFi U7 PRO', 'Băng thông quốc tế 30 Mbps', 'Phù hợp 120 thiết bị']),
        ('Super 800 BIZ Plus', 'Super 800 BIZ Plus', '800 Mbps', '800 Mbps', ['Router Mikrotik RB4011iGS + UniFi U7 PRO', 'Băng thông quốc tế 30 Mbps, có IP tĩnh', 'Phù hợp 120 thiết bị']),
    ]),
]
PROVS = [
    ('ho-chi-minh', 'TP. Hồ Chí Minh (gồm Bình Dương, Vũng Tàu)'), ('dong-nai', 'Đồng Nai'), ('tay-ninh', 'Tây Ninh'),
    ('an-giang', 'An Giang'), ('ca-mau', 'Cà Mau'), ('can-tho', 'Cần Thơ'), ('dong-thap', 'Đồng Tháp'), ('vinh-long', 'Vĩnh Long'),
    ('da-nang', 'Đà Nẵng'), ('dak-lak', 'Đắk Lắk'), ('gia-lai', 'Gia Lai'), ('ha-tinh', 'Hà Tĩnh'), ('thua-thien-hue', 'Huế'),
    ('khanh-hoa', 'Khánh Hòa'), ('lam-dong', 'Lâm Đồng'), ('nghe-an', 'Nghệ An'), ('quang-ngai', 'Quảng Ngãi'), ('quang-tri', 'Quảng Trị'), ('thanh-hoa', 'Thanh Hóa'),
    ('ha-noi', 'Hà Nội'), ('bac-ninh', 'Bắc Ninh'), ('cao-bang', 'Cao Bằng'), ('dien-bien', 'Điện Biên'), ('hai-phong', 'Hải Phòng'), ('hung-yen', 'Hưng Yên'),
    ('lai-chau', 'Lai Châu'), ('lang-son', 'Lạng Sơn'), ('lao-cai', 'Lào Cai'), ('ninh-binh', 'Ninh Bình'), ('phu-tho', 'Phú Thọ'), ('quang-ninh', 'Quảng Ninh'),
    ('son-la', 'Sơn La'), ('thai-nguyen', 'Thái Nguyên'), ('tuyen-quang', 'Tuyên Quang'),
]
assert len(PROVS) == 34 and set(p for p, _ in PROVS) == set(D['tinh'])
LBL = {'N1': '8 tỉnh Bắc (Bắc Ninh, Phú Thọ...)', 'N2': '7 tỉnh (Thanh Hóa, Nghệ An...)', 'N3': '6 tỉnh Trung (Đà Nẵng, Huế...)', 'N4': '5 tỉnh miền Tây (Cần Thơ...)',
       'N5': 'Khánh Hòa, Lâm Đồng', 'N6': 'Đồng Nai', 'N7': 'Hà Nội', 'N8': 'Hải Phòng', 'N9': 'TP.HCM (gồm Bình Dương, Vũng Tàu)', 'N10': 'Quảng Ninh', 'N11': 'Tây Ninh'}
NAT = D['chung_toan_quoc']


from urllib.parse import quote
def urlq(s):
    return quote(s, safe='/_.-')


def li_list(items, cls, inner):
    out = []
    for i, it in enumerate(items):
        out.append('<li class="%s ws1adsitem%s"%s>%s</li>' % (cls, ' ws1NoDelete' if i == 0 else '', inner[i][0], inner[i][1]))
    return ''.join(out)


def card(i, c, tag):
    code, name, down, up, feats = c
    prices = []
    if code in NAT:
        prices.append(('all', NAT[code]))
    else:
        for g in sorted(D['nhom'], key=lambda x: int(x[1:])):
            v = D['nhom'][g].get(code)
            if v:
                prices.append((g, v))
    vis = ''
    if code in IMG:
        src, alt = IMG[code]
        vis = ('<div class="bgf__visual"><figure class="bgf__figure ws1Img" data-name="img" style="background-image: url(&quot;%s&quot;);">'
               '<img class="bgf__img" src="%s" alt="%s" loading="lazy" width="528" height="380"></figure></div>') % (E(urlq(src)), E(src), E(alt))
    fl = li_list(feats, 'bgf__feature', [('', '<i class="bgf__check fas fa-check"></i><span class="bgf__feature-text allowedit">%s</span>' % E(f)) for f in feats])
    pl = li_list(prices, 'bgf__price', [(' data-code="%s"' % g, str(v)) for g, v in prices]) if prices else ''
    return ('<li class="bgf__card ws1adsitem%s" data-code="%s">%s<div class="bgf__body">'
            '<span class="bgf__badge allowedit"></span>'
            '<h3 class="bgf__name ws1Name">%s</h3><span class="bgf__tagline ws1Des">%s</span>'
            '<div class="bgf__cost"><span class="bgf__amount"></span><span class="bgf__unit allowedit">/tháng</span></div><span class="bgf__where"></span>'
            '<div class="bgf__speed"><span class="bgf__speed-down"><i class="bgf__speed-arrow fas fa-arrow-down"></i><span class="bgf__speed-num allowedit">%s</span></span>'
            '<span class="bgf__speed-up"><i class="bgf__speed-arrow fas fa-arrow-up"></i><span class="bgf__speed-num allowedit">%s</span></span></div>'
            '<ul class="bgf__features">%s</ul><ul class="bgf__prices">%s</ul>'
            '<div class="bgf__action"><a class="bgf__call ws1Link" href="tel:0933000870"><i class="bgf__call-icon fas fa-phone-alt"></i>0933 000 870</a>'
            '<a class="bgf__zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="noopener">Zalo</a></div></div></li>') % (
        ' ws1NoDelete' if i == 0 else '', E(code), vis, E(name), E(tag), E(down), E(up), fl, pl)


provs = li_list(PROVS, 'bgf__prov', [(' data-code="%s" data-value="%s"' % (s, D['tinh'][s]['nhom']),
                                      '<span class="bgf__prov-name allowedit">%s</span><span class="bgf__prov-note allowedit">chưa duyệt</span><span class="bgf__prov-wards">%s</span>' % (E(n), E(';'.join(sorted(WARDS[s], key=wkey))))) for s, n in PROVS])
gk = sorted(D['nhom'], key=lambda x: int(x[1:]))
grps = li_list(gk, 'bgf__group', [(' data-code="%s"' % g, E('%s · %s' % (g, LBL[g]))) for g in gk])
secs = ''.join('<div class="bgf__sec" data-code="%s"><h2 class="bgf__sec-title ws1Name">%s</h2><ul class="bgf__list">%s</ul></div>' % (
    k, E(t), ''.join(card(i, c, tag) for i, c in enumerate(cs))) for k, t, tag, cs in SECS)

body = ('<div class="bgf"><div class="bgf__container ws1DefaultWidth">'
        '<div class="bgf__head"><span class="bgf__eyebrow allowedit">Bảng giá FPT Telecom</span>'
        '<h1 class="bgf__title ws1Name">Bảng giá Internet FPT theo tỉnh thành</h1>'
        '<p class="bgf__sub ws1Des">Chọn tỉnh / thành để xem giá gói cước áp dụng tại khu vực của bạn.</p></div>'
        '<div class="bgf__bar"><span class="bgf__bar-label allowedit">Bạn đang xem giá tại</span>'
        '<details class="bgf__picker"><summary class="bgf__picker-head"><span class="bgf__picker-cur">TP. Hồ Chí Minh</span><i class="bgf__picker-icon fas fa-chevron-down"></i></summary>'
        '<ul class="bgf__provs">%s</ul></details>'
        '<details class="bgf__wpick"><summary class="bgf__picker-head"><span class="bgf__wpick-cur">Tất cả phường / xã</span><i class="bgf__picker-icon fas fa-chevron-down"></i></summary>'
        '<div class="bgf__wbox"><input type="text" class="bgf__wsearch" placeholder="Gõ tên phường / xã..." autocomplete="off"><ul class="bgf__wlist"></ul></div></details></div>'
        '<ul class="bgf__groups">%s</ul><ul class="bgf__overs"></ul>%s'
        '<p class="bgf__note allowedit">Giá có thể thay đổi theo chính sách FPT Telecom. Gọi 0933 000 870 để được báo giá chính xác tại địa chỉ của bạn.</p>'
        '</div></div>') % (provs, grps, secs)

css = open('templates/bang-gia/bgf.css').read()
js = open('templates/bang-gia/bgf.js').read()
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
       '<link href="https://mitmmarketing.com/Styles/fontawesome/all.min.css" class="ws1TempMitmIcon" rel="stylesheet" type="text/css">\n'
       '<style>\n' + css + '</style>\n' + body + '\n<script>\n' + js + '</script>\n')
open(sys.argv[1], 'w').write(out)
print(len(out))
