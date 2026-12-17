#!/usr/bin/env python3
# Search Console step for news articles (via bai.py gsc / gsc-so). Numbers are never written to the repo.
#   gsc.py link <slug | "tu khoa">      print the address(es) to open + the JS that reads the table
#   gsc.py so <slug> < rows             compare rows "cum | nhap | hien thi | ctr | vi tri" with title, H2/H3, body
import json
import os
import re
import sys
import unicodedata
from urllib.parse import quote

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gon  # noqa: E402

S = 'https://fptwifishop.vn/'
G = ('https://search.google.com/u/2/search-console/performance/search-analytics?resource_id=' + quote(S, safe='')
     + '&num_of_months=3&metrics=CLICKS%2CIMPRESSIONS%2CCTR%2CPOSITION')
JS = ("await (async()=>{var T=()=>[...document.querySelectorAll('table')].filter(t=>t.offsetParent&&t.rows.length>1).pop(),i=0;"
      "while(!T()&&i++<24)await new Promise(r=>setTimeout(r,500));"
      "var tong=(document.body.innerText.match(/Tổng số lượt nhấp[\\s\\S]{0,130}?Vị trí trung bình\\s*[\\d,.]+/)||['khong thay tong so (sai tai khoan hoac chua tai xong?)'])[0].replace(/\\s+/g,' ');"
      "if(!T())return '# '+tong+'\\n# khong co dong nao';"
      "return '# '+tong+'\\n'+[...T().rows].slice(1).map(r=>[...r.cells].map(c=>c.textContent.replace(/Sao chép URL.*/,'').trim()).filter(Boolean).join(' | ')).join('\\n')})()")
BO = set('fpt la gi sao j cua co khong duoc va thi cho tren o tai bi bao nhieu cach'.split())


def tu(x):
    x = unicodedata.normalize('NFD', x.lower().replace('đ', 'd'))
    w = re.findall(r'[a-z0-9]+', ''.join(c for c in x if unicodedata.category(c) != 'Mn'))
    return ['wifi' if c in ('mang', 'internet') else c for c in w]


def khop(q, t):
    """all words of the query are in t; a number must follow the same word (An Tam 7, WiFi 6)."""
    w, t = tu(q), tu(t)
    cap = {(a, b) for a, b in zip(w, w[1:]) if b.isdigit() and not a.isdigit()}
    return set(w) - BO <= set(t) and cap <= set(zip(t, t[1:]))


def so(x):
    m = re.search(r'\d[\d.,]*', x)
    if not m:
        return 0.0
    v = float(m.group(0).replace('.', '').replace(',', '.'))
    return v * 1000 if re.search(r'\bN\b', x) else v


def link(x):
    if re.fullmatch(r'/?[A-Za-z0-9-]+', x) and '-' in x:
        print('MO (cum tu cua bai): %s&breakdown=query&page=!%s' % (G, quote(S + x.strip('/'), safe='')))
        print('Doc xong: python3 tools/bai.py gsc-so %s  (dan ket qua vao stdin)' % x.strip('/'))
    else:
        for b, t in (('query', 'khach go the nao'), ('page', 'trang nao dang len, vi tri <=20 -> sua trang do')):
            print('MO (%s): %s&breakdown=%s&query=*%s' % (t, G, b, quote(x)))
    print('JS (chay trong tab do): ' + JS)


def compare(slug, title, src, rows):
    B = gon.blocks(src)
    bs = [b['text'] for b in B]
    dau = [title] + [b['text'] for b in B if re.fullmatch(r'h[1-4]', b['tag'])]
    kq, n = {'THIEU': [], 'CHI TRONG THAN': [], 'OK': []}, 0
    for l in rows.split('\n'):
        c = [x.strip() for x in l.split(' | ')]
        if l.startswith(('#', '/')) or len(c) < 5:
            continue
        n += 1
        nhap, ht, vt = so(c[-4]), so(c[-3]), so(c[-1])
        if not (nhap >= 2 or (ht >= 3 and (nhap or vt <= 15))):
            continue
        q = ' | '.join(c[:-4])
        w = set(tu(q)) - BO
        if not w or not any(x.isalpha() and len(x) > 1 for x in w):
            continue
        k, ghi = 'OK', ''
        if not any(khop(q, d) for d in dau):
            k = 'CHI TRONG THAN' if any(khop(q, t) for t in bs) else 'THIEU'
            if k == 'THIEU':
                con = w - max((set(tu(d)) for d in dau + bs), key=lambda d: len(w & d))
                ghi = '  <- thieu chu: ' + ' '.join(dict.fromkeys(x for x in tu(q) if x in con)) if con else '  <- du chu nhung bi tach roi'
        kq[k].append((nhap, ht, '  %s (%d nhap, %d hien thi, vi tri %s)%s' % (q, nhap, ht, c[-1], ghi)))
    if not n:
        sys.exit('khong co dong du lieu nao: kiem dung tai khoan, hoac bai chua index (o Kiem tra URL)')
    print('%s: %d cum, xet %d cum dang giu' % (slug, n, sum(map(len, kq.values()))))
    for k in ('THIEU', 'CHI TRONG THAN', 'OK'):
        if kq[k]:
            print('%s (%d)' % (k, len(kq[k])) + (':' if k != 'OK' else ' trong tieu de/H2/H3'))
            if k != 'OK':
                print('\n'.join(x[2] for x in sorted(kq[k], reverse=True)))
    return kq


if __name__ == '__main__':
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == 'link':
        link(a[1])
    elif len(a) == 2 and a[0] == 'so':
        p = next((q for q in (os.path.join(R, 'tin-tuc', d, a[1] + '.html') for d in ('nguon', 'bai')) if os.path.exists(q)), None)
        if not p:
            sys.exit('chua co %s trong repo: viet (bai.py viet) xong moi so duoc' % a[1])
        e = next((x for x in json.load(open(os.path.join(R, 'tin-tuc', 'danh-sach.json'), encoding='utf-8')) if x['file'] == a[1] + '.html'), {})
        compare(a[1], e.get('title', ''), open(p, encoding='utf-8').read(), sys.stdin.read())
    else:
        sys.exit(open(__file__, encoding='utf-8').read().split('\nimport')[0])
