#!/usr/bin/env python3
"""Trang tim kiem /tim-kiem: python3 templates/tim-kiem/build.py -> modules/tim-kiem/tim-kiem_copN.html + head/tim-kiem.html
Du lieu tim: data/tim-kiem.json (tools/tim_kiem.py), trang tu tai tu jsDelivr @main nen co bai moi khong phai dan lai."""
import html, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
T = R / 'templates/tim-kiem'
E = lambda s: html.escape(s, quote=True)
HOT = ['Gói Sky', 'Camera', 'Truyền hình', 'Khuyến mãi', 'Đổi mật khẩu WiFi', 'Mạng chậm', 'Bình Dương']
nd = lambda i: ' ws1NoDelete' if i == 0 else ''
hot = ''.join('<a class="tks__chip ws1Link ws1adsitem%s" href="/tim-kiem?q=%s" data-value="%s">%s</a>' % (nd(i), E(x.replace(' ', '+')), E(x), E(x)) for i, x in enumerate(HOT))
body = (T / 'tim-kiem.html').read_text(encoding='utf-8').strip().replace('{{HOT}}', hot)
out = '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN"><style>%s</style>%s<script>%s</script>\n' % (
    (T / 'tim-kiem.css').read_text(encoding='utf-8').strip(), body, (T / 'tim-kiem.js').read_text(encoding='utf-8').strip())
(R / 'modules/tim-kiem').mkdir(exist_ok=True)
(R / 'modules/tim-kiem/tim-kiem_copN.html').write_text(out, encoding='utf-8')
G = {'@context': 'https://schema.org', '@type': 'SearchResultsPage', '@id': 'https://fptwifishop.vn/tim-kiem#webpage', 'url': 'https://fptwifishop.vn/tim-kiem', 'name': 'Tìm kiếm trên fptwifishop.vn', 'inLanguage': 'vi-VN'}
(R / 'head/tim-kiem.html').write_text('<script type="application/ld+json">' + json.dumps(G, ensure_ascii=False) + '</script>\n', encoding='utf-8')
print(len(out))
