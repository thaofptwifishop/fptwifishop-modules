#!/usr/bin/env python3
# See and test a landing page BEFORE it goes to Light (cloud container, Chrome).
#   python3 tools/xem-thu.py <slug> [file.html ...]     blocks from data/ladypage.json, else modules/<slug>/; or just the files given
#   --anh <folder>    real pictures (<name>.jpg); without it a grey box of the right size with the file name is drawn
#   --ngay 2027-02-05 pretend today is that date        --ra <prefix> output pictures (default /tmp/xem-<slug>)
#   --khong-hinh      only the checks                   --chung   show menu + footer too
# Checks at 320, 360, 390, 768, 1280 px: overflow, cut text, small buttons, contrast, H1, alt, dead anchors, first screen, JS errors, promo text left after its last day.
import argparse
import datetime
import glob
import io
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = 'https://fptwifishop.vn'
KHOI = ['m0-hero', 'm1-bang-gia', 'm5-wifi7', 'm2-an-tam', 'm6-triple', 'quy-trinh', 'm3-seo', 'm4-de-lai-so', 'vi-sao-chon', 'm7-diem-giao-dich', 'dau-trang', 'tinh-gia', 'so-sanh', 'ai-chon', 'hoi-dap']
rd = lambda p: open(p, encoding='utf-8').read()


def cac_khoi(slug):
    d = json.load(open(os.path.join(R, 'data/ladypage.json'), encoding='utf-8'))['trang'].get(slug)
    if d and d.get('khoi'):
        return [os.path.join(R, k['file']) for k in sorted(d['khoi'], key=lambda k: k['vi_tri']) if k.get('file')]
    L = glob.glob(os.path.join(R, 'modules', slug, '*_copN.html'))
    ten = lambda p: os.path.basename(p)[:-10]
    return sorted(L, key=lambda p: (KHOI.index(ten(p)) if ten(p) in KHOI else 50, ten(p)))


def trang(files, slug, chung=False):
    sec = lambda f, i, k='': '<section class="w1-freecustom w1-freecustom-cop%d%s" data-id="%d" data-position="%d"><div class="ws1FreeCustomGroup">%s</div></section>' % (9000 + i, k, 9000 + i, i, rd(f).replace('copN', 'cop%d' % (9000 + i)))
    s = [sec(f, i + 1) for i, f in enumerate(files)]
    if chung:
        s = [sec(os.path.join(R, 'modules/menu/menu_copN.html'), 90, ' xt-chung')] + s + [sec(os.path.join(R, 'modules/chan-trang/chan-trang_copN.html'), 91, ' xt-chung')]
    h = os.path.join(R, 'head', slug + '.html')
    return ('<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>%s</title><style>%s</style>%s%s</head>'
            '<body style="font-family: Poppins"><div id="lightmain"><div class="light-main main" data-pageid="landing-0">%s</div></div></body></html>') % (slug, rd(os.path.join(R, 'templates/xem-thu/light.css')), rd(os.path.join(R, 'head/_nut-form.html')), rd(h) if os.path.exists(h) else '', ''.join(s))


