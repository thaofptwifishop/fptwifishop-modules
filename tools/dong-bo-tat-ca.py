#!/usr/bin/env python3
# "dong bo gia": python3 tools/dong-bo-tat-ca.py --nguon bgf.html [--play lfp.html] [--lmf lmf.html]
#   lmf.html = /lap-mang-fpt (trang dich Google Ads, gia nhom N12) -> tools/lap-mang-fpt.py --ghi
#   bgf.html = /bang-gia-fpt, lfp.html = /lap-dat-fpt-play (gia app V.VIP 1/2, FPT Play Box -> data/chung.json gia_chung)
# /bang-gia-fpt -> every data/tinh-*.json -> rebuild province pages (tinh.py) + every article with {GIA:
# -> lists pages/articles that changed and must be re-pasted on Light.
import glob
import os
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
if '--nguon' not in sys.argv:
    sys.exit('can --nguon bgf.html (tai /bang-gia-fpt tren Mac truoc)')
src = os.path.abspath(sys.argv[sys.argv.index('--nguon') + 1])


def dong_bo_chung(lfp):
    import json
    import re
    t = open(lfp, encoding='utf-8').read()
    moi = {}
    for ten, gia in re.findall(r'Gói FPT Play (V\.VIP \d)</h3>.*?lfp-app__price">([\d.]+)đ', t, re.S):
        moi.setdefault(ten, int(gia.replace('.', '')))
    m = re.search(r'FPT Play Box, giá ([\d.]+)đ/box', t)
    if m:
        moi['FPT Play Box'] = int(m.group(1).replace('.', ''))
    if len(moi) < 3:
        print('CANH BAO lfp: chi doc duoc %s -> kiem lai trang /lap-dat-fpt-play' % moi)
    p = 'data/chung.json'
    s = open(p, encoding='utf-8').read()
    cu = json.loads(s)['gia_chung']
    for k, v in moi.items():
        if cu.get(k) != v:
            print('gia_chung %s: %s -> %s' % (k, cu.get(k), v))
            s = re.sub(r'("%s": )\d+' % re.escape(k), r'\g<1>%d' % v, s)
    open(p, 'w', encoding='utf-8').write(s)
    json.loads(s)


before = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout
loi = []
if '--play' in sys.argv:
    print('=== gia app FPT Play (/lap-dat-fpt-play)')
    dong_bo_chung(os.path.abspath(sys.argv[sys.argv.index('--play') + 1]))
else:
    print('NHAC: khong co --play lfp.html -> gia V.VIP 1/2, FPT Play Box trong chung.json KHONG duoc kiem')
for p in sorted(glob.glob('data/tinh-*.json')):
    slug = p[len('data/tinh-'):-len('.json')]
    r = subprocess.run(['python3', 'tools/tinh.py', slug, '--nguon', src], capture_output=True, text=True)
    keep = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(('Lech', 'CANH BAO', 'LOI', 'ERR', '  ', 'data thieu', 'seo')) and not l.startswith(('  modules', '  head', '  templates'))]
    print('%-12s %s' % (slug, ' | '.join(keep) or 'ok'))
    if r.returncode:
        loi.append(slug)
if '--lmf' in sys.argv:
    print('\n=== /lap-mang-fpt')
    if subprocess.run(['python3', 'tools/lap-mang-fpt.py', '--html', os.path.abspath(sys.argv[sys.argv.index('--lmf') + 1]), '--ghi']).returncode:
        loi.append('lap-mang-fpt')
else:
    print('NHAC: khong co --lmf lmf.html -> gia /lap-mang-fpt (trang dich Ads) KHONG duoc kiem')
print('\n=== tin tuc')
if subprocess.run(['python3', 'tools/build-bai.py']).returncode:
    loi.append('tin-tuc')

after = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout
doi = sorted({l[3:] for l in after.splitlines()} - {l[3:] for l in before.splitlines()})
trang = sorted({f.split('/')[1] for f in doi if f.startswith('modules/')})
bai = [f for f in doi if f.startswith('tin-tuc/bai/')]
print('\n==== KET QUA')
print('Trang tinh can dan lai: ' + (', '.join('/' + t for t in trang) or 'khong'))
for t in trang:
    print('  ' + t + ': ' + ', '.join(sorted(os.path.basename(f).replace('_copN.html', '') for f in doi if f.startswith('modules/' + t + '/'))))
print('Bai tin tuc can dan lai: ' + (', '.join(bai) or 'khong'))
if bai:
    sl = ', '.join("'%s'" % os.path.basename(f)[:-5] for f in bai)
    print('  -> commit + push, roi tren Light (ManageProduct?type=blog): nap light-tools theo SHA; await __baiDanNhieu([%s], SHA)' % sl)
print('\n=== gia theo vi tri khach Ads (/lap-mang-fpt cop1098)')
if subprocess.run(['bash', 'tools/dong-bo-geo.sh']).returncode:
    loi.append('dong-bo-geo')
if trang or bai:
    print('NHAC: gia doi -> kiem gia tren quang cao Google Ads ("tu 195k/thang"...) - xem Mac Google Ads/TOM_TAT.md muc Lien ket')
if loi:
    print('LOI (xem log tren): ' + ', '.join(loi))
    sys.exit(1)
