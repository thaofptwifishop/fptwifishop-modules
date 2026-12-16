import json, html, os, sys
from urllib.parse import quote

# python3 templates/tinh/build_wifi7.py data/tinh-<tinh>.json -> modules/lap-mang-fpt-<tinh>/m5-wifi7_copN.html
# Goi Wi-Fi 7 (mau khoi goi cuoc fpt.vn/internet-wifi-7-xgspon). Noi dung: templates/tinh/wifi7.json.
# Gia theo nhom: data nhom.<N>.gia[<ma>] (dong-bo-gia.py --ghi lay tu /bang-gia-fpt); nhom thieu gia -> "Goi bao gia".
# wifi7_bao_gia: true trong data -> ca 4 goi 'Goi bao gia'; ma trong goi_bao_gia cung vay.
# /lap-mang-fpt: build_wifi7.py data/tinh-ho-chi-minh.json --lmf (ghi de bang khoa 'lmf' trong wifi7.json; gia doi theo cop1098 goi wifi7Tinh.dat)
# Theo phuong / vung khach chon o module bang gia (.lmt) tren cung trang; nut Dang ky ngay -> popup ws1GeneralForm.
E = html.escape
T = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding='utf-8'))
W = json.load(open(os.path.join(T, 'wifi7.json'), encoding='utf-8'))
LMF = '--lmf' in sys.argv
if LMF:
    W.update(W['lmf'])
    W['loc_hint'] = W['chua_chon']
    D['vung'] = []
G = D['nhom']
TINH = D.get('ten_ngan') or D['ten']
W = json.loads(json.dumps(W, ensure_ascii=False).replace('{{TINH}}', TINH))
V = D.get('vung') or []
VD = D.get('vung_mac_dinh', -1)
DEF = D['mac_dinh']
BG = set(c['ma'] for c in W['the']) if D.get('wifi7_bao_gia') else set(D.get('goi_bao_gia', []))
miss = [c['ma'] for c in W['the'] if c['ma'] not in BG and not any(G[g]['gia'].get(c['ma']) for g in G)]
if miss:
    sys.exit('Data chua co gia: %s -> chay python3 tools/dong-bo-gia.py %s --ghi' % (', '.join(miss), sys.argv[1]))


def money(n):
    return '{:,}'.format(n).replace(',', '.') + 'đ'


def plist(ma):
    if ma in BG:
        return ''
    return ''.join('<li class="wf7__p" data-code="%s">%d</li>' % (g, G[g]['gia'][ma]) for g in G if G[g]['gia'].get(ma))


def first_price(ma):
    if ma in BG:
        return None
    if VD >= 0 and V and not V[VD].get('gia'):
        vals = set(G[g]['gia'].get(ma) for g in V[VD]['nhom']) - {None}
        return vals.pop() if len(vals) == 1 else None
    return G[V[VD]['gia'] if VD >= 0 and V else DEF]['gia'].get(ma)


def feat(i, t):
    return ('<li class="wf7__feat ws1adsitem%s"><i class="wf7__check fas fa-check" aria-hidden="true"></i>'
            '<span class="wf7__feat-text allowedit">%s</span></li>') % (' ws1NoDelete' if i == 0 else '', E(t))


def card(i, c):
    src, alt, w, h = c['img']
    v = first_price(c['ma'])
    return ('<li class="wf7__card ws1adsitem%s" data-code="%s">'
            '<div class="wf7__media"><figure class="wf7__fig ws1Img" data-name="img" style="background-image: url(&quot;%s&quot;);">'
            '<img class="wf7__img" src="%s" alt="%s" width="%d" height="%d" loading="lazy"></figure></div>'
            '<div class="wf7__body"><h3 class="wf7__name ws1Name">%s</h3>'
            '<p class="wf7__price"><span class="wf7__amount%s">%s</span><span class="wf7__unit allowedit%s">/tháng</span></p>'
            '<div class="wf7__speed"><div class="wf7__speed-info"><span class="wf7__speed-label allowedit">%s</span><div class="wf7__speed-val">'
            '<span class="wf7__speed-item"><i class="wf7__arrow fas fa-arrow-down" aria-hidden="true"></i><span class="wf7__speed-num allowedit">%s</span></span>'
            '<span class="wf7__speed-item"><i class="wf7__arrow fas fa-arrow-up" aria-hidden="true"></i><span class="wf7__speed-num allowedit">%s</span></span>'
            '</div></div><i class="wf7__gauge fas fa-tachometer-alt" aria-hidden="true"></i></div>'
            '<ul class="wf7__feats">%s</ul><ul class="wf7__prices display-none">%s</ul></div>'
            '<div class="wf7__actions"><a class="wf7__zalo ws1Link" href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener">Tư vấn Zalo</a>'
            '<a class="wf7__btn ws1Link" href="tel:0933000870">Đăng ký ngay</a></div>'
            '</li>') % (' ws1NoDelete' if i == 0 else '', E(c['ma']), E(quote(src, safe='/_.-')), E(src), E(alt), w, h, E(c['ten']),
                        '' if v else ' wf7__amount--js-call', money(v) if v else 'Gọi báo giá', '' if v else ' wf7__unit--js-hide',
                        E(W['speed']), E(c['down']), E(c['up']), ''.join(feat(k, t) for k, t in enumerate(c['dt'])), plist(c['ma']))


