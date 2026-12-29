#!/usr/bin/env python3
# python3 templates/tinh/build_diem.py data/tinh-<tinh>.json -> modules/lap-mang-fpt-<tinh>/m7-diem-giao-dich_copN.html
# FPT offices of one province (data/phong-giao-dich.json), above the footer. Cards + map frame are those of /diem-giao-dich-fpt
# (tools/diem_giao_dich.py, templates/goi/diem-giao-dich.css|js); diem-giao-dich.css|js here only add the old-province buttons, "Xem them"
# and the order: the office of the ward picked in the price table first, then those of the same old district.
import html
import json
import os
import re
import sys
import unicodedata

T = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(os.path.dirname(T))
sys.path.insert(0, os.path.join(R, 'tools'))
import diem_giao_dich as P  # noqa: E402

HIEN = 6  # cards shown before "Xem them"
HIEN_DT = 3  # same on phones; only the office of the picked ward when there is one
KHAC = {'TP.HCM': 'TP. Hồ Chí Minh', 'Vũng Tàu': 'Bà Rịa - Vũng Tàu'}  # name in data/tinh-*.json -> name in the office list
E = html.escape
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()

D = json.load(open(sys.argv[1], encoding='utf-8'))
t = next((x for x in P.lay()['tinh'] if P.slug(x['tinh']) == D['slug']), None) or sys.exit('khong co tinh %s trong data/phong-giao-dich.json' % D['slug'])
cu = list(dict.fromkeys(x['tinh_cu'] for x in t['diem']))
V = []  # (button label, old province), same order and default as the price table
for v in D.get('vung') or []:
    k = re.sub(r' cũ$', '', v['ten'])
    V.append((v['nhan'], KHAC.get(k, k)))
if len(cu) < 2:
    V, md = [(t['tinh'], cu[0])], 0
else:
    md = D.get('vung_mac_dinh') or 0
    if sorted(x[1] for x in V) != sorted(cu):
        sys.exit('vung trong data %s khac tinh cu cua van phong %s -> sua KHAC trong build_diem.py' % ([x[1] for x in V], cu))



def khoa(s):
    """same key for "Hòa" and "Hoà", "Thủy" and "Thuỷ": the tone mark goes to the end of each word"""
    ra = []
    for w in unicodedata.normalize('NFD', s.strip().lower()).split():
        dau = ''.join(c for c in w if c in '\u0300\u0301\u0303\u0309\u0323')
        ra.append(''.join(c for c in w if c not in dau) + dau)
    return ' '.join(ra)


PX = {khoa(p): p for g in D['nhom'].values() for p in g['phuong_xa']}
CU = D.get('ten_cu') or {}  # new ward -> {old district: [old wards]}
# offices whose address on fpt.vn does not say the ward the way the price table does (29/12: checked with the pins in the KML)
TAY = {('dak-lak', 'Ea Kar'): 'Xã Ea Kar', ('lam-dong', 'Cư Jút'): 'Xã Cư Jút', ('lao-cai', 'Văn Yên'): 'Xã Mậu A',
       ('ninh-binh', 'Châu Cầu'): 'Phường Phủ Lý', ('thanh-hoa', 'Quảng Lợi'): 'Xã Tiên Trang',
       ('ha-tinh', 'Kỳ Anh'): ''}  # '' = the address names no ward and the pin is not in Xã Kỳ Anh
gon = lambda q: re.sub(r'^(Thành phố|Thị xã|Quận|Huyện) (?!\d)', '', q)


