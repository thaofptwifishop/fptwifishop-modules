#!/usr/bin/env python3
# Quality gate for one article (via bai.py soat). Notes are kept in .git/soat, never in the public repo.
#   bai.py soat <slug> < ghi-chu      check + remember the notes; run again without stdin after a fix
# Notes, one per line:
#   cum | luong tim/thang | hien thi 12 thang | vi tri      keyword worth having ("-" = unknown)
#   cum | ... | bo: ly do                                   looked at, left out on purpose
#   hon: chu co that trong bai                              something the top pages do not have (>= 2 lines)
#   anh: ly do                                              images are enough as they are
#   that: 7,12-15 | nguon   (so khoi, hoac chu co trong cau)  every sentence on price, gift, term, checked against: <key of data/chung.json> | Thao dd/mm | bang-gia | /trang-cua-minh (edited sentence = check again)
#   so: <ma>                                                 final draft compared with the top pages (code printed by bai.sh so); any later edit makes it stale
#   top: <url> <url> <url>                                  top pages to compare with, printed back in the Mac command
# New notes only replace old notes of the same kind (cum, hon, anh, so, top); that: and gop: are added. Nothing else is lost.
#   gop: /bai-cu                                            its gsc_bai(days=365) queries are listed above
import collections
import glob
import hashlib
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
    g = {k: [] for k in ('cum', 'hon', 'anh', 'gop', 'that', 'so', 'top')}
    for l in txt.split('\n'):
        l = l.strip()
        m = re.match(r'(hon|anh|gop|that|so|top):\s*(.+)', l)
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
    phang = tron(text)
    sai = [h for h in g['hon'] if re.sub(r'\W+', ' ', h).lower().strip() not in phang]
    if len(g['hon']) < 2:
        loi.append('chua chi ra >= 2 diem hon bai top (dong "hon: <chu co that trong bai>")')
    loi += ['"hon:" khong co trong bai: ' + h[:70] for h in sai]
    return loi, nhac


CAM = re.compile(r'\d[\d.]*\s?(?:đ\b|k\b|%)|tặng|miễn phí|giảm|trả (?:trước|sau)|đặt cọc|bắt buộc|hoà mạng|phụ thu|bồi thường|tạm ngưng|bảo hành|không (?:kèm|có|cần|đóng|cộng|áp dụng)|ngừng (?:bán|phát)|cùng lúc|từ năm|\d+ (?:tháng|kênh|thiết bị|ngày|giờ|phút)|chỉ (?:cần|có|đóng|bán)|cccd|hộ chiếu|giấy tờ', re.I)


def tron(x):
    return re.sub(r'\W+', ' ', re.sub(r'\*\*|\]\([^)]*\)', '', x).replace('<br>', ' ')).lower().strip()


def cau(b):
    if re.fullmatch('h[1-6]', b['tag']):
        return []
    ds = [b['text']] if b['tag'] == 'tr' else re.split(r'(?<=[.!?])\s+(?=[A-ZĐÀ-Ỹ*\[{])|<br>| :: ', b['text'])
    return [c for c in ds if CAM.search(re.sub(r'\{[^}]*\}', ' ', c))]


def trung_doan(slug, B, nguong=.6):
    """paragraphs almost word for word in another article of ours: [(block, other slug, share, text)]"""
    def g(b):
        w = tron(re.sub(r'\{[^}]*\}', ' ', b['text'])).split()
        return {' '.join(w[i:i + 6]) for i in range(len(w) - 5)} if len(w) >= 18 and not re.fullmatch('h[1-6]|tr', b['tag']) else set()
    kho = collections.defaultdict(set)
    for p in glob.glob(os.path.join(R, 'tin-tuc/nguon/*.html')):
        t = os.path.basename(p)[:-5]
        if t != slug:
            for b in gon.blocks(open(p, encoding='utf-8').read()):
                for x in g(b):
                    kho[x].add(t)
    ra = []
    for b in B:
        k = g(b)
        c = collections.Counter(t for x in k for t in kho.get(x, ()))
        if c:
            t, n = c.most_common(1)[0]
            if n / len(k) >= nguong:
                ra.append((b['n'], t, n / len(k), b['text']))
    return ra


def mo_so(txt, slug):
    """'that: 7,12-15 | nguon' -> one line per sentence, so the note follows the words, not the block number"""
    B = None
    ra = []
    for l in txt.split('\n'):
        m = re.match(r'\s*that:\s*([\d,\s-]+)\|(.+)', l)
        if not m:
            ra.append(l)
            continue
        B = B or {b['n']: b for b in gon.blocks(open(os.path.join(R, 'tin-tuc/nguon', slug + '.html'), encoding='utf-8').read())}
        for x in m.group(1).replace(' ', '').strip(',').split(','):
            a, _, z = x.partition('-')
            for n in range(int(a), int(z or a) + 1):
                ra += ['that: %s | %s' % (re.sub(r'\s*\|\s*', ' ', c), m.group(2).strip()) for c in (cau(B[n]) if n in B else [])]
    return '\n'.join(ra)


