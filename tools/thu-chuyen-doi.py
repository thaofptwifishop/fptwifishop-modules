#!/usr/bin/env python3
# Does every form still count as a conversion? Fills and sends each form of the LIVE pages like a customer, on a private copy: every POST and every Google hit is caught here, nothing leaves (no fake lead, no fake conversion).
#   python3 tools/thu-chuyen-doi.py [words of the form names ...]   e.g. "dong nai"     run after any change of forms, popups, Tag Manager, site-wide head code
#   --rong 1280   desktop (default 390 = phone)       --chua-dan   put the repo's head/_nut-form.html + _ket-qua-popup.html + _so-du-phong.html on the copy first (test before they are live)
# Prints per form: conversions fired by the real Tag Manager code, whether the customer's hashed phone number went with them, page reached.
# du phong = the copy sent to the bot (head/_so-du-phong.html): must go once, with the same fields as the one sent to Light.
# SAI = differs from the MONG column below, phone number missing, or an e-mail printed on the page (footer) sent as if it were the customer's.
import base64
import hashlib
import json
import os
import re
import sys
import urllib.parse as up
import urllib.request

from playwright.sync_api import sync_playwright

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = 'https://fptwifishop.vn'
UA = 'Mozilla/5.0 (Linux; Android 14; SM-A556E) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Mobile Safari/537.36'
HIT = re.compile(r'google-analytics\.com|analytics\.google\.com|doubleclick\.net|googleadservices\.com|google\.com(\.\w+)?/(pagead|ccm|rmkt|measurement)|googlesyndication|facebook\.|clarity\.ms|hotjar|histats|sstatic|zalo\.me|tiktok')
SO = 'input[data-formname="phone"], input[data-formname="dienthoai"]'
# name | page | button that opens it (BAI = talk to the chat assistant) | form box | expected conversion | more fields to fill
T = [
    ('trang chu, form cuoi trang', '', '', '.tch-form__card', 'FORM', {}),
    ('trang chu, popup goi cuoc', '', '.tch-internet__btn-reg', '.tch-form__box', 'FORM', {}),
    ('trang chu, popup Goi', '', '.tch-hero__btn-call', '.clp__box', 'GOI', {}),
    ('trang chu, popup Zalo', '', '.tch-hero__btn-zalo', '.zlp__box', 'ZALO', {}),
    ('trang chu, Be AI', '', 'BAI', '.bai__form', 'FORM', {}),
    ('lap-mang-fpt, form trong trang', 'lap-mang-fpt', '', '.w76-ctaregister-2', 'FORM', {}),
    ('lap-mang-fpt, popup Goi', 'lap-mang-fpt', '.cop41-hero__btn-main', '.clp__box', 'GOI', {}),
    ('lap-mang-fpt, popup Zalo', 'lap-mang-fpt', '.cop41-hero__btn-zalo', '.zlp__box', 'ZALO', {}),
    ('lap-mang-fpt, popup WiFi 7', 'lap-mang-fpt', '.wf7__btn', '.wf7__pbox', 'FORM', {}),
    ('lap-mang-fpt, popup goi 3 dich vu', 'lap-mang-fpt', '.tri-price__btn', '.tri-price__pbox', 'FORM', {}),
    ('lap-mang-fpt, Be AI', 'lap-mang-fpt', 'BAI', '.bai__form', 'FORM', {}),
    ('Dong Nai, de lai so', 'lap-mang-fpt-dong-nai', '', '.form-cop7__card', 'FORM', {}),
    ('Dong Nai, popup bang gia', 'lap-mang-fpt-dong-nai', '.lmt__btn-reg', '.lmt__pbox', 'FORM', {}),
    ('Dong Nai, popup WiFi 7', 'lap-mang-fpt-dong-nai', '.wf7__btn', '.wf7__pbox', 'FORM', {}),
    ('Dong Nai, popup An Tam', 'lap-mang-fpt-dong-nai', '.cam-price__btn', '.cam-price__pbox', 'FORM', {}),
    ('Dong Nai, popup goi 3 dich vu', 'lap-mang-fpt-dong-nai', '.tri-price__btn', '.tri-price__pbox', 'FORM', {}),
    ('Dong Nai, popup Goi', 'lap-mang-fpt-dong-nai', 'a[class*="hero__btn"][href^="tel"]', '.clp__box', 'GOI', {}),
    ('Dong Nai, popup Zalo', 'lap-mang-fpt-dong-nai', 'a[class*="hero__btn"][href*="zalo"]', '.zlp__box', 'ZALO', {}),
    ('camera, form cuoi trang', 'fpt-camera', '', '.fcp-form__card', 'FORM', {}),
    ('camera, popup', 'fpt-camera', '.fcp-indoor__btn', '.fcp-form__box', 'FORM', {}),
    ('doanh nghiep, form', 'fpt-doanh-nghiep', '', '.dnp-form__card', 'FORM', {'.dnp-form-addr': '12 Le Loi, Thu Dau Mot'}),
    ('doanh nghiep, popup', 'fpt-doanh-nghiep', '.dnp-plans__btn', '.dnp-form__box', 'FORM', {'.dnp-form-addr': '12 Le Loi, Thu Dau Mot'}),
    ('FPT Play, popup', 'lap-dat-fpt-play', '.lfp-price__btn-reg', '.lfp-form__box', 'FORM', {}),
    ('goi Sky, tinh gia', 'goi-sky-fpt', '', '.tgoi__form', 'FORM', {'.tgoi-name': 'Nguyen Van A'}),
    ('goi da phien, form', 'goi-da-phien-fpt', '', '.gdp__reg', 'FORM', {'.gdp__ten': 'Nguyen Van A'}),
    ('goi da phien, popup', 'goi-da-phien-fpt', '.gdp__pick', '.gdp__popup', 'FORM', {}),
    ('dang ky online', 'dang-ky-online', '', '.dko__form', 'FORM', {'.dko-name': 'Nguyen Van A'}),
    ('khuyen mai, form', 'khuyen-mai-lap-mang-fpt', '', '.tch-form__card', 'FORM', {}),
    ('goi ca nhan, form trong trang', 'internet-wifi-ca-nhan', '', '.w76-ctaregister-2', 'FORM', {}),
    ('goi ca nhan, popup bang gia', 'internet-wifi-ca-nhan', '.lmt__btn-reg', '.lmt__pbox', 'FORM', {}),
    ('bai tin, form mau cu', 'huong-dan-chon-goi-cuoc-wifi-phu-hop-cho-gia-dinh', '', '.w31-ctaregister-1', 'FORM', {'input[placeholder="Họ và tên"]': 'Nguyen Van A'}),
    ('cong tac vien (khong tinh chuyen doi)', 'cong-tac-vien', '', '.ctv-form', '', {'.ctv-form-name': 'Nguyen Van A'}),
]
TRA = {'InsertIntoFormDataJS': '"Ok"', 'ValidateDesktopMouseMoveDis': '"d"', 'ValidateDesktopMouseMove': '"m"', 'GetCheckLoginJS': '"Failed"', 'GetConVersionSetJS': '{"id":0,"conversionSet":"tel;zalo;goi_mo;goi_dong;goi_go_so;goi_hotline;goi_thang;goi_hotline_thang;goi_gui_so;zalo_mo;zalo_dong;zalo_go_so;zalo_hotline;zalo_thang;zalo_hotline_thang;zalo_gui_so","bot":3,"accessNoRead":2,"timeRead":17,"timeCount":1,"type":"GoogleAds"}'}