def gan(x):
    """-> (ward of the office as written in the price table, other wards of the same old district)"""
    doan = [q.strip() for q in re.sub(r'\(.*?\)', '', x['dia_chi']).split(',')]
    c = next((q for q in reversed(doan) if re.match('Phường|Xã|Thị trấn|Đặc khu', q)), '')
    # ward of before the merger -> ten_cu; when several districts have that ward, the district named like the office wins
    m = [(gon(q) == x['ten'], k) for k, v in CU.items() for q, w in v.items() if khoa(c) in map(khoa, w)] if c else []
    m = {k for t0, k in m if t0} or {k for _, k in m}
    cu1 = m.pop() if len(m) == 1 else ''
    moi = PX.get(khoa(c), '')
    tay = TAY.get((D['slug'], x['ten']))
    p = tay or (cu1 or moi if any(re.match('Huyện|Thị xã|Thành phố|TP', q) for q in doan) else moi or cu1)
    if not p and tay is None and (not c or c.startswith('Thị trấn')):
        p = next((PX[khoa(k + x['ten'])] for k in ('Phường ', 'Xã ') if khoa(k + x['ten']) in PX), '')
    if not p and tay is None:
        print('   chua ro phuong cua van phong %s: %s' % (x['ten'], x['dia_chi']))
    ten = re.sub(r' [A-Z]$', '', x['ten'])
    quan = [q for q in {q: 1 for v in CU.values() for q in v} if gon(q) == ten] or list(CU.get(p, {}))[:1]
    return p, sorted(k for k, v in CU.items() if k != p and set(v) & set(quan))


def the(x, j):
    p, ds = gan(x)
    return P.the(x, j, t['tinh'], 'h3').replace('<li ', '<li data-value="%s" data-code="%s" ' % (E(p), E('|'.join(ds))), 1)


nut = nhom = ''
for i, (nhan, c) in enumerate(V):
    ds = [x for x in t['diem'] if x['tinh_cu'] == c]
    nut += '<button type="button" class="gspd__vung" data-value="%d">%s</button>' % (i, E(nhan))
    nhom += '<div class="gspd__group" data-value="%d">%s<ul class="gspd__cards">%s</ul>%s</div>\n' % (
        i, '<p class="gspd__old allowedit">%s%s (%d điểm)</p>' % (E(c), '' if c == t['tinh'] else ' cũ', len(ds)) if len(V) > 1 else '',
        '\n'.join(the(x, j) for j, x in enumerate(ds)),
        '<button type="button" class="gspd__more">Xem thêm</button>' if len(ds) > 1 else '')

body = '''<div class="gspd gspd--tinh" data-value="%d"><div class="gspd__container ws1DefaultWidth">
<h2 class="gspd__title ws1Name">Điểm giao dịch FPT tại %s</h2>
<p class="gspd__desc ws1Des">Đây là văn phòng của FPT Telecom, hỗ trợ đóng cước và hợp đồng. Đăng ký lắp mới gọi <a class="gspd__tel ws1Link" href="tel:0933000870">0933 000 870</a>.</p>
%s%s<p class="gspd__all allowedit"><a class="gspd__tel ws1Link" href="/diem-giao-dich-fpt#%s">Xem tất cả điểm giao dịch</a></p>
</div></div>''' % (md, E(t['tinh']), '<div class="gspd__pick" role="group" aria-label="Chọn khu vực">%s</div>\n' % nut if len(V) > 1 else '', nhom, D['slug'])

js = rd('templates/goi/diem-giao-dich.js').replace('__BAN_DO__', P.BAN_DO).strip() + '\n' + rd('templates/tinh/diem-giao-dich.js').replace('__HIEN__', str(HIEN)).replace('__HIEN_DT__', str(HIEN_DT)).strip()
dung = set(re.findall(r'gspd[\w-]*', body + js)) - {'gspd__find', 'gspd__input', 'gspd__result', 'gspd__region', 'gspd__prov', 'gspd__pname', 'gspd__region--js-off', 'gspd__prov--js-off'}
css = ''
for l in (rd('templates/goi/diem-giao-dich.css').strip() + '\n' + rd('templates/tinh/diem-giao-dich.css').strip()).split('\n'):
    m = re.match(r'\.([\w-]+)', l)
    if not m:
        css += l + '\n'
    elif m.group(1) in dung:
        css += '.w1-freecustom-copN ' + l + '\n'

dst = os.path.join(R, 'modules/lap-mang-fpt-%s/m7-diem-giao-dich_copN.html' % D['slug'])
open(dst, 'w', encoding='utf-8').write('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n%s</style>\n%s\n<script>\n%s\n</script>\n' % (css, body, js))
print(os.path.relpath(dst, R), len(t['diem']), 'diem')
