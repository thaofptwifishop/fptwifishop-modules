#!/usr/bin/env python3
# Build the slim price calculator for one landing page: python3 tools/build-goi-tinh-gia.py <page-slug> <dong[,dong]> "<Ten goi>" [tri]
#   several lines (sky,meta,fgame) = one more row of buttons to pick the line
#   e.g. python3 tools/build-goi-tinh-gia.py goi-sky-fpt sky "gói Sky FPT"  -> modules/<page-slug>/tinh-gia_copN.html
# Shares data, price rules and ward search with /dang-ky-online (templates/dang-ky-online, build-dang-ky-online.py).
import contextlib, io, os, re, runpy, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
page, line, ten = sys.argv[1:4]; lines = line.split(',')  # 4th arg 'tri' = also offer the Triple (camera) packages
keep = {p: open(p, encoding='utf-8').read() for p in ['modules/dang-ky-online/tinh-chi-phi_copN.html']}
with contextlib.redirect_stdout(io.StringIO()):
    B = runpy.run_path('tools/build-dang-ky-online.py')
for p, t in keep.items():
    open(p, 'w', encoding='utf-8').write(t)
rd, js, A = B['rd'], B['js'], B['DATA']
dv = {'net': 'Chỉ Internet', 'tv': 'Internet + truyền hình FPT Play V.VIP'}
if sys.argv[4:] == ['tri']:
    dv['tri'] = 'Internet + truyền hình + 1 camera'
ix = [i for i, g in enumerate(A['goi']) if g['d'] in lines and g['s'] in dv]
assert ix and set(lines) <= {d['id'] for d in A['dong']}, line
wifi = lambda g: ' + '.join(re.sub(r' Wi-Fi [67]$', '', A['tb'][t][0]) for t in g['tb'] if t.startswith(('M', 'AP'))) + ' WiFi ' + ('7' if g['d'] == 'wifi7' else '6')
D = {'src': 'Trang ' + ten, 'dong': [d for x in lines for d in A['dong'] if d['id'] == x], 'dv': dv, 'phi': A['phi'], 'online': A['online'],
     'goi': [dict(ma=g['ma'], d=g['d'], s=g['s'], v=g['v'], h=g['h'], w=wifi(g), ten=g['ten']) for g in (A['goi'][i] for i in ix)],
     'km': {**A['km'], 'nhom': {n: [m for m in l if m in {A['goi'][i]['ma'] for i in ix}] for n, l in A['km']['nhom'].items()}},
     'p': A['p'], 'g': {s: {n: [v[i] for i in ix] for n, v in x.items()} for s, x in A['g'].items()}}
src = rd('templates/dang-ky-online/dko.js')
FN = ('q fmt two dmy iso today parse html show find dong prov codesOf price sold promo camOf kmMonths offOf kmDays label fix row step quote place opts '
      'loadWards useWards needWards listWards fillWards fillProv setRegion setProv setWard shut').split()


def fn(n):
    m = re.search(r'^  function %s\(.*?(?=^  function |^  window\.|^  var )' % n, src, re.S | re.M)
    assert m, n
    return m.group(0)


ren = lambda t: re.sub(r'\bdko(?=__|-|\b)', 'tgoi', t)
J = (rd('templates/goi/tinh-gia.js').replace('__CHUNG__', ren(B['share'])).replace('__DKO__', ren(''.join(fn(n) for n in FN)).rstrip('\n'))
     .replace('__PHUONG__', 'thaofptwifishop/fptwifishop-modules@%s/data/phuong/' % B['sha']).replace('__DATA__', js(D)))
H = rd('templates/goi/tinh-gia.html').replace('{{TEN}}', ten).replace('{{DONG}}', '<p class="tgoi__label allowedit">Gói cước</p><div class="tgoi__opts tgoi-line-list"></div>\n' if lines[1:] else '')
for a, b in (('/*DONG_VE*/', "    html(q(root, '.tgoi-line-list'), opts(D.dong.map(function (x) { return [x.id, esc(x.ten + ' - ' + x.tag)]; }), 'tgoi__opt', 'dong', st.d));\n"), ('/*DONG_K*/', "'dong', "), ('/*DONG_BAM*/', " else if (k === 'dong') { st.d = v; }")):
    J = J.replace(a, b if lines[1:] else '')
if not any(re.search(r' F[123]( |$)', g['ma']) for g in D['goi']):
    H = H.replace(' Bản F1, F2, F3 không áp dụng trả sau.', '')
used = set(re.findall(r'tgoi(?:__[a-z0-9-]+)?', H + J))
used |= {'tgoi__row--good', 'tgoi__row--total'}
css = []
for l in ren(rd('templates/dang-ky-online/dko.css')).split('\n'):
    m = re.match(r'\.w1-freecustom-copN \.([\w-]+)', l)
    if not m or m.group(1) in used or m.group(1).split('--')[0] in used and '--js' in m.group(1):
        css.append(l)
css = re.sub(r'@media[^{]*\{\n\}\n?', '', '\n'.join(css)).rstrip('\n') + '\n' + rd('templates/goi/tinh-gia.css')
out = '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n' + css + '</style>\n' + H + '<script>\n' + J + '</script>\n'
assert 'dko' not in out.replace('html2canvas', ''), re.findall(r'.{30}dko.{30}', out)[:3]
os.makedirs('modules/' + page, exist_ok=True)
f = 'modules/%s/tinh-gia_copN.html' % page
open(f, 'w', encoding='utf-8').write(out)
print(f, len(out.encode()))
