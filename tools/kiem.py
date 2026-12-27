#!/usr/bin/env python3
# Check the whole repo before a push (GitHub Actions runs it too): python3 tools/kiem.py [nhanh]
#   syntax of every tool, JSON files, lint of modules/head, tests of the compact article syntax, every article and ladypage builds,
#   same payment rule everywhere, every button has a role in templates/nut-form, guides name only files that exist,
#   every page rebuilt in a throwaway copy = the files in modules/ and head/ (skipped with "nhanh").
# Prints only what is wrong. Nothing in the repo is changed.
import ast
import concurrent.futures as cf
import glob
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
sys.path.insert(0, os.path.join(R, 'tools'))
MANH = {'templates/gia-chung/init.js'}  # fragments joined by a builder, not whole scripts
LOI = []


def run(*a, cwd=None):
    r = subprocess.run(list(a), capture_output=True, text=True, cwd=cwd)
    return r.returncode, r.stdout + r.stderr


def bao(ten, ds):
    print('%-28s %s' % (ten, 'OK' if not ds else '%d LOI' % len(ds)))
    for x in ds[:25]:
        print('    ' + x[:300])
    if len(ds) > 25:
        print('    ... con %d' % (len(ds) - 25))
    LOI.extend(ds)


def cu_phap():
    ra = []
    for f in glob.glob('tools/**/*.py', recursive=True) + glob.glob('templates/**/*.py', recursive=True):
        try:
            ast.parse(open(f, encoding='utf-8').read())
        except SyntaxError as e:
            ra.append('%s:%s %s' % (f, e.lineno, e.msg))
    for f in glob.glob('tools/**/*.js', recursive=True) + glob.glob('templates/**/*.js', recursive=True):
        if f not in MANH:
            c, o = run('node', '--check', f)
            if c and 'await is only valid' not in o:
                ra.append(f + ': ' + next((l for l in o.split('\n') if 'Error' in l), o[:120]))
    for f in glob.glob('tools/*.sh'):
        c, o = run('bash', '-n', f)
        if c:
            ra.append(o.strip())
    for f in glob.glob('data/**/*.json', recursive=True) + glob.glob('templates/**/*.json', recursive=True) + glob.glob('tin-tuc/*.json'):
        try:
            json.load(open(f, encoding='utf-8'))
        except ValueError as e:
            ra.append('%s: %s' % (f, e))
    return ra


def bai():
    """articles whose source does not build, or whose built file is not what the source gives"""
    B = importlib.import_module('build-bai')
    giu = json.load(open('data/dong-bo-giu.json', encoding='utf-8'))['bai']
    ra = []
    for f in sorted(glob.glob('tin-tuc/nguon/*.html')):
        t = os.path.basename(f)
        out, loi, _ = B.build(f)
        d = 'tin-tuc/bai/' + t
        if loi:
            ra += ['%s: %s' % (t, x) for x in loi]
        elif t[:-5] not in giu and (not os.path.exists(d) or open(d, encoding='utf-8').read() != out):
            ra.append('%s: nguon va bai khac nhau -> python3 tools/build-bai.py %s' % (t, t[:-5]))
    c, o = run('node', 'tools/check-bai.js')
    ten = ''
    for l in o.split('\n'):
        ten = l.split(' — ')[0] if ' — ' in l and not l.startswith(' ') else ten
        if 'LỖI' in l:
            print('    (bai cu) %s:%s' % (ten, l.split('LỖI')[1][:140]))
    return ra


def het_han():
    """data/het-han.json: every old text it looks for still starts a block of the page (else it would stay after the promotion)"""
    import html
    phang = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'</?(?:strong|b|em|a|span|i)\b[^>]*>', '', t))).strip()
    ra = []
    for ma, x in json.load(open('data/het-han.json', encoding='utf-8')).items():
        for slug, t in (x['trang'] if isinstance(x, dict) else {}).items():
            f = ['tin-tuc/bai/%s.html' % slug] + glob.glob('modules/%s/*_copN.html' % slug)
            t_ = ''.join(open(p, encoding='utf-8').read() for p in f if os.path.exists(p))
            khoi = [k.strip() for k in re.split(r'<[^>]+>', phang(re.sub(r'<(script|style)\b.*?</\1>', '', t_, flags=re.S)))]
            ra += ['%s /%s: khong con khoi "%s" -> sua data/het-han.json, chay templates/menu/build.py' % (ma, slug, tim) for tim, _ in t.get('doi', []) if not any(k.startswith(tim) for k in khoi)]
    return ra


def ladypage():
    """every ladypage/<slug>.txt still reads and builds; registry and files agree"""
    L = importlib.import_module('lp_khoi')
    so = json.load(open('data/ladypage.json', encoding='utf-8'))['trang']
    ra = []
    for p in sorted(glob.glob('ladypage/*.txt')):
        s = os.path.basename(p)[:-4]
        try:
            T = L.Trang(open(p, encoding='utf-8').read(), ghi=False)
            T.dung()
        except (ValueError, KeyError) as e:
            ra.append('%s: %s' % (p, e))
            continue
        if T.slug != s:
            ra.append('%s: url /%s khac ten file' % (p, T.slug))
        if s not in so:
            ra.append('%s: chua co trong data/ladypage.json (lp.py xong)' % p)
    return ra + ['data/ladypage.json /%s: khong con file %s' % (s, k['file']) for s, t in so.items() for k in t['khoi'] if not os.path.exists(k['file'])]


