#!/usr/bin/env python3
"""Usage: python3 tools/trang-tinh.py <tinh> [--html saved_page.html] [--json]
Status of the live page /lap-mang-fpt-<tinh> against the repo.
Each module: which repo file it is, whether live code matches the file, leftover names of other provinces.
Page: title, description vs data mo_ta, og:image, schema types, FAQ count vs SEO module.
--json prints {"cop": {...}} (role -> copNNN) for data/tinh-<tinh>.json.
Run where fptwifishop.vn is reachable (Mac shell): git pull, then this script."""
import glob
import html as H
import json
import os
import re
import sys
import urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KNOWN = {'fpwfpt-mark': 'popup-ip-ads', 'tdcn': 'ga4-cuon-nhanh', 'w1-freecustom-copN': 'popup-zalo-chao'}
OFFICE = 'P. Thủ Dầu Một, TP. Hồ Chí Minh'


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Cache-Control': 'no-cache'})
    return urllib.request.urlopen(req, timeout=60).read().decode('utf-8')


def sections(t):
    out = []
    for m in re.finditer(r'<section[^>]*class="[^"]*w1-freecustom-(cop\d+)[ "][^>]*>', t):
        depth, s = 1, m.end()
        for mm in re.finditer(r'<(/?)section\b', t[s:]):
            depth += -1 if mm.group(1) else 1
            if depth == 0:
                out.append((m.group(1), t[s:s + mm.start()]))
                break
    return out


def clean_html(part):
    part = re.sub(r'\s+[\w-]+--js-[\w-]+(?=[\s"])', '', part)
    part = re.sub(r'(class="[^"]*?)\s+"', r'\1"', part)
    return re.sub(r'\s+style=""', '', part)


def to_copn(inner, cop):
    inner = inner.strip()
    w = re.match(r'<div class="ws1FreeCustomGroup[^"]*"[^>]*>([\s\S]*)</div>$', inner)
    code = w.group(1) if w else inner
    parts = re.split(r'(<(?:style|script)\b[^>]*>[\s\S]*?</(?:style|script)>)', code)
    code = ''.join(p if re.match(r'<(style|script)\b', p) else clean_html(p) for p in parts)
    code = re.sub(r'<(style|script) style="">', r'<\1>', code)
    return re.sub(r'w1-freecustom-' + cop + r'\b', 'w1-freecustom-copN', code)


def norm(code):
    code = re.sub(r'<input type="hidden" class="display-none preventedit"[^>]*>', '', code)
    code = clean_html(code)
    code = re.sub(r'\s(?:data-name="img"|aria-pressed="\w+")', '', code)
    code = re.sub(r'(class="[^"]*)"', lambda m: re.sub(r'\s+(allowedit)\b', '', m.group(0)), code)
    code = re.sub(r'\s([\w:-]+)=', lambda m: ' ' + m.group(1).lower() + '=', code)
    code = re.sub(r'<(\w+)([^>]*?)\s*/?>', lambda m: '<' + m.group(1) + ' '.join(sorted(re.findall(r'\s[\w:-]+(?:="[^"]*")?', m.group(2)))) + '>', code)
    return re.sub(r'\s+', '', H.unescape(code))


def root_class(code):
    code = re.sub(r'<input type="hidden" class="display-none preventedit"[^>]*>', '', code)
    code = re.sub(r'<(style|script)\b[\s\S]*?</\1>', '', code)
    m = re.search(r'<\w+[^>]*\sclass="([\w-]+)', code)
    return m.group(1) if m else ''


def repo_files(slug):
    idx = {}
    order = (sorted(glob.glob(os.path.join(R, 'modules', 'lap-mang-fpt-' + slug, '*_copN.html')))
             + sorted(glob.glob(os.path.join(R, 'templates', 'tinh', '*_copN.html')))
             + sorted(glob.glob(os.path.join(R, 'modules', 'lap-mang-fpt-ho-chi-minh', '*_copN.html'))))
    for f in order:
        rc = root_class(open(f, encoding='utf-8').read())
        if rc and rc not in idx:
            idx[rc] = f
    return idx


