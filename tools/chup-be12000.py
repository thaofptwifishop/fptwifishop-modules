#!/usr/bin/env python3
# BE12000Z (ZTE F8728D screen): one full picture per job, all octets filled, 5GHz + 6GHz included. chup-modem.py misses the WiFi lesson here.
#   python3 tools/chup-be12000.py [ten ...]   -> /tmp/modem/be12000z/*.jpg + xem.jpg   (helpers come from chup-modem.py)
import os
import sys

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chup-modem.py'), encoding='utf-8').read().replace('main(sys.argv[1:])', '')
exec(src)
D = '/tmp/modem/be12000z'
GAP = "k=>{const b=document.getElementById(k+'Bar');if(b&&document.getElementById(k+'_container')?.offsetHeight)b.click()}"


class O:  # several boxes framed as one (IP octets)
    def __init__(self, *e):
        self.e = [x for x in e if x]

    def is_visible(self):
        return True

    def evaluate(self, *a):
        return True

    def bounding_box(self, **k):
        b = [x.bounding_box() for x in self.e]
        x, y = min(z['x'] for z in b), min(z['y'] for z in b)
        return {'x': x, 'y': y, 'width': max(z['x'] + z['width'] for z in b) - x, 'height': max(z['y'] + z['height'] for z in b) - y}


class Nut(O):  # radio + its "On" label, so the number sits on the left and hides nothing
    def bounding_box(self, **k):
        b = self.e[0].bounding_box()
        return {'x': b['x'] - 12, 'y': b['y'] - 2, 'width': 52, 'height': b['height'] + 4}


class Khung(O):  # fixed frame
    def __init__(self, x, y, w, h):
        self.b = {'x': x, 'y': y, 'width': w, 'height': h}

    def bounding_box(self, **k):
        return self.b


def ip(pg, mau, v):
    e = [tim(pg, '[id="%s"]' % mau.format(i), 1500) for i in range(4)]
    if not e[0]:
        e = [tim(pg, '[id="%s"]' % mau.format(i), 1500) for i in range(1, 5)]
    for x, s in zip(e, v.split('.')):
        if x and x.is_enabled():
            x.fill(s)
    return O(*e)


def mo(pg, *ids):
    out = []
    for n, s in enumerate(ids, 1):
        e = tim(pg, s, 8000)
        e.click()
        pg.wait_for_timeout(1800)
        out.append((n, e))
    return out


def go(pg, s, v):
    e = tim(pg, '[id="%s"]' % s)
    dien(e, v)
    return e


def canh(br, goc, ten, f):
    pg = br.new_page()
    pg.goto(goc, wait_until='load', timeout=90000)
    pg.wait_for_timeout(2500)
    marks = f(pg)
    pg.wait_for_timeout(800)
    pg.evaluate("()=>{document.activeElement&&document.activeElement.blur();document.querySelectorAll('.tooltip,.tipsy,[class*=tooltip]').forEach(e=>e.style.display='none')}")
    print(ten, ve(pg, marks, '%s/modem-be12000z-%s.jpg' % (D, ten)), flush=True)
    pg.close()


WL = ('#localnet', '#wlanConfig', '#wlanBasic')


def ssid(pg, i, ten, n):
    m = [(n, tim(pg, '[id="instName_WLANSSIDConf:%d"]' % i))]
    if not tim(pg, '[id="ESSID:%d"]' % i, 500):
        m[0][1].click()
        pg.wait_for_timeout(1000)
    m.append((n + 1, go(pg, 'ESSID:%d' % i, ten)))
    m.append((n + 2, go(pg, 'KeyPassphrase:%d' % i, 'fpt12345')))
    m.append((n + 3, tim(pg, '[id="Btn_apply_WLANSSIDConf:%d"]' % i)))
    return m


def doi1(pg):
    m = mo(pg, *WL)
    pg.evaluate(GAP, 'WlanBasicAdOnOff')
    pg.wait_for_timeout(600)
    b = tim(pg, '#WLANSSIDConfBar')
    b.click()
    pg.wait_for_timeout(1500)
    return m + [(4, b)] + ssid(pg, 0, 'FPT Telecom', 5)


def doi2(pg):
    doi1(pg)
    tim(pg, '[id="instName_WLANSSIDConf:0"]').click()
    pg.wait_for_timeout(800)
    return ssid(pg, 4, 'FPT Telecom', 9) + [(13, tim(pg, '[id="instName_WLANSSIDConf:8"]'))]


