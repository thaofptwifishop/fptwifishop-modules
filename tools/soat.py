#!/usr/bin/env python3
# Quality gate for one article (via bai.py soat). Notes are kept in .git/soat, never in the public repo.
#   bai.py soat <slug> < ghi-chu      check + remember the notes; run again without stdin after a fix
# Notes, one per line:
#   cum | luong tim/thang | hien thi 12 thang | vi tri      keyword worth having ("-" = unknown)
#   cum | ... | bo: ly do                                   looked at, left out on purpose
#   hon: chu co that trong bai                              something the top pages do not have (>= 2 lines)
#   anh: ly do                                              images are enough as they are
#   gop: /bai-cu                                            its gsc_bai(days=365) queries are listed above
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gon  # noqa: E402
import gsc  # noqa: E402

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R, '.git', 'soat')
MO_HO = re.compile(r'tu[ỳy] (?:theo )?(?:hợp đồng|trường hợp|chính sách|thời điểm|điều kiện)|liên hệ để (?:biết|được)|theo quy định|có thể thay đổi', re.I)
MAY = re.compile(r'\b(?:A[XC]\d{4}[A-Z]\w*|BE\d{4,5}\w*)')


def f(slug):
    return os.path.join(D, slug + '.txt')


def doc_ghi(txt):
    g = {'cum': [], 'hon': [], 'anh': [], 'gop': []}
    for l in txt.split('\n'):
        l = l.strip()
        m = re.match(r'(hon|anh|gop):\s*(.+)', l)
        if m:
            g[m.group(1)].append(m.group(2).strip('/ ') if m.group(1) == 'gop' else m.group(2))
            continue
        c = [x.strip() for x in l.split('|')]
        if l.startswith('#') or not c[0]:
            continue
        if len(c) < 4:
            sys.exit('dong sai mau (cum | luong tim | hien thi | vi tri [| bo: ly do]): ' + l)
        g['cum'].append((c[0], gsc.so(c[1]), gsc.so(c[2]), c[3], next((x[3:].strip() for x in c[4:] if x.startswith('bo:')), '')))
    return g


def lien(q, t):
    q, t = gsc.tu(q), gsc.tu(t)
    return any(t[i:i + len(q)] == q for i in range(len(t) - len(q) + 1))


def cum(g, title, B):
    dau = [title] + [b['text'] for b in B if re.fullmatch('h[23]', b['tag'])]
    than = [b['text'] for b in B if not re.fullmatch('h[23]', b['tag'])]
    loi, nhac, du = [], [], 0
    for q, lt, ht, vt, bo in sorted(g['cum'], key=lambda x: -(x[1] + x[2])):
        if bo:
            continue
        s = '%s (tim %g, hien thi %g, vi tri %s)' % (q, lt, ht, vt)
        o_dau, o_than = any(gsc.khop(q, x) for x in dau), any(gsc.khop(q, x) for x in than)
        if not o_dau and not o_than:
            con = [w for w in gsc.tu(q) if w not in gsc.BO and w not in {y for x in dau + than for y in gsc.tu(x)}]
            loi.append('THIEU: %s%s' % (s, ' <- chua co chu: ' + ' '.join(con) if con else ' <- chu bi tach roi'))
        elif not o_dau and lt + ht >= 100:
            nhac.append('len H2/H3: ' + s)
        elif lt + ht >= 100 and not any(lien(q, x) for x in dau + than):
            nhac.append('chua co nguyen van: ' + s)
        else:
            du += 1
    print('TU KHOA: %d dat, %d thieu, %d nen sua, %d bo co ly do' % (du, len(loi), len(nhac), sum(bool(x[4]) for x in g['cum'])))
    if not g['cum']:
        loi.append('chua co cum nao: gsc_tim/gsc_bai(days=365) + kw_luong')
    return loi, nhac


