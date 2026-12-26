import json, os, re, subprocess, sys, time, html as H
from collections import OrderedDict

# python3 tools/dong-bo-gia.py data/tinh-<tinh>.json          -> chi bao lech
# python3 tools/dong-bo-gia.py data/tinh-<tinh>.json --ghi    -> ghi gia moi vao data + cards.json
# --nguon <file.html> : doc /bang-gia-fpt da tai san thay vi tai tu web
# Goi Thao chot giu nguyen: data/dong-bo-giu.json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://fptwifishop.vn/bang-gia-fpt'


def load_bgf(src):
    if src:
        return open(src, encoding='utf-8').read()
    return subprocess.run(['curl', '-s', '-m', '30', '%s?t=%d' % (URL, time.time())], capture_output=True, check=True).stdout.decode('utf-8')


def parse(t):
    out = {}
    for m in re.finditer(r'<li class="bgf__card[^"]*" data-code="([^"]+)"', t):
        j = t.find('<ul class="bgf__prices">', m.end())
        k = t.find('</ul>', j)
        p = {}
        for c, v in re.findall(r'data-code="([^"]+)"[^>]*>([^<]*)<', t[j:k]):
            v = v.strip()
            p[c] = int(v) if v.isdigit() else None
        out[H.unescape(m.group(1))] = p
    return out


args = [a for a in sys.argv[1:] if not a.startswith('--')]
ghi = '--ghi' in sys.argv
src = sys.argv[sys.argv.index('--nguon') + 1] if '--nguon' in sys.argv else None
if src in args:
    args.remove(src)
dpath = args[0]
cpath = os.path.join(ROOT, 'templates', 'tinh', 'cards.json')
D = json.load(open(dpath, encoding='utf-8'), object_pairs_hook=OrderedDict)
C = json.load(open(cpath, encoding='utf-8'), object_pairs_hook=OrderedDict)
B = parse(load_bgf(src))
if not B:
    sys.exit('Khong doc duoc the goi nao tu /bang-gia-fpt')

A = json.load(open(os.path.join(ROOT, 'templates', 'tinh', 'antam.json'), encoding='utf-8'))
W7 = json.load(open(os.path.join(ROOT, 'templates', 'tinh', 'wifi7.json'), encoding='utf-8'))
TR = json.load(open(os.path.join(ROOT, 'templates', 'tinh', 'triple.json'), encoding='utf-8'))
the = [c for s in C['sec'] for c in s['the']] + [{'ma': m} for m in OrderedDict.fromkeys([c['ma'] for c in A['the']] + [c['ma'] for c in W7['the']] + [c['ma'] for c in TR['the']])]
GIU = json.load(open(os.path.join(ROOT, 'data', 'dong-bo-giu.json'), encoding='utf-8'))
slug = D.get('slug')
giu = {(m, g): x['ly_do'] for x in GIU['tinh'] if slug not in x.get('tru', []) and slug in x.get('chi', [slug]) for m in x['ma'] for g in x.get('nhom', ['*'])}
giu_ma = lambda m, *g: any((m, k) in giu for k in ('*',) + g)
lech, khong_co, n = [], [], 0
for c in the:
    ma = c['ma']
    if giu_ma(ma):
        continue
    if ma not in B:
        khong_co.append(ma)
        continue
    if 'gia' in c:
        moi = B[ma].get('all')
        n += 1
        if moi is not None and moi != c['gia']:
            lech.append(('chung', ma, c['gia'], moi))
            c['gia'] = moi
        continue
    for g, grp in D['nhom'].items():
        gb = grp.get('ma_bgf', g)
        if giu_ma(ma, gb):
            continue
        if gb in B[ma]:
            moi = B[ma][gb]
        elif 'all' in B[ma]:
            moi = B[ma]['all']
        else:
            khong_co.append('%s @ %s' % (ma, g))
            continue
        cu = grp['gia'].get(ma)
        n += 1
        if cu != moi:
            lech.append((g, ma, cu, moi))
            if moi is None:
                grp['gia'].pop(ma, None)
            else:
                grp['gia'][ma] = moi

f = lambda v: '-' if v is None else '{:,}'.format(v).replace(',', '.')

# canh bao 1: goi co tren /bang-gia-fpt (co gia o nhom cua tinh) nhung trang tinh khong co the
ma_trang = set(c['ma'] for c in the)
ma_nhom = set(grp.get('ma_bgf', g) for g, grp in D['nhom'].items())
thieu_the = sorted(m for m, p in B.items() if m not in ma_trang and m not in GIU['the_khong_co']['ma'] and 'all' not in p and any(p.get(x) is not None for x in ma_nhom))

