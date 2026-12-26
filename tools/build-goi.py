#!/usr/bin/env python3
# All modules + head schema of a package landing page: python3 tools/build-goi.py <sky|meta|fgame|...>
#   text: templates/goi/<goi>.json   css/js: templates/goi/{dau-trang,so-sanh,ai-chon,hoi-dap}.*   calculator: build-goi-tinh-gia.py
# Tokens: [[MIN:<MA>]] [[MAX:<MA>]] = lowest/highest price over every price group of the 34 provinces, [[PHI]] [[BOX]] [[TEL]].
# Light styles every td/th (width 5rem, height 2rem, border, overflow auto) -> each cell class resets them.
# Promo line (.gskc__km): hidden by CSS, JS shows it only from tu to den (GMT+7), so it disappears by itself after den.
import glob, json, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0, os.path.join(R, 'tools')); sys.dont_write_bytecode = True
import ngay
rd = lambda p: open(p, encoding='utf-8').read()
K = json.loads(rd('templates/goi/%s.json' % sys.argv[1])); C = json.loads(rd('data/chung.json'))
G = [n['gia'] for f in sorted(glob.glob('data/tinh-*.json')) for n in json.loads(rd(f))['nhom'].values()]
S = 'https://fptwifishop.vn'; U = S + '/' + K['slug']; HL = C['hotline']; PHI = C['phi_hoa_mang']; ON = C['gia_chung']['Giảm thanh toán online']
KM = next(k for k in C['dot_khuyen_mai'] if k['ma'] == 'FTEL30')
KM_CHU = '<strong>Giảm 30% cước tháng 12/2026 và tháng 1/2027</strong> cho khách đăng ký mới gói Combo đến hết ' + '/'.join(KM['den'].split('-')[::-1]) + '. Đăng ký tháng 1 được giảm cước tháng 1.'
d = lambda v: format(v, ',').replace(',', '.') + 'đ'
N = ngay.Trang(f'head/{K["slug"]}.html')
tel = f'<a class="gskc__tel ws1Link" href="tel:{HL["tel"]}">{HL["so"]}</a>'
na = lambda i: ' ws1adsitem' + ('' if i else ' ws1NoDelete')


def mm(ma):
    v = [g[ma] for g in G if g.get(ma)]
    assert v, 'no price for ' + ma
    return max(min(v), K['san'].get(ma, 0)), max(v)


def t(s):
    s = re.sub(r'\[\[(MIN|MAX):([^\]]+)\]\]', lambda m: d(mm(m[2])[m[1] == 'MAX']), s)
    s = s.replace('[[PHI]]', d(PHI)).replace('[[BOX]]', d(C['gia_chung']['FPT Play Box'])).replace('[[TEL]]', tel)
    assert '[[' not in s, s
    return s


def wr(m, html):
    css = re.sub(r'^\.', '.w1-freecustom-copN .', rd(f'templates/goi/{m}.css').rstrip('\n'), flags=re.M)
    out = f'<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n{css}\n</style>\n{html}\n'
    if os.path.exists(f'templates/goi/{m}.js'):
        out += '<script>\n' + rd(f'templates/goi/{m}.js').replace('__TU__', KM['tu']).replace('__DEN__', KM['den']) + '</script>\n'
    f = f'modules/{K["slug"]}/{m}_copN.html'
    N.ghi(f, out); print(f, len(out.encode()))


# hero
A = K['anh']
wr('dau-trang', f'''<div class="gsky" role="main"><div class="gsky__container ws1DefaultWidth"><div class="gsky__main">
<div class="gsky__content">
<h1 class="gsky__title ws1Name">{K['h1']}</h1>
<p class="gsky__desc ws1Des">{t(K['mo_dau'])}</p>
<p class="gsky__price"><span class="gsky__num allowedit">{'' if K.get('gia_chu') else 'Từ '}{d(mm(K['vi_du'])[0])}</span>/tháng{K.get('gia_chu') or ', tuỳ khu vực'}</p>
<ul class="gsky__list">
''' + ''.join(f'<li class="gsky__item{na(i)}"><span class="gsky__text allowedit">{t(x)}</span></li>\n' for i, x in enumerate(K['y_chinh'])) + f'''</ul>
<div class="gsky__cta"><a class="gsky__btn gsky-go ws1Link" href="#tinh-gia">Tính giá &amp; đăng ký</a><a class="gsky__btn gsky__btn--line ws1Link" href="tel:{HL['tel']}">Gọi {HL['so']}</a></div>
</div>
<div class="gsky__media"><figure class="gsky__pic ws1Img" data-name="img" style="background-image:url('{A[0]}')"><img class="gsky__img" src="{A[0]}" alt="{A[1]}" width="{A[2]}" height="{A[3]}" fetchpriority="high"></figure>
<p class="gsky__cap allowedit">{A[4]}</p></div>
</div></div></div>''')

