#!/usr/bin/env python3
# python3 tools/tao-data.py <tinh> --nguon bgf.html --lap trong_ngay|24h|hen_lich [--mac-dinh "Tỉnh X"] [--ra file] [--ghi-de]
# Builds data/tinh-<tinh>.json from /bang-gia-fpt (wards + price groups + prices) and the legacy CSV (old province per ward).
# Then fill data["seo"] (TODO fields) and run: python3 tools/tinh.py <tinh>
import csv
import html as H
import json
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict as O

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = sys.argv[1:]
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
BGF_MA = {'hue': 'thua-thien-hue'}
slug = {v: k for k, v in BGF_MA.items()}.get(a[0], a[0])
ma_bgf = BGF_MA.get(slug, slug)
LAP = opt('--lap')
if LAP not in ('trong_ngay', '24h', 'hen_lich'):
    sys.exit('--lap trong_ngay | 24h | hen_lich')
dst = opt('--ra', os.path.join(R, 'data', 'tinh-%s.json' % slug))
if os.path.exists(dst) and '--ghi-de' not in a:
    sys.exit(dst + ' da co (them --ghi-de de ghi lai)')
t = open(opt('--nguon'), encoding='utf-8').read()

T = {'òa': 'oà', 'óa': 'oá', 'ỏa': 'oả', 'õa': 'oã', 'ọa': 'oạ', 'òe': 'oè', 'óe': 'oé', 'ỏe': 'oẻ', 'õe': 'oẽ', 'ọe': 'oẹ',
     'ùy': 'uỳ', 'úy': 'uý', 'ủy': 'uỷ', 'ũy': 'uỹ', 'ụy': 'uỵ'}


def key(s):
    s = unicodedata.normalize('NFC', s).lower()
    for x, y in T.items():
        s = s.replace(x, y)
    return s


def slugify(s):
    s = unicodedata.normalize('NFD', s.replace('Đ', 'D').replace('đ', 'd'))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()).strip('-')


def short(p):
    return re.sub(r'^(Tỉnh|Thành phố)\s+', '', p)


m = re.search(r'class="bgf__prov[^"]*" data-code="%s" data-value="([^"]+)"><span class="bgf__prov-name[^"]*">([^<]*)</span>'
              r'<span class="bgf__prov-note[^"]*">[^<]*</span><span class="bgf__prov-wards">([^<]*)' % re.escape(ma_bgf), t)
if not m:
    sys.exit('khong thay tinh %s tren /bang-gia-fpt (them vao BGF_MA neu ma khac ten tinh)' % ma_bgf)
DEF, TEN, wards = m.group(1), H.unescape(m.group(2)), H.unescape(m.group(3)).split(';')
over = O()
for g, ws in re.findall(r'class="bgf__over[^"]*" data-code="%s" data-value="([^"]+)">([^<]*)' % re.escape(ma_bgf), t):
    for w in H.unescape(ws).split(';'):
        over[w] = g
labels = {c: H.unescape(x) for c, x in re.findall(r'class="bgf__group[^"]*" data-code="([^"]+)">([^<]*)', t)}

B = {}
for cm in re.finditer(r'<li class="bgf__card[^"]*" data-code="([^"]+)"', t):
    j = t.find('<ul class="bgf__prices">', cm.end())
    p = {}
    for c, v in re.findall(r'data-code="([^"]+)"[^>]*>([^<]*)<', t[j:t.find('</ul>', j)]):
        v = v.strip()
        p[c] = int(v) if v.isdigit() else None
    B[H.unescape(cm.group(1))] = p
C = json.load(open(os.path.join(R, 'templates', 'tinh', 'cards.json'), encoding='utf-8'))
A = json.load(open(os.path.join(R, 'templates', 'tinh', 'antam.json'), encoding='utf-8'))
W7 = json.load(open(os.path.join(R, 'templates', 'tinh', 'wifi7.json'), encoding='utf-8'))
codes = list(O.fromkeys([c['ma'] for s in C['sec'] for c in s['the'] if 'gia' not in c] + [c['ma'] for c in A['the']] + [c['ma'] for c in W7['the']]))


def gia(g):
    out = O()
    for ma in codes:
        v = B.get(ma, {}).get(g, B.get(ma, {}).get('all'))
        if isinstance(v, int):
            out[ma] = v
    return out


rows = [r for r in csv.DictReader(open(os.path.join(R, 'data', 'convert_legacy_2025_simple.csv'), encoding='utf-8')) if slugify(short(r['newProvince'])) == slug]
if not rows:
    sys.exit('CSV khong co tinh moi slug ' + slug)
HC = rows[0]['newProvince']
by, whole = {}, {}
for r in rows:
    by.setdefault(key(r['newWard']), []).append(r['province'])
    if r['isDividedWard'] != 'True':
        whole.setdefault(key(r['newWard']), []).append(r['province'])
def _doi(w):
    for a, b in (('Phường ', 'Xã '), ('Xã ', 'Phường ')):
        if w.startswith(a) and key(b + w[len(a):]) in by:
            return b + w[len(a):]
    return w
doi = {w: _doi(w) for w in wards if key(w) not in by and _doi(w) != w}
if doi:
    print('doi loai phuong/xa theo CSV (/bang-gia-fpt ghi sai):', doi)
    wards = [doi.get(w, w) for w in wards]
miss = [w for w in wards if key(w) not in by]
if miss:
    sys.exit('phuong/xa khong co trong CSV: %s' % miss)