def su_that(g, B):
    """every sentence that promises something needs a source; matching on its words means an edited sentence must be checked again"""
    key = set(json.load(open(os.path.join(R, 'data/chung.json'), encoding='utf-8')))
    loi, nhac, du = [], [], 0
    ds = []
    for t in g['that']:
        c, _, ng = t.rpartition('|')
        ng = ng.strip()
        if not c.strip() or not (ng.split('/')[0] in key or re.match(r'Thao \d{1,2}/\d{1,2}|bang-gia\b|/[\w-]+$', ng)):
            loi.append('that: nguon la khoa trong data/chung.json, "Thao dd/mm", bang-gia hoac /trang-cua-minh: ' + t[:80])
        elif len(tron(c).split()) < 4:
            loi.append('that: ghi it nhat 4 chu cua cau: ' + t[:80])
        else:
            ds.append([tron(c), 0])
    for b in B:
        for c in cau(b):
            p, co = tron(c), False
            for d in ds:
                if d[0] in p:
                    d[1], co = 1, True
            if co:
                du += 1
            else:
                loi.append('[%d] chua kiem su that: %s' % (b['n'], c[:150]))
    loi += ['that: khong con cau nay trong bai: ' + d[0][:70] for d in ds if not d[1]]
    print('SU THAT: %d cau da co nguon, %d chua' % (du, sum('chua kiem' in x for x in loi)))
    return loi, nhac


def ma(slug):
    return hashlib.md5(open(os.path.join(R, 'tin-tuc/bai', slug + '.html'), 'rb').read()).hexdigest()[:8]


def da_so(slug):
    """final draft already compared with the top pages?"""
    return os.path.exists(f(slug)) and ma(slug) in doc_ghi(open(f(slug), encoding='utf-8').read())['so']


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


LOAI = re.compile(r'(hon|anh|gop|that|so|top):')


def tron_ghi(cu, moi, slug):
    """old notes + new notes: a kind given again replaces the old lines of that kind, that:/gop: add up"""
    loai = lambda l: (LOAI.match(l) or [0, 'cum'])[1]
    dong = lambda x: [l.strip() for l in x.split('\n') if l.strip() and not l.strip().startswith('#')]
    moi = dong(moi)
    thay = {loai(l) for l in moi} - {'that', 'gop'}
    phang = tron(' '.join(b['text'] for b in gon.blocks(open(os.path.join(R, 'tin-tuc/nguon', slug + '.html'), encoding='utf-8').read())))
    # a source noted for a sentence that is no longer in the article is dropped; the new sentence still needs its own
    con = [l for l in dong(cu) if loai(l) not in thay and not (loai(l) == 'that' and tron(l[5:].rpartition('|')[0]) not in phang)]
    return '\n'.join(dict.fromkeys(con + moi)) + '\n'


def top(slug):
    return ' '.join(doc_ghi(open(f(slug), encoding='utf-8').read())['top']).split() if os.path.exists(f(slug)) else []


def ghi(slug, txt):
    os.makedirs(D, exist_ok=True)
    if txt.strip():
        txt = mo_so(txt, slug)
        doc_ghi(txt)
        if os.path.exists(f(slug)):
            txt = tron_ghi(open(f(slug), encoding='utf-8').read(), txt, slug)
        open(f(slug), 'w', encoding='utf-8').write(txt)


def soat(slug, txt=''):
    ghi(slug, txt)
    if not os.path.exists(f(slug)):
        sys.exit(open(__file__, encoding='utf-8').read().split('\nimport')[0])
    g = doc_ghi(open(f(slug), encoding='utf-8').read())
    e = next((x for x in json.load(open(os.path.join(R, 'tin-tuc/danh-sach.json'), encoding='utf-8')) if x['file'] == slug + '.html'), {})
    src = open(os.path.join(R, 'tin-tuc/nguon', slug + '.html'), encoding='utf-8').read()
    B = gon.blocks(src)
    kq = [cum(g, e.get('title', ''), B), noi_dung(g, src, B), su_that(g, B), anh(g, src, B, e.get('img'))]
    kq.append(([], ['[%d] giong %d%% mot doan cua bai /%s, viet lai theo y rieng: %s' % (n, k * 100, t, c[:70]) for n, t, k, c in trung_doan(slug, B)[:8]]))
    loi, nhac = sum((k[0] for k in kq), []), sum((k[1] for k in kq), [])
    print('\n'.join(['  LOI  ' + x for x in loi] + ['  NHAC ' + x for x in nhac]) or '  Khong con gi thieu.')
    print('=> %s' % ('CHUA DAT, sua roi chay lai: bai.py soat ' + slug if loi else 'DAT'))
    return not loi


def da_gop(slug):
    return set(doc_ghi(open(f(slug), encoding='utf-8').read())['gop']) if os.path.exists(f(slug)) else set()
