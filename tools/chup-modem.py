#!/usr/bin/env python3
# Screenshot modem admin pages from the FPT simulator (allowed by Thao 29/12/2026), numbered by step. Device screen only.
#   python3 tools/chup-modem.py ds                       list devices + lessons
#   python3 tools/chup-modem.py <MA> [bai ...]           e.g. AX3000S 1 2 6  -> /tmp/modem/<ma>/*.jpg + buoc.txt + xem.jpg (all shots on one sheet)
# buoc.txt = steps with the same numbers as on the pictures. Login page is skipped: the simulator one is not the real screen.
import json
import os
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

B = 'https://ftc-gialapthietbi.onrender.com'
W, H = 1200, 1500
BO = re.compile('Nộp bài|Lease Time')  # exam-only steps, not for customers
CAM = (242, 111, 33)
TEN = [('pppoe', 'pppoe'), ('iot', 'wifi-iot'), ('mlo', 'wifi-mlo'), ('wi-?fi', 'doi-wifi'), ('dns', 'dns'), ('dhcp', 'dhcp'), ('port', 'mo-port')]

# simulator mistakes: device -> (lesson, step text, new selector or None, new value or None)
SUA = {'AC1000CV2': [
    ('PPPoE', 'Username', None, 'sgfdl-xxxxxx-xxx'),
    ('IoT', 'Chọn SSID 2', None, 'SSID 2'),
    ('DNS|DHCP', 'Chọn mục LAN', '#sub_menu #lan a', None),
    ('DHCP', 'Đổi IP Address', None, '192.168.2.1'),
    ('DHCP', 'Đổi Start IP', None, '192.168.2.2'),
    ('DHCP', 'Đổi End IP', None, '192.168.2.254'),
]}


def curl(u):
    return subprocess.run(['curl', '-sf', '-m', '90', u], capture_output=True, check=True).stdout


def font(n):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(p):
            return ImageFont.truetype(p, n)
    return ImageFont.load_default()


