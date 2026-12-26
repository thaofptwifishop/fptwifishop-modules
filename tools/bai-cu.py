#!/usr/bin/env python3
# Cham diem bai tin tuc CU dang chay tren web, chon bai can viet lai. Chay tren Mac: bash bai.sh cu [so bai]
#   python3 bai-cu.py <thu muc co gon.py, trang.json, danh-sach.json, chung.json> <bai-cu.tsv> [so bai in ra]
# Chi in danh sach ngan; du chi tiet nam trong file tsv.
import concurrent.futures as cf
import datetime
import json
import os
import re
import sys
import urllib.request

D, OUT = sys.argv[1], sys.argv[2]
TOP = int(sys.argv[3]) if len(sys.argv) > 3 else 15
sys.path.insert(0, D)
import gon  # noqa: E402

J = lambda f: json.load(open(os.path.join(D, f), encoding='utf-8'))
CH = J('chung.json')
moi = {x['url'] for x in J('danh-sach.json')}
urls = [x['url'] for x in J('trang.json') if x['loai'] == 'tin-tuc' and x['url'] not in moi and x['url'] not in ('/tin-tuc', '/goi-cuoc-fpt-gia-re', '/phi-hoa-mang-la-gi') and 'noindex' not in (x.get('robots') or '')]
nam = datetime.date.today().year
SAI = []
for r in CH['sai']:
    try:
        SAI.append((r['ten'], re.compile(r['mau'], re.I), r.get('dung_so')))
    except re.error as e:
        print('bo qua luat %s: %s' % (r['ten'], e))
so = lambda s: int(re.sub(r'\D', '', s)) * (1000 if re.search(r'[kK]$', s.strip()) else 1)
HUA = re.compile(r'(liên hệ|gọi lại|phản hồi|xử lý|hỗ trợ|có mặt)[^.!?]{0,25}(trong|sau)( vòng)? (\d+\s*[–-]\s*)?\d+ phút|cài (đặt )?giúp miễn phí|nhanh hơn (gọi )?tổng đài', re.I)


def soi(u):
    for lan in range(2):
        try:
            rq = urllib.request.Request('https://fptwifishop.vn' + u, headers={'User-Agent': 'Mozilla/5.0 bai-cu'})
            h = urllib.request.urlopen(rq, timeout=30).read().decode('utf-8', 'replace')
            break
        except Exception as e:
            if lan:
                return u, -1, ['khong tai duoc: %s' % e], ''
    if 'data-productname="sub"' not in h:
        return u, -1, ['khong thay than bai'], ''
    m, a = gon.meta(h), gon.article(h)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', gon.view(a)).replace('**', '').replace('<br>', ' ')
    n, d, ly = len(t.split()), 0, []

    def them(k, s):
        nonlocal d
        d += k
        ly.append(s)
    for ten, re_, dung in SAI:
        c = [x for x in re_.finditer(t) if not (dung and x.groups() and x.group(1) and so(x.group(1)) in dung)]
        if c:
            them(4, 'sai sự thật: ' + ten)
    if HUA.search(t):
        them(3, 'hứa phút')
    gia = {x for x in re.findall(r'\d{1,3}(?:\.\d{3})+\s?(?:đ|đồng|vnđ)\b', t, re.I) if so(x) not in (300000, 750000)}
    if gia:
        them(min(4, 1 + len(gia) // 3), '%d giá gõ tay' % len(gia))
    y = [int(x) for x in re.findall(r'\b(20[12]\d)\b', m['title']) if int(x) < nam]
    if y:
        them(3, 'tiêu đề ghi %d' % max(y))
    if n < 400:
        them(3, 'ngắn %d chữ' % n)
    elif n > 2000:
        them(2, 'dài %d chữ' % n)
    if not re.search(r'câu hỏi thường gặp|FAQ|\bQ:', t, re.I):
        them(1, 'không FAQ')
    if 'href="/lap-mang-fpt"' not in a and 'fptwifishop.vn/lap-mang-fpt"' not in a:
        them(1, 'thiếu link /lap-mang-fpt')
    k = len(m['title'])
    if k < 35 or k > 70:
        them(1, 'tiêu đề %d ký tự' % k)
    if not 110 <= len(m['desc']) <= 170:
        them(1, 'mô tả %d ký tự' % len(m['desc']))
    dai = [p for p in re.findall(r'<p\b[^>]*>(.*?)</p>', a, re.S) if len(gon.view(p).split()) > 70]
    if len(dai) > 2:
        them(2, '%d đoạn quá 70 chữ' % len(dai))
    if '<img' not in a:
        them(1, 'không ảnh')
    return u, d, ly, m['title']


with cf.ThreadPoolExecutor(6) as ex:
    R = sorted(ex.map(soi, urls), key=lambda r: -r[1])
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('diem\turl\ttieu_de\tly_do\n')
    for u, d, ly, t in R:
        f.write('%d\t%s\t%s\t%s\n' % (d, u, t, '; '.join(ly)))
loi = [r for r in R if r[1] < 0]
print('soi %d bai cu, %d loi tai. %d bai diem cao nhat:' % (len(R), len(loi), TOP))
for u, d, ly, t in R[:TOP]:
    print('%2d %s — %s' % (d, u, '; '.join(ly)))