def nhan_ads(ma):
    """{conversion label: FORM | GOI | ZALO | XEM-TRANG} read from the published Tag Manager container"""
    s = urllib.request.urlopen('https://www.googletagmanager.com/gtm.js?id=' + ma, timeout=30).read().decode('utf-8', 'replace')
    r = json.JSONDecoder().raw_decode(s[s.index('{', s.index('var data')):])[0]['resource']
    ra = {}
    for luat in r['rules']:
        dk = ' '.join(str(r['predicates'][i].get('arg1')) for x in luat if x[0] == 'if' for i in x[1:])
        ten = 'GOI' if 'call_popup' in dk else 'ZALO' if 'zalo_popup' in dk else 'FORM' if 'thank-you' in dk or 'bai_submit' in dk else ''
        for i in (i for x in luat if x[0] == 'add' for i in x[1:]):
            t = r['tags'][i]
            if t['function'] == '__awct':
                ra[t['vtp_conversionLabel']] = ten or 'KHAC'
            for y in re.findall(r'"conversionLabel", "([\w-]+)"', json.dumps(t)):
                ra[y] = 'XEM-TRANG'
    return ra


def mot(p, rong, t, them, nhan):
    ten, slug, mo, form, mong, khac = t
    hit, gui, di, js, dp = [], [], [], [], {}
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None, args=['--no-sandbox'], proxy={'server': os.environ['HTTPS_PROXY']} if os.environ.get('HTTPS_PROXY') else None)
    dt = rong < 800
    c = b.new_context(viewport={'width': rong, 'height': 844}, is_mobile=dt, has_touch=dt, locale='vi-VN', timezone_id='Asia/Ho_Chi_Minh', ignore_https_errors=True, **({'user_agent': UA} if dt else {}))

    def tuyen(route):
        q = route.request
        u = q.url
        if HIT.search(u):
            hit.append(up.unquote(u + ' ' + (q.post_data or '')))
            return route.fulfill(status=204, headers={'access-control-allow-origin': '*'})
        if q.method != 'GET':
            if 'InsertIntoFormDataJS' in u:
                gui.append(q.post_data or '')
            if 'script.google.com/macros' in u:  # backup copy of the lead sent straight to the bot (head/_so-du-phong.html)
                d = json.loads(q.post_data or '{}')
                dp.setdefault(d.get('k'), {}).update({'l': d['l']} if 'l' in d else {'f': d.get('f')})
            return route.fulfill(content_type='application/json', body=next((v for k, v in TRA.items() if k in u), '""'))
        if q.resource_type == 'image' or not re.match(r'https://(fptwifishop\.vn|www\.googletagmanager\.com/(gtm|gtag)|cdn\.jsdelivr\.net/gh/thaofptwifishop)', u):
            return route.abort()
        if q.resource_type == 'document' and them:
            x = route.fetch()
            return route.fulfill(response=x, body=re.sub(r'(<style id="ftPhong">.*?</style>)', lambda m: m.group(1) + them, re.sub(r'<style id="ftNut">[^<]*</style>|<script id="(?:ftKetQua|ftSoDuPhong)">[^<]*</script>', '', x.text()), count=1, flags=re.S))
        return route.continue_()
    c.route('**/*', tuyen)
    g = c.new_page()
    g.on('pageerror', lambda e: js.append(str(e)[:90]))
    g.on('framenavigated', lambda f: f == g.main_frame and di.append(re.sub(r'#.*', '', f.url).replace(G, '')))
    thay = lambda s: next((x for x in g.locator(s).all() if x.is_visible()), g.locator(s).first)

    def bam(x):
        x.scroll_into_view_if_needed(timeout=8000)
        g.wait_for_timeout(400)
        x.tap(timeout=8000) if dt else x.click(timeout=8000)
    try:
        g.goto('%s/%s' % (G, slug), wait_until='load', timeout=90000)
        g.wait_for_timeout(2000)
        if mo == 'BAI':
            bam(thay('.bai__launcher'))
            for _ in range(9):
                g.wait_for_timeout(1500)
                if thay('.bai__form').is_visible():
                    break
                ch = [x for x in g.locator('.bai__choices .bai__choice, .bai__cta').all() if x.is_visible()]
                if ch:
                    bam(next((x for x in ch if re.search('ăng ký|số', x.inner_text())), ch[0]))
        elif mo:
            bam(thay(mo))
            g.wait_for_timeout(800)
        for s, v in khac.items():
            bam(thay(form + ' ' + s))
            g.keyboard.type(v, delay=20)
        o = thay(', '.join('%s %s' % (form, x.strip()) for x in SO.split(',')))
        bam(o)
        g.keyboard.type('0912345678', delay=40)
        g.wait_for_timeout(400)
        mail = {x.rstrip('.') for x in re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+', g.content())}
        bam(thay(form + ' .ws1GeneralFormSendBtn'))
        g.wait_for_timeout(5000)
        cd = {n for h in hit for l, n in nhan.items() if l in h}
        bam_ = lambda x: base64.urlsafe_b64encode(hashlib.sha256(x.lower().encode()).digest()).decode().rstrip('=')
        sdt = any(bam_('+84912345678') in h for h in hit)
        la = sorted(x for x in mail if any(bam_(x) in h for h in hit))
        lg = json.loads(re.search(r'name="data"\r\n\r\n(.*?)\r\n--', gui[0], re.S).group(1)) if gui else {}
        o_ = {k: v for k, v in lg.items() if k not in ('url', 'time', 'data', 'device', 'userAgent')}
        co = 'id="ftSoDuPhong"' in g.content()
        dpx = list(dp.values())
        sai_dp = '' if not co else 'gui %d lan' % len(dpx) if len(dpx) != 1 else 'khac o cua Light: %s / %s' % (dpx[0].get('f'), o_) if dpx[0].get('f') != o_ else '' if '200' in str(dpx[0].get('l')) or 'bai_submit' in ' '.join(hit) else 'khong thay cau tra loi cua Light'
        ok = not sai_dp and len(gui) == 1 and '0912345678' in gui[0] and cd - {'XEM-TRANG'} == ({mong} if mong else set()) and sdt == bool(mong) and not la
        print('%s %-40s chuyen doi: %-16s sdt ma hoa: %-6s du phong: %-6s toi: %s%s' % ('OK ' if ok else 'SAI', ten, '+'.join(sorted(cd)) or 'khong', 'co' if sdt else 'khong', 'SAI ' + sai_dp if sai_dp else 'co' if co else '-', di[-1] if di else '?', '' if ok else '   mong %s, form gui %d lan %s%s' % (mong or 'khong', len(gui), js[:2], ', gui kem email cua web: ' + la[0] if la else '')), flush=True)
        return ok
    except Exception as e:
        print('SAI %-40s %s' % (ten, str(e).split('\n')[0][:200]), flush=True)
        return False
    finally:
        b.close()


def main():
    a = sys.argv[1:]
    rong = int(a.pop(a.index('--rong') + 1)) if '--rong' in a else 390
    them = '\n'.join(open(os.path.join(R, f), encoding='utf-8').read().strip() for f in ('head/_ket-qua-popup.html', 'head/_so-du-phong.html', 'head/_nut-form.html')) if '--chua-dan' in a else ''
    loc = [x.lower() for x in a if not x.startswith('--')]
    with sync_playwright() as p:
        nhan = nhan_ads(re.search(r'GTM-\w+', urllib.request.urlopen(urllib.request.Request(G, headers={'User-Agent': UA}), timeout=30).read().decode('utf-8', 'replace')).group(0))
        ds = [t for t in T if not loc or any(x in t[0].lower() for x in loc)]
        kq = [mot(p, rong, t, them, nhan) for t in ds]
    print('%d/%d form dung' % (sum(kq), len(kq)))
    return 0 if all(kq) else 1


if __name__ == '__main__':
    sys.exit(main())
