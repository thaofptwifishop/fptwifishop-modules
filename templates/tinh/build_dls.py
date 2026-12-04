import json, html, os, sys

# python3 templates/tinh/build_dls.py data/tinh-<tinh>.json -> modules/lap-mang-fpt-<tinh>/m4-de-lai-so_copN.html
# Form "De lai so" (ws1GeneralForm). Danh sach phuong doc tu module bang gia (.lmt) tren cung trang.
E = html.escape
T = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding='utf-8'))
V = D.get('vung') or []
regions = ('<ul class="form-cop7__regions">%s</ul>' % ''.join(
    '<li class="form-cop7__region" data-code="%s" data-value="%s" role="button" tabindex="0">%s</li>' % (','.join(v['nhom']), E(v['ten']), E(v['nhan'])) for v in V)) if V else ''
body = open(os.path.join(T, 'dls.html'), encoding='utf-8').read().strip().replace('{{TEN}}', E(D['ten'])).replace('{{REGIONS}}', regions)
css = open(os.path.join(T, 'dls.css'), encoding='utf-8').read()
js = open(os.path.join(T, 'dls.js'), encoding='utf-8').read()
out = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
       '<style>\n' + css + '</style>\n' + body + '\n<script>\n' + js + '</script>\n')
dst = 'modules/lap-mang-fpt-%s/m4-de-lai-so_copN.html' % D['slug']
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w', encoding='utf-8').write(out)
print(dst, len(out))