# canh bao 2: phuong/xa doi nhom so voi data
nf = lambda x: re.sub(r'o([àáảãạ])', lambda m: {'à': 'ò', 'á': 'ó', 'ả': 'ỏ', 'ã': 'õ', 'ạ': 'ọ'}[m.group(1)] + 'a', x.strip().lower())
BGF_MA = {'hue': 'thua-thien-hue'}
tm = BGF_MA.get(D.get('slug', ''), D.get('slug', ''))
T = load_bgf(src)
mp = re.search(r'class="bgf__prov[^"]*" data-code="%s" data-value="([^"]+)"' % re.escape(tm), T)
mac_dinh = mp.group(1) if mp else None
rieng = {}
for g, txt in re.findall(r'class="bgf__over[^"]*" data-code="%s" data-value="([^"]+)">([^<]*)<' % re.escape(tm), T):
    for w in H.unescape(txt).split(';'):
        if w.strip():
            rieng[nf(w)] = g
doi = []
for g, grp in D['nhom'].items():
    cu = grp.get('ma_bgf', g)
    for w in grp.get('phuong_xa', []):
        moi = rieng.get(nf(w), mac_dinh)
        if mac_dinh and moi != cu:
            doi.append((w, g, cu, moi))


def gia_o(ma, g):
    p = B.get(ma, {})
    return p[g] if g in p else p.get(mac_dinh, p.get('all'))


# phuong/xa doi nhom: chuyen thang khi nhom dich da co trong data (cung tinh cu); nhom chua co ma gia dang hien van y nguyen -> khong can lam gi
chuyen, sot = [], []
hien = [c['ma'] for c in the if c['ma'] in B]
for w, g, cu, moi in doi:
    nk = next((k for k, x in D['nhom'].items() if k != g and x.get('ma_bgf', k) == moi and x.get('tinh_cu') == D['nhom'][g].get('tinh_cu')), None)
    khac = ['%s %s->%s' % (m, gia_o(m, cu), gia_o(m, moi)) for m in hien if gia_o(m, cu) != gia_o(m, moi) and not giu_ma(m, cu, moi)]
    if nk:
        chuyen.append((w, g, nk, khac))
    elif khac:
        sot.append((w, cu, moi, khac))
for w, g, nk, _ in chuyen:
    D['nhom'][g]['phuong_xa'].remove(w)
    L = D['nhom'][nk]['phuong_xa']
    L.insert(next((i for i, x in enumerate(L) if nf(x) > nf(w)), len(L)), w)
print('Da so %d gia voi /bang-gia-fpt%s' % (n, '; giu nguyen: ' + ', '.join(sorted(m + ('' if g == '*' else ' @ ' + g) for m, g in giu)) if giu else ''))
print('Lech: %d' % len(lech))
for g, ma, cu, moi in lech:
    print('  %-6s %-22s %s -> %s' % (g, ma, f(cu), f(moi)))
if khong_co:
    print('Khong co tren /bang-gia-fpt (giu nguyen):', ', '.join(sorted(set(khong_co))))
if thieu_the:
    print('CANH BAO goi co gia tren /bang-gia-fpt nhung trang tinh KHONG co the (hoi Thao co them the khong):', ', '.join(thieu_the))
if chuyen:
    print('Doi nhom %d phuong/xa: %s' % (len(chuyen), '; '.join('%s %s->%s%s' % (w, a, b, ' (%s)' % ', '.join(k[:4]) if k else '') for w, a, b, k in chuyen)))
if sot:
    print('CANH BAO %d phuong/xa sang nhom chua co trong data -> them nhom bang tay:' % len(sot))
    for w, cu, moi, k in sot:
        print('  %-28s %s -> %s: %s' % (w, cu, moi, ', '.join(k[:6])))
lech += [('phuong', w, None, None) for w, *_ in chuyen]
if lech and ghi:
    D['dong_bo_gia'] = '/bang-gia-fpt ' + time.strftime('%d/%m/%Y %H:%M')
    json.dump(D, open(dpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if any(x[0] == 'chung' for x in lech):
        json.dump(C, open(cpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Da ghi. Chay tiep: python3 templates/tinh/build.py %s' % dpath)
    print('BAT BUOC sau khi xong moi tinh: python3 tools/dong-bo-trang.py (bang gia chung, /lap-mang-fpt, trang goi...)')
elif lech:
    print('Chua ghi (them --ghi de cap nhat).')
