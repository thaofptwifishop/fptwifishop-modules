import json, html, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "tools"))
import km
from urllib.parse import quote
E = html.escape
T = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1]))
C = json.load(open(os.path.join(T, 'cards.json')))
G = D['nhom']
DEF = D['mac_dinh']


def money(n):
    return '{:,}'.format(n).replace(',', '.') + 'đ'


def items(lst, cls, fn):
    return ''.join('<li class="%s ws1adsitem%s"%s>%s</li>' % ((cls, ' ws1NoDelete' if i == 0 else '') + fn(x)) for i, x in enumerate(lst))


def km_the(cards, ma):
    # F1, F2, F3 have no "tra sau": drop that line (Thao 23/12)
    return [x for x in cards['km'] if not (re.search(r'\bF[1-3]\b', ma) and isinstance(x, str) and 'trả sau' in x)]


def card(i, c, green):
    if c['ma'] in D.get('goi_bao_gia', []):
        prices = [('all', 0)]
    elif 'gia' in c:
        prices = [('all', c['gia'])]
    else:
        prices = [(g, G[g]['gia'][c['ma']]) for g in G if c['ma'] in G[g]['gia']]
    if not prices:
        return ''
    shown = dict(prices).get('all')
    if shown is None:
        shown = dict(prices).get(DEF)
    feats = []
    for f in c['dt']:
        feats += km_the(C, c['ma']) if f == 'KM' else [f]
    def feat(f):
        if isinstance(f, list) and isinstance(f[0], list):
            segs = ''.join('<a class="lmt__feat-link ws1Link" href="%s">%s</a>' % (E(h), E(t)) if h else E(t) for t, h in f)
            return ('', '<i class="lmt__feat-icon fas fa-check"></i><span class="lmt__feat-text">%s</span>' % segs)
        if isinstance(f, list):
            return ('', '<i class="lmt__feat-icon fas fa-check"></i><a class="lmt__feat-link ws1Link" href="%s">%s</a>' % (E(f[1]), E(f[0])))
        return ('', '<i class="lmt__feat-icon fas fa-check"></i><span class="lmt__feat-text allowedit">%s</span>' % E(f))
    fl = items(feats, 'lmt__feat', feat)
    pl = ''.join('<li class="lmt__p" data-code="%s">%d</li>' % (g, v) for g, v in prices)
    badge = '<span class="lmt__badge allowedit">%s</span>' % E(c['badge']) if c['badge'] else ''
    if c.get('img'):
        src, alt, w, h = c['img']
        head = ('<div class="lmt__visual"><figure class="lmt__figure ws1Img" data-name="img" style="background-image: url(&quot;%s&quot;); aspect-ratio: %d / %d;">'
                '<img class="lmt__img" src="%s" alt="%s" loading="lazy" width="%d" height="%d"></figure></div>') % (E(quote(src, safe='/_.-')), w, h, E(src), E(alt), w, h)
        body_badge = badge.replace('lmt__badge', 'lmt__tag')
    else:
        body_badge = ''
        head = '<div class="%s">%s<div class="lmt__plan allowedit">%s</div><div class="lmt__target allowedit">%s</div></div>' % (
            'lmt__head-green' if green else 'lmt__head', badge, E(c['plan']), E(c['hop']))
    return ('<li class="lmt__card ws1adsitem%s%s" data-code="%s">'
            '%s'
            '<div class="lmt__body">%s<h4 class="lmt__name ws1Name">%s</h4>'
            '<div class="lmt__row"><span class="lmt__price">%s</span><span class="lmt__unit allowedit">/tháng</span></div>'
            '<div class="lmt__speed"><div class="lmt__speed-text"><span class="lmt__speed-label allowedit">Tốc độ (Download / Upload)</span>'
            '<span class="lmt__speed-val"><i class="lmt__arrow fas fa-arrow-down"></i><span class="lmt__speed-num allowedit">%s</span>'
            '<i class="lmt__arrow fas fa-arrow-up"></i><span class="lmt__speed-num allowedit">%s</span></span></div>'
            '<i class="lmt__speed-icon fas fa-tachometer-alt"></i></div>'
            '<ul class="lmt__feats">%s</ul><ul class="lmt__prices display-none">%s</ul>'
            '<a class="lmt__btn-reg ws1Link" href="tel:0933000870"><span class="lmt__btn-text allowedit">Đăng ký ngay</span></a>'
            '<a class="lmt__btn-zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener"><span class="lmt__btn-text allowedit">Tư vấn qua Zalo</span></a>'
            '</div></li>') % (' ws1NoDelete' if i == 0 else '', ' display-none' if shown is None else '', E(c['ma']),
                              head, body_badge, E(c['ten']),
                              ('Gọi báo giá' if shown == 0 else money(shown)) if shown is not None else '', E(c['down']), E(c['up']), fl, pl)


ten = D['ten']
V = D.get('vung') or []
VD = D.get('vung_mac_dinh', -1)
if V:
    assert V[VD]['gia'] == DEF
regions = ('<ul class="lmt__regions">%s</ul>' % ''.join(
    '<li class="lmt__region%s" data-code="%s" data-def="%s" data-value="%s" role="button" tabindex="0"><span class="lmt__region-text allowedit">%s</span></li>' % (
        ' lmt__region--js-on' if i == VD else '', ','.join(v['nhom']), v['gia'], E(v['ten']), E(v['nhan'])) for i, v in enumerate(V))) if V else ''