def noi_dung(g, src, B):
    loi, nhac = [], []
    text = ' '.join(b['text'] for b in B)
    sec = json.load(open(os.path.join(R, 'templates/tinh/cards.json'), encoding='utf-8'))['sec']
    co = set(x.strip() for m in re.findall(r'\{(?:GIA|GIASO|THE_GOI|THE_COMBO):([^}]*)\}', src) for x in re.split(r'[:,@/]', m))
    if not re.search(r'\{BANG_GIA:', src) and co:
        ten = {re.sub(r'^Internet | -', '', t['ten']): t['ma'] for s in sec for t in s['the']}
        sach = re.sub(r'\{[^}]*\}', ' ', text)
        for t in sorted(ten, key=len, reverse=True):
            r = re.compile(r'(?<![\w.-])%s(?![\w-])' % re.escape(t))
            if r.search(sach) and ten[t] not in co:
                nhac.append('nhac goi %s ma bai khong co gia goi nay' % t)
            sach = r.sub(' ', sach)
    for b in B:
        m = MO_HO.search(b['text'])
        if m:
            nhac.append('[%d] mo ho "%s": hoi Thao cho ro, hoac bo cau' % (b['n'], m.group(0)))
    phang = re.sub(r'\W+', ' ', re.sub(r'\*\*|\]\([^)]*\)', '', text)).lower()
    sai = [h for h in g['hon'] if re.sub(r'\W+', ' ', h).lower().strip() not in phang]
    if len(g['hon']) < 2:
        loi.append('chua chi ra >= 2 diem hon bai top (dong "hon: <chu co that trong bai>")')
    loi += ['"hon:" khong co trong bai: ' + h[:70] for h in sai]
    return loi, nhac


def anh(g, src, B, img):
    loi, nhac = [], []
    n = len(re.findall(r'<img\b', src))
    if not img:
        loi.append('chua co anh dai dien (img:)')
    muc, x = [], None
    for b in B:
        if b['tag'] == 'h2':
            x = [b['n'], b['text'], 0, 0]
            muc.append(x)
        elif x:
            x[2] += len(b['text'].split())
            x[3] += '[ảnh' in b['text'] or b['tag'] == 'tr' or '{THE_' in b['text']
    trong = [m for m in muc if m[2] >= 120 and not m[3] and not re.match(r'câu hỏi|kết luận', m[1], re.I)]
    if not g['anh']:
        nhac += ['[%d] "%s" %d chu, chi co chu: can anh chup man hinh / so do / bang?' % (m[0], m[1][:50], m[2]) for m in trong]
        may = sorted(set(MAY.findall(' '.join(b['text'] for b in B))))
        alt = ' '.join(re.findall(r'<img\b[^>]*alt="([^"]*)"', src))
        if may and not MAY.search(alt):
            nhac.append('nhac may %s ma khong co anh that (/Files/224/Modemaccesspoint/modem-fpt-<ma>.webp)' % ', '.join(may[:4]))
        if n == 0:
            nhac.append('bai khong co anh nao')
    print('ANH: %d trong bai, dai dien %s' % (n, 'co' if img else 'CHUA'))
    return loi, nhac


def soat(slug, txt=''):
    os.makedirs(D, exist_ok=True)
    if txt.strip():
        doc_ghi(txt)
        open(f(slug), 'w', encoding='utf-8').write(txt)
    elif not os.path.exists(f(slug)):
        sys.exit(open(__file__, encoding='utf-8').read().split('\nimport')[0])
    g = doc_ghi(open(f(slug), encoding='utf-8').read())
    e = next((x for x in json.load(open(os.path.join(R, 'tin-tuc/danh-sach.json'), encoding='utf-8')) if x['file'] == slug + '.html'), {})
    src = open(os.path.join(R, 'tin-tuc/nguon', slug + '.html'), encoding='utf-8').read()
    B = gon.blocks(src)
    kq = [cum(g, e.get('title', ''), B), noi_dung(g, src, B), anh(g, src, B, e.get('img'))]
    loi, nhac = sum((k[0] for k in kq), []), sum((k[1] for k in kq), [])
    print('\n'.join(['  LOI  ' + x for x in loi] + ['  NHAC ' + x for x in nhac]) or '  Khong con gi thieu.')
    print('=> %s' % ('CHUA DAT, sua roi chay lai: bai.py soat ' + slug if loi else 'DAT'))
    return not loi


def da_gop(slug):
    return set(doc_ghi(open(f(slug), encoding='utf-8').read())['gop']) if os.path.exists(f(slug)) else set()
