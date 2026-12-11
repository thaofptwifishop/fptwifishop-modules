#!/usr/bin/env python3
# Dua gia Triple tu /bang-gia-fpt vao data/tinh-<tinh>.json (CHI ma TRIPLE, khong dung gia khac).
#   python3 tools/triple-tinh.py --nguon bgf.html [tinh ...]     (khong ghi tinh -> moi tinh tru ho-chi-minh)
# Phuong/xa nam o nhom rieng chi danh cho Triple (vd N60) -> tach thanh nhom moi trong data
# (chep ten + gia cua nhom cu, key = ma moi + hau to cua nhom cu, vd N29B -> N60B), them vao vung cua nhom cu.
# O Triple trong tren nhom rieng = lay gia nhom tinh (giong /bang-gia-fpt).
import glob, json, os, re, sys, html as H
from collections import OrderedDict

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R)
sys.path.insert(0, 'tools')
a = sys.argv[1:]
src = a[a.index('--nguon') + 1]
slugs = [x for x in a if not x.startswith('--') and x != src] or [
    f[10:-5] for f in sorted(glob.glob('data/tinh-*.json')) if 'ho-chi-minh' not in f]
T = open(src, encoding='utf-8').read()
MA = ['TRIPLE GIGA AN TAM 7', 'TRIPLE SKY AN TAM 7', 'TRIPLE GIGA F1 AN TAM 7', 'TRIPLE META AN TAM 7']


def parse(t):
    out = {}
    for m in re.finditer(r'<li class="bgf__card[^"]*" data-code="([^"]+)"', t):
        j = t.find('<ul class="bgf__prices">', m.end())
        k = t.find('</ul>', j)
        p = {}
        for c, v in re.findall(r'data-code="([^"]+)"[^>]*>([^<]*)<', t[j:k]):
            v = v.strip()
            p[c] = int(v) if v.isdigit() else None
        out[H.unescape(m.group(1))] = p
    return out


B = parse(T)
# nhom chi co gia Triple (khong co o internet nao) - ngoai le: N62/N66 chep gia internet nhom cu nen cung tinh la tach Triple
CODES = set(g for p in B.values() for g in p)
CHI_TRIPLE = set(g for g in CODES if not any(g in B[c] for c in B if not c.startswith('TRIPLE '))) | {'N62', 'N66'}
nf = lambda x: re.sub(r'o([àáảãạ])', lambda m: {'à': 'ò', 'á': 'ó', 'ả': 'ỏ', 'ã': 'õ', 'ạ': 'ọ'}[m.group(1)] + 'a', re.sub(r'^(phường|xã|đặc khu) ', '', x.strip().lower()))
BGF_MA = {'hue': 'thua-thien-hue'}
for slug in slugs:
    dp = 'data/tinh-%s.json' % slug
    D = json.load(open(dp, encoding='utf-8'), object_pairs_hook=OrderedDict)
    tm = BGF_MA.get(slug, slug)
    mp = re.search(r'class="bgf__prov[^"]*" data-code="%s" data-value="([^"]+)"' % re.escape(tm), T)
    if not mp:
        sys.exit('khong thay tinh tren /bang-gia-fpt: ' + tm)
    mac = mp.group(1)
    rieng = {}
    for g, txt in re.findall(r'class="bgf__over[^"]*" data-code="%s" data-value="([^"]+)">([^<]*)<' % re.escape(tm), T):
        for w in H.unescape(txt).split(';'):
            if w.strip():
                rieng[nf(w)] = g
    G = D['nhom']
    tach = []
    for k in list(G):
        cu = G[k].get('ma_bgf', k)
        for w in list(G[k].get('phuong_xa', [])):
            moi = rieng.get(nf(w), mac)
            if moi == cu or moi not in CHI_TRIPLE:
                continue  # khong doi, hoac doi sang nhom co gia internet rieng -> de dong-bo-gia xu ly
            nk = moi + re.sub(r'^N\d+', '', k)
            if nk not in G:
                G[nk] = OrderedDict([('ten', G[k]['ten']), ('ma_bgf', moi)] + [(x, json.loads(json.dumps(G[k][x]))) for x in G[k] if x not in ('ten', 'ma_bgf', 'phuong_xa')] + [('phuong_xa', [])])
                if nk == moi:
                    G[nk].pop('ma_bgf')
                for v in D.get('vung') or []:
                    if k in v['nhom']:
                        v['nhom'].append(nk)
            G[k]['phuong_xa'].remove(w)
            G[nk]['phuong_xa'].append(w)
            tach.append('%s %s->%s' % (w, k, nk))
    for k in [k for k in G if not G[k].get('phuong_xa')]:
        G.pop(k)
        for v in D.get('vung') or []:
            if k in v['nhom']:
                v['nhom'].remove(k)
    doi = []
    for k, g in G.items():
        gb = g.get('ma_bgf', k)
        for m in MA:
            p = B.get(m, {})
            moi = p[gb] if gb in p else p.get(mac)
            if g['gia'].get(m) != moi:
                doi.append('%s %s %s->%s' % (k, m[7:-10] or m, g['gia'].get(m), moi))
                if moi is None:
                    g['gia'].pop(m, None)
                else:
                    g['gia'][m] = moi
    json.dump(D, open(dp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    nhom_moi = sorted(set(t.rsplit(' ', 1)[1] for t in tach))
    print('%s: %d gia, %d phuong tach%s' % (slug, len(doi), len(tach), (' | ' + '; '.join(nhom_moi)) if tach else ''))