def other_names(slug):
    names = set()
    for f in sorted(glob.glob(os.path.join(R, 'data', 'tinh-*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        if d.get('slug') == slug:
            continue
        names |= {d.get('ten'), d.get('ten_ngan')}
        names |= {v.get('ten') for v in d.get('vung') or []}
    return sorted(n for n in names if n)


def first_diff(a, b):
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return 'live: ' + a[max(0, i - 30):i + 50] + '\n           repo: ' + b[max(0, i - 30):i + 50]


def main():
    a = sys.argv[1:]
    local = a[a.index('--html') + 1] if '--html' in a else None
    as_json = '--json' in a
    slug = [x for x in a if not x.startswith('--') and x != local][0]
    dpath = os.path.join(R, 'data', 'tinh-%s.json' % slug)
    D = json.load(open(dpath, encoding='utf-8')) if os.path.exists(dpath) else {}
    t = open(local, encoding='utf-8').read() if local else fetch('https://fptwifishop.vn/lap-mang-fpt-%s?t=%d' % (slug, os.getpid()))
    idx, others = repo_files(slug), other_names(slug)
    cops, rows, seo = {}, [], None
    for cop, inner in sections(t):
        code = to_copn(inner, cop)
        rc = root_class(code)
        f = idx.get(rc)
        role = os.path.basename(f).replace('_copN.html', '') if f else '?' + rc
        if f:
            cops[role] = cop
        if role == 'm3-seo':
            seo = code
        if not f and rc in KNOWN:
            role, st = KNOWN[rc], 'chung, khong co trong repo'
        elif not f:
            st = 'KHONG CO FILE REPO (class %s)' % rc
        else:
            rel = os.path.relpath(f, R)
            same = norm(code) == norm(open(f, encoding='utf-8').read())
            st = ('khop ' if same else 'KHAC ') + rel
            if not same and '/lap-mang-fpt-ho-chi-minh/' in rel and slug != 'ho-chi-minh':
                st += ' (mau TP.HCM)'
        txt = re.sub(r'<(style|script)\b[\s\S]*?</\1>', '', code)
        txt = H.unescape(re.sub(r'<[^>]+>', ' ', txt)) + ' ' + ' '.join(re.findall(r'(?:value|data-value)="([^"]*)"', code))
        txt = txt.replace(OFFICE, '')
        left = [n for n in others if n in txt]
        rows.append((cop, role, st, left))
        if st.startswith('KHAC') and f:
            rows.append(('', '', '           ' + first_diff(norm(code), norm(open(f, encoding='utf-8').read())), []))
    if as_json:
        print(json.dumps({'cop': cops}, ensure_ascii=False, indent=1))
        return
    print('Trang /lap-mang-fpt-%s' % slug)
    for cop, role, st, left in rows:
        print('%-7s %-18s %s%s' % (cop, role, st, ('  !! ten tinh khac: ' + ', '.join(left)) if left else ''))
    title = re.search(r'<title>([^<]*)', t)
    desc = re.search(r'<meta name="description" content="([^"]*)"', t)
    og = re.search(r'<meta property="og:image" content="([^"]*)"', t)
    print('\ntitle:', H.unescape(title.group(1)) if title else 'THIEU')
    d = H.unescape(desc.group(1)) if desc else ''
    print('description:', 'khop mo_ta' if D.get('mo_ta') and d == D['mo_ta'] else 'KHAC mo_ta / thieu: ' + d)
    ogv = og.group(1) if og else ''
    print('og:image:', ogv if re.search(r'\.(jpe?g|png|webp)(\?|$)', ogv, re.I) else 'LOI (' + (ogv or 'thieu') + ')')
    types = re.findall(r'"@type":\s*"(\w+)"', t)
    need = ['Service', 'FAQPage']
    print('schema:', ', '.join(sorted(set(types))), '' if all(n in types for n in need) else ' !! thieu ' + ', '.join(n for n in need if n not in types))
    if seo is not None:
        nq = len(re.findall(r'class="smseo__q', seo))
        print('FAQ: schema %d cau, bai SEO %d cau%s' % (types.count('Question'), nq, '' if types.count('Question') == nq else ' !! lech'))
    miss = [r for r in ('m0-hero', 'm1-bang-gia', 'm2-an-tam', 'm3-seo', 'm4-de-lai-so') if r not in cops]
    if miss:
        print('chua co tren trang:', ', '.join(miss))


if __name__ == '__main__':
    main()