def kiem(slug, files, anh=None, ngay=None, ra=None, chung=False):
    """-> ({problem: {text: [widths]}}, [pictures])"""
    from playwright.sync_api import sync_playwright
    html = trang(files, slug, chung)
    co = {}
    for m in re.finditer(r'<img\b[^>]*>', html):
        s, w, h = (re.search(r'\b%s="([^"]*)"' % k, m.group(0)) for k in ('src', 'width', 'height'))
        if s:
            co[s.group(1).split('/')[-1]] = (w.group(1) if w else '600', h.group(1) if h else '400')
    kq, hinh, loi_js, thieu = {}, [], [], set()

    def tuyen(route):
        u = route.request.url
        p = u.split('?')[0]
        ten = p.split('/')[-1]
        if '/Files/' in p:
            f = os.path.join(anh, ten) if anh else ''
            if f and os.path.exists(f):
                return route.fulfill(path=f)
            w, h = co.get(ten, ('600', '400'))
            return route.fulfill(content_type='image/svg+xml', body='<svg xmlns="http://www.w3.org/2000/svg" width="%s" height="%s"><rect width="100%%" height="100%%" fill="#d8dee9"/><text x="50%%" y="50%%" font-size="26" text-anchor="middle" fill="#4b5563" font-family="Arial">%s</text></svg>' % (w, h, ten[:44]))
        m = re.search(r'fptwifishop-modules@[0-9a-f]{40}/(data/[\w/.-]+)', u) or re.search(r'fptwifishop-modules/[0-9a-f]{40}/(data/[\w/.-]+)', u)
        if m and os.path.exists(os.path.join(R, m.group(1))):
            return route.fulfill(path=os.path.join(R, m.group(1)), headers={'access-control-allow-origin': '*'})
        if p.rstrip('/') == '%s/%s' % (G, slug):
            return route.fulfill(content_type='text/html; charset=utf-8', body=html)
        if not u.startswith(('data:', 'blob:')):
            thieu.add(p[:90])
        return route.abort()
    gio = "(()=>{const D=Date,t=new D('%sT10:00:00+07:00').getTime()-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+t)}static now(){return D.now()+t}}})()"
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None, args=['--no-sandbox'])

        def mo(rong, cao, ngay=None):
            c = b.new_context(viewport={'width': rong, 'height': cao}, is_mobile=rong < 800, has_touch=rong < 800, locale='vi-VN', timezone_id='Asia/Ho_Chi_Minh')
            c.route('**/*', tuyen)
            if ngay:
                c.add_init_script(gio % ngay)
            g = c.new_page()
            g.on('pageerror', lambda e: loi_js.append(str(e).split('\n')[0][:160]))
            g.goto('%s/%s' % (G, slug), wait_until='load')
            g.wait_for_timeout(700)
            return c, g
        js = rd(os.path.join(R, 'tools/xem-thu.js'))
        for rong, cao in ((320, 568), (360, 740), (390, 844), (768, 1024), (1280, 800)):
            c, g = mo(rong, cao, ngay)
            for k, v in g.evaluate(js, rong == 390).items():
                for x in v:
                    kq.setdefault(k, {}).setdefault(re.sub(r'\d+px$', '', x) if k == 'tran ngang' else x, []).append(rong)
            if ra and rong in (390, 1280):
                f = '%s-%s.png' % (ra, 'dien-thoai' if rong == 390 else 'may-tinh')
                g.evaluate("()=>{document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')}")
                g.wait_for_timeout(200)
                hinh.append(ghep(g.screenshot(full_page=True), f, rong))
            c.close()
        for k in json.load(open(os.path.join(R, 'data/chung.json'), encoding='utf-8'))['dot_khuyen_mai']:
            if k['ma'] != 'FTEL30':
                continue
            sau = (datetime.date.fromisoformat(k['den']) + datetime.timedelta(days=1)).isoformat()
            c, g = mo(390, 844, sau)
            con = g.evaluate("()=>[...document.querySelectorAll('.light-main *')].filter(e=>!e.closest('.xt-chung')&&!/^(SCRIPT|STYLE)$/.test(e.tagName)&&e.getClientRects().length&&[...e.childNodes].some(n=>n.nodeType===3&&/(giảm|tặng)\\s*30\\s*(%|K)|FTEL30/i.test(n.data))).map(e=>e.innerText.trim().replace(/\\s+/g,' ').slice(0,90)).slice(0,5)")
            for x in filter(None, con):
                kq.setdefault('khuyen mai het han van hien (%s)' % sau, {})[x] = [390]
            c.close()
        b.close()
    for x in dict.fromkeys(loi_js):
        kq.setdefault('loi JavaScript', {})[x] = ['']
    if thieu:
        kq.setdefault('(chi de biet) tai tu ngoai, khong co trong ban xem thu', {}).update({x: [''] for x in sorted(thieu)[:6]})
    return kq, hinh


def ghep(png, f, rong):
    """tall page -> columns side by side, small enough to read in one look"""
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert('RGB')
    if rong > 800:
        im = im.resize((im.width * 5 // 8, im.height * 5 // 8), Image.LANCZOS)
    cao = max(900, min(2000, -(-im.height // max(1, round((im.height / im.width / (1.0 if rong < 800 else .8)) ** .5)))))
    n = -(-im.height // cao)
    o = Image.new('RGB', (n * im.width + (n - 1) * 16, min(cao, im.height)), '#111')
    for i in range(n):
        o.paste(im.crop((0, i * cao, im.width, min(im.height, (i + 1) * cao))), (i * (im.width + 16), 0))
    o.save(f)
    return f


def in_ra(kq):
    n = 0
    for k, v in kq.items():
        nhe = k.startswith('(')
        n += 0 if nhe else len(v)
        print('%s %s:' % ('    ' if nhe else 'LOI ', k))
        for x, r in list(v.items())[:12]:
            print('      %s%s' % (x, '  [%s]' % ', '.join(map(str, r)) if r != [''] else ''))
    print('=> %s' % ('%d cho can sua' % n if n else 'DAT, xem hinh roi hay dan'))
    return n


def main():
    a = argparse.ArgumentParser()
    a.add_argument('slug')
    a.add_argument('files', nargs='*')
    a.add_argument('--anh')
    a.add_argument('--ngay')
    a.add_argument('--ra')
    a.add_argument('--khong-hinh', action='store_true')
    a.add_argument('--chung', action='store_true')
    a = a.parse_args()
    slug = a.slug.strip('/')
    files = a.files or cac_khoi(slug)
    if not files:
        sys.exit('khong co khoi nao cua /%s trong modules/' % slug)
    print('/%s: %s' % (slug, ', '.join(os.path.basename(f)[:-10] for f in files)))
    kq, hinh = kiem(slug, files, a.anh, a.ngay, None if a.khong_hinh else a.ra or '/tmp/xem-' + slug, a.chung)
    n = in_ra(kq)
    if hinh:
        print('HINH: ' + '  '.join(hinh))
    return 1 if n else 0


if __name__ == '__main__':
    sys.exit(main())
