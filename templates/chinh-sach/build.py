#!/usr/bin/env python3
"""Trang chinh sach: python3 templates/chinh-sach/build.py  ->  modules/<slug>/noi-dung_copN.html + head/<slug>.html
Chu o chinh-sach/<slug>.txt (cu phap nhu bai tin tuc: ## ### - 1. | | ! va [chu](/link), § = hotline). So tien lay tu data/chung.json, khong go tay.
Them trang: them file .txt + ten vao TRANG, roi them link o templates/chan-trang/build.py. Trang moi: data/ladypage.json (muc tao) -> __lp.tao."""
import html, json, os, re, sys
sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, 'tools'))
import gon, ngay  # noqa: E402
os.chdir(R)
TRANG = ['chinh-sach-bao-mat', 'chinh-sach-thanh-toan', 'chinh-sach-lap-dat-bao-hanh']
S = 'https://fptwifishop.vn'
C = json.load(open('data/chung.json', encoding='utf-8'))
d = lambda v: format(v, ',').replace(',', '.') + 'đ'
SO = {'PHI': C['phi_hoa_mang'], 'PHI_DN': C['phi_hoa_mang_doanh_nghiep'], 'PHI_WIFI7': C['phi_hoa_mang_wifi7'], 'ONLINE': C['gia_chung']['Giảm thanh toán online'],
      'DAY_LAN': C['gia_chung']['Dây LAN 1 mét'], 'CHUYEN_TU': C['gia_chung']['Chuyển địa điểm từ'], 'CHUYEN_DEN': C['gia_chung']['Chuyển địa điểm đến']}
nd = lambda i: '' if i else ' ws1NoDelete'
lien = lambda h: re.sub(r'(?<![\d/:])(1900 6600|0933 000 870)', lambda m: m[1].replace(' ', '&nbsp;'), h)  # phone numbers never break over two lines


def doc(slug):
    dau, _, than = open('chinh-sach/%s.txt' % slug, encoding='utf-8').read().partition('\n---\n')
    K = dict(re.match(r'([a-z]+):\s*(.+?)\s*$', l).groups() for l in dau.strip().split('\n'))
    than = re.sub(r'\{([A-Z_0-9]+)\}', lambda m: d(SO[m[1]]), than)
    return K, [l.strip() for l in than.split('\n') if l.strip()]


def t(x):
    h = gon.inline(x)
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a target="_blank" rel="nofollow noopener" href="\1"', h)
    return h.replace('<a ', '<a class="chs__link ws1Link" ').replace('<strong>', '<strong class="chs__b">')


def than(L):
    o, i, h2 = [], 0, 0
    while i < len(L):
        l = L[i]
        if l.startswith('## '):
            o.append('<h2 class="chs__h2%s ws1Name">%s</h2>' % ('' if h2 else ' chs__h2--first', t(l[3:])))
            h2 += 1
        elif l.startswith('### '):
            o.append('<h3 class="chs__h3 ws1Name">%s</h3>' % t(l[4:]))
        elif l.startswith('- ') or re.match(r'\d+\. ', l):
            so = l[0] != '-'
            j = i
            while j < len(L) and (re.match(r'\d+\. ', L[j]) if so else L[j].startswith('- ')):
                j += 1
            if so:
                o.append('<ol class="chs__list">' + ''.join('<li class="chs__step ws1adsitem%s"><span class="chs__num">%d</span><span class="chs__steptext allowedit">%s</span></li>' % (nd(k), k + 1, t(x.split('. ', 1)[1])) for k, x in enumerate(L[i:j])) + '</ol>')
            else:
                o.append('<ul class="chs__list">' + ''.join('<li class="chs__item ws1adsitem%s"><span class="chs__val allowedit">%s</span></li>' % (nd(k), t(x[2:])) for k, x in enumerate(L[i:j])) + '</ul>')
            i = j
            continue
        elif l.startswith('|'):
            j = i
            while j < len(L) and L[j].startswith('|'):
                j += 1
            H, *B = [gon.o_bang(x) for x in L[i:j]]
            assert all(len(r) == len(H) for r in B), 'bang lech cot: ' + l
            o.append('<table class="chs__table"><thead class="chs__thead"><tr class="chs__row">%s</tr></thead><tbody class="chs__tbody">%s</tbody></table>' % (
                ''.join('<th class="chs__th allowedit" scope="col">%s</th>' % t(x) for x in H),
                ''.join('<tr class="chs__row ws1adsitem%s">%s</tr>' % (nd(k), ''.join('<td class="chs__td%s allowedit">%s</td>' % ('' if c else ' chs__td--name', t(x)) for c, x in enumerate(r))) for k, r in enumerate(B))))
            i = j
            continue
        elif l.startswith('! '):
            o.append('<p class="chs__box allowedit"><strong class="chs__b">Lưu ý:</strong> %s</p>' % t(l[2:]))
        else:
            o.append('<p class="chs__p ws1Des allowedit">%s</p>' % t(l))
        i += 1
    return '\n'.join(o)


