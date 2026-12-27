#!/usr/bin/env python3
# Live pages and articles against the repo: what is behind (paste), what was edited by hand on the web (do NOT overwrite).
#   Mac:   bash bai.sh lech [slug ...]        (no slug = every page that has files in modules/ or head/, and every article)
#          bash bai.sh lech bai               only the articles
#   Repo:  python3 tools/web-lech.py [bai | slug ...] [--html <folder with <slug>.html>]
# Every live block is matched to its file, then to the older versions of that file in git:
#   OK = newest version | CU = an older version, text or price changed since -> in the paste command | code = older, only script/CSS changed
#   GIU = older, but Thao has not decided yet (data/dong-bo-giu.json)
#   LA = no version in the repo matches -> somebody edited it on the web: read it before pasting
import collections
import concurrent.futures as cf
import glob
import hashlib
import importlib
import json
import os
import re
import subprocess
import sys
import urllib.error

sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
sys.path.insert(0, os.path.join(R, 'tools'))
TT = importlib.import_module('trang-tinh')
DB = importlib.import_module('dong-bo-trang')
from ngay import loai  # noqa: E402

CHUNG = ['modules/gia-chung', 'modules/menu', 'templates/tinh']
SLUG = {'gia-chung': 'internet-wifi-ca-nhan', 'trang-chu': '', 'menu': ''}
BO = {'bang-gia-fpt'}  # price source page, edited in the Light price admin
JS_VE = re.compile(r'(tinh-gia|tinh-chi-phi|tao-bao-gia)_copN\.html$')  # drawn by JS: the saved page never equals the file word for word
SO_BAN = 15
nen = lambda s: re.sub(r'\s+', '', s)
rd = lambda p: open(p, encoding='utf-8').read()
_ban = {}


def ban(f):
    """[(sha, date, subject, code)] newest first; [0] = working file"""
    if f not in _ban:
        L = subprocess.run(['git', 'log', '-n', str(SO_BAN), '--format=%h\t%ad\t%s', '--date=format:%d/%m', '--', f], capture_output=True, text=True).stdout.splitlines()
        o = []
        for l in L:
            h, d, s = l.split('\t', 2)
            c = subprocess.run(['git', 'show', '%s:%s' % (h, f)], capture_output=True, text=True).stdout
            if c:
                o.append((h, d, s, c))
        moi = rd(f)
        _ban[f] = ([] if o and o[0][3] == moi else [('', '', 'chua commit', moi)]) + o
    return _ban[f]


def ma(code):
    return [nen(x) for x in re.findall(r'<(?:style|script)(?![^>]*\bsrc=)[^>]*>(.*?)</(?:style|script)>', code, re.S)]


def chu(code):
    t = re.sub(r'<(style|script)\b.*?</\1>', '', code, flags=re.S)
    return [nen(TT.H.unescape(x)) for x in re.split(r'<[^>]+>', t) if x.strip()]


def thieu(c, live):
    """how many text pieces of version c are not on the page; 0 only when all of them stand there in the same order"""
    a, it = chu(c), iter(live)
    if all(x in it for x in a):
        return 0
    return sum((collections.Counter(a) - collections.Counter(live)).values()) or 1


def so(code, f):
    """live block code (copN) against file f -> (index of version, note); -1 = no version, the web has text of its own; -2 = no version, but the new one has everything the web has"""
    n, co, live = TT.norm(code), nen(code), chu(code)
    m = re.search(r'data-ban="([0-9a-f]{8})"', code)  # stamp written by light-tools when it pasted the block (first 8 of the git blob)
    gan = []
    for i, (h, d, s, c) in enumerate(ban(f)):
        if TT.norm(c) == n:
            return i, ''
        dau = m and hashlib.sha1(b'blob %d\0' % len(c.encode()) + c.encode()).hexdigest()[:8] == m[1]
        if dau or all(x in co for x in ma(c)):
            k = thieu(c, live)
            if dau and JS_VE.search(f):
                return i, ''
            gan.append((k, i))
    if gan:
        k, i = min(gan)
        if not k or JS_VE.search(f) and k < 6:
            return i, ''
        moi, web = collections.Counter(chu(ban(f)[0][3])), collections.Counter(live)
        in_ = lambda x: ' | '.join(y[:40] for y in x)[:140]
        if not web - moi:  # nothing on the web that the new version lacks: safe to paste
            return -2, 'web thieu so voi ban moi: ' + in_(moi - web)
        return -1, 'gan nhat ban %s; web co ma repo khong: %s; repo co ma web khong: %s' % (ban(f)[i][1] or 'moi', in_(web - moi), in_(moi - web))
    return -1, TT.first_diff(n, TT.norm(ban(f)[0][3]))


