#!/usr/bin/env python3
# Shared price table (all 34 provinces, province + ward picker, FTEL30) for pages without their own province.
#   python3 templates/gia-chung/build.py --phuong  -> data/phuong/<tinh>.json (commit first when it changes)
#   python3 templates/gia-chung/build.py           -> modules/gia-chung/bang-gia_copN.html
# Cards, CSS, form = templates/tinh (cards.json, lmt.css, lmt.js, build.py); prices = data/tinh-*.json.
import glob, json, os, re, subprocess, sys, unicodedata
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(T)); os.chdir(R)
MAC = 'ho-chi-minh'
FIRST = [MAC, 'ha-noi', 'dong-nai']
VIEW = {'internet-wifi-ca-nhan': ['ca-nhan', 'combo'], 'internet-wifi-cho-game-thu': ['game-thu'],
        'dang-ky-lap-mang-fpt': ['ca-nhan', 'combo', 'game-thu'], 'goi-cuoc-fpt-gia-re': ['ca-nhan', 'combo']}
rd = lambda p: open(p, encoding='utf-8').read()
js_ = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
TINH = {d['slug']: d for d in (json.loads(rd(f)) for f in sorted(glob.glob('data/tinh-*.json')))}
assert len(TINH) == 34, len(TINH)


def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:90])
    return s.replace(a, b)


if '--phuong' in sys.argv:
    os.makedirs('data/phuong', exist_ok=True)
    for s, d in TINH.items():
        w = [[n, g] for g, v in d['nhom'].items() for n in v['phuong_xa']]
        o = {n: ';'.join(k + '=' + ','.join(x) for k, x in m.items()) for n, m in (d.get('ten_cu') or {}).items()}
        open('data/phuong/%s.json' % s, 'w', encoding='utf-8').write(js_({'w': w, 'o': o}))
    print('data/phuong: %d files' % len(TINH)); sys.exit()

sha = subprocess.check_output(['git', 'log', '-1', '--format=%H', '--', 'data/phuong']).decode().strip()
if not sha or subprocess.check_output(['git', 'status', '--porcelain', '--', 'data/phuong']).strip():
    sys.exit('chay --phuong roi commit data/phuong truoc')

src = rd('templates/tinh/build.py').split("\nten = D['ten']\n")
assert len(src) == 2
sys.argv = ['build.py', 'data/tinh-%s.json' % MAC]
ns = {'__file__': os.path.join(R, 'templates', 'tinh', 'build.py')}
exec(compile(src[0], 'tinh/build.py', 'exec'), ns)
C, E, items, km = ns['C'], ns['E'], ns['items'], ns['km']

codes, chung = [], {}
for s in C['sec']:
    for c in s['the']:
        if 'gia' in c and not any(c['ma'] in (d.get('goi_bao_gia') or []) for d in TINH.values()):
            continue
        codes.append(c['ma'])
        if 'gia' in c:
            chung[c['ma']] = c['gia']


def khong_dau(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t.replace('Đ', 'D').replace('đ', 'd')) if unicodedata.category(c) != 'Mn').lower()


def price(d, g, c):
    if c in (d.get('goi_bao_gia') or []):
        return 0
    return chung.get(c) or d['nhom'][g]['gia'].get(c) or None


P = [[s, d['ten'], d['mac_dinh'], d.get('vung_mac_dinh', -1) if d.get('vung') else -1,
      [[v['nhan'], v['ten'], v['nhom'], v['gia']] for v in d.get('vung') or []]] for s, d in TINH.items()]
P.sort(key=lambda p: (FIRST.index(p[0]) if p[0] in FIRST else len(FIRST), khong_dau(p[1])))
DATA = {'c': codes, 'p': P, 'g': {s: {g: [price(d, g, c) for c in codes] for g in d['nhom']} for s, d in TINH.items()}}

secs = ''
for s in C['sec']:
    cards = ''.join(ns['card'](i, c, s.get('xanh')) for i, c in enumerate(s['the']))
    secs += '<div class="lmt__sec" id="lmt-%s"><h3 class="lmt__sec-title ws1Name">%s</h3><ul class="lmt__list">%s</ul></div>' % (s['id'], E(s['ten']), cards)
