#!/usr/bin/env python3
# Google Ads location codes (cq_loc) -> province / ward / price group, nationwide.
#   python3 tools/build-geo-vn.py  -> data/geo-vn.json (+ report of unmatched codes)
# Reads: data/geo-google-vn.json (geo_target_constant, country VN), data/tinh-*.json, data/lap-mang-fpt.json
import glob
import json
import os
import re
import sys
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(p):
    return json.load(open(os.path.join(R, p), encoding='utf-8'))


def fold(s):
    s = s.replace('Đ', 'D').replace('đ', 'd')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()
    s = s.replace('natural heritage area', 'nha').replace('dj', 'd').replace('-', ' ')
    s = re.sub(r"[’'`]", '', s)
    return re.sub(r'\s+', ' ', s).strip()


def bare(s):
    return re.sub(r'^(phuong|xa|dac khu)\s+', '', fold(s))


def kind(s):
    f = fold(s)
    return 'Ward' if f.startswith('phuong ') else 'Commune'


def build():
    cfg = load('data/lap-mang-fpt.json')
    hcm = load('data/tinh-%s.json' % cfg['tinh'])
    w7 = set(cfg.get('ma_wifi7', []))
    codes = set(hcm['nhom'][cfg['nhom']]['gia']) | w7
    pages = {x['tinh'] for x in load('data/trang.json') if x.get('loai') == 'tinh'}
    T = {}
    for f in sorted(glob.glob(os.path.join(R, 'data', 'tinh-*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        if d.get('mac_dinh') in d['nhom']:
            T[d['slug']] = d
    byname = {fold(d['ten'].replace('TP. ', '')): s for s, d in T.items()}
    G = load('data/geo-google-vn.json')
    pv = {}
    for r in G:
        if r['t'] in ('Province', 'Municipality') and r['cn'].count(',') == 1 and r['s'] == 'ENABLED':
            s = byname.get(fold(r['name'].replace(' City', '')))
            if s:
                pv[r['name']] = s
    slugs = sorted(T)
    pi = {s: i for i, s in enumerate(slugs)}
    idx = {}
    for s, d in T.items():
        for grp, v in d['nhom'].items():
            for w in v['phuong_xa']:
                idx.setdefault((s, bare(w)), []).append((w, grp))
    m, used, miss, amb = {}, set(), [], []
    for r in G:
        if r['name'] in pv and r['cn'].count(',') == 1 and pv[r['name']] != cfg['tinh']:
            ps = pv[r['name']]
            m[str(r['id'])] = [pi[ps], '', T[ps]['mac_dinh']]
            used.add((ps, T[ps]['mac_dinh']))
            continue
        parts = r['cn'].split(',')
        if len(parts) < 3 or parts[-2] not in pv:
            continue
        s = pv[parts[-2]]
        if r['t'] in ('Ward', 'Commune'):
            c = idx.get((s, fold(r['name'])), [])
            if len(c) > 1:
                c = [x for x in c if kind(x[0]) == r['t']] or c
            if len(c) > 1 and len({x[1] for x in c}) == 1:
                c = [('', c[0][1])]
            if len(c) == 1:
                if s == cfg['tinh']:
                    continue
                m[str(r['id'])] = [pi[s], c[0][0], c[0][1]]
                used.add((s, c[0][1]))
                continue
            (amb if c else miss).append([r['id'], r['cn'], r['s']])
        if s == cfg['tinh']:
            continue
        md = T[s]['mac_dinh']
        m[str(r['id'])] = [pi[s], '', md]
        used.add((s, md))
    g = {}
    for s, grp in sorted(used):
        g['%s/%s' % (s, grp)] = {c: v for c, v in T[s]['nhom'][grp]['gia'].items() if c in codes and v and not (c in w7 and T[s].get('wifi7_bao_gia'))}
    for k in m:
        s = slugs[m[k][0]]
        m[k][2] = '%s/%s' % (s, m[k][2])
    p = [[s, T[s]['ten'], 1 if s in pages else 0] for s in slugs]
    return {'p': p, 'g': g, 'm': m}, miss, amb


def main():
    out, miss, amb = build()
    f = os.path.join(R, 'data', 'geo-vn.json')
    s = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
    open(f, 'w', encoding='utf-8').write(s)
    w = sum(1 for v in out['m'].values() if v[1])
    print('data/geo-vn.json: %d codes (%d ward, %d province-level), %d price groups, %d bytes' % (len(out['m']), w, len(out['m']) - w, len(out['g']), len(s.encode('utf-8'))))
    print('ward/commune codes not matched -> province price: %d, ambiguous: %d' % (len(miss), len(amb)))
    if '-v' in sys.argv:
        for x in amb + miss:
            print('  ', x)


if __name__ == '__main__':
    main()
