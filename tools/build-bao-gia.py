#!/usr/bin/env python3
# Build /bao-gia-internet-fpt (quote maker, Excel + print): python3 tools/build-bao-gia.py [--nguon bgf.html]
#   -> modules/bao-gia-internet-fpt/tao-bao-gia_copN.html
# Shares price data, ward files and picker code with /dang-ky-online (templates/dang-ky-online/dko.js, goi.json)
import base64, glob, html, json, os, re, sys, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.abspath(sys.argv[sys.argv.index('--nguon') + 1]) if '--nguon' in sys.argv else None
os.chdir(R)
rd = lambda p: open(p, encoding='utf-8').read()
js = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
T = 'templates/bao-gia/'
FIRST = ['ho-chi-minh', 'dong-nai', 'ha-noi']
C = json.loads(rd('templates/dang-ky-online/goi.json')); X = json.loads(rd(T + 'them.json'))
chung = json.loads(rd('data/chung.json')); KM = json.loads(rd('data/km-ftel30.json'))
W7 = {'SpeedX1', 'SpeedX1 F1', 'COMBO SPEEDX1 V.VIP', 'COMBO SPEEDX1 F1 V.VIP'}
if SRC:
    t, raw, n = rd(SRC), rd(T + 'them.json'), 0
    for g in X['goi']:
        i = t.find('data-code="%s"' % html.escape(g['ma'])); j = t.find('<ul class="bgf__prices">', i)
        m = re.search(r'data-code="all"[^>]*>\s*(\d+)\s*<', t[j:t.find('</ul>', j)]) if i >= 0 else None
        if not m: sys.exit('Khong thay gia %s tren /bang-gia-fpt' % g['ma'])
        if int(m.group(1)) != g['gia']:
            print('Doi gia %s: %d -> %s' % (g['ma'], g['gia'], m.group(1)))
            raw = re.sub(r'("ma": "%s", .*?"gia": )\d+' % re.escape(g['ma']), r'\g<1>' + m.group(1), raw); g['gia'] = int(m.group(1)); n += 1
    if n: open(T + 'them.json', 'w', encoding='utf-8').write(raw)
info = {}
for c in [x for s in json.loads(rd('templates/tinh/cards.json'))['sec'] for x in s['the']] + json.loads(rd('templates/tinh/wifi7.json'))['the']:
    info.setdefault(c['ma'], c)
def speed(a, b):
    return a.split()[0] + ' / ' + b if a.split()[1] == b.split()[1] == 'Mbps' else a + ' / ' + b


GOI = []
for g in C['goi']:
    if g['ma'] in X['bo']: continue
    c = info[g['ma']]
    GOI.append({'ma': g['ma'], 'd': g['d'], 'ten': c['ten'], 'tocdo': speed(c['down'], c['up']), 'ph': X['ph'].get(g['ma'], g['h']), 'tb': g['tb'], 'cam': g.get('cam', 0), 'gia': c.get('gia')})
for g in X['goi']:
    GOI.append(dict(g, ph=X['ph'][g['ma']], cam=0))
order = [d['id'] for d in C['dong']]
GOI.sort(key=lambda g: order.index(g['d']))
for g in GOI: g['tb'] = [X['tb'][t] for t in g['tb']]
TINH = [json.loads(rd(f)) for f in sorted(glob.glob('data/tinh-*.json'))]
assert len(TINH) == 34
kd = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t.replace('Đ', 'D').replace('đ', 'd')) if unicodedata.category(c) != 'Mn').lower()
TINH.sort(key=lambda d: (FIRST.index(d['slug']) if d['slug'] in FIRST else 9, kd(d['ten'])))


def price(d, grp, g):
    ma = g['ma']
    if g.get('chi_tinh') and d['slug'] not in g['chi_tinh']: return None
    if ma in (d.get('goi_bao_gia') or []) or (ma in W7 and d.get('wifi7_bao_gia')): return None
    if ma in W7: return d['nhom'][grp]['gia'].get(ma) or None
    return g.get('gia') or d['nhom'][grp]['gia'].get(ma) or None


phi = {'': chung['phi_hoa_mang'], 'wifi7': chung['phi_hoa_mang_wifi7'], 'dn': chung['phi_hoa_mang_doanh_nghiep']}
DATA = {'dong': [[d['id'], d['ten'], d['tag'], phi.get(d['id'], phi[''])] for d in C['dong']],
        'km': {'ma': KM['ma'], 'tu': KM['tu'], 'den': KM['den'], 'pt': KM['phan_tram'], 'th': KM['so_thang'], 'nhom': KM['nhom']},
        'p': [[d['slug'], d['ten'], d['mac_dinh'], [[v['nhan'], v['ten'], v['nhom'], v['gia']] for v in d.get('vung') or []], d.get('vung_mac_dinh', 0) if d.get('vung') else -1] for d in TINH],
        'g': {d['slug']: {n: [price(d, n, g) for g in GOI] for n in d['nhom']} for d in TINH},
        'goi': [{k: g[k] for k in ('ma', 'd', 'ten', 'tocdo', 'ph', 'tb', 'cam')} for g in GOI]}
dls = rd('templates/tinh/dls.js'); share = dls[dls.index('  var TYPE'):dls.index('  function loadData')].replace('form-cop7', 'bgo').rstrip('\n')
dko = rd('templates/dang-ky-online/dko.js')
pick = dko[dko.index('  function loadWards'):dko.index('  function save(')].replace('dko', 'bgo').rstrip('\n')
sha = rd('data/phuong.sha').strip(); assert re.fullmatch('[0-9a-f]{40}', sha)
logo = base64.b64encode(open(T + 'logo-fpt.png', 'rb').read()).decode()
J = rd(T + 'bgo.js').replace('__DATA__', js(DATA)).replace('__PHUONG__', 'thaofptwifishop/fptwifishop-modules@%s/data/phuong/' % sha).replace('__CHUNG__', share).replace('__PICK__', pick).replace('__LOGO__', logo)
base = rd('templates/dang-ky-online/dko.css').replace('dko', 'bgo')
keep = ('container', 'title', 'desc', 'label', 'picker', 'head', 'cur', 'arrow', 'box', 'search', 'ward', 'regions', 'hint', 'opt', 'sub', 'input', 'link', 'off')
css = '\n'.join(l for l in base.split('@media')[0].split('\n') if re.search(r'\.bgo(__(%s)[a-z]*(-[a-z-]+)?)?[{:]' % '|'.join(keep), l))
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n' + css + '\n' + rd(T + 'bgo.css') + '</style>\n' + rd(T + 'bgo.html') + '<script>\n' + J + '</script>\n')
os.makedirs('modules/bao-gia-internet-fpt', exist_ok=True)
open('modules/bao-gia-internet-fpt/tao-bao-gia_copN.html', 'w', encoding='utf-8').write(out)
print('modules/bao-gia-internet-fpt/tao-bao-gia_copN.html', len(out.encode()))
