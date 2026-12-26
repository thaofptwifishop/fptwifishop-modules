#!/usr/bin/env python3
# Price check for /lap-mang-fpt (Google Ads landing page) against repo data.
#   python3 tools/lap-mang-fpt.py --html lmf.html          -> report only
#   python3 tools/lap-mang-fpt.py --html lmf.html --ghi    -> write changed modules to modules/lap-mang-fpt/<cop>_copN.html
# lmf.html: download on the Mac: curl -s "https://fptwifishop.vn/lap-mang-fpt?t=$(date +%s)" -o lmf.html
import html as H
import json
import os
import re
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRICE = re.compile(r'(\d{1,3}(?:\.\d{3})+)\s*đ')


def num(s):
    return int(s.replace('.', ''))


def fmt(v):
    return '{:,}'.format(v).replace(',', '.')


def norm(s):
    s = H.unescape(s).replace('–', '-').strip()
    s = re.sub(r'\s+-\s+V\.VIP$', ' V.VIP', s)
    return re.sub(r'\s+', ' ', s)


def gia_nguon(cfg):
    d = json.load(open(os.path.join(R, 'data', 'tinh-%s.json' % cfg['tinh']), encoding='utf-8'))
    g = dict(d['nhom'][cfg['nhom']]['gia'])
    C = json.load(open(os.path.join(R, 'templates', 'tinh', 'cards.json'), encoding='utf-8'))
    for s in C['sec']:
        for c in s['the']:
            if c.get('gia'):
                g.setdefault(c['ma'], c['gia'])
    return g


def check(code, ten_goi, G, khong_nguon):
    out, lech, lo = code, [], []
    body = re.sub(r'<(style|script)\b[\s\S]*?</\1>', lambda m: ' ' * len(m.group(0)) if m.group(1) == 'style' else m.group(0), code)

    def want(name):
        ma = ten_goi.get(name)
        return (ma, G.get(ma)) if ma else (None, None)

    edits = []
    cur = None
    for m in re.finditer(r'>([^<>]+)<', body):
        txt = norm(m.group(1))
        if not txt:
            continue
        if txt in ten_goi or txt in khong_nguon:
            cur = txt
            continue
        p = re.fullmatch(r'(\d{1,3}(?:\.\d{3})+)\s*đ(?:\s*/\s*tháng)?', txt)
        if p and cur:
            ma, moi = want(cur)
            if ma and moi and num(p.group(1)) != moi:
                s = m.start(1) + m.group(1).index(p.group(1))
                edits.append((s, s + len(p.group(1)), fmt(moi)))
                lech.append((cur, num(p.group(1)), moi))
            elif cur in khong_nguon:
                lo.append(cur)
            cur = None
    for m in re.finditer(r'gói (?:doanh nghiệp )?([^"<>]+?) - ([\d.]+)đ', body):
        name = norm(m.group(1))
        ma, moi = want(name)
        if ma and moi and num(m.group(2)) != moi:
            edits.append((m.start(2), m.end(2), fmt(moi)))
            lech.append((name + ' (nut dang ky)', num(m.group(2)), moi))
    for m in re.finditer(r'"name":\s*"([^"]+)",\s*"price":\s*"?(\d+)"?', body):
        ma, moi = want(norm(m.group(1)))
        if ma and moi and int(m.group(2)) != moi:
            edits.append((m.start(2), m.end(2), str(moi)))
            lech.append((m.group(1) + ' (schema)', int(m.group(2)), moi))
    sky = G.get('SKY')
    for m in re.finditer(r'(?:\bSky(?! An)|[Cc]hỉ từ)\s+(?:<[^>]+>)?([\d.]{7,})\s*đ', body):
        if sky and num(m.group(1)) != sky:
            lech.append(('chu "Sky/tu %s" (sua tay)' % m.group(1), num(m.group(1)), sky))
    for s, e, v in sorted(set(edits), reverse=True):
        out = out[:s] + v + out[e:]
    return out, lech, lo


def main():
    a = sys.argv[1:]
    if '--html' not in a:
        sys.exit('can --html lmf.html')
    src = a[a.index('--html') + 1]
    ghi = '--ghi' in a
    cfg = json.load(open(os.path.join(R, 'data', 'lap-mang-fpt.json'), encoding='utf-8'))
    ten_goi = {norm(k): v for k, v in cfg['ten_goi'].items()}
    khong = [norm(x) for x in cfg['khong_nguon']]
    giu = json.load(open(os.path.join(R, 'data', 'dong-bo-giu.json'), encoding='utf-8'))['khoi']
    G = gia_nguon(cfg)
    page = open(src, encoding='utf-8').read()
    cops = sorted(set(re.findall(r'w1-freecustom-(cop\d+)[ "]', page)), key=lambda c: int(c[3:]))
    tong, doi, lo_all = 0, [], set()
    tmp = os.path.join(R, '.lmf-tmp.html')
    for cop in cops:
        r = subprocess.run(['python3', os.path.join(R, 'tools', 'lay-module.py'), 'lap-mang-fpt', cop, tmp, '--html', src], capture_output=True, text=True)
        if r.returncode:
            continue
        code = open(tmp, encoding='utf-8').read()
        new, lech, lo = check(code, ten_goi, G, khong)
        lo_all.update(lo)
        g = giu.get('modules/lap-mang-fpt/%s_copN.html' % cop)
        if g and lech:
            print('GIU     %s: %s' % (cop, g))
            continue
        for name, cu, moi in lech:
            tong += 1
            print('%-7s %-40s %s -> %s' % (cop, name, fmt(cu), fmt(moi)))
        if new != code:
            doi.append(cop)
            if ghi:
                d = os.path.join(R, 'modules', 'lap-mang-fpt')
                os.makedirs(d, exist_ok=True)
                open(os.path.join(d, cop + '_copN.html'), 'w', encoding='utf-8').write(new)
    if os.path.exists(tmp):
        os.remove(tmp)
    print('Nguon: data/tinh-%s.json nhom %s + cards.json (goi DN)' % (cfg['tinh'], cfg['nhom']))
    print('/lap-mang-fpt: %d module, lech %d' % (len(cops), tong))
    if lo_all:
        print('Khong co nguon gia (giu nguyen, kiem tay): ' + ', '.join(sorted(lo_all)))
    if doi:
        print(('Da ghi modules/lap-mang-fpt/: ' if ghi else 'Module can sua (them --ghi): ') + ', '.join(doi))
        print('NHAC: dan lai tren Light + ghi gio vao Mac Google Ads/NHAT_KY.md; kiem RSA "tu 195k/thang"')


if __name__ == '__main__':
    main()
