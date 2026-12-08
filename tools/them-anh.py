#!/usr/bin/env python3
# Put Light-made images into tin-tuc/nguon/<slug>.html with width/height.
#   python3 tools/them-anh.py <slug> '<JSON from __baiAnh(slug,SHA)>'
# Each image goes right after the block it follows on the live page; <!-- ẢNH n --> placeholders are removed.
import difflib
import html
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = ('<p style="text-align:center;"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy" '
       'style="max-width:100%%;height:auto;"></p>\n')


def norm(x):
    x = re.sub(r'\{[A-Z_]+:[^}]*\}', ' ', x)
    x = html.unescape(re.sub(r'<[^>]+>', ' ', x))
    return re.sub(r'\s+', ' ', x).strip().lower()


def main(slug, data):
    p = os.path.join(R, 'tin-tuc', 'nguon', slug + '.html')
    s = open(p, encoding='utf-8').read()
    imgs = json.loads(data)
    s = re.sub(r'<p[^>]*>\s*<!-- ẢNH \d+ -->\s*</p>\n?|<!-- ẢNH \d+ -->\n?', '', s)
    for im in imgs:
        if im['src'] in s:
            print('da co: ' + im['src'])
            continue
        if not im.get('w') or not im.get('h'):
            sys.exit('thieu w/h: ' + im['src'])
        tag, _, txt = im['sau'].partition(':')
        best, pos = 0, None
        for m in re.finditer(r'<%s\b[^>]*>.*?</%s>' % (tag, tag), s, re.S):
            r = difflib.SequenceMatcher(None, norm(m.group(0))[:80], txt.lower()[:80]).ratio()
            if r > best:
                best, pos = r, m.end()
        if best < 0.6:
            sys.exit('khong tim thay cho dat anh sau "%s" (khop %.2f)' % (im['sau'], best))
        s = s[:pos] + '\n' + IMG % (im['src'], html.escape(im['alt']), im['w'], im['h']) + s[pos:].lstrip('\n')
        print('them %s sau %s (khop %.2f)' % (im['src'], im['sau'][:50], best))
    s = re.sub(r'\n{3,}', '\n\n', s)
    open(p, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__ or 'python3 tools/them-anh.py <slug> <json>')
    main(sys.argv[1], sys.argv[2])
