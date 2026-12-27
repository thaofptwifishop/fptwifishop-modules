#!/usr/bin/env python3
# python3 tools/build-bai.py [slug ...]   (no arg: every tin-tuc/nguon/*.html)
# tin-tuc/nguon/<slug>.html -> tin-tuc/bai/<slug>.html
#   {GIA:<MA>@<tinh>}               price, province default group (data/tinh-<tinh>.json mac_dinh)
#   {GIA:<MA>@<tinh>/<noi>}         price at <noi> = group code (N13) or ward (phuong-tan-dinh | tan-dinh | Tân Định)
#   {THE_GOI:<tinh>:<MA>,<MA>[:<noi>]} price cards for any packages in templates/tinh/cards.json + area note
#   {GIA:<MA>@chung}               national price from data/chung.json gia_chung (FPT Play app V.VIP 1/2, box)
#   {GIASO:...}                     same, plain number (schema)
#   {BANG_GIA:<tinh>:<nhom>[:<noi>]} static price table, nhom = internet | combo | game | doanh-nghiep
#   First <img> (usually the LCP): loading=lazy removed, fetchpriority=high added.
#   FAQPage schema: appended automatically from H2 "Câu hỏi thường gặp" + H3/<p> (skipped if the source already has FAQPage)
#   {THE_WIFI7:<tinh>[:<noi>]}      4 static Wi-Fi 7 cards (templates/tinh/wifi7.json), call + Zalo buttons
#   {PHONG_GIAO_DICH:all | <tinh cu, vd Bình Dương>}  FPT offices from data/phong-giao-dich.json (tools/phong-giao-dich.py)
#   {THE_ANTAM:<tinh>[:<noi>]}      4 static Sky An Tam 7 (tang camera) cards (templates/tinh/antam.json), same style
import glob
import html
import json
import os
import re
import sys
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NGUON, BAI = os.path.join(R, 'tin-tuc', 'nguon'), os.path.join(R, 'tin-tuc', 'bai')
W7 = json.load(open(os.path.join(R, 'templates', 'tinh', 'wifi7.json'), encoding='utf-8'))
AT = json.load(open(os.path.join(R, 'templates', 'tinh', 'antam.json'), encoding='utf-8'))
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
    if t.strip() == 'chung':
        v = json.load(open(os.path.join(R, 'data', 'chung.json'), encoding='utf-8')).get('gia_chung', {}).get(ma)
        if not v:
            raise ValueError('%s khong co trong data/chung.json gia_chung' % ma)
        return v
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


CARD = ('<div style="flex:1 1 280px;max-width:420px;display:flex;flex-direction:column;background:#fff;border:1px solid #eef0f5;'
        'border-radius:24px;box-shadow:0 2px 24px -4px rgba(16,24,40,.08);overflow:hidden;box-sizing:border-box;">'
        '<p style="margin:0;padding:14px 14px 10px;"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" '
        'style="display:block;width:100%%;height:auto;border-radius:18px;"></p>'
        '<div style="padding:0 16px;flex:1;">'
        '<p style="margin:0;font-size:20px;line-height:1.4;font-weight:700;color:#191e67;">%s</p>'
        '<p style="margin:4px 0 12px;">%s</p>'
        '<p style="margin:0;padding:10px 12px;border-radius:14px;background:#f7f7f8;color:#191e67;font-size:14px;line-height:1.6;">'
        'Tốc độ (Download / Upload)<br><strong>↓ %s &nbsp; ↑ %s</strong></p>'
        '<ul style="margin:14px 0;padding:0 0 0 4px;list-style:none;">%s</ul></div>'
        '<p style="margin:0;padding:4px 16px 20px;display:flex;justify-content:space-between;align-items:center;gap:10px;">'
        '<a href="https://zalo.me/0933000870" target="_blank" rel="nofollow noopener" style="color:#232a85;font-size:14px;font-weight:600;'
        'text-decoration:none;border-bottom:1px solid #d1d1d1;">Tư vấn Zalo</a>'
        '<a href="tel:0933000870" style="display:inline-block;padding:12px 20px;border-radius:100px;background:#c8420c;'
        'background-image:linear-gradient(180deg,#cf4a0e 0,#b83c09 100%%);box-shadow:0 6px 16px rgba(243,112,33,.45);color:#fff;'
        'font-size:14px;font-weight:600;text-decoration:none;white-space:nowrap;">Đăng ký ngay</a></p></div>')

def the_wifi7(arg):
    p = [x.strip() for x in arg.split(':')]
    if len(p) not in (1, 2):
        raise ValueError('cu phap {THE_WIFI7:<tinh>[:<noi>]}')
    D = tinh(p[0])
    g, w, ws = noi(D, p[1] if len(p) == 2 else '')
    G = D['nhom'][g]['gia']
    bg = set(c['ma'] for c in W7['the']) if D.get('wifi7_bao_gia') else set(D.get('goi_bao_gia', []))
    return _the(W7, G, bg, D, g)



