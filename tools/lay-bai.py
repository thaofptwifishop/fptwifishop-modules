#!/usr/bin/env python3
# Pull a live fptwifishop.vn article into the repo (content exactly as stored in Light's Sub field).
#   On the Mac:  curl -s https://fptwifishop.vn/<slug> -o "tam/<slug>.html"   (stage it to the cloud)
#   python3 tools/lay-bai.py <page.html> [slug]
# -> tin-tuc/nguon/<slug>.html + entry in tin-tuc/danh-sach.json
#    (nguon already exists, e.g. has {GIA:} tags -> writes tin-tuc/nguon/<slug>.light.html to compare, never overwrites)
import html
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def body(s):
    i = s.find('data-productname="sub"')
    if i < 0:
        sys.exit('khong thay khung noi dung (data-productname="sub")')
    i = s.find('>', i) + 1
    depth = 1
    for m in re.finditer(r'<(/?)div\b', s[i:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return s[i:i + m.start()].strip()
    sys.exit('khung noi dung khong dong')


def meta(s, pat):
    m = re.search(pat, s, re.I | re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''


def main(a):
    src = open(a[0], encoding='utf-8').read()
    slug = a[1] if len(a) > 1 else (re.search(r'<link rel="canonical" href="https?://[^/]+/([^"?#]+)', src) or re.search(r'/([^/]+?)\.html?$', a[0])).group(1)
    c = body(src)
    info = dict(h1=meta(src, r'<h1[^>]*>(.*?)</h1>'), title=meta(src, r'<title>(.*?)</title>'),
                desc=meta(src, r'<meta name="description" content="([^"]*)"'))
    dst = os.path.join(R, 'tin-tuc', 'nguon', slug + '.html')
    if os.path.exists(dst):
        dst = dst[:-5] + '.light.html'
        print('da co nguon (giu nguyen) -> ban tren Light ghi vao tin-tuc/nguon/%s.light.html' % slug)
    open(dst, 'w', encoding='utf-8').write(c + '\n')
    p = os.path.join(R, 'tin-tuc', 'danh-sach.json')
    ds = json.load(open(p, encoding='utf-8'))
    e = next((x for x in ds if x.get('url') == '/' + slug), None)
    if not e:
        e = {'file': slug + '.html', 'title': info['h1'], 'desc': info['desc'], 'keyword': '', 'url': '/' + slug, 'status': 'Lay tu Light'}
        ds.append(e)
        json.dump(ds, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('%s: %d ky tu, %d anh, %d H2' % (os.path.relpath(dst, R), len(c), c.count('<img'), c.count('<h2')))
    print('H1: %s\ntitle: %s\nmo ta: %s' % (info['h1'], info['title'], info['desc']))
    if info['h1'] != info['title']:
        print('CANH BAO: tieu de SEO khac H1')


if __name__ == '__main__':
    if not sys.argv[1:]:
        sys.exit(open(__file__).read().split('\nimport')[0])
    main(sys.argv[1:])
