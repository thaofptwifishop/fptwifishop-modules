import csv, json, sys, unicodedata
from collections import OrderedDict

# python3 tools/ten-cu.py <convert_legacy_2025_simple.csv> data/tinh-<slug>.json "Thành phố Hồ Chí Minh"
# CSV: github.com/tranngocminhhieu/vietnamadminunits data/interim (MIT)

T = {'òa': 'oà', 'óa': 'oá', 'ỏa': 'oả', 'õa': 'oã', 'ọa': 'oạ', 'òe': 'oè', 'óe': 'oé', 'ỏe': 'oẻ', 'õe': 'oẽ', 'ọe': 'oẹ',
     'ùy': 'uỳ', 'úy': 'uý', 'ủy': 'uỷ', 'ũy': 'uỹ', 'ụy': 'uỵ'}


def key(s):
    s = unicodedata.normalize('NFC', s).lower()
    for a, b in T.items():
        s = s.replace(a, b)
    return s


src, dst, prov = sys.argv[1], sys.argv[2], sys.argv[3]
rows = [r for r in csv.DictReader(open(src, encoding='utf-8')) if r['newProvince'] == prov]
by = {}
for r in rows:
    by.setdefault(key(r['newWard']), []).append(r)
D = json.load(open(dst, encoding='utf-8'), object_pairs_hook=OrderedDict)
out, miss = OrderedDict(), []
for g in D['nhom'].values():
    for w in g['phuong_xa']:
        if key(w) not in by:
            miss.append(w)
            continue
        m = OrderedDict()
        for r in by[key(w)]:
            lst = m.setdefault(r['district'], [])
            if r['ward'] and r['ward'] not in lst:
                lst.append(r['ward'])
        out[w] = m
D['ten_cu'] = out
D['nguon_ten_cu'] = 'vietnamadminunits (sapnhap.bando.com.vn + danhmuchanhchinh.gso.gov.vn), NQ 1685/NQ-UBTVQH15'
json.dump(D, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'phuong co ten cu;', 'khong khop:', miss)