def trang(slug, TEN):
    K, L = doc(slug)
    h1 = L[0][2:]
    k = next(i for i, l in enumerate(L) if l.startswith('## '))
    css = re.sub(r'(^|,)\.chs', r'\1.w1-freecustom-copN .chs', open('templates/chinh-sach/chinh-sach.css', encoding='utf-8').read().strip(), flags=re.M).replace(' + .chs', ' + .chs')
    nav = ''.join('<li class="chs__navitem ws1adsitem%s"><a class="chs__navlink%s ws1Link" href="/%s"%s>%s</a></li>' % (nd(i), ' chs__navlink--on' if s == slug else '', s, ' aria-current="page"' if s == slug else '', TEN[s]) for i, s in enumerate(TRANG))
    H = C['hotline']
    tep = 'modules/%s/noi-dung_copN.html' % slug
    khung = '''<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN"><style>
%s
</style>
<div class="chs"><div class="chs__head"><div class="chs__container ws1DefaultWidth"><p class="chs__crumb"><a class="chs__home ws1Link" href="/">Trang chủ</a> / <span class="allowedit">%s</span></p><h1 class="chs__title ws1Name">%s</h1><p class="chs__lead ws1Des allowedit">%s</p><p class="chs__date">Cập nhật ngày __NGAY__</p></div></div>
<div class="chs__container chs__body ws1DefaultWidth"><nav class="chs__side" aria-label="Chính sách"><p class="chs__navname allowedit">Chính sách</p><ul class="chs__nav">%s</ul></nav>
<div class="chs__text">
%s
<div class="chs__contact"><p class="chs__ask ws1Name allowedit">Cần hỏi thêm?</p><p class="chs__asktext ws1Des allowedit">Đăng ký mới, hỏi giá: gọi hoặc nhắn Zalo %s, 7h – 23h tất cả các ngày. Đang dùng mạng FPT cần hỗ trợ: gọi %s hoặc mở ứng dụng Hi FPT.</p><div class="chs__acts"><a class="chs__act chs__act--main ws1Link" href="tel:%s">Gọi %s</a><a class="chs__act ws1Link" href="https://zalo.me/%s" target="_blank" rel="nofollow noopener">Nhắn Zalo</a></div></div>
</div></div></div>
'''
    khung = lien(khung % (css, TEN[slug], t(h1), t(' '.join(L[1:k])), nav, than(L[k:]), H['so'], C['khach_dang_dung']['tong_dai'], H['tel'], H['so'], H['tel']))
    chuan = lambda s: re.sub(r'Cập nhật ngày [\d/_NGAY]+', '', s)
    cu = ngay.doc(tep)
    m = re.search(r'Cập nhật ngày ([\d/]+)', cu)
    n = m[1] if m and ngay.loai(chuan(cu), chuan(khung)) != 'chu' else '/'.join(ngay.hom_nay().split('-')[::-1])
    os.makedirs(os.path.dirname(tep), exist_ok=True)
    open(tep, 'w', encoding='utf-8').write(khung.replace('__NGAY__', n))
    G = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': '%s/%s#webpage' % (S, slug), 'url': '%s/%s' % (S, slug), 'name': K['title'], 'description': K['desc'], 'inLanguage': 'vi-VN',
         'dateModified': '-'.join(n.split('/')[::-1]), 'isPartOf': {'@id': S + '/#website'}, 'publisher': {'@id': S + '/#organization'}}
    open('head/%s.html' % slug, 'w', encoding='utf-8').write('<script type="application/ld+json">' + json.dumps(G, ensure_ascii=False) + '</script>\n')
    print('/%s: %d ky tu, title %d, mo ta %d, cap nhat %s' % (slug, len(khung), len(K['title']), len(K['desc']), n))
    return {'url': slug, 'ten': K['ten'], 'title': K['title'], 'desc': K['desc'], 'img': K['img'], 'head': 'head/%s.html' % slug, 'khoi': [tep]}


def main():
    TEN = {s: doc(s)[0]['ten'] for s in TRANG}
    return {s: trang(s, TEN) for s in TRANG}


if __name__ == '__main__':
    main()
