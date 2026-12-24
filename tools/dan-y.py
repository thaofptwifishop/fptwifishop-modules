#!/usr/bin/env python3
# Dan y + so chu cua bai top, khong in noi dung. Chay tren Mac: bash bai.sh top <url | slug cua minh> [...]
#   python3 dan-y.py <file.html> [ten hien thi]
# Tu tim khung than bai (bo menu, cot phai, chan trang, bai lien quan). In: tieu de, mo ta, so chu/anh/bang, H2/H3 kem so chu, cau FAQ.
import html
import re
import sys
from html.parser import HTMLParser

VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
BO = set('script style noscript svg nav footer header aside form template iframe button select'.split())
RAC = re.compile(r'(^|[\s_-])(menu|sidebar|footer|breadcrumb|related|lienquan|lien-quan|comment|binh-luan|toc|muc-luc|share|popup|modal|banner|widget)([\s_-]|$)', re.I)
HET = re.compile(r'^(bài viết (liên quan|cùng|mới|nổi bật)|tin (tức )?(liên quan|mới|cùng)|có thể bạn|xem thêm|đọc thêm|bình luận|sản phẩm (liên quan|nổi bật)|tags?\b|từ khóa|chia sẻ|hỏi đáp & đánh giá)', re.I)


class N:
    __slots__ = ('t', 'c', 'up', 'bo')

    def __init__(s, t, up, bo):
        s.t, s.up, s.bo, s.c = t, up, bo, []


class P(HTMLParser):
    def __init__(s, bo, rac):
        super().__init__(convert_charrefs=True)
        s.bo, s.rac = bo, rac
        s.g = s.x = N('root', None, False)

    def handle_starttag(s, t, a):
        a = dict(a)
        n = N(t, s.x, t in s.bo or (s.rac and t not in ('body', 'html', 'main', 'article') and bool(RAC.search('%s %s' % (a.get('class') or '', a.get('id') or '')))))
        s.x.c.append(n)
        if t not in VOID:
            s.x = n

    def handle_endtag(s, t):
        x = s.x
        while x and x.t != t:
            x = x.up
        if x and x.up:
            s.x = x.up

    def handle_data(s, d):
        if d.strip():
            s.x.c.append(d)


def chu(n):
    if isinstance(n, str):
        return n
    return '' if n.bo else ' '.join(chu(c) for c in n.c)


gon = lambda x: re.sub(r'\s+', ' ', x).strip()
dem = lambda x: len(x.split())


def diem(n):
    """words inside p/li/td/h2/h3 of this node"""
    if isinstance(n, str) or n.bo:
        return 0
    if n.t in ('p', 'li', 'td', 'h2', 'h3'):
        return dem(chu(n))
    return sum(diem(c) for c in n.c)


def than(g):
    """deepest node that still holds 70% of the text"""
    x, tong = g, diem(g)
    while True:
        k = max((c for c in x.c if not isinstance(c, str)), key=diem, default=None)
        if not k or diem(k) < 0.7 * tong or k.t in ('p', 'li', 'td', 'table', 'ul', 'ol'):
            return x
        x = k


def duyet(n, ra):
    if isinstance(n, str):
        ra.append(('chu', n))
        return
    if n.bo:
        return
    if n.t in ('h2', 'h3', 'h4'):
        ra.append((n.t, gon(chu(n))))
        return
    if n.t in ('img', 'table'):
        ra.append((n.t, ''))
    for c in n.c:
        duyet(c, ra)


def main(f, ten):
    s = open(f, encoding='utf-8', errors='replace').read()

    def g(p):
        m = re.search(p, s, re.I | re.S)
        return gon(html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))) if m else ''
    # strict first; pages that wrap the article in a <form>/"popup" element need the looser passes
    ra = []
    for bo, rac in ((BO, True), (BO, False), (BO - {'form', 'header', 'aside'}, False)):
        p = P(bo, rac)
        p.feed(s)
        t = []
        duyet(than(p.g), t)
        if sum(k in ('h2', 'h3') for k, _ in t) > sum(k in ('h2', 'h3') for k, _ in ra) or not ra:
            ra = t
        if sum(k in ('h2', 'h3') for k, _ in ra) >= 3:
            break
    muc, anh, bang, tong = [], 0, 0, 0
    for k, v in ra:
        if k in ('h2', 'h3', 'h4'):
            if HET.match(v):
                break
            if v and k != 'h4' and dem(v) <= 30 and not re.match(r'(đăng (nhập|ký ngay)|hướng dẫn)$', v, re.I):
                muc.append([k, v, 0])
        elif k == 'img':
            anh += 1
        elif k == 'table':
            bang += 1
        else:
            n = dem(v)
            tong += n
            if muc:
                muc[-1][2] += n
    print('=== %s' % ten)
    print('title: %s' % g(r'<title[^>]*>(.*?)</title>')[:120])
    m = re.search(r'<meta\b[^>]*name=["\']description["\'][^>]*>', s, re.I)
    c = re.search(r'content="([^"]*)"|content=\'([^\']*)\'', m.group(0)) if m else None
    print('mo ta: %s' % gon(html.unescape((c.group(1) or c.group(2) or '') if c else ''))[:170])
    if tong < 120:
        print('KHONG doc duoc than bai (%d chu): trang tai bang JS hoac chan -> dung firecrawl_scrape' % tong)
        return
    print('%d chữ, %d ảnh, %d bảng, %d H2, %d H3%s' % (tong, anh, bang, sum(x[0] == 'h2' for x in muc), sum(x[0] == 'h3' for x in muc), ', có schema FAQ' if 'FAQPage' in s else ''))
    for k, v, n in muc[:45]:
        print('%s%s (%d)' % ('## ' if k == 'h2' else '   - ', v[:110], n))
    if len(muc) > 45:
        print('... còn %d mục' % (len(muc) - 45))


if __name__ == '__main__':
    if not sys.argv[1:]:
        sys.exit(open(__file__, encoding='utf-8').read().split('\nimport')[0])
    main(sys.argv[1], sys.argv[2] if sys.argv[2:] else sys.argv[1])
