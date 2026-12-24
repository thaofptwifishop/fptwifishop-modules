#!/usr/bin/env python3
# What the top pages cover and ours does not. Runs on the Mac: bash bai.sh so <slug> <url> <url> [url]   (SHA=<sha> = the draft in the repo)
#   so-top.py <ours.html> <name=file.html> [...]
import importlib.util
import os
import re
import sys
from collections import Counter

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dan-y.py')
s = importlib.util.spec_from_file_location('dan_y', p)
D = importlib.util.module_from_spec(s)
s.loader.exec_module(D)
BO = set('là và của có cho các một những được khi với trong không này đó từ đến tại ở trên dưới thì mà để như hay hoặc cũng đã sẽ đang bạn mình nên cần phải rất nhiều ít hơn nhất nào gì sao về theo vào ra lên xuống qua bằng do vì nếu còn chỉ đều sự việc cách loại dòng giúp mang lại tới bao nhiêu thế anh chị quý khách hàng dụng sử'.split())
QC = re.compile(r'liên hệ|hotline|tổng đài|kết luận|lời kết|zalo|email|đăng ký ngay|nhận ngay|ưu đãi|cam kết', re.I)


def doc(f):
    h = open(f, encoding='utf-8', errors='replace').read()
    best = []
    for bo, rac in ((D.BO, True), (D.BO, False), (D.BO - {'form', 'header', 'aside'}, False)):
        q = D.P(bo, rac)
        q.feed(h)
        t = []
        D.duyet(D.than(q.g), t)
        if sum(k in ('h2', 'h3') for k, _ in t) > sum(k in ('h2', 'h3') for k, _ in best) or not best:
            best = t
        if sum(k in ('h2', 'h3') for k, _ in best) >= 3:
            break
    dau, chu, anh, bang, muc = [], [], 0, 0, [[]]
    for k, v in best:
        if k in ('h2', 'h3', 'h4'):
            if D.HET.match(v):
                break
            if v and D.dem(v) <= 30:
                v = re.sub(r'^\W*(\d+|[A-H])([.*]\d+)*[.*)\s:]+(?=\D)|^\W+', '', v)
                dau.append(v)
                chu.append(v)
                muc.append([])
                muc[-1].append(v)
        elif k == 'img':
            anh += 1
        elif k == 'table':
            bang += 1
        else:
            chu.append(v)
            muc[-1].append(v)
    return dau, chu, anh, bang, 'FAQPage' in h, [' '.join(m) for m in muc]


tu = lambda x: re.findall(r'\w[\w.\-]*\w|\w', re.sub(r'wi-fi', 'wifi', re.sub(r'(\d) (?=[gm](hz|bps))', r'\1', x.lower())))
TEN = re.compile(r'(?<![\w-])(?=[\w-]*[A-Z0-9])(?:[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+|[A-Z]{3,}\d*|[A-Z]+\d+[A-Z0-9]*|\d+-?[A-Z]{2,})(?![\w-])')
CHUNG = re.compile(r'kết nối|ổn định|công nghệ|khả năng|hiệu (suất|quả)|trải nghiệm|tối (đa|ưu)|cung cấp|người dùng|nhu cầu|phù hợp|hiện (nay|đại|hành)|thông tin|sản phẩm|dịch vụ|thời gian|chất lượng|nâng cao|cải thiện|đảm bảo|hỗ trợ|đáp ứng|vượt trội|nhanh chóng|lựa chọn|gia đình|thiết bị|hệ thống|gói cước|khu vực|tốc độ|truy cập|băng thông|dữ liệu|giải trí|mở rộng')


def cum(chu):
    """Vietnamese 2-3 word phrases, generic marketing words left out"""
    c = Counter()
    for d in chu:
        w = tu(d)
        for n in (2, 3):
            for i in range(len(w) - n + 1):
                g = w[i:i + n]
                t = ' '.join(g)
                if g[0] in BO or g[-1] in BO or CHUNG.search(t) or any(len(x) < 2 or re.search(r'\d', x) for x in g):
                    continue
                c[t] += 1
    return c


def main(a):
    minh = doc(a[0])
    khac = []
    print('trang | chu | anh | bang | muc | FAQ')
    for ten, x in [('MINH', minh)] + [(y.split('=', 1)[0], doc(y.split('=', 1)[1])) for y in a[1:]]:
        n = sum(D.dem(t) for t in x[1])
        print('%s | %d | %d | %d | %d | %s' % (ten, n, x[2], x[3], len(x[0]), 'co' if x[4] else '-'))
        if ten != 'MINH':
            if n < 120:
                print('  ^ khong doc duoc -> firecrawl_scrape')
            else:
                khac.append((ten, x))
    cm = ' ' + ' '.join(' '.join(tu(t)) for t in minh[1]) + ' '
    c = [cum(x[1]) for _, x in khac]
    can = 2 if len(khac) > 1 else 1
    diem = {}
    for g in set().union(*c) if c else ():
        n = [k[g] for k in c if k[g]]
        if len(n) >= can and sum(n) >= 4 and ' %s ' % g not in cm:
            diem[g] = (len(n), sum(n) * (1 + g.count(' ')))
    ra = []
    for g in sorted(diem, key=lambda g: diem[g], reverse=True):
        if not any(g in r or r in g for r in ra):
            ra.append(g)
    ten = [set(TEN.findall(' '.join(x[1]).replace('Wi-Fi', 'WiFi'))) for _, x in khac]
    tm = ' '.join(minh[1]).lower()
    tr = Counter(t for k in ten for t in k if t.lower() not in tm and not t.isdigit())
    print('TEN, THUAT NGU >=%d TRANG CO, MINH KHONG: %s' % (can, ', '.join('%s (%d)' % x for x in tr.most_common(15) if x[1] >= can) or 'khong'))
    print('CHU >=%d TRANG CO, MINH KHONG: %s' % (can, ', '.join('%s (%d)' % (g, diem[g][0]) for g in ra[:8]) or 'khong'))
    W = lambda t: set(w for w in tu(t) if len(w) > 1 or w.isdigit()) - BO
    co = [W(t) for t in minh[5]]
    chung = W(' '.join(minh[0][:1]))
    print('MUC TRANG TOP CO, MINH CHUA NOI TOI:')
    da = []
    for t_, x in khac:
        t = []
        for d in x[0]:
            k = W(d) - chung
            if QC.search(d) or len(k) < 2 or k in da or max((len(k & m) / len(k) for m in co), default=0) >= 0.7:
                continue
            da.append(k)
            t.append(d)
        print('  %s: %s' % (t_, ' · '.join(d[:75] for d in t[:7]) or 'khong'))
    ho = [W(t) for _, x in khac for t in x[5]]
    r = [d for d in minh[0] if not QC.search(d) and len(W(d) - chung) >= 2 and max((len((W(d) - chung) & m) / len(W(d) - chung) for m in ho), default=0) < 0.7]
    print('MINH CO, TRANG TOP KHONG (goi y dong hon:): %s' % (' · '.join(d[:80] for d in r[:8]) or 'KHONG CO GI RIENG -> them kinh nghiem that, anh that, bang tra'))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(open(__file__, encoding='utf-8').read().split('\nimport')[0])
    main(sys.argv[1:])
    if '<html' not in open(sys.argv[1], encoding='utf-8').read()[:3000].lower():
        import hashlib
        print('MA BAN NHAP (ghi vao soat): so: ' + hashlib.md5(open(sys.argv[1], 'rb').read()).hexdigest()[:8])
