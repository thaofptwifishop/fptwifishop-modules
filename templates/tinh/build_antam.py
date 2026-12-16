import json, html, os, sys
from urllib.parse import quote

# python3 templates/tinh/build_antam.py data/tinh-<tinh>.json -> modules/lap-mang-fpt-<tinh>/m2-an-tam_copN.html
# Goi Sky An Tam 7 tang camera. Gia theo nhom: data nhom.<N>.gia["SKY AN TAM 7" | "SKY AN TAM 7 2CAM"]; thieu gia -> "Goi bao gia".
# Theo phuong khach chon o module bang gia (.lmt) tren cung trang; nut Dang ky ngay -> popup ws1GeneralForm.
# Module khac cung khung (vd Triple): build_antam.py data/tinh-<tinh>.json --cfg triple.json
# /lap-mang-fpt: build_antam.py data/tinh-ho-chi-minh.json --cfg triple-lmf.json (mac_dinh N12, bo vung + dong 'Dang xem gia', gia doi theo cop1098)
#   cfg: root (class goc, mac dinh cam-price), out (ten file), goicuoc; the[i].speed / the[i].feats rieng tung the.
E = html.escape
T = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding='utf-8'))
CFG = sys.argv[sys.argv.index('--cfg') + 1] if '--cfg' in sys.argv else 'antam.json'
A = json.load(open(os.path.join(T, CFG), encoding='utf-8'))
ROOT = A.get('root', 'cam-price')
OUT = A.get('out', 'm2-an-tam')
GOI = A.get('goicuoc', 'Sky An Tâm 7 tặng camera')
if A.get('mac_dinh'):
    D['mac_dinh'] = A['mac_dinh']
if A.get('bo_vung'):
    D['vung'] = []
G = D['nhom']
TINH = D.get('ten_ngan') or D['ten']
A = json.loads(json.dumps(A, ensure_ascii=False).replace('{{TINH}}', TINH))
V = D.get('vung') or []
VD = D.get('vung_mac_dinh', -1)


def plist(cls, ma):
    return ''.join('<li class="%s" data-code="%s">%d</li>' % (cls, g, G[g]['gia'][ma]) for g in G if G[g]['gia'].get(ma))


DEF = D['mac_dinh']


def money(n):
    return '{:,}'.format(n).replace(',', '.') + 'đ'


SKY = G[DEF]['gia'].get('SKY')
FROM = G[DEF]['gia'].get(A['the'][0]['ma'])


def fill(s):
    return E(s).replace('{{SKY}}', '<span class="cam-price__sky">%s</span>' % (' ' + money(SKY) if SKY else '')).replace(
        '{{FROM}}', '<span class="cam-price__from">%s</span>' % (' (từ %s/tháng)' % money(FROM) if FROM else ''))


LINKS = [('Modem Wi-Fi 6', '/modem-fpt-ax3000cv2'), ('camera trong nhà Play4', '/camera-fpt-play-4'), ('camera ngoài trời IQ4S', '/camera-fpt-iq4s')]


def link(t):
    if A.get('link_thiet_bi'):
        for k, h in LINKS:
            t = t.replace(k, '<a class="dev-link ws1Link" href="%s" target="_blank" rel="noopener">%s</a>' % (h, k), 1)
    return t


def feat(i, t):
    return ('<li class="cam-price__feat ws1adsitem%s"><i class="cam-price__check fas fa-check" aria-hidden="true"></i>'
            '<span class="cam-price__feattext allowedit">%s</span></li>') % (' ws1NoDelete' if i == 0 else '', link(E(t)))


def card(i, c):
    src, alt, w, h = c['img']
    feats = ''.join(feat(k, t) for k, t in enumerate([c['dt']] + c.get('feats', A['feats'])))
    v = G[DEF]['gia'].get(c['ma'])
    return ('<li class="cam-price__card ws1adsitem%s" data-code="%s"><div class="cam-price__media">'
            '<figure class="cam-price__fig ws1Img" data-name="img" style="background-image: url(&quot;%s&quot;);">'
            '<img class="cam-price__img" src="%s" alt="%s" width="%d" height="%d" loading="lazy"></figure></div>'
            '<div class="cam-price__body"><span class="cam-price__gift allowedit">Tặng camera</span><div class="cam-price__name ws1Name">%s</div>'
            '<p class="cam-price__price"><span class="cam-price__amount">%s</span><span class="cam-price__unit allowedit">/tháng</span></p>'
            '<div class="cam-price__speed"><span class="cam-price__speedlabel allowedit">Tốc độ (Download / Upload)</span><span class="cam-price__speedval allowedit">%s</span></div>'
            '<ul class="cam-price__feats">%s</ul><ul class="cam-price__prices display-none">%s</ul>'
            '<div class="cam-price__actions"><a class="cam-price__btn ws1Link" href="tel:0933000870">Đăng ký ngay</a>'
            '<a class="cam-price__zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener">Nhắn Zalo tư vấn</a></div>'
            '</div></li>') % (' ws1NoDelete' if i == 0 else '', E(c['ma']), E(quote(src, safe='/_.-')), E(src), E(alt), w, h,
                              E(c['ten']), money(v) if v else 'Gọi báo giá', E(c.get('speed', A['speed'])), feats, plist('cam-price__p', c['ma']))


