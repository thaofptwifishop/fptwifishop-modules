#!/usr/bin/env python3
# Did a built page really change?  loai(old, new) -> '' same | 'code' script/CSS only | 'chu' text, price or ward data
# dateModified for page builders: today only when the page's text or price changed, otherwise the date already in the head file.
#   N = ngay.Trang('head/goi-sky-fpt.html'); N.ghi(path, html) for every module; N.ghi_head(html with "dateModified": "NGAY")
import collections
import datetime
import os
import re

VN = datetime.timezone(datetime.timedelta(hours=7))
DAU = 'ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ'


def hom_nay():
    return datetime.datetime.now(VN).strftime('%Y-%m-%d')


def doc(p):
    return open(p, encoding='utf-8').read() if os.path.exists(p) else ''


def loai(a, b):
    if a == b:
        return ''
    phu = lambda s: re.sub(r'"(dateModified|offerCount)":\s*"?[\w-]+"?', '', s)
    ld = lambda s: ' '.join(re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', s, re.S))
    html = lambda s: re.sub(r'\s+', '', re.sub(r'<(script|style)\b.*?</\1>', '', s, flags=re.S) + ld(s))
    js = lambda s: ' '.join(re.findall(r'<script(?![^>]*ld\+json)[^>]*>(.*?)</script>', s, re.S))
    a, b = phu(a), phu(b)
    if a == b:
        return 'code'
    if html(a) != html(b):
        return 'chu'
    so = lambda s: collections.Counter(re.findall(r'(?<![\w.])\d{4,}(?!\w)', js(s)))
    # short Vietnamese pieces in JS ('/tháng') are glue, not content
    chu = lambda s: collections.Counter(x.strip() for x in re.findall(r'[^\'"<>]*[%s][^\'"<>]*' % DAU, js(s), re.I) if len(x.strip()) > 7)
    ghim = lambda s: set(re.findall(r'@([0-9a-f]{40})/data/phuong', s))
    return 'chu' if so(a) != so(b) or chu(a) != chu(b) or ghim(a) != ghim(b) else 'code'


class Trang:
    def __init__(s, head):
        s.head, s.doi = head, False

    def ghi(s, p, html):
        s.xem(p, doc(p), html)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(html)

    def xem(s, p, cu, moi):
        s.doi |= loai(cu, moi) == 'chu'

    def ghi_head(s, html):
        assert html.count('"dateModified": "NGAY"') == 1
        cu = doc(s.head)
        m = re.search(r'"dateModified":\s*"(\d{4}-\d\d-\d\d)"', cu)
        d = hom_nay() if s.doi or not m or loai(cu, html) == 'chu' else m.group(1)
        os.makedirs(os.path.dirname(s.head), exist_ok=True)
        open(s.head, 'w', encoding='utf-8').write(html.replace('"dateModified": "NGAY"', '"dateModified": "%s"' % d))