def tai_lieu():
    """guides that name a tool or data file which is gone"""
    ra = []
    for f in ['README.md', 'BAT_DAU.md', 'CLAUDE.md', 'LADYPAGE.md', 'CONG_CU_LIGHT.md', 'bang-gia/QUY_TRINH_GIA.md', 'tin-tuc/ANH_LIGHT.md'] + glob.glob('tin-tuc/QUY_TAC*.md') + glob.glob('*/TOM_TAT.md') + glob.glob('templates/*/TOM_TAT.md') + glob.glob('templates/tinh/HOI_TINH.md'):
        if os.path.exists(f):
            for x in sorted(set(re.findall(r'(?<![\w/])(?:tools|templates|data|head|modules|ladypage|bang-gia|tin-tuc)/[\w./-]+\.(?:json|py|js|sha|sh|md|html|css|txt|csv)(?![\w*])', open(f, encoding='utf-8').read()))):
                if not os.path.exists(x):
                    ra.append('%s nhac %s: file khong con' % (f, x))
    return ra


def nut_form():
    """head/_nut-form.html is built from templates/nut-form, and every button / field class of modules/ has a role there"""
    c, o = run('python3', 'templates/nut-form/build.py', '--kiem')
    return [l for l in o.split('\n') if l.strip()] if c else []


def luat_tra():
    """ways to pay per package: the rule stands in 3 scripts and in lp_khoi.luat -> must say the same"""
    L = importlib.import_module('lp_khoi')
    ma = [g['ma'] for g in L.GOI]
    ra, dung = [], [L.Trang.luat(m)[1] for m in ma]
    for f in ('templates/dang-ky-online/dko.js', 'templates/bao-gia/bgo.js', 'templates/goi/tinh-gia.js'):
        m = re.search(r'function payOf\(\w+\) \{.*\}', open(f, encoding='utf-8').read())
        if not m:
            ra.append(f + ': khong tim thay ham payOf')
            continue
        c, o = run('node', '-e', m.group(0) + ';console.log(JSON.stringify(%s.map(payOf)))' % json.dumps(ma))
        co = [[int(x[1:]) if x != 'sau' else 0 for x in l] for l in json.loads(o)] if not c else o
        ra += ['%s: %s tra %s, lp_khoi.luat ghi %s' % (f, m_, a, b) for m_, a, b in zip(ma, co, dung) if a != b]
    return ra


def sinh_lai():
    """run every page builder in a copy and compare modules/ + head/"""
    from ngay import loai
    TR = importlib.import_module('dong-bo-trang')
    T = tempfile.mkdtemp()
    try:
        run('bash', '-c', 'cp -r data head modules templates tools tin-tuc ladypage chinh-sach backup anh %s/ 2>/dev/null; cd %s && git init -q' % (T, T))
        ra = []
        tinh = [p[len('data/tinh-'):-5] for p in sorted(glob.glob('data/tinh-*.json'))]
        with cf.ThreadPoolExecutor(4) as ex:
            for s, (c, o) in zip(tinh, ex.map(lambda s: run('python3', 'tools/tinh.py', s, cwd=T), tinh)):
                if c:
                    ra.append('tinh.py %s: %s' % (s, o.strip().split('\n')[-1]))
        for c in [['templates/gia-chung/build.py', '--phuong'], ['tools/build-geo-vn.py'], ['templates/menu/build.py'], ['templates/chan-trang/build.py'], ['templates/chinh-sach/build.py'], ['templates/tim-kiem/build.py']] + TR.LAM:
            k, o = run('python3', *c, cwd=T)
            if k:
                ra.append('%s: %s' % (' '.join(c), o.strip().split('\n')[-1]))
        for d in ('modules', 'head', 'data'):
            for p in sorted(glob.glob('%s/%s/**/*.*' % (T, d), recursive=True)):
                f = os.path.relpath(p, T)
                a = open(f, encoding='utf-8').read() if os.path.exists(f) else ''
                b = open(p, encoding='utf-8').read()
                if a != b:
                    k = ('chu/gia' if loai(a, b) == 'chu' else 'code') if f.endswith('.html') else 'du lieu'
                    ra.append('%s (%s): sinh lai ra khac -> python3 tools/dong-bo-trang.py hoac tools/tinh.py' % (f, k))
        return ra
    finally:
        shutil.rmtree(T, ignore_errors=True)


def main():
    bao('cu phap + JSON', cu_phap())
    c, o = run('node', 'tools/lint.js', '--loi')
    bao('lint modules, head', [l for l in o.split('\n') if l.startswith('ERROR')] or ([o[-300:]] if c else []))
    c, o = run('python3', 'tools/thu-gon.py')
    bao('chu gon (thu-gon.py)', [o.strip()] if c else [])
    bao('bai tin tuc', bai())
    c, o = run('node', 'tools/check-chung.js', 'modules')
    bao('su that chung (modules)', [l for l in o.split('\n') if re.match(r'\s*(LỖI|LOI|LECH)', l)])
    bao('ladypage', ladypage())
    bao('het khuyen mai', het_han())
    bao('luat tra truoc/tra sau', luat_tra())
    bao('nut + form chung', nut_form())
    bao('tai lieu', tai_lieu())
    if 'nhanh' not in sys.argv:
        bao('sinh lai moi trang', sinh_lai())
    print('=> ' + ('DAT' if not LOI else '%d LOI' % len(LOI)))
    return 1 if LOI else 0


if __name__ == '__main__':
    sys.exit(main())
