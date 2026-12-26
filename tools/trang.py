#!/usr/bin/env python3
# data/trang.json – every fptwifishop.vn page.
#   python3 tools/trang.py tao <trang-quet.tsv>   merge scan (tools/lay-trang.sh on the Mac) into data/trang.json
#   python3 tools/trang.py kiem "<tu khoa | slug>"  pages on the same topic (check before a new article)
#   python3 tools/trang.py trung                   groups of pages on the same place/keyword
#   python3 tools/trang.py khu-vuc <tinh>          other province pages (block "Khu vuc khac")
#   python3 tools/trang.py lien-ket "<tu khoa>" [url bai]  internal-link candidates for an article
#   python3 tools/trang.py them <url> <loai> "<title>"     add a live page the sitemap scan missed
# Fields an entry lists in "sua_tay" are never overwritten by "tao".
import collections
import glob
import html
import json
import math
import os
import re
import sys
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R, 'data', 'trang.json')
ADS = {'/lap-mang-fpt', '/lap-dat-fpt-play'}
RAC = re.compile(r'^/(backup|demo|coppy|copy|test|\d\d-\d+-\d+)|^/(thank-you|cam-on-ctv)$')
PRE = r'^(thanh pho|thi xa|thi tran|dac khu|phuong|quan|huyen|tinh|xa) '
TONE = {'òa': 'oà', 'óa': 'oá', 'ỏa': 'oả', 'õa': 'oã', 'ọa': 'oạ', 'òe': 'oè', 'óe': 'oé', 'ỏe': 'oẻ', 'õe': 'oẽ', 'ọe': 'oẹ',
        'ùy': 'uỳ', 'úy': 'uý', 'ủy': 'uỷ', 'ũy': 'uỹ', 'ụy': 'uỵ'}


def fold(s):
    s = unicodedata.normalize('NFD', s.replace('Đ', 'D').replace('đ', 'd'))
    return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()).strip()


def norm(s):
    s = unicodedata.normalize('NFC', html.unescape(s)).lower()
    for a, b in TONE.items():
        s = s.replace(a, b)
    return ' ' + re.sub(r'[^\w]+', ' ', s).strip() + ' '


def bare(name):
    n = unicodedata.normalize('NFC', name).lower()
    return re.sub(r'^(thành phố|thị xã|thị trấn|đặc khu|phường|quận|huyện|tỉnh|xã) ', '', n)


def load_tinh():
    T, places = {}, []
    for p in sorted(glob.glob(os.path.join(R, 'data', 'tinh-*.json'))):
        D = json.load(open(p, encoding='utf-8'))
        s = D['slug']
        T[s] = D
        for n in {D['ten'], D.get('ten_ngan') or D['ten']} | {v.get('tinh_cu', '') for v in D['nhom'].values()} - {''}:
            places.append((bare(n), s, None, 'tinh'))
        for v in D['nhom'].values():
            for w in v.get('phuong_xa', []):
                places.append((bare(w), s, w, 'phuong'))
        for moi, cu in D.get('ten_cu', {}).items():
            for quan, ds in cu.items():
                places.append((bare(quan), s, None, 'quan_cu'))
                for w in ds:
                    places.append((bare(w), s, moi, 'phuong_cu'))
    seen, out = set(), []
    for x in places:
        f = fold(x[0])
        if x not in seen and len(f.replace(' ', '')) >= 4 and not f.isdigit() and (x[3] == 'tinh' or ' ' in f):
            seen.add(x)
            out.append(x)
    return T, out


def noi(title, url, places):
    t = norm(title)
    hit = [(t.find(' %s ' % norm(n).strip()), -len(n), n, s, w, lv) for n, s, w, lv in places if (' %s ' % norm(n).strip()) in t]
    if not hit:
        u = ' %s ' % fold(url)
        hit = [(u.find(' %s ' % fold(n)), -len(n), n, s, w, lv) for n, s, w, lv in places if lv == 'tinh' and ' %s ' % fold(n) in u]
    if not hit:
        return None, None, None, None
    tn = {h[2] for h in hit if h[5] == 'tinh'}
    hit = [h for h in hit if h[5] == 'tinh' or h[2] not in tn]
    tinhs = {h[3] for h in hit if h[5] == 'tinh'}
    if tinhs:
        hit = [h for h in hit if h[3] in tinhs]
    loc = [h for h in hit if h[5] != 'tinh'] or hit
    loc.sort(key=lambda h: (h[0], h[1]))
    key = norm(loc[0][2])
    first = [h for h in loc if norm(h[2]) == key]
    ctx = {h[3] for h in loc if norm(h[2]) != key}
    if len({h[3] for h in first}) > 1 and ctx & {h[3] for h in first}:
        first = [h for h in first if h[3] in ctx]
    if len({h[3] for h in first}) > 1 and any(h[5] == 'phuong' for h in first):
        first = [h for h in first if h[5] == 'phuong']
    ts = sorted({h[3] for h in first})
    if len(ts) > 1:
        return None, loc[0][2].title(), None, 'nhieu tinh: ' + ', '.join(ts)
    ws = sorted({h[4] for h in first if h[4]})
    return ts[0], (loc[0][2].title() if loc[0][5] != 'tinh' else None), (ws[0] if len(ws) == 1 else None), None