def tim(pg, sel, ms=5000):
    for _ in range(max(1, ms // 250)):
        for f in pg.frames:
            for s in re.split(r',(?![^\[(]*[\])])', sel):  # one by one, in order: a joined selector picks the first in the page (wrong Apply)
                try:
                    L = f.locator(s.strip())
                    for i in range(min(L.count(), 6)):
                        e = L.nth(i)
                        b = e.bounding_box()
                        if e.is_visible() and b and b['width'] > 3 and b['height'] > 3:
                            return e
                except Exception:
                    pass
        pg.wait_for_timeout(250)


def hop(e):
    # box of a target still on screen; None when gone or covered by a dialog
    try:
        if not e.is_visible() or not e.evaluate("""e=>{const r=e.getBoundingClientRect(),d=e.ownerDocument,h=d.defaultView.innerHeight;
            const P=[[.5,.5],[.2,.5],[.5,.25]].map(([a,b])=>[r.left+r.width*a,r.top+Math.min(r.height,40)*b]).filter(q=>q[1]<h);
            return !P.length||P.some(q=>{const t=d.elementFromPoint(q[0],q[1]);return t&&(e.contains(t)||t.contains(e)&&!t.matches('body,html,[class*=overlay],[class*=modal]')||t.closest('label')&&t.closest('label')==e.closest('label'))})}"""):
            return None
        return e.bounding_box(timeout=500)
    except Exception:
        return None


def dien(e, v):
    t = e.evaluate("e=>e.tagName+':'+(e.type||'')").lower()
    if t.startswith('select'):
        for k in ({'label': v}, {'value': v}):
            try:
                e.select_option(timeout=800, **k)
                return
            except Exception:
                pass
        e.evaluate("(e,v)=>{for(const o of e.options)if(o.text.replace(/\\s/g,'').toLowerCase()==v.replace(/\\s/g,'').toLowerCase()){e.value=o.value;e.dispatchEvent(new Event('change',{bubbles:true}))}}", v)
    elif t.startswith('input:') and t.split(':')[1] in ('text', 'password', 'number', '', 'tel'):
        e.fill(v, timeout=2000)
        if t.endswith('password'):
            e.evaluate("e=>{e.type='text'}")
    elif t in ('input:checkbox', 'input:radio'):
        e.check(timeout=2000, force=True)
    else:
        e.click(timeout=2000)


def bat_tat(e, chu):
    # tick boxes: end up ON for "Bat/Enable", OFF for "Tat", whatever the simulator starts with
    muon = False if re.match('Tắt', chu) else True if re.search('Bật|Enable', chu) else None
    if muon is None:
        return False
    return e.evaluate("""(e,m)=>{const c=e.matches('input[type=checkbox]')?e:e.htmlFor?e.ownerDocument.getElementById(e.htmlFor):null;
        if(!c||c.type!='checkbox')return false;if(c.checked!=m)(c.offsetHeight?c:e).click();if(c.checked!=m)c.checked=m;return true}""", muon)


def ve(pg, marks, ra):
    pg.wait_for_timeout(500)
    bb = [(n, hop(e)) for n, e in marks]
    bb = [(n, b) for n, b in bb if b and b['y'] < H]
    if not bb:
        return None
    pg.screenshot(path=ra + '.png')
    im = Image.open(ra + '.png').convert('RGB')
    os.remove(ra + '.png')
    d, f = ImageDraw.Draw(im), font(20)
    for n, b in bb:
        x, y, x2, y2 = b['x'] - 4, b['y'] - 4, b['x'] + b['width'] + 4, b['y'] + b['height'] + 4
        if x < 60 and x2 - x < 330 and y2 - y > 75:
            y2 = y + 50  # open menu group: frame its title only
        d.rounded_rectangle([x, y, x2, y2], 6, outline=CAM, width=3)
        if x2 - x < 60:
            cx, cy = (x + x2) / 2, y - 14
        elif y < 200 and y2 - y < 60:
            cx, cy = x2 - 6, y - 4
        elif x2 - x > 420:
            cx, cy = x + 320, (y + y2) / 2
        else:
            cx, cy = (x - 18 if x > 250 else x2 + 2), (y + y2) / 2
        cx, cy = min(max(cx, 16), W - 16), min(max(cy, 16), H - 16)
        d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=CAM, outline='white', width=2)
        d.text((cx, cy), str(n), fill='white', font=f, anchor='mm')
    phai = int(min(W, max(800, max(min(b['x'] + b['width'], b['x'] + 420) for _, b in bb) + 50)))  # drop the empty right side: bigger text on phones
    im = im.crop((0, 0, phai, int(min(H, max(320, max(b['y'] + b['height'] for _, b in bb) + 70)))))
    im.save(ra, quality=84, optimize=True)
    return im.size


def vao(pg, u):
    # simulator login (admin/admin) once, returns the page to start every lesson from
    pg.goto(B + u, wait_until='load', timeout=90000)
    pw = tim(pg, 'input[type=password]', 6000)
    if pw:
        us = tim(pg, 'input[type=text]', 500)
        if us:
            us.fill('admin')
        pw.fill('admin')
        nut = tim(pg, '#login-button, #LoginId, #loadBtn, button[type=submit], input[type=submit], button', 1000)
        nut.click() if nut else pw.press('Enter')
        pg.wait_for_timeout(5000)
    return pg.url


def bai(pg, ma, l, i, out, goc):
    ten = next((b for a, b in TEN if re.search(a, l['title'], re.I)), 'bai-%d' % i)
    u = l.get('practiceUrl') or ''
    pg.goto(goc, wait_until='load', timeout=90000)
    pg.wait_for_timeout(2500)
    log, shots, marks, n = ['## %s' % re.sub(r'^Bài \d+ - ', '', l['title'])], [], [], 0

    def chup():
        if da:
            pg.wait_for_timeout(2500)
        for e, v in da * 2:  # pages reload their own data late and wipe what was typed
            try:
                if e.evaluate("e=>e.tagName=='SELECT'?e.options[e.selectedIndex]?.text+'|'+e.value:/^(text|password|number|tel|)$/.test(e.type||'')?e.value:'='+0") not in ('=0', v) and hop(e):
                    dien(e, v)
            except Exception:
                pass
        p = '%s/modem-%s-%s%s.jpg' % (out, ma.lower().replace('_', '-'), ten, '-%d' % (len(shots) + 1) if shots else '')
        s = ve(pg, marks, p)
        if s:
            shots.append(p)
            log.append('  [ANH %s %dx%d]' % (os.path.basename(p), *s))

    st, lai, cho, da = l.get('guidePopups') or [], 0, [], []
    for s in st:
        for b, t, q, v in SUA.get(ma, []):
            if re.search(b, l['title']) and re.search(t, s['text']):
                s['selector'], s['expected'] = q or s['selector'], v or s.get('expected')
    for k, s in enumerate(st):
        chu = re.sub(r'^Bước [^:]*:\s*', '', s['text'])
        if BO.search(chu):
            continue
        e = tim(pg, s['selector'])
        if not e:  # simulator leaves some panels hidden: show the hidden parent, as the real page does
            for f in pg.frames:
                try:
                    f.evaluate("q=>{let e=document.querySelector(q);while(e&&e!==document.body){if(getComputedStyle(e).display=='none')e.style.display='block';e=e.parentElement}}", s['selector'].split(',')[0])
                except Exception:
                    pass
            e = tim(pg, s['selector'], 1000)
        if not e and u and not lai and not pg.url.endswith(u.split('sim_')[-1]):
            lai = 1  # menu link dead in the simulator: open the page itself
            pg.goto('about:blank')
            pg.goto(B + u, wait_until='load', timeout=90000)
            pg.wait_for_timeout(3000)
            marks = [(a, tim(pg, z, 1500)) for a, z in cho]
            marks = [m for m in marks if m[1]]
            e = tim(pg, s['selector'])
        if not e:
            log.append('  ?? khong thay: %s' % chu)
            continue
        if not s.get('expected') and re.match('Nhập|Điền|Đặt', chu):  # some devices keep the sample value only in the text
            v = re.search(r':\s*([^:()]+?)\s*\)?$', chu)
            if v and e.evaluate("e=>/^(INPUT|TEXTAREA)$/.test(e.tagName)&&!/^(button|submit|checkbox|radio)$/.test(e.type)"):
                s['expected'] = v.group(1)
        n += 1
        marks.append((n, e))
        cho.append((n, s['selector']))
        log.append('%d. %s' % (n, chu))
        cuoi = not any(not BO.search(x['text']) for x in st[k + 1:])
        if cuoi:
            break
        try:
            if s.get('expected') and not (s['expected'] == 'on' and bat_tat(e, chu)):
                dien(e, s['expected'])
                da.append((e, s['expected']))
                continue
            if s.get('expected'):
                continue
            truoc = [m for m in marks if hop(m[1])]
            tam = '%s/_t.jpg' % out
            size = ve(pg, marks, tam)
            if not bat_tat(e, chu):
                e.click(timeout=3000)
            pg.wait_for_timeout(1200)
            mat = [m for m in truoc if not hop(m[1])]
            if mat and size:
                p = '%s/modem-%s-%s%s.jpg' % (out, ma.lower().replace('_', '-'), ten, '-%d' % (len(shots) + 1) if shots else '')
                os.replace(tam, p)
                shots.append(p)
                log.append('  [ANH %s %dx%d]' % (os.path.basename(p), *size))
                marks = [m for m in marks if hop(m[1])]
        except Exception as x:
            log.append('  ?? loi buoc %d: %s' % (n, str(x).split('\n')[0][:90]))
    chup()
    return log, shots


def main(a):
    os.makedirs('/tmp/modem', exist_ok=True)
    h = curl(B + '/portal.html').decode()
    open('/tmp/modem/b.js', 'wb').write(curl(B + '/' + re.search(r'assets/portal-devices-bundle[^"\']+', h).group(0)))
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={'width': W, 'height': H})
        pg.add_script_tag(path='/tmp/modem/b.js')
        if not a or a[0] == 'ds':
            for k in re.findall(r'DEVICE_(\w+)_LESSONS\s*=', open('/tmp/modem/b.js', encoding='utf-8').read()):
                print(k, '|', ' · '.join(pg.evaluate('()=>DEVICE_%s_LESSONS.map(l=>l.title.replace(/^Bài (\\d+) - (Cấu hình )?/,"$1 "))' % k)))
            return
        ma = a[0].upper()
        L = json.loads(pg.evaluate('()=>JSON.stringify(DEVICE_%s_LESSONS)' % ma))
        out = '/tmp/modem/' + ma.lower()
        os.makedirs(out, exist_ok=True)
        for x in os.listdir(out) if not a[1:] else []:
            os.remove(os.path.join(out, x))
        log, shots = [], []
        c = br.new_context(viewport={'width': W, 'height': H})
        q = c.new_page()
        q.on('dialog', lambda d: d.accept())
        goc = vao(q, pg.evaluate('()=>DEVICE_%s.loginUrl' % ma))
        for i, l in enumerate(L, 1):
            if a[1:] and str(i) not in a[1:]:
                continue
            x, s = bai(q, ma, l, i, out, goc)
            log += x
            print('\n'.join(x), flush=True)
            shots += s
        br.close()
    if os.path.exists(out + '/_t.jpg'):
        os.remove(out + '/_t.jpg')
    open(out + '/buoc.txt', 'w').write('\n'.join(log) + '\n')
    T = [Image.open(s) for s in shots]
    cot = [[], []]
    for t in T:
        t = t.resize((900, int(t.height * 900 / t.width)))
        min(cot, key=lambda c: sum(z.height + 12 for z in c)).append(t)
    g = Image.new('RGB', (1812, max(1, max(sum(z.height + 12 for z in c) for c in cot))), '#888')
    for j, c in enumerate(cot):
        y = 0
        for z in c:
            g.paste(z, (j * 912, y))
            y += z.height + 12
    g.save(out + '/xem.jpg', quality=80)
    print('xem:', out + '/xem.jpg', g.size)


main(sys.argv[1:])
