#!/usr/bin/env python3
# python3 tools/build-bai.py [slug ...]   (no arg: every tin-tuc/nguon/*.html)
# tin-tuc/nguon/<slug>.html -> tin-tuc/bai/<slug>.html
#   {GIA:<MA>@<tinh>}               price, province default group (data/tinh-<tinh>.json mac_dinh)
#   {GIA:<MA>@<tinh>/<noi>}         price at <noi> = group code (N13) or ward (phuong-tan-dinh | tan-dinh | Tân Định)
#   {GIASO:...}                     same, plain number (schema)
#   {BANG_GIA:<tinh>:<nhom>[:<noi>]} static price table, nhom = internet | combo | game | doanh-nghiep
import glob
import html
import json
import os
import re
import sys
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NGUON, BAI = os.path.join(R, 'tin-tuc', 'nguon'), os.path.join(R, 'tin-tuc', 'bai')
CARDS = json.load(open(os.path.join(R, 'templates', 'tinh', 'cards.json'), encoding='utf-8'))
NHOM = {'internet': 'ca-nhan', 'combo': 'combo', 'game': 'game-thu', 'doanh-nghiep': 'doanh-nghiep'}
COT4 = {'doanh-nghiep': 'Đặc điểm'}
PREFIX = ('phuong-', 'xa-', 'dac-khu-', 'thi-tran-')
E = html.escape
_cache = {}


def tinh(slug):
    if slug not in _cache:
        p = os.path.join(R, 'data', 'tinh-%s.json' % slug)
        if not os.path.exists(p):
            raise ValueError('khong co data/tinh-%s.json' % slug)
        _cache[slug] = json.load(open(p, encoding='utf-8'))
    return _cache[slug]


def slugify(s):
    s = unicodedata.normalize('NFD', s.replace('Đ', 'D').replace('đ', 'd'))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()).strip('-')


def money(n):
    return '{:,}'.format(n).replace(',', '.') + 'đ'


def bare(s):
    for p in PREFIX:
        if s.startswith(p):
            return s[len(p):]
    return s


def noi(D, q):
    """-> (group code, ward name or None, ward slug or None)"""
    if not q:
        return D['mac_dinh'], None, None
    if q in D['nhom']:
        return q, None, None
    k = slugify(q)
    seen, all_ = {}, []
    for g, v in D['nhom'].items():
        for w in v.get('phuong_xa', []):
            s = slugify(w)
            seen[s] = seen.get(s, 0) + 1
            all_.append((g, w, s if seen[s] == 1 else '%s-%d' % (s, seen[s])))
    hit = [x for x in all_ if x[2] == k] or [x for x in all_ if k in (slugify(x[1]), bare(slugify(x[1])))]
    if not hit:
        raise ValueError('khong thay phuong/nhom "%s" trong data/tinh-%s.json' % (q, D['slug']))
    if len(hit) > 1:
        raise ValueError('"%s" trung %d noi, ghi ro 1 trong: %s' % (q, len(hit), ', '.join('%s (%s %s)' % (s, w, g) for g, w, s in hit)))
    return hit[0]


def gia_so(ma, where):
    t, _, q = where.partition('/')
    D = tinh(t.strip())
    g, w, _ = noi(D, q.strip())
    if ma in D.get('goi_bao_gia', []):
        raise ValueError('%s o %s ghi "Goi bao gia" (goi_bao_gia) -> khong ghi so' % (ma, D['slug']))
    v = D['nhom'][g]['gia'].get(ma)
    if not v:
        raise ValueError('%s khong ban/khong co gia o %s %s' % (ma, D['slug'], w or 'nhom ' + g))
    return v


def bang(arg):
    p = [x.strip() for x in arg.split(':')]
    if len(p) not in (2, 3):
        raise ValueError('cu phap {BANG_GIA:<tinh>:<nhom>[:<noi>]}')
    D = tinh(p[0])
    if p[1] not in NHOM:
        raise ValueError('nhom "%s" khong co (chon: %s)' % (p[1], ' | '.join(NHOM)))
    g, w, ws = noi(D, p[2] if len(p) == 3 else '')
    sec = next(s for s in CARDS['sec'] if s['id'] == NHOM[p[1]])
    G = D['nhom'][g]['gia']
    rows = []
    for c in sec['the']:
        if c['ma'] in D.get('goi_bao_gia', []):
            gia = 'Gọi báo giá'
        elif 'gia' in c:
            gia = money(c['gia'])
        elif G.get(c['ma']):
            gia = money(G[c['ma']])
        else:
            continue
        rows.append('<tr><td>%s</td><td>%s / %s</td><td>%s</td><td>%s</td></tr>' % (E(c['ten']), c['down'], c['up'], gia, E(c['phu_hop'])))
    if not rows:
        raise ValueError('%s nhom %s: khong goi nao ban' % (D['slug'], p[1]))
    o = w or (D['nhom'][g]['ten'] if len(D['nhom']) > 1 else '')
    th = 'Giá/tháng' + (' (%s)' % E(o) if o else '')
    href = '/lap-mang-fpt-%s' % D['slug'] + ('?phuong=%s' % ws if ws else '')
    ten = D.get('ten_ngan') or D['ten']
    rows.append('<tr><td colspan="4"><a href="%s">Xem giá theo phường tại %s</a></td></tr>' % (href, E(ten)))
    return ('<table>\n<thead><tr><th>Gói cước</th><th>Tốc độ tải xuống/lên</th><th>%s</th><th>%s</th></tr></thead>\n'
            '<tbody>\n%s\n</tbody>\n</table>') % (th, COT4.get(p[1], 'Phù hợp'), '\n'.join(rows))


def build(src):
    s = open(src, encoding='utf-8').read()
    loi = []

    def sub(tag, fn):
        def rep(m):
            try:
                return fn(m.group(1))
            except (ValueError, KeyError) as e:
                loi.append('{%s:%s}: %s' % (tag, m.group(1), e))
                return m.group(0)
        return rep

    def one(fmt):
        def f(a):
            ma, _, where = a.partition('@')
            if not where.strip():
                raise ValueError('thieu @<tinh>')
            return fmt(gia_so(ma.strip(), where.strip()))
        return f

    out = re.sub(r'\{BANG_GIA:([^}]+)\}', sub('BANG_GIA', bang), s)
    out = re.sub(r'\{GIA:([^}]+)\}', sub('GIA', one(money)), out)
    out = re.sub(r'\{GIASO:([^}]+)\}', sub('GIASO', one(str)), out)
    loi += ['the chua ho tro: ' + x for x in re.findall(r'\{[A-Z_]+:[^}]*\}', out) if not x.startswith(('{GIA:', '{GIASO:', '{BANG_GIA:'))]
    ts = set(m.split('/')[0].strip() for m in re.findall(r'\{GIA(?:SO)?:[^}@]+@([^}]+)\}', s))
    ts |= set(m.strip() for m in re.findall(r'\{BANG_GIA:([^:}]+)', s))
    return out, loi, sorted(ts)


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
