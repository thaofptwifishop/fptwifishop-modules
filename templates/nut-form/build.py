#!/usr/bin/env python3
# Shared look of every button and form field: nhom.json (which class plays which role) + nut-form.css (the look) -> head/_nut-form.html
#   python3 templates/nut-form/build.py          write the file
#   python3 templates/nut-form/build.py --kiem   check only: file up to date, every button class of modules/ is in a group
import glob
import gzip
import json
import os
import re
import sys

D = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(os.path.dirname(D))
RA = os.path.join(R, 'head/_nut-form.html')
rd = lambda p: open(p, encoding='utf-8').read()


def nhom():
    return {k: (' '.join(v) if isinstance(v, list) else v).split() for k, v in json.loads(rd(os.path.join(D, 'nhom.json'))).items() if k != '_'}


def tach(s):
    """split a selector list on the commas that are not inside brackets"""
    ra, cap, nay = [], 0, ''
    for c in s:
        cap += (c in '([') - (c in ')]')
        if c == ',' and not cap:
            ra.append(nay)
            nay = ''
        else:
            nay += c
    return [x.strip() for x in ra + [nay] if x.strip()]


def css():
    g = nhom()
    s = re.sub(r'/\*.*?\*/', '', rd(os.path.join(D, 'nut-form.css')), flags=re.S)
    doan = {}

    def lay(m):
        doan[m.group(1)] = m.group(2).strip().rstrip(';')
        return ''
    s = re.sub(r'@(?!media)(\w+)\s*\{([^{}]*)\}', lay, s)

    def chon(sel):
        o = []
        for p in tach(sel):
            m = re.search(r'%(\w+)%', p)
            o += [p.replace(m.group(0), '.' + c) for c in g[m.group(1)]] if m else [p]
        o = [re.sub(r'\s*([>+~])\s*', r'\1', re.sub(r'\s+', ' ', x)) for x in dict.fromkeys(o)]
        duoi = {(re.search(r'::[\w-]+$', x) or [''])[0] for x in o}
        assert len(duoi) == 1, 'tron ::phan tu gia voi chon thuong: ' + sel
        d = duoi.pop()
        # an id that no page has: the whole list gets the weight of an id, so it beats the CSS inside the blocks
        return ':is(#_,%s)%s' % (','.join(x[:len(x) - len(d)] if d else x for x in o), d)

    def khai(d):
        d = re.sub(r'@(\w+)', lambda m: doan[m.group(1)], d)
        o = {}
        for x in filter(None, (y.strip() for y in d.split(';'))):
            k, v = x.split(':', 1)
            o.pop(k.strip(), None)
            o[k.strip()] = re.sub(r'\s*!\s*important', '!important', re.sub(r'\s+', ' ', re.sub(r'\s*,\s*', ',', v.strip())))
        return ';'.join('%s:%s' % x for x in o.items())
    ra = []
    for m in re.finditer(r'(@media[^{]+)\{((?:[^{}]*\{[^{}]*\})*)\s*\}|([^{}]+)\{([^{}]*)\}', s):
        if m.group(1):
            t = ''.join('%s{%s}' % (chon(a), khai(b)) for a, b in re.findall(r'([^{}]+)\{([^{}]*)\}', m.group(2)))
            ra.append('%s{%s}' % (re.sub(r'\s+', ' ', m.group(1).strip()).replace(': ', ':'), t))
        else:
            ra.append('%s{%s}' % (chon(m.group(3)), khai(m.group(4))))
    return ''.join(ra)


def html():
    return '<style id="ftNut">%s</style>\n' % css()


def kiem():
    """what is wrong, [] = fine"""
    ra = [] if os.path.exists(RA) and rd(RA) == html() else ['head/_nut-form.html cu -> python3 templates/nut-form/build.py, roi dan lai HeadCode (GIAO_DIEN_CHUNG.md)']
    co = {c for x in nhom().values() for y in x for c in re.findall(r'^[\w-]+', y)}
    la = {}
    for f in glob.glob(os.path.join(R, 'modules/**/*.html'), recursive=True):
        for the, lop in re.findall(r'<(a|button|input|textarea)\b[^>]*\bclass="([^"]*)"', rd(f)):
            for c in lop.split():
                k = re.sub(r'--.*', '', c)
                if re.search(r'__[\w-]*(btn|send|submit|button)$' if the in ('a', 'button') else r'__(input|search|date)$', k) and k not in co and '-admin__' not in k:
                    la.setdefault(k, os.path.relpath(f, R))
    return ra + ['%s (%s): nut / o nhap moi chua vao nhom nao -> templates/nut-form/nhom.json' % x for x in sorted(la.items())]


if __name__ == '__main__':
    if '--kiem' in sys.argv:
        sys.exit('\n'.join(kiem()) or 0)
    h = html()
    open(RA, 'w', encoding='utf-8').write(h)
    print('head/_nut-form.html', len(h), 'ky tu, nen con', len(gzip.compress(h.encode())))