def file_cua(slug):
    thu = next((k for k, v in SLUG.items() if v == slug and k not in ('menu',)), slug)
    idx = {}
    for f in sorted(glob.glob('modules/%s/*_copN.html' % thu)) + [x for d in CHUNG if slug.startswith('lap-mang-fpt') or d != 'templates/tinh' for x in sorted(glob.glob(d + '/*_copN.html'))]:
        rc = TT.root_class(rd(f))
        if rc:
            idx.setdefault(rc, []).append(f)
    return idx, glob.glob('modules/%s/*_copN.html' % thu)


def mot(slug, t):
    """-> [(kind, file, cop, note)]"""
    idx, rieng = file_cua(slug)
    ra, thay = [], set()
    for cop, inner in TT.sections(t):
        code = TT.to_copn(inner, cop)
        fs = idx.get(TT.root_class(code)) or []
        if not fs:
            continue
        kq = [(so(code, f), f) for f in fs]
        (i, note), f = min(kq, key=lambda x: (x[0][0] < 0, x[0][0]))
        thay.add(f)
        if i == -2:
            ra.append(('GIU' if f in DB.GIU['khoi'] else 'CU', f, cop, DB.GIU['khoi'].get(f, note)))
        elif i == 0:
            ra.append(('OK', f, cop, note))
        elif i > 0:
            h, d, s, c = ban(f)[i]
            k = 'GIU' if f in DB.GIU['khoi'] else 'CU' if loai(c, ban(f)[0][3]) == 'chu' else 'code'
            ra.append((k, f, cop, 'web = ban %s %s "%s"%s' % (d, h, s[:50], '; ' + DB.GIU['khoi'].get(f, note) if note or f in DB.GIU['khoi'] else '')))
        else:
            ra.append(('LA', f, cop, note))
    for f in rieng:
        if f not in thay and not re.search(r'cop\d+_copN|cot-bai-viet', f):
            ra.append(('THIEU', f, '', 'khong thay khoi nay tren trang'))
    for hf in ['head/%s.html' % slug] if slug else sorted(glob.glob('head/_*.html')):  # head/_*: site-wide head code, read on the homepage
        if not os.path.exists(hf):
            continue
        co = nen(t)
        for i, (h, d, s, c) in enumerate(ban(hf)):
            if nen(c) in co:
                if i:
                    ra.append(('CU' if loai(c, ban(hf)[0][3]) == 'chu' else 'code', hf, '', 'web = ban %s %s "%s"' % (d, h, s[:50])))
                else:
                    ra.append(('OK', hf, '', ''))
                break
        else:
            ra.append(('LA', hf, '', 'ma head tren trang khac moi ban trong repo'))
    return ra


def chu_bai(h):
    """article -> what a reader or Google gets, in order: text, links, pictures, schema (CSS left out)"""
    ra = []
    for x in re.split(r'(<script\b.*?</script>|<[^>]+>)', re.sub(r'<style\b.*?</style>', '', h, flags=re.S), flags=re.S):
        if x.startswith('<script'):
            ra.append('schema ' + nen(re.sub(r'<[^>]+>', '', x)))
        elif x.startswith('<'):
            ra += ['%s=%s' % (k, TT.H.unescape(v)) for k, v in re.findall(r'\b(href|src|alt)="([^"]*)"', x)]
        elif x.strip():
            ra.append(nen(TT.H.unescape(x)).rstrip('.'))
    return ra


def mot_bai(f, t):
    """one article -> (kind, note)"""
    m = re.search(r'<div class="[^"]*ws1ProductDetailContent[^"]*"[^>]*data-productid="\d+"[^>]*>', t)
    if not m:
        return 'LA', 'khong thay khung bai viet (dia chi dang chuyen huong hay la trang khac?)'
    sau, s, het = 1, m.end(), len(t)
    for x in re.finditer(r'<(/?)div\b', t[s:]):
        sau += -1 if x.group(1) else 1
        if not sau:
            het = s + x.start()
            break
    web = chu_bai(t[s:het])
    in_ = lambda x: ' | '.join(y[:40] for y in x)[:100]
    moi = chu_bai(ban(f)[0][3])
    if web == moi:
        return 'OK', ''
    sai = 'repo co: %s; web co: %s' % (in_(collections.Counter(moi) - collections.Counter(web)) or '-', in_(collections.Counter(web) - collections.Counter(moi)) or '-')
    tung = set(moi)  # everything any version ever said: text on the web that is not in here was typed there by hand
    for h, d, m_, c in ban(f)[1:]:
        cu = chu_bai(c)
        if web == cu:
            return 'CU', 'web = ban %s; %s' % (d, sai)
        tung.update(cu)
    la = [x for x in web if x not in tung]
    return ('LA', 'chi web co: %s; %s' % (in_(la), sai)) if la else ('CU', sai)