secs = re.sub(r'<ul class="lmt__prices display-none">.*?</ul>', '', secs)
tabs = items(C['sec'], 'lmt__tab', lambda s: ('', '<a class="lmt__tab-link ws1Link" href="#lmt-%s">%s</a>' % (s['id'], E(s['tab']))))


def picker(kind, cur, ph, aria):
    return ('<details class="lmt__picker lmt__picker--%s"><summary class="lmt__picker-head"><span class="lmt__picker-cur lmt__picker-cur--%s">%s</span><i class="lmt__picker-icon fas fa-chevron-down"></i></summary>'
            '<div class="lmt__box"><input type="text" class="lmt__search lmt__search--%s" placeholder="%s" autocomplete="off" aria-label="%s"><ul class="lmt__wards lmt__wards--%s"></ul></div></details>') % (kind, kind, cur, kind, ph, aria, kind)


m = TINH[MAC]; v = m['vung'][m['vung_mac_dinh']]
tail = re.search(r"'(<p class=\"lmt__note allowedit\">.*?)'\) % \(DEF", src[1], re.S).group(1)
tail = re.sub(r"'\s*\n\s*'", '', tail)
assert tail.count('%s') == 1 and "'" not in tail, tail[:300]
tail = tail.replace('%s', E(m['ten']))
body = ('<div class="lmt" data-code="' + m['mac_dinh'] + '" data-value="' + MAC + '"><div class="lmt__container ws1DefaultWidth">'
        '<h2 class="lmt__title ws1Name">Bảng giá Internet FPT theo khu vực</h2>'
        '<p class="lmt__intro ws1Des">Giá cước FPT khác nhau theo tỉnh thành, phường / xã. Chọn nơi bạn ở để xem đúng giá gói Internet, Combo truyền hình, gói game thủ và doanh nghiệp.</p>'
        '<div class="lmt__bar"><span class="lmt__bar-label allowedit">Xem giá theo nơi bạn ở:</span>'
        + picker('prov', E(m['ten']), 'Gõ tên tỉnh / thành, cũ hoặc mới...', 'Tìm tỉnh / thành')
        + picker('ward', 'Chọn phường / xã của bạn', 'Gõ phường / xã, hoặc quận / huyện cũ...', 'Tìm phường / xã') + '</div>'
        '<ul class="lmt__regions">' + ''.join('<li class="lmt__region%s" role="button" tabindex="0"><span class="lmt__region-text">%s</span></li>' % (' lmt__region--js-on' if i == m['vung_mac_dinh'] else '', E(x['nhan'])) for i, x in enumerate(m['vung'])) + '</ul>'
        '<p class="lmt__where"><span class="lmt__where-label allowedit">Đang xem giá ở</span> <span class="lmt__where-name">' + E(m['ten'] + ' - khu vực ' + v['ten']) + '</span></p>'
        '<ul class="lmt__tabs">' + tabs + '</ul><div class="lmt__secs">' + secs + '</div>' + tail)

js = rd('templates/tinh/lmt.js')
js = js[:js.index('  function setRegion(root, st, i) {')]
js = one(js, "card.querySelectorAll('.lmt__p').forEach(function (p) { var c = p.getAttribute('data-code'); if (c === 'all' || c === g || (wait && codes.indexOf(c) >= 0)) { v = p.textContent.trim(); } });",
         "var code = card.getAttribute('data-code'); if (D.c.indexOf(code) < 0) { return; } v = priceOf(st, code, g, codes); v = v === null ? '' : String(v);")
js = one(js, "root.querySelector('.lmt__picker-cur')", "root.querySelector('.lmt__picker-cur--ward')")
js = one(js, "var ul = root.querySelector('.lmt__wards');", "var ul = root.querySelector('.lmt__wards--ward');")
ini = rd(os.path.join(T, 'init.js'))
ini = one(one(one(ini, '__DATA__', js_(DATA)), '__PHUONG__', 'thaofptwifishop/fptwifishop-modules@%s/data/phuong/' % sha), '__VIEW__', js_(VIEW))
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n'
       + rd('templates/tinh/lmt.css') + rd(os.path.join(T, 'gia.css')) + '</style>\n' + body + '\n<script>\n' + js + ini + '</script>\n' + km.khoi(m['mac_dinh']))
dst = 'modules/gia-chung/bang-gia_copN.html'
open(dst, 'w', encoding='utf-8').write(out)
print(dst, len(out.encode()))
