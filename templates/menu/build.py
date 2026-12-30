#!/usr/bin/env python3
"""Menu dau trang: python3 templates/menu/build.py -> modules/menu/menu_copN.html (tinh lay tu modules/trang-chu/chon-tinh_copN.html)"""
import re, html, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
T = R / 'templates/menu'
src = (R / 'modules/trang-chu/chon-tinh_copN.html').read_text(encoding='utf-8')
MIEN = [('bac', 'Miền Bắc'), ('trung', 'Miền Trung'), ('nam', 'Miền Nam')]
E = lambda s: html.escape(s, quote=False)

def tinh(code):
    p = src.split('tct__panel ws1adsitem', 1)[1]
    seg = re.search(r'data-code="%s"><h3.*?</ul>' % code, src, re.S).group(0)
    return re.findall(r'href="(/lap-mang-fpt-[^"]+)".*?tct__name ws1Name">([^<]+)<', seg, re.S)

MENU = [
    ('Trang chủ', '/', 'fa-home-alt', None),
    ('Internet', '/lap-mang-fpt', 'fa-wifi', [
        ('Internet cá nhân', '/internet-wifi-ca-nhan', 'fa-user'),
        ('Internet gia đình', '/lap-mang-fpt', 'fa-home-heart'),
        ('Internet game thủ', '/f-game-fpt', 'fa-gamepad-alt'),
        ('Internet doanh nghiệp', '/fpt-doanh-nghiep', 'fa-building'),
        ('Gói giá rẻ nhất', '/goi-cuoc-fpt-gia-re', 'fa-tags'),
        ('Tính chi phí online', '/dang-ky-online', 'fa-calculator'),
        ('Tạo báo giá', '/bao-gia-internet-fpt', 'fa-file-invoice-dollar'),
        ('Modem & Mesh WiFi', '/modem-access-point-fpt', 'fa-router')]),
    ('Gói cước', '/cac-goi-mang-fpt', 'fa-layer-group', [
        ('Gói Sky', '/goi-sky-fpt', 'fa-cloud'),
        ('Gói Giga', '/giga-fpt', 'fa-tachometer-alt'),
        ('Gói Meta', '/meta-fpt', 'fa-rocket'),
        ('Gói WiFi 7', '/wifi-7-fpt-speedx', 'fa-bolt'),
        ('Gói đa phiên', '/goi-da-phien-fpt', 'fa-network-wired')]),
    ('Truyền hình', '/lap-dat-fpt-play', 'fa-tv', None),
    ('Camera', '/fpt-camera', 'fa-cctv', None),
    ('Khu vực', '/#w1-freecustom-cop1099', 'fa-map-marker-alt', 'TINH'),
    ('Khuyến mãi', '/khuyen-mai-lap-mang-fpt', 'fa-gift', None),
    ('Hỗ trợ', '/lien-he', 'fa-headset', [
        ('Tin tức', '/tin-tuc', 'fa-newspaper'),
        ('Điểm giao dịch FPT', '/diem-giao-dich-fpt', 'fa-map-marked-alt'),
        ('Liên hệ', '/lien-he', 'fa-comment-alt-dots'),
        ('Cộng tác viên', '/cong-tac-vien', 'fa-users')]),
]
nd = lambda i: ' ws1NoDelete' if i == 0 else ''

def drop(ch):
    if ch == 'TINH':
        o = ''
        for i, (c, ten) in enumerate(MIEN):
            ds = tinh(c)
            li = ''.join('<li class="mnt__pitem ws1adsitem%s"><a class="mnt__plink ws1Link ws1Name allowedit" href="%s">%s</a></li>' % (nd(k), u, E(n)) for k, (u, n) in enumerate(ds))
            o += '<div class="mnt__region mnt__region--%s ws1adsitem%s"><span class="mnt__rname allowedit">%s</span><ul class="mnt__plist">%s</ul></div>' % (c, nd(i), ten, li)
        return '<div class="mnt__drop mnt__drop--wide"><div class="mnt__panel mnt__panel--wide">%s</div></div>' % o
    li = ''.join('<li class="mnt__sitem ws1adsitem%s"><a class="mnt__slink ws1Link" href="%s"><i class="mnt__sicon far %s"></i><span class="mnt__sname ws1Name allowedit">%s</span></a></li>' % (nd(k), u, ic, E(n)) for k, (n, u, ic) in enumerate(ch))
    return '<div class="mnt__drop"><ul class="mnt__panel">%s</ul></div>' % li

items = ''
for i, (n, u, ic, ch) in enumerate(MENU):
    caret = '<i class="mnt__caret far fa-angle-down"></i>' if ch else ''
    cls = ('mnt__item mnt__item--has' if ch else 'mnt__item') + (' mnt__item--wide' if ch == 'TINH' else '')
    items += '<li class="%s ws1adsitem%s"><a class="mnt__link ws1Link" href="%s"><span class="mnt__icon"><i class="mnt__fa far %s"></i></span><span class="mnt__name"><span class="mnt__text ws1Name allowedit">%s</span>%s</span></a>%s</li>' % (cls, nd(i), u, ic, E(n), caret, drop(ch) if ch else '')

# texts that replace an ended promotion on every page (data/het-han.json, last day in data/chung.json)
H = json.loads((R / 'data/het-han.json').read_text(encoding='utf-8'))
het = ''
for x in json.loads((R / 'data/chung.json').read_text(encoding='utf-8'))['dot_khuyen_mai']:
    if x['ma'] in H:
        k = json.dumps(dict(H[x['ma']], den=x['den']), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        het += '<script>' + (T / 'het-han.js').read_text(encoding='utf-8').strip().replace("'{{HET_HAN}}'", k) + '</script>'

body = (T / 'menu.html').read_text(encoding='utf-8').replace('{{ITEMS}}', items)
# menu.js: menu + search box (-> /tim-kiem); thanh.js: call/Zalo bar at the bottom on phones, only on pages that have no bar of their own
js = ''.join('<script>%s</script>' % (T / f).read_text(encoding='utf-8').strip() for f in ('menu.js', 'thanh.js'))
out = '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN"><style>%s</style>%s%s%s\n' % (
    (T / 'menu.css').read_text(encoding='utf-8').strip(), body.strip(), het, js)
assert not re.search(r'^\s*//', out, re.M), 'Light joins lines: a // comment would switch off the rest of the script'
(R / 'modules/menu/menu_copN.html').write_text(out, encoding='utf-8')
print(len(out), {c: len(tinh(c)) for c, _ in MIEN})
