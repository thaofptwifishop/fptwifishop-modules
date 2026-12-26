#!/usr/bin/env python3
# After ANY change of price / ward group / promotion in data/: rebuild every page that reads it, 1 commit, 1 push, 1 paste command.
#   python3 tools/dong-bo-trang.py          (dong-bo-tat-ca.py calls it by itself)
#   python3 tools/dong-bo-trang.py --thu    only report, put every file back
# Pages: shared price table, /dang-ky-online, /bao-gia-internet-fpt, /lap-mang-fpt, every ladypage/<slug>.txt, Wi-Fi 7, /goi-cuoc-fpt-gia-re, promo page, home promo block.
# Only pages whose TEXT or PRICE changed are listed for pasting; a change of script/CSS alone is reported apart (paste it with the next real change).
import collections
import hashlib
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ngay import loai  # noqa: E402

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
TAIL = '\n\nCo-Authored-By: Claude <noreply@anthropic.com>'
HCM = 'data/tinh-ho-chi-minh.json'
GIU = json.load(open('data/dong-bo-giu.json', encoding='utf-8'))  # decisions of Thao: blocks not to paste yet
LAM = [
    ['templates/gia-chung/build.py'],
    ['tools/build-dang-ky-online.py'],
    ['tools/build-bao-gia.py'],
    ['templates/tinh/build_wifi7.py', HCM, '--lmf'],
    ['templates/tinh/build_antam.py', HCM, '--cfg', 'triple-lmf.json'],
    ['tools/build-lmf-geo.py'],
    ['tools/lp.py', 'sinh'],
    ['tools/build-gia-re.py'],
    ['tools/build-wifi7.py'],
    ['templates/khuyen-mai/build.py'],
    ['tools/km-trang-chu.py'],
]
# folder in modules/ -> page to open in the Light editor, when it is not the folder name
TRANG = {'gia-chung': 'internet-wifi-ca-nhan', 'trang-chu': '', 'tin-tuc': 'tin-tuc'}


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True)


def cu(f):
    """file as last committed, '' when new"""
    r = git('show', 'HEAD:' + f)
    return r.stdout if not r.returncode else ''


def doi():
    """changed module/head files -> {file: 'chu' = text or price changed | 'code' = script/CSS only}"""
    ra = {}
    for l in git('status', '--porcelain', '-uall', '--', 'modules', 'head').stdout.splitlines():
        f = l[3:].strip('"')
        if f.endswith('.html') and os.path.exists(f):
            ra[f] = loai(cu(f), open(f, encoding='utf-8').read())
    return ra


def gom(ra):
    """{file: loai} -> [[slug, [file | [file, cop]]]] to paste, [[slug, file]] heads, [files] script only"""
    dan, dau, code, km = collections.OrderedDict(), [], [], []
    cop = {k['file']: k['cop'] for t in json.load(open('data/ladypage.json', encoding='utf-8'))['trang'].values() for k in t['khoi']}
    for f, k in sorted(ra.items()):
        p = f.split('/')
        if f in GIU['khoi']:
            if k == 'chu':
                print('KHONG DAN %s: %s' % (f, GIU['khoi'][f]))
        elif k == 'code':
            code.append(f)
        elif p[0] == 'head':
            dau.append([p[1][:-5], f])
        elif re.search(r'_cop\d+\.html$', f):
            km.append(f)
        else:
            m = re.match(r'(cop\d+)_copN\.html$', p[-1])
            dan.setdefault(TRANG.get(p[1], p[1]), []).append([f, m.group(1)] if m else [f, cop[f]] if f in cop else f)
    return [[s, x] for s, x in dan.items()], dau, code, km


def ghim(f, thu_muc, msg):
    """data that pages load from GitHub: commit it, then pin the commit in data/<f>"""
    if not git('status', '--porcelain', '--', thu_muc).stdout.strip():
        return False
    git('add', thu_muc)
    git('commit', '-qm', msg + TAIL)
    sha = git('rev-parse', 'HEAD').stdout.strip()
    if f == 'data/geo-vn.sha':
        sha += ' ' + hashlib.md5(open(thu_muc, 'rb').read()).hexdigest()
    open(f, 'w').write(sha + '\n')
    return True


def dung():
    loi = []
    for c in (['templates/gia-chung/build.py', '--phuong'], ['tools/build-geo-vn.py']):
        r = subprocess.run([sys.executable, *c], capture_output=True, text=True)
        if r.returncode:
            sys.exit('LOI %s\n%s' % (c[0], (r.stdout + r.stderr)[-800:]))
    ghim('data/phuong.sha', 'data/phuong', 'data/phuong: cap nhat phuong theo nhom gia')
    ghim('data/geo-vn.sha', 'data/geo-vn.json', 'geo-vn.json: cap nhat theo gia moi')
    for c in LAM:
        r = subprocess.run([sys.executable, *c], capture_output=True, text=True)
        if r.returncode:
            loi.append(' '.join(c) + ': ' + (r.stdout + r.stderr).strip().split('\n')[-1][:200])
    return loi


def day(files, msg):
    git('add', '--', *files)
    if git('diff', '--cached', '--quiet').returncode:
        git('commit', '-qm', msg + TAIL)
    if git('rev-list', 'origin/main..HEAD').stdout.strip():
        p = git('-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD:main')
        if p.returncode:
            sys.exit('push loi: ' + p.stderr)
    return git('rev-parse', 'HEAD').stdout.strip()


def lenh(dan, dau, sha):
    """print the commands that paste blocks and heads of many pages"""
    nap = "eval(await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/%s/tools/light-tools.js')).text())" % sha
    js = lambda x: json.dumps(x, separators=(',', ':'))
    print('Tab EditViewLight?url=thu-repo:\n  ' + nap)
    if dan:
        print("DAN %d trang, %d khoi:\n  await __dangNhieu(%s,'%s')\n  roi lap: await __dangCho()  toi khi xong:true" % (len(dan), sum(len(x) for _, x in dan), js(dan), sha))
    if dau:
        print("SCHEMA HEAD %d trang:\n  await __headNhieu(%s,'%s')" % (len(dau), js(dau), sha))


def in_lenh(ra, sha):
    dan, dau, code, km = gom(ra)
    if not dan and not dau and not km:
        print('KHONG TRANG NAO PHAI DAN LAI.')
    if dan or dau:
        lenh(dan, dau, sha)
    for f in km:
        print("TRANG CHU (EditViewLight?url=): await __kmPut('%s','%s','%s')" % (re.search(r'cop\d+', f).group(0), f, sha))
    if code:
        g = collections.Counter(os.path.basename(f) for f in code)
        print('Chi doi code, KHONG can dan rieng: ' + ', '.join('%s x%d' % x for x in g.items()))


def main():
    thu = '--thu' in sys.argv
    if thu and git('status', '--porcelain').stdout.strip():
        sys.exit('--thu can repo sach (con file chua commit)')
    dau = git('rev-parse', 'HEAD').stdout.strip()
    loi = dung()
    ra = doi()
    if thu:
        print('\n'.join('%-5s %s' % (k, f) for f, k in sorted(ra.items())) or 'khong file nao doi')
        git('reset', '-q', '--hard', dau)
        git('clean', '-fdq', 'modules', 'head', 'data')
    else:
        sha = day(['modules', 'head', 'data/phuong.sha', 'data/geo-vn.sha'], 'Dong bo gia: sinh lai cac trang')
        in_lenh(ra, sha)
    for x in loi:
        print('LOI ' + x)
    return 1 if loi else 0


if __name__ == '__main__':
    sys.exit(main())
