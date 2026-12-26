#!/usr/bin/env python3
# Tests for the compact article syntax (tools/gon.py). Called by tools/kiem.py. python3 tools/thu-gon.py
import glob
import os
import re
import sys

sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools'))
import gon  # noqa: E402

LOI = []


def dung(ten, a, b=True):
    if a != b:
        LOI.append('%s\n    co:  %s\n    can: %s' % (ten, str(a)[:400], str(b)[:400]))


def tu_choi(ten, fn, *chu):
    try:
        x = fn()
    except ValueError as e:
        for c in chu:
            dung('%s: bao "%s"' % (ten, c), c in str(e))
        return
    LOI.append('%s: phai tu choi, lai ra: %s' % (ten, str(x)[:200]))


def xem(h, loc=''):
    return gon.show(h, loc)


def viet():
    H = gon.compile_('Mở bài **đậm** [link](/a-b), § nhé.\n## Mục\n1. Việc một :: Mô tả một\n2) Việc hai :: Mô tả hai\n* gạch\n• gạch nữa\n| A | B |\n|---|---|\n| 1 | x \\| y |\n![ảnh có dấu cách](/Files/224/a b.jpg 1200x630)\nGõ `ipconfig` rồi xem [trang (cũ)](https://vi.wikipedia.org/wiki/Wi-Fi_(chuan)).\n[Gọi §](/lien-he)\n---')
    dung('viet: khong con ky hieu', re.findall(r'\*\*|\]\(|!\[|`| :: |<p>-', H), [])
    dung('viet: 2 buoc', H.count('class="step-box"'), 2)
    dung('viet: gach dau dong gop 1 ul', (H.count('<ul>'), H.count('<li>')), (1, 2))
    dung('viet: | trong o', '<td>x | y</td>' in H)
    dung('viet: ten anh co dau cach', 'src="/Files/224/a%20b.jpg"' in H)
    dung('viet: link co ngoac', 'href="https://vi.wikipedia.org/wiki/Wi-Fi_(chuan)"' in H)
    dung('viet: khong long link', '<a href="/lien-he">Gọi 0933 000 870</a>' in H)
    dung('viet: code', '<code>ipconfig</code>' in H)
    dung('xem: giu | trong o va `code`', (xem(H, '8'), '`ipconfig`' in xem(H)), ('8 | 1 | x \\| y', True))
    dung('sua dong bang co | trong o', gon.patch(H, '@8= | 1 | x \\| z')[0].count('<td>x | z</td>'), 1)
    tu_choi('viet sai', lambda: gon.compile_('# Tiêu đề\n![x](/a.jpg)\n**lệch\n[a](b c)\nGiá {THE_GOI:hue:SKY} nhé\n{GIAA:SKY@hue}\n| A | B |\n| 1 |\n| 2 | 3 |\n> trả lời\n##Thiếu cách\nViệc :: mô tả'),
            'dong 1', 'dong 2', 'dong 3', 'dong 4', 'dong 5', 'dong 6', 'bang lech so cot', 'dong 10', 'dong 11', 'dong 12')
    tu_choi('bang 1 dong', lambda: gon.compile_('| A | B |'), 'it nhat 1 dong')


def thay():
    h = '<p>Bảng</p>\n{THE_GOI:hue:SKY}\n<p>Xem</p>'
    dung('thay the gia: giu xuong dong', gon.patch(h, '@2= {THE_GOI:hue:META}')[0], h.replace('SKY', 'META'))
    dung('xoa chu: khong du dau cach', gon.patch('<p>Giá 1 (cũ). Xong (cũ) rồi (cũ)</p>', '~ (cũ) => ""')[0], '<p>Giá 1. Xong rồi</p>')
    dung('xoa chu dau cau', gon.patch('<p>Nhé bạn</p>', '~Nhé => ""')[0], '<p> bạn</p>')