def tin(ds, web):
    """report the articles, then the paste command"""
    dem, dan = {}, []
    for x in ds:
        s = x['url'].strip('/')
        if web[s].startswith('LOI '):
            print('/%s: khong mo duoc (%s)' % (s, web[s][4:]))
            continue
        k, note = mot_bai('tin-tuc/bai/' + x['file'], web[s])
        if k != 'OK' and x['file'][:-5] in DB.GIU['bai']:
            k, note = 'GIU', DB.GIU['bai'][x['file'][:-5]]
        dem[k] = dem.get(k, 0) + 1
        if k != 'OK':
            print('/%s  %s  %s' % (s[:60], k, note))
        if k == 'CU':
            dan.append(x['file'][:-5])
    print('%d bai tin: %s' % (len(ds), ', '.join('%s %d' % x for x in sorted(dem.items()))))
    if dan:
        print("BAI TIN %d bai (tab ManageProduct?type=blog, nap light-tools nhu tren): await __baiDanNhieu(%s,'%s')" % (len(dan), json.dumps(dan), DB.git('rev-parse', 'HEAD').stdout.strip()))


def main():
    a = sys.argv[1:]
    thu = a[a.index('--html') + 1] if '--html' in a else None
    ds = [x.strip('/') for x in a if not x.startswith('--') and x != thu]
    bai = [x for x in json.load(open('tin-tuc/danh-sach.json', encoding='utf-8')) if x['url'].strip('/') and not x.get('nhap') and os.path.exists('tin-tuc/bai/' + x['file'])]
    chi_bai = ds == ['bai']
    if ds and not chi_bai:
        bai = [x for x in bai if x['url'].strip('/') in ds]
        ds = [d for d in ds if d not in {x['url'].strip('/') for x in bai}]
    elif chi_bai:
        ds = []
    else:
        ds = sorted({SLUG.get(d, d) for d in os.listdir('modules') if os.path.isdir('modules/' + d)} | {f[5:-5] for f in glob.glob('head/[!_]*.html')})
        ds = [d for d in ds if d not in BO and (not thu or os.path.exists('%s/%s.html' % (thu, d)))]

    def tai(s):
        try:
            return rd('%s/%s.html' % (thu, s)) if thu else TT.fetch('https://fptwifishop.vn/%s?t=%d' % (s, os.getpid()))
        except (OSError, urllib.error.URLError) as e:
            return 'LOI ' + str(e)[:80]
    with cf.ThreadPoolExecutor(6) as ex:
        cac = list(dict.fromkeys(ds + [x['url'].strip('/') for x in bai]))
        web = dict(zip(cac, ex.map(tai, cac)))
    dem, dan, dau, chung = {}, [], [], []
    for s in ds:
        if web[s].startswith('LOI '):
            print('/%s: khong mo duoc (%s)' % (s, web[s][4:]))
            continue
        kq = mot(s, web[s])
        for k, f, cop, note in kq:
            dem[k] = dem.get(k, 0) + 1
            if k in ('CU', 'LA', 'THIEU', 'GIU') or (k == 'code' and len(ds) < 4):
                print('/%-28s %-5s %s%s  %s' % (s, k, f, ' ' + cop if cop else '', note))
        dan.append([s, [[f, cop] for k, f, cop, n in kq if k == 'CU' and cop]])
        dau += [[s, f] for k, f, cop, n in kq if k == 'CU' and not cop and s]
        chung += [f for k, f, cop, n in kq if k != 'OK' and '/_' in f]
    # a shared module stands on several pages with the same cop: paste it once, on its own page
    chu_nha = {}
    for s, p in dan:
        for f, cop in p:
            if (f, cop) not in chu_nha or s == SLUG.get(f.split('/')[1]):
                chu_nha[f, cop] = s
    dan = [[s, [x for x in p if chu_nha[tuple(x)] == s]] for s, p in dan]
    dan = [[s, p] for s, p in dan if p]
    if ds:
        print('%d trang: %s' % (len(ds), ', '.join('%s %d' % x for x in sorted(dem.items()))))
    if dan or dau or chung:
        sha = DB.git('rev-parse', 'HEAD').stdout.strip()
        if DB.git('status', '--porcelain', '--', 'modules', 'head').stdout.strip():
            print('(repo con file chua day len -> commit + push truoc khi dan)')
        DB.lenh(dan, dau, sha)
        for f in chung:
            print("MA CHUNG TOAN TRANG (tab thu-repo, nap them tools/head-chung.js): await __headChung('%s','%s')" % (f, sha))
    if bai:
        if thu:
            bai = [x for x in bai if not web[x['url'].strip('/')].startswith('LOI ')]
        tin(bai, web)
    return 0


if __name__ == '__main__':
    sys.exit(main())
