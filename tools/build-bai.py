#!/usr/bin/env python3
# python3 tools/build-bai.py [slug ...]   (no arg: every tin-tuc/nguon/*.html)
# tin-tuc/nguon/<slug>.html -> tin-tuc/bai/<slug>.html
#   {GIA:<MA>@<tinh>}  -> price of the province's default group (data/tinh-<tinh>.json)
#   {GIASO:<MA>@<tinh>} -> same price as a plain number (schema)
import glob
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NGUON, BAI = os.path.join(R, 'tin-tuc', 'nguon'), os.path.join(R, 'tin-tuc', 'bai')
_cache = {}


def tinh(slug):
    if slug not in _cache:
        p = os.path.join(R, 'data', 'tinh-%s.json' % slug)
        if not os.path.exists(p):
            raise ValueError('khong co data/tinh-%s.json' % slug)
        _cache[slug] = json.load(open(p, encoding='utf-8'))
    return _cache[slug]


def money(n):
    return '{:,}'.format(n).replace(',', '.') + 'đ'


def gia(ma, t):
    D = tinh(t)
    v = D['nhom'][D['mac_dinh']]['gia'].get(ma)
    if not v:
        raise ValueError('%s khong co gia o nhom mac dinh %s cua %s' % (ma, D['mac_dinh'], t))
    return money(v)


def build(src):
    s = open(src, encoding='utf-8').read()
    loi = []

    def rep(m):
        ma, _, t = m.group(1).partition('@')
        try:
            if not t:
                raise ValueError('thieu @<tinh>')
            return gia(ma.strip(), t.strip())
        except ValueError as e:
            loi.append('{GIA:%s}: %s' % (m.group(1), e))
            return m.group(0)

    def so(m):
        ma, _, t = m.group(1).partition('@')
        try:
            D = tinh(t.strip())
            v = D['nhom'][D['mac_dinh']]['gia'].get(ma.strip())
            if not v:
                raise ValueError('khong co gia')
            return str(v)
        except (ValueError, KeyError) as e:
            loi.append('{GIASO:%s}: %s' % (m.group(1), e))
            return m.group(0)

    out = re.sub(r'\{GIA:([^}]+)\}', rep, s)
    out = re.sub(r'\{GIASO:([^}]+)\}', so, out)
    con = re.findall(r'\{[A-Z_]+:[^}]*\}', out)
    loi += ['the chua ho tro: ' + x for x in con if not x.startswith(('{GIA:', '{GIASO:'))]
    return out, loi, sorted(set(re.findall(r'\{GIA:[^}@]+@([^}]+)\}', s)))


def main(args):
    files = [os.path.join(NGUON, a if a.endswith('.html') else a + '.html') for a in args] or sorted(glob.glob(os.path.join(NGUON, '*.html')))
    bad = 0
    for f in files:
        out, loi, ts = build(f)
        name = os.path.basename(f)
        if loi:
            bad += 1
            print('LOI %s:\n  ' % name + '\n  '.join(loi))
            continue
        dst = os.path.join(BAI, name)
        old = open(dst, encoding='utf-8').read() if os.path.exists(dst) else None
        if old != out:
            open(dst, 'w', encoding='utf-8').write(out)
            print('DOI  tin-tuc/bai/%s (tinh: %s) -> can dan lai len Light' % (name, ', '.join(ts) or '-'))
        else:
            print('giu  tin-tuc/bai/%s' % name)
    return bad


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
