import csv, json, os, sys, unicodedata
from collections import OrderedDict

# python3 tools/ten-cu.py [csv] data/tinh-<slug>.json ["Tỉnh <Tên>"]
# csv default: data/convert_legacy_2025_simple.csv (github.com/tranngocminhhieu/vietnamadminunits, MIT)
# province default: data "ten_hanh_chinh". A group with "tinh_cu" keeps only old names from that old province.

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = {'òa': 'oà', 'óa': 'oá', 'ỏa': 'oả', 'õa': 'oã', 'ọa': 'oạ', 'òe': 'oè', 'óe': 'oé', 'ỏe': 'oẻ', 'õe': 'oẽ', 'ọe': 'oẹ',
     'ùy': 'uỳ', 'úy': 'uý', 'ủy': 'uỷ', 'ũy': 'uỹ', 'ụy': 'uỵ'}


def key(s):
    s = unicodedata.normalize('NFC', s).lower()
    for a, b in T.items():
        s = s.replace(a, b)
    return s


args = sys.argv[1:]
src = args.pop(0) if args[0].endswith('.csv') else os.path.join(R, 'data', 'convert_legacy_2025_simple.csv')
dst = args[0]
D = json.load(open(dst, encoding='utf-8'), object_pairs_hook=OrderedDict)
prov = args[1] if len(args) > 1 else D['ten_hanh_chinh']
rows = [r for r in csv.DictReader(open(src, encoding='utf-8')) if r['newProvince'] == prov]
if not rows:
    sys.exit('khong co dong nao cho tinh moi: ' + prov)
by = {}
for r in rows:
    by.setdefault(key(r['newWard']), []).append(r)
out, miss, loc = OrderedDict(), [], 0
for g in D['nhom'].values():
    cu = g.get('tinh_cu')
    for w in g['phuong_xa']:
        if key(w) not in by:
            miss.append(w)
            continue
        m = OrderedDict()
        for r in by[key(w)]:
            if cu and r['province'] != cu:
                loc += 1
                continue
            lst = m.setdefault(r['district'], [])
            if r['ward'] and r['ward'] not in lst:
                lst.append(r['ward'])
        out[w] = m
D['ten_cu'] = out
D['nguon_ten_cu'] = 'vietnamadminunits (sapnhap.bando.com.vn + danhmuchanhchinh.gso.gov.vn), NQ 1685/NQ-UBTVQH15'
json.dump(D, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), 'phuong co ten cu;', 'bo', loc, 'dong khac tinh cu;', 'khong khop:', miss)