def s6(pg):
    m = mo(pg, *WL)
    e = tim(pg, '#RadioStatus0_2')
    e.check(force=True)
    return m + [(4, Nut(e)), (5, tim(pg, '#WlanBasicAdOnOff_container #Btn_apply_WlanBasicAdOnOff, #WlanBasicAdOnOff_container [id^="Btn_apply"], #WlanBasicAdOnOff_container input[value=Apply]'))]


def mlo(pg):
    m = mo(pg, *WL)[:2]
    pg.evaluate("()=>document.querySelector('#WLANMLO').click()")  # tab sits behind the arrow at the right end
    pg.wait_for_timeout(2500)
    e = pg.evaluate_handle("()=>[...document.querySelectorAll('input[type=radio]')].filter(e=>e.offsetHeight)[0]").as_element()
    e.check(force=True)
    return m + [(3, Khung(1058, 138, 28, 28)), (4, Nut(e)), (5, Khung(839, 427, 100, 28))]


def iot(pg):
    m = doi1(pg)[:4]
    tim(pg, '[id="instName_WLANSSIDConf:0"]').click()
    pg.wait_for_timeout(500)
    e = tim(pg, '[id="Enable1:1"]')
    e.evaluate("e=>{if(!e.checked)e.click()}")
    s = ssid(pg, 1, 'FPT IoT', 6)
    dien(tim(pg, '[id="EncryptionType:1"]'), 'WPA2-PSK-AES')
    return m + [(5, Nut(e)), (6, s[1][1]), (7, tim(pg, '[id="EncryptionType:1"]')), (8, s[2][1]), (9, s[3][1])]


def pppoe(pg):
    m = mo(pg, '#internet', '#internetConfig')
    t = tim(pg, '#addInstBar_Internet')
    t.click()
    pg.wait_for_timeout(1200)
    q = lambda k: tim(pg, 'input[id^="%s"]:not(:disabled)' % k)
    a, b, c = q('WANCName'), q('UserName'), q('Password')
    dien(a, 'FPT')
    dien(b, 'hnfdl-xxxxxx-xxx')
    dien(c, 'fpt12345')
    return m + [(3, t), (4, a), (5, b), (6, c), (7, tim(pg, '[id^="Btn_apply_internet"]'))]


def lan(pg):
    m = mo(pg, '#localnet', '#lanConfig', '#lanMgrIpv4')
    b = tim(pg, '#DHCPBasicCfgBar')
    b.click()
    pg.wait_for_timeout(1500)
    return m + [(4, b)]


def dns(pg):
    return lan(pg) + [(5, ip(pg, 'sub_DNSServer1{}', '8.8.8.8')), (6, ip(pg, 'sub_DNSServer2{}', '8.8.4.4')), (7, tim(pg, '#Btn_apply_DHCPBasicCfg'))]


def dhcp(pg):
    m = lan(pg)
    k = [(n, ip(pg, 'sub_%s{}:DHCPBasicCfg' % a, v)) for n, a, v in ((5, 'IPAddr', '192.168.10.1'), (6, 'MinAddress', '192.168.10.2'), (7, 'MaxAddress', '192.168.10.254'))]
    return m + k + [(8, tim(pg, '#Btn_apply_DHCPBasicCfg'))]


def port(pg):
    m = mo(pg, '#internet', '#security', '#portForwarding')
    r = [(4, go(pg, 'Alias:0', 'Camera')), (5, tim(pg, '[id="Protocol:0"]')), (6, go(pg, 'InternalClient:0', '192.168.1.20'))]
    for n, k, v in ((7, 'ExternalPort', '8080'), (8, 'InternalPort', '8000')):
        e = tim(pg, '[id="%s:0"]' % k, 1000), tim(pg, '[id="%sEndRange:0"]' % k, 1000)
        for x in e:
            if x and x.is_enabled():
                x.fill(v)
        r.append((n, O(*e)))
    return m + r + [(9, tim(pg, '[id="Btn_apply_PortForwarding:0"]'))]


CANH = {'doi-wifi': doi1, 'doi-wifi-2': doi2, 'bat-6ghz': s6, 'mlo': mlo, 'wifi-iot': iot, 'pppoe': pppoe, 'dns': dns, 'dhcp': dhcp, 'mo-port': port}


def main(a):
    os.makedirs(D, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch()
        c = br.new_context(viewport={'width': W, 'height': H})
        q = c.new_page()
        goc = vao(q, '/sim_be12000/login')
        for k, f in CANH.items():
            if a and k not in a:
                continue
            try:
                canh(c, goc, k, f)
            except Exception as x:
                print('??', k, str(x)[:300])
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
    main(sys.argv[1:])