def _the(W, G, bg, D, g):
    """a package that is not sold in this area must not vanish silently: the sentence above the cards would be wrong"""
    thieu = [c['ma'] for c in W['the'] if c['ma'] not in bg and not (c.get('gia') or G.get(c['ma']))]
    if thieu:
        du = [n for n, v in D['nhom'].items() if all(v['gia'].get(m) for m in thieu)]
        raise ValueError('khong ban o %s nhom %s: %s -> ghi them nhom/phuong co ban (%s), hoac chon dung goi can hien: {THE_GOI:%s:MA,MA}, roi sua cau chu quanh the' % (
            D['slug'], g, ', '.join(thieu), ', '.join(du) or 'khong nhom nao', D['slug']))
    card = CARD
    out = []
    for c in W['the']:
        if c['ma'] in bg:
            gia = '<span style="font-size:20px;font-weight:700;color:#c8420c;">Gọi báo giá</span>'
        else:
            gia = '<span style="font-size:24px;font-weight:700;color:#0062d6;">%s</span><span style="margin-left:4px;font-size:13px;color:#191e67;">/tháng</span>' % money(c.get('gia') or G[c['ma']])
        li = ''.join('<li style="margin:0 0 6px;font-size:14px;line-height:1.5;color:#232a85;"><span style="color:#1f9d55;margin-right:8px;">✓</span>%s</li>' % E(f) for f in c['dt'])
        out.append(card % (c['img'][0], E(c['img'][1]), c['img'][2], c['img'][3], E(c['ten']), gia, c['down'], c['up'], li))
    return '<!--wf7--><div class="bai-wf7" style="display:flex;flex-wrap:wrap;gap:20px;justify-content:center;margin:20px 0;">%s</div><!--/wf7-->' % ''.join(out)


def the_antam(arg):
    p = [x.strip() for x in arg.split(':')]
    if len(p) not in (1, 2):
        raise ValueError('cu phap {THE_ANTAM:<tinh>[:<noi>]}')
    D = tinh(p[0])
    g, w, ws = noi(D, p[1] if len(p) == 2 else '')
    G = D['nhom'][g]['gia']
    dn, up = [x.strip() for x in AT['speed'].split('/')]
    W = {'the': [dict(c, down=dn, up=up, dt=[c['dt']] + AT['feats'][1:]) for c in AT['the']]}
    return _the(W, G, set(D.get('goi_bao_gia', [])), D, g)

GHI_CHU_KV = ('<p style="flex:1 1 100%;margin:0;font-size:14px;color:#555;text-align:center;">Giá trên áp dụng cho khu vực tỉnh. '
             'Nội thành TP.HCM và Hà Nội, gọi/Zalo <a href="tel:0933000870">0933 000 870</a> để nhân viên báo giá.</p>')


def the_goi(arg):
    p = [x.strip() for x in arg.split(':')]
    if len(p) not in (2, 3):
        raise ValueError('cu phap {THE_GOI:<tinh>:<MA>,<MA>[:<noi>]}')
    D = tinh(p[0])
    g, w, ws = noi(D, p[2] if len(p) == 3 else '')
    G = D['nhom'][g]['gia']
    mas = [m.strip() for m in p[1].split(',')]
    by = {c['ma']: c for c in W7['the'] + [c for sec in CARDS['sec'] for c in sec['the']]}
    txt = lambda f: f if isinstance(f, str) else (f[0] if isinstance(f[0], str) else ''.join(x[0] for x in f))
    the = []
    for m in mas:
        if m not in by:
            raise ValueError('%s khong co trong templates/tinh/cards.json' % m)
        c = by[m]
        fs = [txt(x) for f in c['dt'] for x in ([k for k in CARDS['km'] if not (re.search(r'\bF[1-3]\b', m) and 'trả sau' in txt(k))] if f == 'KM' else [f])]
        dt = [('Trả trước 12 tháng: tặng Camera IQ4S hoặc Play 4 + Cloud 12 tháng' if 'Camera' in f or 'IQ4S' in f else f) for f in fs]
        the.append(dict(c, dt=dt))
    out = _the({'the': the}, G, set(D.get('goi_bao_gia', [])), D, g)
    return out[:-len('</div><!--/wf7-->')] + GHI_CHU_KV + '</div><!--/wf7-->'

def faq_schema(h):
    if '"FAQPage"' in h:
        return ''
    m = re.search(r'<h2[^>]*>\s*Câu hỏi thường gặp\s*</h2>(.*?)(?=<h2|$)', h, re.S)
    if not m:
        return ''
    txt = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
    qa = []
    for q, a in re.findall(r'<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|$)', m.group(1), re.S):
        ans = ' '.join(txt(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', a, re.S))
        if txt(q) and ans:
            qa.append({'@type': 'Question', 'name': txt(q), 'acceptedAnswer': {'@type': 'Answer', 'text': ans}})
    if not qa:
        return ''
    return '\n<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': qa}, ensure_ascii=False)