cu = {w: Counter(whole.get(key(w)) or by[key(w)]).most_common(1)[0][0] for w in wards}
amb = {w: dict(Counter(whole[key(w)])) for w in wards if len(set(whole.get(key(w), []))) > 1}
mix = {w: dict(Counter(by[key(w)])) for w in wards if len(set(by[key(w)])) > 1}
olds = sorted(set(cu.values()), key=lambda p: (short(p) != short(HC), -list(cu.values()).count(p)))
if opt('--mac-dinh'):
    olds.remove(opt('--mac-dinh'))
    olds.insert(0, opt('--mac-dinh'))
merged = len(olds) > 1


def gname(p, g):
    base = short(p) + (' cũ' if merged else '')
    if g == DEF:
        return base
    sky = gia(g).get('SKY')
    return base + ' - ' + ('Sky %dk' % (sky // 1000) if sky else labels.get(g, g).split('·')[-1].strip())


nhom, vung, letters = O(), [], ['', 'B', 'C', 'D', 'E']
for i, p in enumerate(olds):
    vn = []
    for g in [DEF] + list(O.fromkeys(over.values())):
        ws = sorted([w for w in wards if cu[w] == p and over.get(w, DEF) == g], key=key)
        if not ws:
            continue
        code = g if g not in nhom else g + letters[i]
        grp = O(ten=gname(p, g if vn or g == DEF else DEF))
        if code != g:
            grp['ma_bgf'] = g
        grp['tinh_cu'] = p
        grp['gia'] = gia(g)
        grp['phuong_xa'] = ws
        nhom[code] = grp
        vn.append(code)
    vung.append(O(nhan=short(p), ten=short(p) + ' cũ', nhom=vn, gia=vn[0]))

TEN_N = short(HC)
cu_names = [short(p) + ' cũ' for p in olds[1:]]
vung_chu = TEN_N if not merged else ', '.join([TEN_N] + cu_names[:-1]) + ' và ' + cu_names[-1]
sky = [g['gia']['SKY'] for g in nhom.values() if g['gia'].get('SKY')]
lap_txt = {'trong_ngay': 'lắp trong ngày, ', '24h': 'lắp trong ngày hoặc 24 giờ, ', 'hen_lich': ''}[LAP]
gom = (', gồm cả ' + ' và '.join(cu_names)) if merged else ''
nn = O()
for g in O.fromkeys(over.values()):
    ws = [w for w in wards if over.get(w) == g]
    lab = ('%d phường trung tâm' if all(w.startswith('Phường') for w in ws) else '%d phường, xã') % len(ws)
    for code, grp in nhom.items():
        if grp.get('ma_bgf', code) == g and ' - ' in grp['ten']:
            nn[code] = lab
TODO = 'TODO'
D = O(slug=slug, ten=TEN_N, ten_ngan=TEN_N, ten_hanh_chinh=HC,
      metatitle='Lắp Mạng FPT %s – Giá Theo Phường, %s' % (TEN_N, {'trong_ngay': 'Lắp Trong Ngày', '24h': 'Có Mạng Trong 24 Giờ', 'hen_lich': 'Đăng Ký Nhanh'}[LAP]),
      mo_ta='Bảng giá lắp mạng FPT %s theo phường/xã mới%s. Internet từ %s/tháng, %smodem WiFi 6. Gọi/Zalo 0933 000 870.' % (
          TEN_N, gom, '{:,}'.format(min(sky)).replace(',', '.') + 'đ', lap_txt),
      khu_vuc_schema=O([('@type', 'AdministrativeArea'), ('name', HC)]),
      mac_dinh=DEF)
if merged:
    D['vung'] = vung
    D['vung_mac_dinh'] = 0
D['nguon'] = '/bang-gia-fpt %s (nhóm %s); tỉnh cũ theo vietnamadminunits; sinh bằng tools/tao-data.py' % (labels.get(DEF, DEF), ', '.join(O.fromkeys([DEF] + list(over.values()))))
D['nhom'] = nhom
D['goi_bao_gia'] = ['SpeedX1']
D['wifi7_bao_gia'] = True
D['thong_tin'] = O(lap=LAP, vung_chu=vung_chu, an_tam_7='Gọi báo giá', wifi7='giữ module, Gọi báo giá',
                   vung=('%d vùng theo tỉnh cũ, mặc định %s cũ' % (len(olds), short(olds[0]))) if merged else '1 vùng')
D['seo'] = O(h2='Lắp mạng FPT %s: bảng giá theo phường, xã và cách đăng ký' % TEN_N, tom_tat=TODO, mo_dau=TODO, gia_h3=TODO, gia_intro=TODO,
             nhan_nhom=nn, ghi_chu_gia=TODO, phuong=['Sau sáp nhập, tìm phường, xã của mình ở đâu?' if merged else 'Tìm phường, xã của mình ở đâu?', TODO, TODO],
             faq=[[TODO, TODO], [TODO, TODO]], ket=TODO)
json.dump(D, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(dst)
print('Tinh moi:', HC, '| phuong/xa:', len(wards), '| nhom mac dinh:', DEF, labels.get(DEF))
for code, g in nhom.items():
    print('  %-5s %-28s %3d  Sky %s' % (code, g['ten'], len(g['phuong_xa']), g['gia'].get('SKY')))
if mix:
    print('%d phuong co ten cu trung o tinh khac (xa cu bi chia tach), da chon tinh theo xa cu nhap nguyen; ten-cu.py se loc' % len(mix))
if amb:
    print('CAN KIEM TAY (xa cu nhap nguyen thuoc >1 tinh cu):', amb)
import subprocess
subprocess.run(['python3', os.path.join(R, 'tools', 'ten-cu.py'), dst], check=True)
subprocess.run(['python3', os.path.join(R, 'tools', 'seo', 'nhap-seo.py'), dst], check=True)
print('Con lai: doc + sua ban nhap "seo" (xoa khoa _nhap), roi python3 tools/tinh.py', slug)