def tu_khoa(title):
    t = html.unescape(title).strip()
    t = re.split(r'\s[–—|:]\s|:\s|\s-\s|\(|\[|\?', t)[0]
    t = re.sub(r'\b(20\d\d)(\s*[–-]\s*20\d\d)?\b', '', t)
    return re.sub(r'\s+', ' ', t).strip(' -–,./')


def tao(tsv):
    T, places = load_tinh()
    cu = {e['url']: e for e in json.load(open(OUT, encoding='utf-8'))} if os.path.exists(OUT) else {}
    tin = {x['url']: x for x in json.load(open(os.path.join(R, 'tin-tuc', 'danh-sach.json'), encoding='utf-8'))}
    rows = {}
    for line in open(tsv, encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        p += [''] * (8 - len(p))
        u = re.sub(r'^https?://fptwifishop\.vn', '', p[0]) or '/'
        rows[u] = p
    for u, p in rows.items():
        title, a, pr = html.unescape(p[1]).strip(), int(p[4] or 0), int(p[5] or 0)
        tinh_slug = u[len('/lap-mang-fpt-'):] if u.startswith('/lap-mang-fpt-') and u[len('/lap-mang-fpt-'):] in T else None
        if tinh_slug:
            auto = dict(loai='tinh', tinh=tinh_slug, noi=None, phuong=None, ghi_chu=None, tu_khoa_chinh='lắp mạng FPT ' + (T[tinh_slug].get('ten_ngan') or T[tinh_slug]['ten']))
        else:
            loai = 'khac' if RAC.search(u) or not title else 'tin-tuc' if a else 'san-pham' if pr else 'landing'
            t, n, w, gc = noi(title, u, places)
            auto = dict(loai=loai, tinh=t, noi=n, phuong=w, ghi_chu=gc, tu_khoa_chinh=tin[u]['keyword'] if u in tin else tu_khoa(title))
        auto['ads'] = u in ADS
        e = cu.get(u, {'url': u})
        lock = set(e.get('sua_tay', []))
        e['title'] = title
        for k, v in auto.items():
            if k not in lock:
                e[k] = v
        e['sitemap'] = p[7] == '1'
        e['robots'] = p[6]
        if p[3] and (re.sub(r'^https?://fptwifishop\.vn', '', p[3]).rstrip('/') or '/') != (u.rstrip('/') or '/'):
            e['canonical'] = p[3]
        else:
            e.pop('canonical', None)
        e.setdefault('sua_tay', [])
        cu[u] = e
    for u, x in tin.items():
        if u and u not in cu:
            cu[u] = {'url': u, 'title': x['title'], 'loai': 'tin-tuc', 'tinh': None, 'tu_khoa_chinh': x['keyword'], 'ads': False, 'sitemap': False, 'sua_tay': []}
    for u, e in cu.items():
        if u not in rows:
            e['quet'] = 'chua quet / khong thay lan quet cuoi'
        else:
            e.pop('quet', None)
    order = ['url', 'title', 'loai', 'tinh', 'noi', 'phuong', 'ghi_chu', 'tu_khoa_chinh', 'ads', 'sitemap', 'robots', 'canonical', 'quet', 'sua_tay']
    data = [{k: e[k] for k in order if k in e and (e[k] is not None or k in ('tinh',))} for e in sorted(cu.values(), key=lambda e: (e['loai'] != 'tinh', e['loai'], e['url']))]
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    c = collections.Counter(e['loai'] for e in data)
    print('data/trang.json: %d trang (%s)' % (len(data), ', '.join('%s %d' % kv for kv in sorted(c.items()))))
    print('co tinh: %d, khong ro tinh: %d' % (sum(1 for e in data if e.get('tinh')), sum(1 for e in data if not e.get('tinh'))))


def goc():
    return json.load(open(OUT, encoding='utf-8'))


def load():
    """page list with the newest title/keyword of our own articles, also those written after the last scan"""
    d = goc()
    co = {e['url']: e for e in d}
    for x in json.load(open(os.path.join(R, 'tin-tuc', 'danh-sach.json'), encoding='utf-8')):
        if not x['url']:
            continue
        e = co.get(x['url'])
        if not e:
            e = co[x['url']] = {'url': x['url'], 'loai': 'tin-tuc', 'tinh': None, 'ads': False, 'sitemap': False, 'robots': '', 'sua_tay': []}
            d.append(e)
        e['title'], e['tu_khoa_chinh'] = x['title'] or e.get('title', ''), x['keyword'] or e.get('tu_khoa_chinh', '')
    return d


NAM = re.compile(r'\b(20\d\d|tháng \d+|\d+/20\d\d)\b')
CHUNG = set(('fpt mạng lắp wifi internet và cho tại của nhanh mới nhất giá từ khi có là cách hướng dẫn thế nào gói cước đăng ký telecom chi tiết '
             'bao nhiêu gì đặt trên bằng ở mua').split())
DONG_TU = set('tải xem dùng sử dụng kiểm tra nào lại nhà tốt làm sao mở'.split())  # light when looking for links: the topic is the noun
DAU = re.compile('[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]')


def diem(q, E, nhe=frozenset()):
    """[(0..1, page)]: how much of the topic q a page covers. Rare words count most, generic ones a quarter, words side by side add.
    Typed without accents = compared without accents. Two words side by side in the address count too (single ones do not: "an" is ẩn, ăn, an)."""
    co_dau = bool(DAU.search(q.lower()))
    tach = lambda s: [w if co_dau else fold(w) for w in norm(NAM.sub(' ', s.lower())).split()]
    D = [tach(e['title']) + ['|'] + tach(e.get('tu_khoa_chinh', '')) for e in E]
    df = collections.Counter(w for d in D for w in set(d))
    bo = CHUNG | nhe if co_dau else {fold(w) for w in CHUNG | nhe}
    qw = [w for w in tach(q) if w]
    if not qw:
        sys.exit('thieu tu khoa')
    he = 1 if all(w in bo for w in qw) else .25
    w = lambda x: max(.15, math.log(len(D) / (df[x] or .5))) * (he if x in bo else 1)
    s, b = set(qw), set(zip(qw, qw[1:]))
    wb = lambda p: (w(p[0]) + w(p[1])) / 2
    tong = sum(map(w, s)) + sum(map(wb, b))
    ra = []
    for e, d in zip(E, D):
        u = e['url'].lower().strip('/').split('-')
        up = set(zip(u, u[1:]))
        cu = {p for p in b if (fold(p[0]), fold(p[1])) in up}
        cb = b & set(zip(d, d[1:])) | cu
        ra.append(((sum(w(x) for x in s & set(d) | {x for p in cu for x in p}) + sum(map(wb, cb))) / tong, e))
    return ra


def kiem(q):
    res = sorted(((sc, e) for sc, e in diem(q, load()) if sc >= .5 and e['loai'] != 'khac'), key=lambda x: (-x[0], x[1]['url']))
    for sc, e in res[:20]:
        print('%3d%%  %-8s %-60s %s' % (sc * 100, e['loai'], e['url'], e['title'][:70]))
    if not res:
        print('khong trang nao trung')


def trung():
    by = collections.defaultdict(list)
    for e in load():
        if e['loai'] == 'khac':
            continue
        if e.get('noi'):
            by[('noi', e.get('tinh'), e['noi'], e['loai'])].append(e)
        by[('tu-khoa', fold(e.get('tu_khoa_chinh', '')))].append(e)
    n = 0
    for k, es in sorted(by.items(), key=lambda kv: -len(kv[1])):
        if len(es) < 2 or not k[1]:
            continue
        n += 1
        print('== %s: %s' % (k[0], ' / '.join(x for x in k[1:] if x)))
        for e in es:
            print('   %-60s %s' % (e['url'], e['title'][:70]))
    print('\n%d nhom trung' % n)


def link_ok(e):
    return e['loai'] != 'khac' and 'noindex' not in (e.get('robots') or '')


def lien_ket(q, bo=None):
    res = [(sc, e) for sc, e in diem(q, load(), DONG_TU) if sc >= .2 and link_ok(e) and e['url'] not in (bo, '/lap-mang-fpt')]
    res.sort(key=lambda x: (-round(x[0], 1), x[1]['loai'] != 'tin-tuc', -x[0], x[1]['url']))
    print('bat buoc  /lap-mang-fpt')
    for sc, e in res[:10]:
        print('%3d%%  %-8s %-60s %s' % (sc * 100, e['loai'], e['url'], e['title'][:60]))


def them(url, loai, title):
    data = goc()
    if any(e['url'] == url for e in data):
        sys.exit('da co ' + url)
    data.append({'url': url, 'title': title, 'loai': loai, 'tinh': None, 'tu_khoa_chinh': tu_khoa(title), 'ads': False, 'sitemap': False,
                 'robots': 'index,follow', 'sua_tay': ['title', 'loai', 'tinh', 'tu_khoa_chinh']})
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('them ' + url)


def khu_vuc(slug):
    T, _ = load_tinh()
    pages = {e['tinh']: e for e in load() if e['loai'] == 'tinh'}
    if slug not in T:
        sys.exit('khong co data/tinh-%s.json' % slug)
    for s in sorted(pages, key=lambda s: fold(T[s].get('ten_ngan') or T[s]['ten'])):
        if s != slug:
            print('%s\t%s' % (pages[s]['url'], T[s].get('ten_ngan') or T[s]['ten']))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__ or open(__file__).read().split('\nimport')[0])
    {'tao': lambda: tao(a[1]), 'kiem': lambda: kiem(' '.join(a[1:])), 'trung': trung, 'khu-vuc': lambda: khu_vuc(a[1]),
     'lien-ket': lambda: lien_ket(a[1], a[2] if len(a) > 2 else None), 'them': lambda: them(a[1], a[2], a[3])}[a[0]]()