# compare tables
HEAD = ['Phiên bản', 'Thiết bị WiFi 6', 'Hợp với', 'Cách trả cước', 'Giá mỗi tháng']


def bang(rows, dv, HEAD=HEAD):
    o = '<table class="gskc__table"><thead class="gskc__thead"><tr class="gskc__hrow">' + ''.join(
        f'<th class="gskc__th allowedit" scope="col">{h}</th>' for h in HEAD) + '<th class="gskc__th" scope="col"><span class="gskc__sr">Chọn gói</span></th></tr></thead>\n<tbody class="gskc__tbody">\n'
    cell = lambda k, v: f'<td class="gskc__td"><span class="gskc__label allowedit">{HEAD[k]}</span><span class="gskc__val allowedit">{v}</span></td>'
    for i, (ma, ten, tb, nha, tra, *url) in enumerate(rows):
        gia, nut = 'Gọi báo giá', f'<a class="gskc__btn ws1Link" href="tel:{HL["tel"]}" aria-label="Gọi hỏi giá gói {ten}">Gọi hỏi giá</a>'  # empty code = no price in data
        if ma:
            lo, hi = mm(ma); gia = d(lo) if lo == hi else f'{d(lo)} – {d(hi)}'
            nut = f'<a class="gskc__btn ws1Link" href="#tinh-gia" data-code="{dv}" data-value="{ma}" aria-label="Tính giá gói {ten}">Tính giá</a>'
        if url:  # 6th item = package sold on another page: link there instead of picking it in the calculator
            nut = f'<a class="gskc__btn ws1Link" href="{url[0]}" aria-label="Xem gói {ten}">Xem gói</a>'
        o += (f'<tr class="gskc__row{na(i)}"><th class="gskc__name" scope="row"><span class="gskc__ten allowedit">{ten}</span></th>'
              + cell(1, tb) + cell(2, nha) + cell(3, tra)
              + f'<td class="gskc__td"><span class="gskc__label allowedit">{HEAD[4]}</span><span class="gskc__gia allowedit">{gia}</span></td>'
              + f'<td class="gskc__act">{nut}</td></tr>\n')
    return o + '</tbody></table>'


h = '<div class="gskc"><div class="gskc__container ws1DefaultWidth">\n'
for i, x in enumerate(K['so_sanh']):
    h += (f'<h2 class="gskc__title{" gskc__title--two" if i else ""} ws1Name">{x["h2"]}</h2>\n<p class="gskc__desc ws1Des">{t(x["mo_ta"])}</p>\n'
          + (f'<p class="gskc__km allowedit">{KM_CHU}</p>\n' if x.get('km') else '') + bang(x['goi'], x['dv'], x.get('head', HEAD)) + f'\n<p class="gskc__note allowedit">{t(x["ghi_chu"])}</p>\n')
wr('so-sanh', h + '</div></div>')