def lcp_first(h):
    m = re.search(r'<img\b[^>]*>', h)
    if not m:
        return h
    t = re.sub(r'\s+loading="lazy"', '', m.group(0))
    if 'fetchpriority' not in t:
        t = t.replace('<img', '<img fetchpriority="high"', 1)
    return h[:m.start()] + t + h[m.end():]


def phong_giao_dich(arg):
    d = json.load(open(os.path.join(R, 'data/phong-giao-dich.json'), encoding='utf-8'))
    li = lambda x: '<li style="margin:0;padding:10px 0;border-top:1px solid #e6edf4;list-style:none;"><strong>FPT Telecom %s</strong><br>%s%s</li>' % (
        x['ten'], x['dia_chi'], '<br><span style="color:#555;font-size:.92em;">%s</span>' % x['gio'] if x['gio'] else '')
    ul = lambda v: '<ul style="margin:0;padding:0;">' + ''.join(li(x) for x in v) + '</ul>'
    if arg.strip() != 'all':
        v = [x for t in d['tinh'] for x in t['diem'] if x['tinh_cu'] == arg.strip()]
        if not v:
            raise ValueError('khong co tinh cu nay')
        return '<!--wf7-->' + ul(v) + '<!--/wf7-->'
    out = []
    for mien in ('Nam', 'Trung', 'Bắc'):
        out.append('<h3>Điểm giao dịch FPT miền %s</h3>' % mien)
        for t in (t for t in d['tinh'] if t['mien'] == mien):
            cu = list(dict.fromkeys(x['tinh_cu'] for x in t['diem']))
            than = ''.join(('<p style="margin:14px 0 6px;color:#c8420c;font-weight:700;">%s%s</p>' % (c, '' if c == t['tinh'] else ' (cũ)') if len(cu) > 1 else '')
                           + ul([x for x in t['diem'] if x['tinh_cu'] == c]) for c in cu)
            them = [c for c in cu if c != t['tinh']]
            out.append('<!--wf7--><details style="border:1px solid #dce8f4;border-radius:8px;margin:8px 0;padding:0 14px;"><summary style="cursor:pointer;padding:12px 0;font-weight:700;color:#1F5C99;">'
                       '%s%s: %d điểm</summary>%s</details><!--/wf7-->' % (t['tinh'], ' (gồm %s cũ)' % ', '.join(them) if them else '', len(t['diem']), than))
    return '\n'.join(out)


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
    out = re.sub(r'\{THE_WIFI7:([^}]+)\}', sub('THE_WIFI7', the_wifi7), out)
    out = re.sub(r'\{THE_ANTAM:([^}]+)\}', sub('THE_ANTAM', the_antam), out)
    out = re.sub(r'\{THE_(?:GOI|COMBO):([^}]+)\}', sub('THE_GOI', the_goi), out)
    out = re.sub(r'\{PHONG_GIAO_DICH:([^}]+)\}', sub('PHONG_GIAO_DICH', phong_giao_dich), out)
    out = re.sub(r'\{GIA:([^}]+)\}', sub('GIA', one(money)), out)
    out = re.sub(r'\{GIASO:([^}]+)\}', sub('GIASO', one(str)), out)
    out = lcp_first(out.rstrip('\n')) + faq_schema(out) + '\n'
    loi += ['the chua ho tro: ' + x for x in re.findall(r'\{[A-Z_]+:[^}]*\}', out) if not x.startswith(('{GIA:', '{GIASO:', '{BANG_GIA:', '{THE_WIFI7:', '{THE_ANTAM:', '{THE_GOI:', '{THE_COMBO:'))]
    ts = set(m.split('/')[0].strip() for m in re.findall(r'\{GIA(?:SO)?:[^}@]+@([^}]+)\}', s))
    ts |= set(m.strip() for m in re.findall(r'\{(?:BANG_GIA|THE_WIFI7|THE_ANTAM|THE_GOI|THE_COMBO):([^:}]+)', s))
    return out, loi, sorted(ts)


def main(args):
    giu = {} if args else json.load(open(os.path.join(R, 'data', 'dong-bo-giu.json'), encoding='utf-8'))['bai']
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
        if old != out and name[:-5] in giu:
            print('GIU  tin-tuc/bai/%s (%s)' % (name, giu[name[:-5]]))
        elif old != out:
            open(dst, 'w', encoding='utf-8').write(out)
            print('DOI  tin-tuc/bai/%s (tinh: %s) -> can dan lai len Light' % (name, ', '.join(ts) or '-'))
        else:
            print('giu  tin-tuc/bai/%s' % name)
    return bad


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
