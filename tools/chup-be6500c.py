#!/usr/bin/env python3
# BE6500C (ONT + AP share this Actiontec screen): menu opens on hover only, so shots are scripted here instead of chup-modem.py.
#   python3 tools/chup-be6500c.py            -> /tmp/modem/be6500c/*.jpg + xem.jpg   (helpers come from chup-modem.py)
import os

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chup-modem.py'), encoding='utf-8').read().replace('main(sys.argv[1:])', '')
exec(src)
D = '/tmp/modem/be6500c'
G = '/sim_ONT_be6500c/'
MENU = {'wifi': ('Wi-Fi', 'General'), 'wan': ('Advanced', 'WAN'), 'lan': ('Advanced', 'LAN'), 'port': ('Network', 'Port Forwarding')}
SAVE = 'button:has-text("SAVE"):visible >> nth=-1'


class Hang:  # whole menu row, so the number does not cover the word
    def __init__(self, e):
        b = e.bounding_box()
        self.b = {'x': 8, 'y': b['y'] - 3, 'width': 134, 'height': b['height'] + 6}

    def is_visible(self):
        return True

    def evaluate(self, *a):
        return True

    def bounding_box(self, **k):
        return self.b


def menu(pg, k):
    a, b = MENU[k]
    out = []
    for n, t in ((1, a), (2, b)):
        L = pg.get_by_text(t, exact=True)
        e = min((L.nth(i) for i in range(L.count()) if L.nth(i).is_visible() and L.nth(i).bounding_box()['x'] < 170 and L.nth(i).bounding_box()['y'] > 45), key=lambda z: z.bounding_box()['y'], default=None)
        if e is None:
            print('?? menu', t)
            continue
        out.append((n, Hang(e)))
    return out


def canh(br, trang, k, ten, buoc, cao=900, truoc=None, hover=True):
    global H
    H = cao
    pg = br.new_page(viewport={'width': W, 'height': cao})
    pg.goto(B + G + trang, wait_until='load', timeout=90000)
    pg.wait_for_timeout(3000)
    if truoc:
        truoc(pg)
    marks = []
    for n, s, v in buoc:
        e = pg.locator(s).first
        try:
            e.wait_for(state='visible', timeout=4000)
            if v is not None:
                dien(e, v)
                if e.get_attribute('type') == 'password':
                    e.evaluate("e=>{e.type='text'}")
            marks.append((n, e))
        except Exception as x:
            print('??', ten, n, str(x).split('\n')[0][:100])
    pg.evaluate("()=>document.activeElement&&document.activeElement.blur()")
    pg.evaluate("()=>document.querySelectorAll('img,svg').forEach(e=>{const r=e.getBoundingClientRect();if(r.left>900&&r.top<60)e.style.visibility='hidden'})")  # maker logo (Actiontec), Thao 29/12
    if hover:
        for x in (600, 40, 20):
            pg.mouse.move(x, 200)
            pg.wait_for_timeout(300)
        pg.wait_for_timeout(1200)
        marks = menu(pg, k) + marks
    print(ten, ve(pg, marks, '%s/modem-be6500c-%s.jpg' % (D, ten)))
    pg.close()


def pppoe(pg):
    pg.locator('div[id*="ipv4Settings.protocol"]').first.click()
    pg.wait_for_timeout(800)
    pg.locator('[role=option]:has-text("PPPoE"), li.MuiMenuItem-root:has-text("PPPoE")').first.click()
    pg.wait_for_timeout(1200)


def smarthome(pg):
    pg.locator('button#SmartHome').click()
    pg.wait_for_timeout(1000)


def them(pg):
    pg.locator('button:has-text("ADD NEW")').first.click()
    pg.wait_for_timeout(1200)


def main():
    os.makedirs(D, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()
        canh(br, 'wifi__general.html', 'wifi', 'doi-wifi', [(3, 'input[name="networks.1.name"]', 'FPT Telecom'), (4, 'input[name="networks.1.passphrase"]', 'fpt12345'), (5, SAVE, None)], 860)
        canh(br, 'wifi__general.html', 'wifi', 'wifi-iot', [(3, 'button#SmartHome', None), (4, '#tabpanel-SmartHome input[name="networks.0.name"]', 'FPT IoT'), (5, '#tabpanel-SmartHome input[name="networks.0.passphrase"]', 'fpt12345'), (6, SAVE, None)], 830, smarthome)
        canh(br, 'advanced__wan.html', 'wan', 'pppoe', [(3, 'div[id*="ipv4Settings.protocol"]', None), (4, 'input[name="ipv4Settings.pppoe.username"]', 'hnfdl-xxxxxx-xxx'), (5, 'input[name="ipv4Settings.pppoe.password"]', 'fpt12345'), (6, SAVE, None)], 1000, lambda pg: pppoe(pg))
        canh(br, 'advanced__wan.html', 'wan', 'dns', [(3, 'input[name="ipv4Settings.dns.dnsServers.primary"]', '8.8.8.8'), (4, 'input[name="ipv4Settings.dns.dnsServers.secondary"]', '8.8.4.4'), (5, SAVE, None)], 1250, pppoe)
        canh(br, 'advanced__lan.html', 'lan', 'dhcp', [(3, 'input[name="ipv4Settings.ipAddress"]', '192.168.2.1'), (4, 'input[name="ipv4Settings.mask"], .MuiAutocomplete-input', None), (5, SAVE, None)], 1000)
        canh(br, 'network__portforward.html', 'port', 'mo-port', [(3, 'button:has-text("ADD NEW")', None)], 620)
        canh(br, 'network__portforward.html', 'port', 'mo-port-2', [(4, 'input[name="name"]', 'Camera'), (5, '#mui-component-select-protocol', None), (6, 'input[name="source.portRange"]', '8080'), (7, '[role=dialog] .MuiAutocomplete-input', '192.168.1.20'), (8, 'input[name="destination.portRange"]', '8000'), (9, 'button.dlg-luu', None)], 900, them, False)
        br.close()
    T = [Image.open(D + '/' + f).convert('RGB') for f in sorted(os.listdir(D)) if f.startswith('modem-')]
    T = [t.resize((900, int(t.height * 900 / t.width))) for t in T]
    cot = [[], []]
    for t in T:
        min(cot, key=lambda c: sum(z.height + 12 for z in c)).append(t)
    g = Image.new('RGB', (1812, max(sum(z.height + 12 for z in c) for c in cot)), '#888')
    for j, c in enumerate(cot):
        y = 0
        for z in c:
            g.paste(z, (j * 912, y))
            y += z.height + 12
    g.save(D + '/xem.jpg', quality=80)


if __name__ == '__main__':
    main()
