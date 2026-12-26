#!/usr/bin/env python3
# "dong bo gia": python3 tools/dong-bo-tat-ca.py --nguon bgf.html [--play lfp.html] [--lmf lmf.html]
#   bgf.html = /bang-gia-fpt, lfp.html = /lap-dat-fpt-play (gia app V.VIP 1/2, FPT Play Box), lmf.html = /lap-mang-fpt (trang dich Google Ads)
#   Tai tren Mac: bash bai.sh gia  -> tam/bgf.html, lfp.html, lmf.html + bao ngay co gi lech khong
#   --xem  = chi bao lech, khong ghi gi
# 34 tinh -> trang tinh + /lap-mang-fpt + bang gia chung, trang goi, Wi-Fi 7... (dong-bo-trang.py) + bai tin tuc co {GIA:
# -> 1 commit, 1 push, 1 lenh dan. Gia Thao chot giu nguyen: data/dong-bo-giu.json
import concurrent.futures as cf
import glob
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
sys.path.insert(0, os.path.join(R, 'tools'))
import importlib  # noqa: E402
TR = importlib.import_module('dong-bo-trang')
if '--nguon' not in sys.argv:
    sys.exit(open(__file__, encoding='utf-8').read().split('\nimport')[0])
opt = lambda k: os.path.abspath(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else None
src, XEM = opt('--nguon'), '--xem' in sys.argv
if not XEM and subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout.strip():
    sys.exit('repo con file chua commit -> commit hoac bo di truoc (de danh sach trang can dan khong lan)')


def dong_bo_chung(lfp):
    n = 0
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
            n += 1
            s = re.sub(r'("%s": )\d+' % re.escape(k), r'\g<1>%d' % v, s)
    json.loads(s)
    if not XEM:
        open(p, 'w', encoding='utf-8').write(s)
    return n


loi, khac = [], 0
if opt('--play'):
    khac += dong_bo_chung(opt('--play'))
else:
    print('NHAC: khong co --play lfp.html -> gia V.VIP 1/2, FPT Play Box KHONG duoc kiem')

tinh = [p[len('data/tinh-'):-len('.json')] for p in sorted(glob.glob('data/tinh-*.json'))]
# cards.json is shared: read all price differences first (one by one), then build the pages in parallel
print('=== 34 tinh so voi /bang-gia-fpt')
im = 0
for s in tinh:
    r = subprocess.run(['python3', 'tools/dong-bo-gia.py', 'data/tinh-%s.json' % s, '--nguon', src] + ([] if XEM else ['--ghi']), capture_output=True, text=True)
    keep = [l.strip() for l in r.stdout.splitlines() if l.startswith(('  ', 'CANH BAO', 'Doi nhom'))]
    if r.returncode:
        loi.append(s)
        keep.append((r.stderr or r.stdout).strip().split('\n')[-1])
    if keep:
        khac += 1
        print('%-12s %s' % (s, ' | '.join(re.sub(r'\s+', ' ', x) for x in keep)))
    else:
        im += 1
print('%d tinh khong doi' % im)
if XEM:
    if opt('--lmf'):
        r = subprocess.run(['python3', 'tools/lap-mang-fpt.py', '--html', opt('--lmf')], capture_output=True, text=True)
        l = [x for x in r.stdout.splitlines() if ' -> ' in x]
        khac += len(l)
        print('/lap-mang-fpt (gia go tay): ' + ('; '.join(re.sub(r'\s+', ' ', x) for x in l) or 'khop'))
    print('KHONG LECH, khong can dong bo.' if not khac and not loi else 'CO LECH -> dong bo: chay lai lenh nay KHONG co --xem trong repo co quyen day len')
    sys.exit(1 if loi else 0)
with cf.ThreadPoolExecutor(4) as ex:
    for s, r in zip(tinh, ex.map(lambda s: subprocess.run(['python3', 'tools/tinh.py', s], capture_output=True, text=True), tinh)):
        x = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(('CANH BAO', 'LOI', 'ERROR', 'data thieu', 'seo '))]
        if r.returncode or x:
            print('%-12s %s' % (s, ' | '.join(x) or 'LOI: ' + (r.stderr or r.stdout).strip().split('\n')[-1]))
        if r.returncode:
            loi.append(s)
if opt('--lmf'):
    print('\n=== /lap-mang-fpt')
    if subprocess.run(['python3', 'tools/lap-mang-fpt.py', '--html', opt('--lmf'), '--ghi']).returncode:
        loi.append('lap-mang-fpt')
else:
    print('NHAC: khong co --lmf lmf.html -> gia go tay tren /lap-mang-fpt (trang dich Ads) KHONG duoc kiem')
loi += TR.dung()

r = subprocess.run(['python3', 'tools/build-bai.py'], capture_output=True, text=True)
if r.returncode:
    loi.append('tin tuc: ' + ' '.join(l.strip() for l in r.stdout.splitlines() if l.startswith(('LOI', '  '))))
bai = [os.path.basename(l[3:].strip('"'))[:-5] for l in TR.git('status', '--porcelain', '--', 'tin-tuc/bai').stdout.splitlines()]
ra = TR.doi()
sha = TR.day(['data', 'modules', 'head', 'templates', 'tin-tuc'], 'Dong bo gia tu /bang-gia-fpt')
print('\n==== KET QUA (da day len repo, %s)' % sha[:7])
TR.in_lenh(ra, sha)
if bai:
    print("BAI TIN TUC %d bai (tab ManageProduct?type=blog, nap light-tools nhu tren): await __baiDanNhieu(%s,'%s')" % (len(bai), json.dumps(bai), sha))
if ra or bai:
    print('NHAC: gia doi -> kiem gia tren quang cao Google Ads ("tu 195k/thang"...), xem Mac Google Ads/TOM_TAT.md muc Lien ket')
if loi:
    print('LOI: ' + ' | '.join(loi))
    sys.exit(1)
