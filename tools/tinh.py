#!/usr/bin/env python3
# python3 tools/tinh.py <tinh> [--nguon bgf.html] [--ten-cu other.csv]
# New province: python3 tools/tao-data.py <tinh> --nguon bgf.html --lap ... first, fill seo TODO.
# Builds every module of /lap-mang-fpt-<tinh> from data/tinh-<tinh>.json in the right order.
import json
import os
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
a = sys.argv[1:]
opt = lambda k: a[a.index(k) + 1] if k in a else None
slug = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or not a[i - 1].startswith('--'))][0]
dp = 'data/tinh-%s.json' % slug
D = json.load(open(dp, encoding='utf-8'))
TT = D.get('thong_tin', {})

thieu = [k for k in ('mo_ta', 'khu_vuc_schema') if k not in D] + [k for k in ('lap', 'vung_chu') if k not in TT]
if thieu:
    sys.exit('data thieu: ' + ', '.join(thieu))
sky = min(g['gia']['SKY'] for g in D['nhom'].values() if g['gia'].get('SKY'))
mt = __import__('re').search(r'từ ([\d.]+)đ', D['mo_ta'])
if mt and int(mt.group(1).replace('.', '')) != sky:
    print('CANH BAO mo_ta ghi "tu %sd" nhung Sky thap nhat la %d -> sua mo_ta trong data VA o mo ta trong Light' % (mt.group(1), sky))
todo = [k for k, v in D.get('seo', {}).items() if 'TODO' in json.dumps(v, ensure_ascii=False)]
if todo:
    sys.exit('seo con TODO: ' + ', '.join(todo))
if '_nhap' in D.get('seo', {}):
    sys.exit('seo la ban nhap tu dong: doc lai, sua, xoa khoa "_nhap" roi chay lai')


def run(*cmd):
    print('>', ' '.join(cmd))
    r = subprocess.run(cmd)
    if r.returncode:
        sys.exit('LOI o buoc: ' + ' '.join(cmd))


if opt('--ten-cu'):
    run('python3', 'tools/ten-cu.py', opt('--ten-cu'), dp, D.get('ten_hanh_chinh', 'Tỉnh ' + D['ten']))
elif D.get('ten_hanh_chinh'):
    run('python3', 'tools/ten-cu.py', dp)
if opt('--nguon'):
    run('python3', 'tools/dong-bo-gia.py', dp, '--ghi', '--nguon', opt('--nguon'))
run('python3', 'templates/tinh/build.py', dp)
run('python3', 'templates/tinh/build_antam.py', dp)
if any(k.startswith('TRIPLE ') for g in D['nhom'].values() for k in g.get('gia', {})):
    run('python3', 'templates/tinh/build_antam.py', dp, '--cfg', 'triple.json')
run('python3', 'templates/tinh/build_dls.py', dp)
if TT.get('wifi7', '') != 'khong':
    run('python3', 'templates/tinh/build_wifi7.py', dp)
if 'seo' in D:
    run('python3', 'tools/seo/seo-tinh.py', dp)
else:
    print('(khong co seo trong data: giu m3-seo viet tay)')
run('python3', 'templates/tinh/build_khung.py', dp)
run('python3', 'templates/tinh/build_hero.py', dp)
if TT.get('diem_giao_dich'):  # FPT offices above the footer: only provinces Thao has approved (DIEM_GIAO_DICH.md)
    run('python3', 'templates/tinh/build_diem.py', dp)
run('node', 'tools/lint.js', '--loi', 'modules/lap-mang-fpt-%s' % slug, 'head/lap-mang-fpt-%s.html' % slug)
run('node', 'tools/check-chung.js', 'modules/lap-mang-fpt-%s' % slug, 'head/lap-mang-fpt-%s.html' % slug)

m = 'modules/lap-mang-fpt-%s/' % slug
print('\nXong. File de dan (theo thu tu tren trang):')
for f in ['m0-hero', 'm1-bang-gia', 'm5-wifi7', 'm2-an-tam', 'm6-triple', 'quy-trinh', 'm3-seo', 'm4-de-lai-so', 'vi-sao-chon', 'm7-diem-giao-dich']:
    p = m + f + '_copN.html'
    if os.path.exists(p):
        print('  ' + p)
    elif f == 'quy-trinh':
        print('  templates/tinh/quy-trinh_copN.html (dung chung)')
print('  head/lap-mang-fpt-%s.html (Ma Code Rieng)' % slug)