# who should pick it + first payment
Y = K['ai_chon']; V = K.get('gia_vi_du') or mm(K['vi_du'])[0]
TRA = [('Trả sau', d(PHI), f'Chỉ đóng phí hoà mạng. Trả online giảm {d(ON)}. Cước tháng đầu đóng trước ngày 12 của tháng sau.')]
TRA += [(f'Trả trước {m} tháng', d(PHI + V * m), f'{m} tháng cước {d(V * m)} + phí hoà mạng {d(PHI)}.' + ((' Được dùng 13 tháng.' if K.get('khong_camera') else ' Được dùng 13 tháng, chọn nhận thêm 1 camera nếu cần.') if m == 12 else '')) for m in (3, 6, 12)]
H2 = ['Cách trả cước', 'Đóng khi lắp xong', 'Gồm']
hop = ''.join(f'<li class="gskn__item{na(i)}"><span class="gskn__text allowedit">{x}</span></li>' for i, x in enumerate(Y['hop']))
khac = ''.join(f'<li class="gskn__item{na(i)}"><span class="gskn__text allowedit">{a} </span><a class="gskn__link ws1Link" href="{u}">{x}</a><span class="gskn__text allowedit">, {b}</span></li>' for i, (a, u, x, b) in enumerate(Y['khac']))
rows = ''.join(f'<tr class="gskn__row{na(i)}"><th class="gskn__name" scope="row"><span class="gskn__ten allowedit">{a}</span></th><td class="gskn__td"><span class="gskn__label allowedit">{H2[1]}</span><span class="gskn__gia allowedit">{b}</span></td><td class="gskn__td"><span class="gskn__val allowedit">{c}</span></td></tr>\n' for i, (a, b, c) in enumerate(TRA))
wr('ai-chon', f'''<div class="gskn"><div class="gskn__container ws1DefaultWidth">
<h2 class="gskn__title ws1Name">{Y['h2']}</h2>
<div class="gskn__cols">
<div class="gskn__col"><h3 class="gskn__sub ws1Name">Gói {K['ten']} hợp với</h3><ul class="gskn__list">{hop}</ul></div>
<div class="gskn__col"><h3 class="gskn__sub ws1Name">Nên xem gói khác nếu</h3><ul class="gskn__list">{khac}</ul></div>
</div>
<h2 class="gskn__title gskn__title--two ws1Name">Lắp gói {K['ten']} đóng bao nhiêu tiền?</h2>
<p class="gskn__desc ws1Des">Ví dụ gói {K.get('ten_vi_du') or K['ten']} {d(V)}/tháng. Phí hoà mạng {d(PHI)} đóng 1 lần, miễn phí công lắp, không đặt cọc.</p>
<table class="gskn__table"><thead class="gskn__thead"><tr class="gskn__hrow">{''.join(f'<th class="gskn__th allowedit" scope="col">{x}</th>' for x in H2)}</tr></thead>
<tbody class="gskn__tbody">
{rows}</tbody></table>
<p class="gskn__note allowedit">{t(Y['ghi_chu'])}</p>
</div></div>''')

# FAQ
FAQ = [(q, t(a)) for q, a in K['hoi_dap']]
items = '\n'.join(f'<details class="gskh__item{na(i)}"{"" if i else " open"}><summary class="gskh__q"><h3 class="gskh__h ws1Name">{q}</h3><span class="gskh__mark"></span></summary><p class="gskh__a ws1Des">{a}</p></details>' for i, (q, a) in enumerate(FAQ))
wr('hoi-dap', f'''<div class="gskh"><div class="gskh__container ws1DefaultWidth"><div class="gskh__inner">
<h2 class="gskh__title ws1Name">Hỏi đáp về gói {K['ten']} FPT</h2>
<div class="gskh__list">
{items}
</div>
<div class="gskh__cta"><p class="gskh__ask allowedit">Chưa biết nhà mình hợp gói nào?</p><div class="gskh__btns"><a class="gskh__btn ws1Link" href="tel:{HL['tel']}">Gọi {HL['so']}</a><a class="gskh__btn gskh__btn--line ws1Link" href="https://zalo.me/{HL['tel']}" target="_blank" rel="nofollow noopener">Nhắn Zalo</a></div></div>
</div></div></div>''')

# head (BreadcrumbList is left out: Light prints its own on every page)
DES = t(K['desc']); ORG = {'@type': 'Organization', 'name': 'FPT WiFi Shop', 'url': S}
ld = {'@context': 'https://schema.org', '@graph': [
 {'@type': 'WebPage', '@id': U + '#webpage', 'url': U, 'name': K['title'], 'description': DES, 'inLanguage': 'vi-VN', 'primaryImageOfPage': S + A[0], 'dateModified': 'NGAY', 'publisher': ORG},
 {'@type': 'Service', '@id': U + '#service', 'name': f'Gói {K["ten"]} FPT', 'serviceType': 'Internet cáp quang', 'areaServed': {'@type': 'Country', 'name': 'Việt Nam'}, 'provider': dict(ORG, telephone='+84933000870'),
  'offers': [{'@type': 'AggregateOffer', 'name': 'Gói ' + n, 'lowPrice': str(mm(k)[0]), 'highPrice': str(mm(k)[1]), 'priceCurrency': 'VND', 'url': U} for k, n in K['ten_goi'].items()]},
 {'@type': 'FAQPage', '@id': U + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}
TG = f'modules/{K["slug"]}/tinh-gia_copN.html'; cu = ngay.doc(TG)
subprocess.run([sys.executable, 'tools/build-goi-tinh-gia.py', K['slug'], *K['tinh_gia']], check=True)
N.xem(TG, cu, ngay.doc(TG))
N.ghi_head('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')
print(len(K['title']), K['title']); print(len(DES), DES)