where = W['chua_chon'] if LMF else D['ten'] + (' - khu vực ' + V[VD]['ten'] if V and VD >= 0 else '')
body = ('<div class="wf7" data-code="%s" data-value="%s" data-region="%d" data-hint="%s"><div class="wf7__container ws1DefaultWidth">'
        '<div class="wf7__head"><h2 class="wf7__title ws1Name">%s</h2>'
        '<div class="wf7__loc" role="button" tabindex="0" aria-label="%s"><i class="wf7__loc-icon fas fa-map-marker-alt" aria-hidden="true"></i><span class="wf7__loc-name">%s</span></div>'
        '<p class="wf7__sub ws1Des">%s</p></div>'
        '<ul class="wf7__list">%s</ul><p class="wf7__note ws1Des">%s</p>'
        '</div>'
        '<div class="wf7__popup"><div class="wf7__overlay"></div><div class="wf7__pbox">'
        '<div class="wf7__close" aria-label="Đóng"><i class="wf7__close-icon fas fa-times"></i></div>'
        '<div class="wf7__ptitle allowedit">Đăng ký gói cước</div><div class="wf7__pplan"></div><div class="wf7__parea"></div>'
        '<div class="wf7__form ws1GeneralForm">'
        '<input type="text" class="wf7__hidden ws1GeneralFormInput" data-formname="goicuoc" value="Gói Wi-Fi 7" tabindex="-1" autocomplete="off">'
        '<input type="text" class="wf7__hidden ws1GeneralFormInput" data-formname="tinhthanh" value="%s" tabindex="-1" autocomplete="off">'
        '<div class="wf7__field ws1adsitem ws1NoDelete"><input class="wf7__input ws1GeneralFormInput" type="text" placeholder="Họ và tên" autocomplete="off" data-formname="hoten"></div>'
        '<div class="wf7__field ws1adsitem"><input class="wf7__input ws1GeneralFormInput wf7-phone" type="tel" inputmode="tel" maxlength="12" placeholder="Số điện thoại" autocomplete="off" data-formname="dienthoai">'
        '<div class="wf7__err allowedit">Số điện thoại chưa đúng (10 số, bắt đầu bằng 0)</div></div>'
        '<div class="wf7__sendbox"><a class="wf7__send ws1GeneralFormSendBtn ws1Link" href="/thank-you"><span class="wf7__send-text allowedit">GỬI ĐĂNG KÝ</span></a></div></div>'
        '<a class="wf7__pcall ws1Link" href="tel:0933000870"><span class="wf7__pcall-text allowedit">Hoặc gọi ngay 0933 000 870</span></a>'
        '</div></div>'
        '</div>') % (DEF, E('Chưa chọn khu vực' if LMF else D['ten']), VD if V else -1, E(W['loc_hint']), E(W['title']), E(W['loc_hint']), E(where), E(W['sub']),
                     ''.join(card(i, c) for i, c in enumerate(W['the'])), E(W['note']), E('Chưa chọn khu vực' if LMF else D['ten']))

css = open(os.path.join(T, 'wifi7.css'), encoding='utf-8').read()
js = open(os.path.join(T, 'wifi7.js'), encoding='utf-8').read()
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
       '<style>\n' + css + '</style>\n' + body + '\n<script>\n' + js + '</script>\n')
dst = 'modules/lap-mang-fpt/wifi7_copN.html' if LMF else 'modules/lap-mang-fpt-%s/m5-wifi7_copN.html' % D['slug']
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w', encoding='utf-8').write(out)
print(dst, len(out))