where = ten + (' - khu vực ' + V[VD]['ten'] if V else '')
secs = ''
for s in C['sec']:
    cards = ''.join(card(i, c, s.get('xanh')) for i, c in enumerate(s['the']))
    secs += '<div class="lmt__sec" id="lmt-%s"><h3 class="lmt__sec-title ws1Name">%s</h3><ul class="lmt__list">%s</ul></div>' % (s['id'], E(s['ten']), cards)
tabs = items(C['sec'], 'lmt__tab', lambda s: ('', '<a class="lmt__tab-link ws1Link" href="#lmt-%s">%s</a>' % (s['id'], E(s['tab']))))
olds = ''.join('<li class="lmt__old" data-value="%s">%s</li>' % (E(w), E(';'.join(d + '=' + ','.join(ws) for d, ws in m.items()))) for w, m in D.get('ten_cu', {}).items())
groups = ''.join('<li class="lmt__group" data-code="%s" data-value="%s">%s</li>' % (g, E(G[g]['ten']), E(';'.join(G[g]['phuong_xa']))) for g in G)

body = ('<div class="lmt" data-code="%s" data-value="%s"><div class="lmt__container ws1DefaultWidth">'
        '<h2 class="lmt__title ws1Name">Bảng giá lắp mạng FPT %s</h2>'
        '<p class="lmt__intro ws1Des">Giá cước FPT khác nhau theo phường / xã. Chọn phường / xã của bạn để xem đúng giá gói Internet, Combo truyền hình, gói game thủ và doanh nghiệp.</p>'
        '%s<div class="lmt__bar"><span class="lmt__bar-label allowedit">Bạn ở phường / xã nào?</span>'
        '<details class="lmt__picker"><summary class="lmt__picker-head"><span class="lmt__picker-cur">Chọn phường / xã của bạn</span><i class="lmt__picker-icon fas fa-chevron-down"></i></summary>'
        '<div class="lmt__box"><input type="text" class="lmt__search" placeholder="Gõ phường / xã, hoặc quận / huyện cũ..." autocomplete="off" aria-label="Tìm phường / xã"><ul class="lmt__wards"></ul></div></details></div>'
        '<p class="lmt__where"><span class="lmt__where-label allowedit">Đang xem giá ở</span> <span class="lmt__where-name">%s</span></p>'
        '<ul class="lmt__groups display-none">%s</ul><ul class="lmt__olds display-none">%s</ul>'
        '<ul class="lmt__tabs">%s</ul>%s'
        '<p class="lmt__calc"><a class="lmt__calc-link ws1Link allowedit" href="/dang-ky-online?tinh=%s">Tính chi phí đóng lần đầu theo phường của bạn</a></p>'
        '<p class="lmt__note allowedit">Phí hoà mạng 300.000đ (gói Wi-Fi 7 SpeedX1: 750.000đ), công lắp đặt không tính phí, không đặt cọc, cước trả sau từng tháng. Giá và khuyến mãi theo chính sách FPT Telecom từng thời điểm, gọi hoặc nhắn Zalo 0933 000 870 để được báo giá chính xác tại địa chỉ của bạn.</p>'
        '</div>'
        '<div class="lmt__popup"><div class="lmt__overlay"></div><div class="lmt__pbox">'
        '<div class="lmt__close" aria-label="Đóng"><i class="lmt__close-icon fas fa-times"></i></div>'
        '<div class="lmt__ptitle allowedit">Đăng ký gói cước</div><div class="lmt__pplan"></div><div class="lmt__parea"></div>'
        '<div class="lmt__form ws1GeneralForm">'
        '<input type="text" class="lmt__hidden ws1GeneralFormInput" data-formname="goicuoc" value="Đăng ký tư vấn gói cước" tabindex="-1" autocomplete="off">'
        '<input type="text" class="lmt__hidden ws1GeneralFormInput" data-formname="tinhthanh" value="%s" tabindex="-1" autocomplete="off">'
        '<div class="lmt__field ws1adsitem ws1NoDelete"><input class="lmt__input ws1GeneralFormInput" type="text" placeholder="Họ và tên" autocomplete="off" data-formname="hoten"></div>'
        '<div class="lmt__field ws1adsitem"><input class="lmt__input ws1GeneralFormInput lmt-phone" type="tel" inputmode="tel" maxlength="12" placeholder="Số điện thoại" autocomplete="off" data-formname="dienthoai">'
        '<div class="lmt__err allowedit">Số điện thoại chưa đúng (10 số, bắt đầu bằng 0)</div></div>'
        '<div class="lmt__sendbox"><a class="lmt__send ws1GeneralFormSendBtn ws1Link" href="/thank-you"><span class="lmt__send-text allowedit">GỬI ĐĂNG KÝ</span></a></div></div>'
        '<a class="lmt__pcall ws1Link" href="tel:0933000870"><span class="lmt__pcall-text allowedit">Hoặc gọi ngay 0933 000 870</span></a>'
        '</div></div>'
        '</div>') % (DEF, E(ten), E(ten), regions, E(where), groups, olds, tabs, secs, D['slug'], E(ten))

css = open(os.path.join(T, 'lmt.css')).read()
js = open(os.path.join(T, 'lmt.js')).read()
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
       '<style>\n' + css + '</style>\n' + body + '\n<script>\n' + js + '</script>\n' + km.khoi(DEF))
dst = 'modules/lap-mang-fpt-%s/m1-bang-gia_copN.html' % D['slug']
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w').write(out)
print(dst, len(out))