def buoc():
    h = gon.compile_('## M\n1. A :: a\n2. B :: b\n3. C :: c\n## N\n1. D :: d\n2. E')
    dung('buoc la 1 khoi', xem(h), '1 ## M\n2 1. A :: a\n3 2. B :: b\n4 3. C :: c\n5 ## N\n6 1. D :: d\n7 2. E')
    for n, l in enumerate(xem(h).split('\n'), 1):
        dung('sua y nguyen khoi %d' % n, gon.patch(h, '@%d= %s' % (n, l.split(' ', 1)[1]))[0], h)
    t = lambda x: re.sub(r'(?m)^\d+ ', '', xem(gon.patch(h, x)[0]))
    dung('xoa buoc: khong con o rong, danh so lai', t('@2x'), '## M\n1. B :: b\n2. C :: c\n## N\n1. D :: d\n2. E')
    dung('xoa het buoc', 'step-' in gon.patch(h, '@2-4x\n@6-7x')[0], False)
    dung('sua buoc khong go so', t('@3= Bê :: bê'), '## M\n1. A :: a\n2. Bê :: bê\n3. C :: c\n## N\n1. D :: d\n2. E')
    dung('sua buoc go sai so', t('@3= 9. Bê'), '## M\n1. A :: a\n2. Bê\n3. C :: c\n## N\n1. D :: d\n2. E')
    dung('them buoc o giua', t('@2+\n1. X :: x\n2. Y :: y'), '## M\n1. A :: a\n2. X :: x\n3. Y :: y\n4. B :: b\n5. C :: c\n## N\n1. D :: d\n2. E')
    dung('gop 3 buoc thanh 1', t('@2-4= 1. Z :: z'), '## M\n1. Z :: z\n## N\n1. D :: d\n2. E')
    dung('buoc thanh doan van', t('@7= <p>Hết.</p>').endswith('1. D :: d\nHết.'))
    b = gon.patch(gon.compile_('| A | B |\n| 1 | 2 |'), '@1+ | 0 | 0 |')[0]
    dung('them dong sau tieu de bang nam trong tbody', re.sub(r'\s', '', b), '<table><thead><tr><th>A</th><th>B</th></tr></thead><tbody><tr><td>0</td><td>0</td></tr><tr><td>1</td><td>2</td></tr></tbody></table>')
    tu_choi('them dong thieu cot', lambda: gon.patch(b, '@2+ | 9 |'), 'bang co 2 cot')
    tu_choi('sua doan sai ky hieu', lambda: gon.patch(gon.compile_('Đoạn.'), '@1= **lệch'), 'khong du cap')
    dung('~ thay chu', gon.patch('<p>giá <strong>rẻ</strong> nhất, rẻ</p>', '~rẻ => tốt')[0], '<p>giá <strong>tốt</strong> nhất, tốt</p>')
    tu_choi('~ co ky hieu', lambda: gon.patch('<p>giá rẻ</p>', '~rẻ => **tốt**'), 'chi thay chu tron')
    dung('xuong dong giu nguyen', gon.patch('<p>a<br>b</p>', '@1= a<br>c')[0], '<p>a<br>c</p>')


def bai_that():
    """writing a block back exactly as shown must not change what the page says (old files keep their few odd paragraphs)"""
    n, sai = 0, []
    ss = lambda s: [('' if re.fullmatch(gon.RIENG, b['text']) else b['tag'], gon.chinh_ta(b['text'])) for b in gon.blocks(s)]
    for p in sorted(glob.glob(os.path.join(R, 'tin-tuc/nguon/*.html'))):
        s = open(p, encoding='utf-8').read()
        goc = ss(s)
        for b in gon.blocks(s):
            if gon.KHO.search(b['raw']) or len(re.findall(gon.RIENG, b['text'])) > 1:
                continue
            n += 1
            try:
                if ss(gon.patch(s, '@%d= %s%s' % (b['n'], gon.mark(b), b['text']))[0]) != goc:
                    sai.append('%s @%d %s' % (os.path.basename(p), b['n'], b['text'][:60]))
            except ValueError as e:
                sai.append('%s @%d %s' % (os.path.basename(p), b['n'], str(e)[:90]))
    dung('viet lai y nguyen tung khoi cua bai that (%d khoi)' % n, sai[:12], [])
    return n


viet()
buoc()
thay()
N = bai_that()
print('gon: %s (%d khoi bai that)' % ('OK' if not LOI else '%d LOI' % len(LOI), N))
for x in LOI:
    print('  ' + x)
sys.exit(1 if LOI else 0)
