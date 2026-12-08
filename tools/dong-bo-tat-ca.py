#!/usr/bin/env python3
# "dong bo gia": python3 tools/dong-bo-tat-ca.py --nguon bgf.html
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

before = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout
loi = []
for p in sorted(glob.glob('data/tinh-*.json')):
    slug = p[len('data/tinh-'):-len('.json')]
    r = subprocess.run(['python3', 'tools/tinh.py', slug, '--nguon', src], capture_output=True, text=True)
    keep = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(('Lech', 'CANH BAO', 'LOI', 'ERR', '  ', 'data thieu', 'seo')) and not l.startswith(('  modules', '  head', '  templates'))]
    print('%-12s %s' % (slug, ' | '.join(keep) or 'ok'))
    if r.returncode:
        loi.append(slug)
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
if trang or bai:
    print('NHAC: gia doi -> kiem gia tren quang cao Google Ads ("tu 195k/thang"...) - xem Mac Google Ads/TOM_TAT.md muc Lien ket')
if loi:
    print('LOI (xem log tren): ' + ', '.join(loi))
    sys.exit(1)