regions = ('<ul class="cam-price__regions">%s</ul>' % ''.join(
    '<li class="cam-price__region%s" data-code="%s" data-def="%s" data-value="%s" role="button" tabindex="0"><span class="cam-price__region-text allowedit">%s</span></li>' % (
        ' cam-price__region--js-on' if i == VD else '', ','.join(v['nhom']), v['gia'], E(v['ten']), E(v['nhan'])) for i, v in enumerate(V))) if V else ''
where = D['ten'] + (' - khu vực ' + V[VD]['ten'] if V else '')
cards = ''.join(card(i, c) for i, c in enumerate(A['the']))
notes = ''.join('<p class="cam-price__note ws1Des">%s</p>' % fill(n) for n in A.get('notes_rieng', {}).get(D['slug'], A['notes']))

body = ('<div class="cam-price" data-code="%s" data-value="%s"><div class="cam-price__container ws1DefaultWidth">'
        '<div class="cam-price__head"><span class="cam-price__eyebrow allowedit">%s</span><h2 class="cam-price__title ws1Name">%s</h2><p class="cam-price__sub ws1Des">%s</p></div>'
        '%s%s'
        '<ul class="cam-price__list">%s</ul>%s<ul class="cam-price__skys display-none">%s</ul>'
        '</div>'
        '<div class="cam-price__popup"><div class="cam-price__overlay"></div><div class="cam-price__pbox">'
        '<div class="cam-price__close" aria-label="Đóng"><i class="cam-price__close-icon fas fa-times"></i></div>'
        '<div class="cam-price__ptitle allowedit">Đăng ký gói cước</div><div class="cam-price__pplan"></div><div class="cam-price__parea"></div>'
        '<div class="cam-price__form ws1GeneralForm">'
        '<input type="text" class="cam-price__hidden ws1GeneralFormInput" data-formname="goicuoc" value="%s" tabindex="-1" autocomplete="off">'
        '<input type="text" class="cam-price__hidden ws1GeneralFormInput" data-formname="tinhthanh" value="%s" tabindex="-1" autocomplete="off">'
        '<div class="cam-price__field ws1adsitem ws1NoDelete"><input class="cam-price__input ws1GeneralFormInput" type="text" placeholder="Họ và tên" autocomplete="off" data-formname="hoten"></div>'
        '<div class="cam-price__field ws1adsitem"><input class="cam-price__input ws1GeneralFormInput cam-price-phone" type="tel" inputmode="tel" maxlength="12" placeholder="Số điện thoại" autocomplete="off" data-formname="dienthoai">'
        '<div class="cam-price__err allowedit">Số điện thoại chưa đúng (10 số, bắt đầu bằng 0)</div></div>'
        '<div class="cam-price__sendbox"><a class="cam-price__send ws1GeneralFormSendBtn ws1Link" href="/thank-you"><span class="cam-price__send-text allowedit">GỬI ĐĂNG KÝ</span></a></div></div>'
        '<a class="cam-price__pcall ws1Link" href="tel:0933000870"><span class="cam-price__pcall-text allowedit">Hoặc gọi ngay 0933 000 870</span></a>'
        '</div></div>'
        '</div>') % (D['mac_dinh'], E(D['ten']), E(A['eyebrow']), E(A['title']), E(A['sub']), regions, '' if A.get('bo_where') else '<p class="cam-price__where"><span class="cam-price__where-label allowedit">Đang xem giá ở</span> <span class="cam-price__where-name">%s</span></p>' % E(where),
                     cards, notes, plist('cam-price__s', 'SKY'), E(GOI), E(D['ten']))

css = open(os.path.join(T, 'antam.css'), encoding='utf-8').read()
js = open(os.path.join(T, 'antam.js'), encoding='utf-8').read()
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
       '<style>\n' + css + '</style>\n' + body + '\n<script>\n' + js + '</script>\n')
if A.get('link_thiet_bi'):
    css = '.w1-freecustom-copN .dev-link{color:#2a52c9;text-decoration:underline;text-underline-offset:2px;}\n' + css
if ROOT != 'cam-price':
    css, body, js = [x.replace('cam-price', ROOT).replace('camPrice', ROOT.title().replace('-', '')[0].lower() + ROOT.title().replace('-', '')[1:]) for x in (css, body, js)]
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
       '<style>\n' + css + '</style>\n' + body + '\n<script>\n' + js + '</script>\n')
dst = A.get('dst') or 'modules/lap-mang-fpt-%s/%s_copN.html' % (D['slug'], OUT)
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w', encoding='utf-8').write(out)
print(dst, len(out))
