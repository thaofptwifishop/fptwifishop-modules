#!/usr/bin/env python3
# Article workflow in 2 commands.
#   python3 tools/bai.py moi <slug> "<title>" "<desc>" "<keyword>"   -> tin-tuc/nguon/<slug>.html (khung) + danh-sach.json + trung chu de + goi y link
#   python3 tools/bai.py xong <slug> ["commit message"]                  -> build + check-bai + commit + push, prints SHA + Light command
import json
import os
import re
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
DS = 'tin-tuc/danh-sach.json'
TAIL = '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'


def run(*a, **k):
    return subprocess.run(list(a), text=True, capture_output=k.get('cap', False))


def ds():
    return json.load(open(DS, encoding='utf-8'))


def moi(slug, title, desc, kw):
    if not re.fullmatch(r'[a-z0-9-]+', slug):
        sys.exit('slug chi gom a-z 0-9 -')
    src = 'tin-tuc/nguon/%s.html' % slug
    if os.path.exists(src) or any(x['url'] == '/' + slug for x in ds()):
        sys.exit('da co ' + slug)
    print('tieu de %d ky tu (50-60), mo ta %d ky tu (150-160)' % (len(title), len(desc)))
    if not title.lower().startswith(kw.lower()):
        print('NHAC: tieu de nen bat dau bang tu khoa')
    k = open('tin-tuc/khung.html', encoding='utf-8').read()
    open(src, 'w', encoding='utf-8').write(k)
    s = open(DS, encoding='utf-8').read().rstrip()
    item = json.dumps({'file': slug + '.html', 'title': title, 'desc': desc, 'keyword': kw, 'url': '/' + slug,
                       'status': 'Claude viết, chưa đăng'}, ensure_ascii=False, indent=2)
    item = '\n'.join('  ' + l for l in item.splitlines())
    open(DS, 'w', encoding='utf-8').write(s[:-1].rstrip() + ',\n' + item + '\n]\n')
    json.load(open(DS, encoding='utf-8'))
    print('tao ' + src)
    run('python3', 'tools/trang.py', 'kiem', kw)
    run('python3', 'tools/trang.py', 'lien-ket', kw, '/' + slug)


def xong(slug, msg):
    if run('python3', 'tools/build-bai.py', slug).returncode:
        sys.exit('build loi')
    if run('node', 'tools/check-bai.js', 'tin-tuc/bai/%s.html' % slug).returncode:
        sys.exit('check-bai con LOI -> sua roi chay lai')
    run('git', 'add', 'tin-tuc', 'data/trang.json', 'data/chung.json', 'data/tu-da-chot.json')
    if run('git', 'diff', '--cached', '--quiet').returncode:
        run('git', 'commit', '-qm', (msg or 'tin tuc: ' + slug) + TAIL)
    p = run('git', '-c', 'push.negotiate=true', 'push', '-q', 'origin', 'HEAD', cap=True)
    if p.returncode and 'negotiation' not in p.stderr:
        sys.exit('push loi: ' + p.stderr)
    sha = run('git', 'rev-parse', 'HEAD', cap=True).stdout.strip()
    m = next(x for x in ds() if x['url'] == '/' + slug)
    da_dang = re.search(r'đăng[^,;.]*\(id|id \d+', m.get('status', '')) and 'chưa đăng' not in m['status']
    load = "eval(await (await fetch('https://raw.githubusercontent.com/thaofptwifishop/fptwifishop-modules/%s/tools/light-tools.js')).text());" % sha
    print('SHA ' + sha)
    print('Light (trang ManageProduct?type=blog): ' + load + (" await __baiDan('%s','%s')" % (slug, sha) if da_dang else " await __baiTao('%s','%s')  -> sau ~8s: __baiKiem('%s',{title,desc})" % (slug, sha, slug)))
    print('NHAC: luu tin-tuc/bai/%s.html vao Mac "viet bai tin tuc"' % slug)


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 5 and a[0] == 'moi':
        moi(*a[1:])
    elif len(a) in (2, 3) and a[0] == 'xong':
        xong(a[1], a[2] if len(a) == 3 else '')
    else:
        sys.exit(open(__file__).read().split('\nimport')[0])
