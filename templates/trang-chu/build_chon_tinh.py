#!/usr/bin/env python3
# Usage: python3 templates/trang-chu/build_chon_tinh.py -> modules/trang-chu/chon-tinh_copN.html
import glob
import json
import os
import html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

MIEN = [
    ('nam', 'Miền Nam', 'fa-sun', ['ho-chi-minh', 'dong-nai', 'tay-ninh', 'can-tho', 'an-giang', 'dong-thap', 'vinh-long', 'ca-mau', 'lam-dong']),
    ('trung', 'Miền Trung', 'fa-umbrella-beach', ['da-nang', 'hue', 'khanh-hoa', 'gia-lai', 'dak-lak', 'quang-ngai', 'quang-tri', 'ha-tinh', 'nghe-an', 'thanh-hoa']),
    ('bac', 'Miền Bắc', 'fa-mountain', ['ha-noi', 'hai-phong', 'quang-ninh', 'bac-ninh', 'hung-yen', 'ninh-binh', 'thai-nguyen', 'phu-tho', 'tuyen-quang', 'lao-cai', 'lang-son', 'cao-bang', 'son-la', 'dien-bien', 'lai-chau']),
]
MAC_DINH = 'nam'
LAP_TRONG_NGAY = {'ho-chi-minh', 'dong-nai'}


def tinh(slug):
    d = json.load(open(os.path.join(ROOT, 'data', 'tinh-' + slug + '.json'), encoding='utf-8'))
    vung = [v.get('ten', '') if isinstance(v, dict) else str(v) for v in (d.get('vung') or [])]
    cu = [v.replace(' cũ', '') for v in vung[1:]]
    return d['ten'], cu


def card(slug, first):
    ten, cu = tinh(slug)
    sub = ('Gồm ' + ', '.join(cu) + ' cũ') if cu else 'Báo giá theo phường/xã'
    badge = '<span class="tct__badge">Lắp trong ngày</span>' if slug in LAP_TRONG_NGAY else ''
    key = ' '.join([ten] + cu)
    cls = 'tct__item ws1adsitem' + (' ws1NoDelete' if first else '')
    return ('<li class="%s" data-value="%s"><a class="tct__card ws1Link" href="/lap-mang-fpt-%s" title="Lắp mạng FPT %s">'
            '<span class="tct__pin"><i class="fas fa-map-marker-alt"></i></span>'
            '<span class="tct__info"><span class="tct__name ws1Name">%s</span><span class="tct__sub ws1Des">%s</span>%s</span>'
            '<i class="tct__arrow fas fa-chevron-right"></i></a></li>') % (
        cls, html.escape(key), slug, html.escape(ten), html.escape(ten), html.escape(sub), badge)


def main():
    all_slugs = sorted(os.path.basename(f)[5:-5] for f in glob.glob(os.path.join(ROOT, 'data', 'tinh-*.json')))
    used = [s for m in MIEN for s in m[3]]
    missing = set(all_slugs) - set(used)
    extra = set(used) - set(all_slugs)
    if missing or extra or len(used) != len(set(used)):
        raise SystemExit('mien mismatch: missing %s extra %s' % (sorted(missing), sorted(extra)))

    tabs, panels = [], []
    for i, (code, ten, icon, slugs) in enumerate(MIEN):
        tabs.append('<li class="tct__tabitem ws1adsitem%s"><button type="button" class="tct__tab" data-code="%s">'
                    '<i class="tct__tabicon fas %s"></i><span class="tct__tabname allowedit">%s</span>'
                    '<span class="tct__tabcount">%d tỉnh</span></button></li>' % (' ws1NoDelete' if i == 0 else '', code, icon, ten, len(slugs)))
        items = ''.join(card(s, j == 0) for j, s in enumerate(slugs))
        panels.append('<div class="tct__panel ws1adsitem%s" data-code="%s"><h3 class="tct__ptitle ws1Name">Lắp mạng FPT %s</h3>'
                      '<ul class="tct__list">%s</ul></div>' % (' ws1NoDelete' if i == 0 else '', code, ten, items))

    css = open(os.path.join(os.path.dirname(__file__), 'chon-tinh.css'), encoding='utf-8').read()
    js = open(os.path.join(os.path.dirname(__file__), 'chon-tinh.js'), encoding='utf-8').read()
    js = js.replace('__MAC_DINH__', MAC_DINH)
    body = (
        '<div class="tct"><div class="tct__container ws1DefaultWidth">'
        '<div class="tct__head"><span class="tct__eyebrow allowedit">FPT Telecom 34 tỉnh thành</span>'
        '<h2 class="tct__title ws1Name">Chọn Tỉnh Để Xem Giá Lắp Mạng FPT</h2>'
        '<p class="tct__lead ws1Des">Mỗi tỉnh có bảng giá riêng theo phường/xã sau sáp nhập. Chọn miền, rồi bấm vào tỉnh của anh/chị.</p></div>'
        '<div class="tct__bar"><ul class="tct__tabs">%s</ul>'
        '<div class="tct__search"><i class="tct__sicon fas fa-search"></i>'
        '<input type="text" class="tct__input" placeholder="Tìm tỉnh, vd: Bình Dương, Vũng Tàu..." aria-label="Tìm tỉnh"></div></div>'
        '<div class="tct__panels">%s</div>'
        '<p class="tct__empty allowedit">Không thấy tỉnh này. Gọi 0933 000 870 để được tư vấn khu vực của anh/chị.</p>'
        '</div></div>') % (''.join(tabs), ''.join(panels))
    out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">'
           '<style>%s</style>%s<script>%s</script>') % (css, body, js)
    dst = os.path.join(ROOT, 'modules', 'trang-chu', 'chon-tinh_copN.html')
    open(dst, 'w', encoding='utf-8').write(out)
    print(dst, len(out), 'bytes,', len(used), 'tinh')


main()
