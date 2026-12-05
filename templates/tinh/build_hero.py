#!/usr/bin/env python3
# Usage: python3 templates/tinh/build_hero.py data/tinh-<tinh>.json
# -> modules/lap-mang-fpt-<slug>/m0-hero_copN.html + head/lap-mang-fpt-<slug>.html
# FAQPage is read from modules/lap-mang-fpt-<slug>/m3-seo_copN.html (.smseo__q / .smseo__a).
import html
import json
import os
import re
import sys

E = html.escape
T = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding='utf-8'))
H = D.get('hero', {})
slug = 'lap-mang-fpt-' + D['slug']
url = 'https://fptwifishop.vn/' + slug
name = 'Lắp mạng FPT ' + D.get('ten_ngan', D['ten'])


def money(n):
    return '{:,}'.format(n).replace(',', '.') + 'đ'


sky = [g['gia']['SKY'] for g in D['nhom'].values() if g['gia'].get('SKY')]
if not sky:
    sys.exit('no SKY price in data')

TT = D.get('thong_tin', {})
LAP = TT.get('lap') or ('trong_ngay' if TT.get('lap_trong_ngay', True) else 'hen_lich')
H1 = {'trong_ngay': ' – Có Mạng Ngay Trong Ngày', '24h': ' – Có Mạng Trong Ngày Hoặc 24 Giờ', 'hen_lich': ' – Giá Theo Phường, Đăng Ký Nhanh'}
hero = open(os.path.join(T, 'hero.html'), encoding='utf-8').read()
hero = (hero.replace('{{TAG}}', E(H.get('tag', 'Đăng ký Internet FPT • ' + D['ten'])))
        .replace('{{H1}}', E(H.get('h1', 'Lắp Mạng FPT ' + D.get('ten_ngan', D['ten']) + H1[LAP])))
        .replace('{{GIA}}', money(min(sky))))
left = re.findall(r'\{\{\w+\}\}', hero)
if left:
    sys.exit('placeholder left: ' + ', '.join(left))

if 'mo_ta' not in D or 'khu_vuc_schema' not in D:
    sys.exit('data needs "mo_ta" (= meta description) and "khu_vuc_schema" ({"@type": ..., "name": ...})')
graph = [{
    '@context': 'https://schema.org', '@type': 'Service', '@id': url + '#service',
    'name': name, 'serviceType': 'Internet cáp quang FTTH', 'url': url,
    'description': D['mo_ta'], 'provider': {'@id': 'https://fptwifishop.vn/#organization'},
    'areaServed': D['khu_vuc_schema'],
    'offers': {'@type': 'AggregateOffer', 'priceCurrency': 'VND', 'lowPrice': min(sky), 'highPrice': max(sky),
               'offerCount': len(sky),
               'description': 'Cước tháng gói Internet Sky theo khu vực phường, xã; phí hoà mạng 300.000đ, không đặt cọc'},
}, {
    '@context': 'https://schema.org', '@type': 'BreadcrumbList', '@id': url + '#breadcrumb',
    'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': 'https://fptwifishop.vn/'},
                        {'@type': 'ListItem', 'position': 2, 'name': name, 'item': url}],
}]
head = '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False) + '</script>\n'


def text(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


seo = os.path.join('modules', slug, 'm3-seo_copN.html')
faq = []
if os.path.exists(seo):
    s = open(seo, encoding='utf-8').read()
    faq = [(text(q), text(a)) for q, a in re.findall(
        r'<h\d class="smseo__q[^"]*">([\s\S]*?)</h\d>\s*<p class="smseo__a[^"]*">([\s\S]*?)</p>', s)]
if faq:
    head += '<script type="application/ld+json">' + json.dumps({
        '@context': 'https://schema.org', '@type': 'FAQPage', '@id': url + '#faq',
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq],
    }, ensure_ascii=False) + '</script>\n'
else:
    print('WARN no FAQ in', seo, '- head has no FAQPage')

dst = os.path.join('modules', slug, 'm0-hero_copN.html')
os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w', encoding='utf-8').write(hero)
open(os.path.join('head', slug + '.html'), 'w', encoding='utf-8').write(head)
print(dst, len(hero), '| head/%s.html' % slug, len(head), 'faq', len(faq), '| Sky', money(min(sky)), '-', money(max(sky)))
