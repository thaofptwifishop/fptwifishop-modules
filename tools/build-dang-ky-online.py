#!/usr/bin/env python3
# Build /dang-ky-online (cost calculator + form): python3 tools/build-dang-ky-online.py
#   -> modules/dang-ky-online/tinh-chi-phi_copN.html
# Reads templates/dang-ky-online/*, data/tinh-*.json, data/chung.json, data/km-ftel30.json, templates/tinh/{cards,wifi7,triple}.json, dls.js (ward search)
import glob, json, os, re, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
rd = lambda p: open(p, encoding='utf-8').read()
js = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
T = 'templates/dang-ky-online/'
FIRST = ['ho-chi-minh', 'dong-nai', 'ha-noi']
C = json.loads(rd(T + 'goi.json')); chung = json.loads(rd('data/chung.json')); KM = json.loads(rd('data/km-ftel30.json'))
W7 = {'SpeedX1', 'SpeedX1 F1', 'COMBO SPEEDX1 V.VIP', 'COMBO SPEEDX1 F1 V.VIP'}
info = {}
for c in [x for s in json.loads(rd('templates/tinh/cards.json'))['sec'] for x in s['the']] + json.loads(rd('templates/tinh/wifi7.json'))['the'] + json.loads(rd('templates/tinh/triple.json'))['the']:
    info.setdefault(c['ma'], c)
for g in C['goi']:
    g['ten'] = info[g['ma']]['ten']; g['img'] = (info[g['ma']].get('img') or [''])[0]
TINH = [json.loads(rd(f)) for f in sorted(glob.glob('data/tinh-*.json'))]
assert len(TINH) == 34
kd = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t.replace('Đ', 'D').replace('đ', 'd')) if unicodedata.category(c) != 'Mn').lower()
TINH.sort(key=lambda d: (FIRST.index(d['slug']) if d['slug'] in FIRST else 9, kd(d['ten'])))


def price(d, grp, ma):
    if ma in (d.get('goi_bao_gia') or []) or (ma in W7 and d.get('wifi7_bao_gia')):
        return 0
    if ma in W7:
        return d['nhom'][grp]['gia'].get(ma) or None
    return info[ma].get('gia') or d['nhom'][grp]['gia'].get(ma) or None


DATA = {'dong': C['dong'], 'dv': C['dich_vu'], 'goi': C['goi'], 'tb': C['thiet_bi'], 'cam': C['camera'], 'phi': chung['phi_hoa_mang'], 'online': chung['gia_chung']['Giảm thanh toán online'],
        'km': {'ma': KM['ma'], 'tu': KM['tu'], 'den': KM['den'], 'pt': KM['phan_tram'], 'th': KM['so_thang'], 'nhom': KM['nhom']},
        'p': [[d['slug'], d['ten'], d['mac_dinh'], [[v['nhan'], v['ten'], v['nhom'], v['gia']] for v in d.get('vung') or []], d.get('vung_mac_dinh', 0) if d.get('vung') else -1] for d in TINH],
        'g': {d['slug']: {n: [price(d, n, g['ma']) for g in C['goi']] for n in d['nhom']} for d in TINH}}
assert next(x for x in C['dong'] if x['id'] == 'wifi7')['phi'] == chung['phi_hoa_mang_wifi7']
assert next(x for x in C['dong'] if x['id'] == 'dn')['phi'] == chung['phi_hoa_mang_doanh_nghiep']
dls = rd('templates/tinh/dls.js'); share = dls[dls.index('  var TYPE'):dls.index('  function loadData')].replace('form-cop7', 'dko').rstrip('\n')
sha = rd('data/phuong.sha').strip(); assert re.fullmatch('[0-9a-f]{40}', sha)
J = rd(T + 'dko.js').replace('__DATA__', js(DATA)).replace('__PHUONG__', 'thaofptwifishop/fptwifishop-modules@%s/data/phuong/' % sha).replace('__CHUNG__', share).replace('__QR__', rd(T + 'qr-zalo.txt').strip())
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n' + rd(T + 'dko.css') + rd(T + 'own.css') + '</style>\n'
       + rd(T + 'dko.html').replace('{{IMG}}', info['SKY']['img'][0]) + '<script>\n' + J + '</script>\n')
os.makedirs('modules/dang-ky-online', exist_ok=True)
open('modules/dang-ky-online/tinh-chi-phi_copN.html', 'w', encoding='utf-8').write(out)
print('modules/dang-ky-online/tinh-chi-phi_copN.html', len(out.encode()))
