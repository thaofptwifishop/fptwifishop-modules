#!/usr/bin/env python3
# python3 templates/tinh/build_diem.py data/tinh-<tinh>.json -> modules/lap-mang-fpt-<tinh>/m7-diem-giao-dich_copN.html
# FPT offices of one province (data/phong-giao-dich.json), above the footer. Cards + map frame are those of /diem-giao-dich-fpt
# (tools/diem_giao_dich.py, templates/goi/diem-giao-dich.css|js); diem-giao-dich.css|js here only add the old-province buttons and "Xem them".
import html
import json
import os
import re
import sys

T = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(os.path.dirname(T))
sys.path.insert(0, os.path.join(R, 'tools'))
import diem_giao_dich as P  # noqa: E402

HIEN = 6  # cards shown before "Xem them"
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

nut = nhom = ''
for i, (nhan, c) in enumerate(V):
    ds = [x for x in t['diem'] if x['tinh_cu'] == c]
    nut += '<button type="button" class="gspd__vung" data-value="%d">%s</button>' % (i, E(nhan))
    nhom += '<div class="gspd__group" data-value="%d">%s<ul class="gspd__cards">%s</ul>%s</div>\n' % (
        i, '<p class="gspd__old allowedit">%s%s (%d điểm)</p>' % (E(c), '' if c == t['tinh'] else ' cũ', len(ds)) if len(V) > 1 else '',
        '\n'.join(P.the(x, j, t['tinh'], 'h3') for j, x in enumerate(ds)),
        '<button type="button" class="gspd__more">Xem thêm %d điểm</button>' % (len(ds) - HIEN) if len(ds) > HIEN else '')

body = '''<div class="gspd gspd--tinh" data-value="%d"><div class="gspd__container ws1DefaultWidth">
<h2 class="gspd__title ws1Name">Điểm giao dịch FPT tại %s</h2>
<p class="gspd__desc ws1Des">Đây là văn phòng của FPT Telecom, hỗ trợ đóng cước và hợp đồng. Đăng ký lắp mới gọi <a class="gspd__tel ws1Link" href="tel:0933000870">0933 000 870</a>.</p>
%s%s<p class="gspd__all allowedit"><a class="gspd__tel ws1Link" href="/diem-giao-dich-fpt#%s">Xem tất cả điểm giao dịch</a></p>
</div></div>''' % (md, E(t['tinh']), '<div class="gspd__pick" role="group" aria-label="Chọn khu vực">%s</div>\n' % nut if len(V) > 1 else '', nhom, D['slug'])

js = rd('templates/goi/diem-giao-dich.js').replace('__BAN_DO__', P.BAN_DO).strip() + '\n' + rd('templates/tinh/diem-giao-dich.js').replace('__HIEN__', str(HIEN)).strip()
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
