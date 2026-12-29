#!/usr/bin/env python3
# Which words make Google Maps find each FPT office -> data/ban-do-diem.json {"address|province": query}. No query = no map button on the site.
# The fpt.vn coordinates are only used here to reject wrong results (over 1.5 km away); they are never written to the repo.
#   1) repo: python3 tools/ban-do-diem.py ds <raw fpt.vn json> ds-map.json        offices that have no line yet
#   2) Mac:  python3 ban-do-diem.py do ds-map.json kq-map.json                    asks Google, repeat until n / n
#   3) repo: python3 tools/ban-do-diem.py ghi ds-map.json kq-map.json [id=0 ...]  id=0: query 0 checked by hand
import json
import math
import os
import re
import subprocess
import sys
import time
import urllib.parse as u

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(R, 'data/ban-do-diem.json')


def doc(p, k=None):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else k


def ds(raw, ra):
    src = open(os.path.join(R, 'tools/phong-giao-dich.py'), encoding='utf-8').read()
    ns = {'__file__': os.path.join(R, 'tools/phong-giao-dich.py')}
    exec(src[:src.rindex('main()')], ns)
    tinh = {i: t[0] for t in ns['TINH'] for i in t[2]}
    co, o = doc(F, {}), []
    for x in doc(raw):
        t = tinh[x['provinceId']]
        a = ns['dia_chi'](x, t, ns['CU'].get(x['provinceId'], t))
        if '%s|%s' % (a, t) in co:
            continue
        b = re.sub(r'\s*\([^)]*\)', '', a)
        xa = ([p for p in b.split(', ') if re.match(r'(Phường|Xã|Thị trấn|Thị xã|Đặc khu)', p)] or [b])[-1]
        o.append({'id': x['id'], 'khoa': '%s|%s' % (a, t), 'lat': x['lat'], 'lng': x['lng'], 'q': ['FPT Telecom, %s, %s' % (b, t), '%s, %s' % (b, t), 'FPT Telecom %s, %s' % (xa, t), '%s, %s' % (xa, t)]})
    json.dump(o, open(ra, 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(o), 'diem can do')


def do(vao, ra):
    from concurrent.futures import ThreadPoolExecutor
    D, K, t0 = doc(vao), doc(ra, {}), time.time()

    def lam(x):
        if x['id'] in K or time.time() - t0 > 150:
            return
        r = []
        for q in x['q']:
            h = subprocess.run(['curl', '-sL', '-m', '15', '-A', 'Mozilla/5.0', 'https://www.google.com/maps?q=' + u.quote(q) + '&hl=vi&z=15&output=embed'], capture_output=True, text=True).stdout
            if 'initEmbed' not in h:
                return
            m = re.search(r'\[(\d{8,9}),(10\d{8})\]', h)
            r.append(round(math.hypot((int(m[1]) / 1e7 - x['lat']) * 111, (int(m[2]) / 1e7 - x['lng']) * 108), 1) if m else None)
            if r[-1] is not None and r[-1] <= 1.5:
                break
        K[x['id']] = r
    with ThreadPoolExecutor(3) as e:
        list(e.map(lam, D))
    json.dump(K, open(ra, 'w'))
    print(len(K), '/', len(D))


def ghi(vao, kq, *tay):
    co, K, T = doc(F, {}), doc(kq), dict(x.split('=') for x in tay)
    for x in doc(vao):
        r = K.get(x['id'], [])
        i = int(T[x['id']]) if x['id'] in T else next((i for i, d in enumerate(r) if d is not None and d <= 1.5), None)
        co[x['khoa']] = '' if i is None else x['q'][i]
        if i is None:
            print('khong nut:', x['khoa'], r)
    json.dump(co, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    print(sum(1 for v in co.values() if v), 'co ban do /', len(co))


{'ds': ds, 'do': do, 'ghi': ghi}[sys.argv[1]](*sys.argv[2:])
