#!/usr/bin/env python3
# Library: compact landing page text (ladypage/<slug>.txt) -> blocks in modules/<slug>/ + head/<slug>.html. Used by tools/lp.py; syntax: LADYPAGE.md.
# CSS/JS of each block: templates/goi/<block>.css|js (look approved by Thao on /goi-sky-fpt, 24/12/2026).
# Light styles every td/th (width 5rem, height 2rem, border, overflow auto) -> each cell class resets them.
# Promo line (.gskc__km): hidden by CSS, JS shows it only from tu to den (GMT+7), so it disappears by itself after den.
import glob
import html
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gon  # noqa: E402
import ngay  # noqa: E402
from diem_giao_dich import BAN_DO  # noqa: E402

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 'https://fptwifishop.vn'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
C = json.loads(rd('data/chung.json'))
_g = json.loads(rd('templates/dang-ky-online/goi.json'))
GOI, DONG = _g['goi'], {x['id']: x for x in _g['dong']}
CO_DINH = {x['ma']: x['gia'] for c in json.loads(rd('templates/tinh/cards.json'))['sec'] for x in c['the'] if x.get('gia')}  # one price nationwide (business packages)
G = [(os.path.basename(f)[5:-5], g, n['gia']) for f in sorted(glob.glob(os.path.join(R, 'data/tinh-*.json'))) for g, n in json.loads(rd(f))['nhom'].items()]
HL, PHI, ON = C['hotline'], C['phi_hoa_mang'], C['gia_chung']['Giảm thanh toán online']
KM = next(k for k in C['dot_khuyen_mai'] if k['ma'] == 'FTEL30')
KM_CHU = '<strong>Giảm 30% cước tháng 12/2026 và tháng 1/2027</strong> cho khách đăng ký mới gói Combo đến hết ' + '/'.join(KM['den'].split('-')[::-1]) + '. Đăng ký tháng 1 được giảm cước tháng 1.'
LOAI = ('tinh-gia', 'so-sanh', 'ai-chon', 'dong-tien', 'buoc', 'the', 'chu', 'hoi-dap', 'tep', 'diem-giao-dich')
DAU_BAI = ('url', 'title', 'desc', 'kw', 'img', 'dich-vu', 'ads')
d = lambda v: format(v, ',').replace(',', '.') + 'đ'
na = lambda i: ' ws1adsitem' + ('' if i else ' ws1NoDelete')


class Loi(ValueError):
    pass


def doc(txt):
    """-> {meta, hero lines, blocks [(kind, args, lines)]}; Loi lists every wrong line"""
    hong, K, khoi = [], {'khoi': []}, None
    dau, _, than = txt.partition('\n---\n')
    for i, l in enumerate(dau.split('\n'), 1):
        if not l.strip():
            continue
        m = re.match(r'([a-z-]+):\s*(.+?)\s*$', l)
        if not m or m.group(1) not in DAU_BAI:
            hong.append('dong %d: dau bai chi gom %s: %s' % (i, ', '.join(DAU_BAI), l[:60]))
        else:
            K[m.group(1)] = m.group(2)
    n0 = dau.count('\n') + 2
    khoi = ['dau-trang', '', []]
    K['khoi'].append(khoi)
    for i, l in enumerate(than.split('\n'), n0 + 1):
        m = re.match(r'==\s*([a-z-]+)\s*(.*?)\s*$', l)
        if m:
            if m.group(1) not in LOAI:
                hong.append('dong %d: khong co khoi "%s" (co: %s)' % (i, m.group(1), ', '.join(LOAI)))
            khoi = [m.group(1), m.group(2), []]
            K['khoi'].append(khoi)
        elif l.strip():
            khoi[2].append((i, gon.chuan(l)))
    for k in ('url', 'title', 'desc', 'kw', 'img'):
        if k not in K:
            hong.append('thieu dong %s:' % k)
    for _, _, L in K['khoi']:
        for i, l in L:
            for e in gon.soi([re.sub(r'\{(?:MIN|MAX|PHI):[^}]+\}|\{(?:PHI|BOX|KM|SO|NGAY)\}', 'x', re.sub(r'^(#{1,3}) ', '## ', l))]):
                hong.append('dong %d: %s' % (i, e))
    if hong:
        raise Loi('\n'.join(hong))
    return K


class Trang:
    def __init__(s, txt, ghi=True):
        s.K = K = doc(txt)
        s.slug, s.ghi, s.ra = K['url'].strip('/'), ghi, {}
        s.U = S + '/' + s.slug
        m = re.match(r'(\S+) (\d+)x(\d+)\s*\|\s*([^|]+?)\s*(?:\|\s*(.+?)\s*)?$', K['img'])
        if not m:
            raise Loi('img: /Files/224/x.jpg 1536x1024 | alt | chu thich')
        s.anh = m.groups()
        s.goi, s.faq, s.co = {}, [], set()
        s.N = ngay.Trang('head/%s.html' % s.slug)

    # prices and inline text ------------------------------------------------
    def mm(s, ma):
        v = [g[ma] for _, _, g in G if g.get(ma)] or [x[ma] for x in (CO_DINH, C['gia_chung']) if isinstance(x.get(ma), int)][:1]
        if not v:
            raise Loi('khong co gia nao cho ma goi "%s"' % ma)
        return max(min(v), C['gia_san'].get(ma, 0)), max(v)

    def gia(s, a):
        ma, _, noi = a.partition('@')
        t, _, g = noi.partition('/')
        if t == 'chung':
            m = re.fullmatch(r'(.+?) x(\d+)', ma)  # {GIA:Giga Multi x6@chung} = 6 months
            return d(C['gia_chung'][m[1]] * int(m[2]) if m else C['gia_chung'][ma])
        D = json.loads(rd('data/tinh-%s.json' % t))
        v = D['nhom'][g or D['mac_dinh']]['gia'].get(ma)
        if not v:
            raise Loi('khong co gia %s' % a)
        return d(v)

    @staticmethod
    def luat(ma):
        """-> (set-up fee, ways to pay, free camera when paying 12 months): same rules as payOf, quote, camOf in dko.js"""
        g = next((g for g in GOI if g['ma'] == ma), {})
        tra = [3, 6, 12] if re.search(r' F[123]( |$)', ma) else [0, 6, 12] if re.search(r'BIZ|LUX', ma, re.I) else [0, 3, 6, 12]
        return DONG.get(g.get('d'), {}).get('phi') or PHI, tra, bool(g.get('cam'))

    def so(s, t):
        t = re.sub(r'\{(MIN|MAX):([^}]+)\}', lambda m: d(s.mm(m[2])[m[1] == 'MAX']), t)
        t = re.sub(r'\{GIA:([^}]+)\}', lambda m: s.gia(m[1]), t)
        t = re.sub(r'\{PHI:([^}]+)\}', lambda m: d(s.luat(m[1])[0]), t)
        return t.replace('{PHI}', d(PHI)).replace('{BOX}', d(C['gia_chung']['FPT Play Box']))

    def t(s, x, lop='gskc__tel'):
        """compact inline text -> html, links carry the class of the block"""
        return re.sub(r'<a href="', '<a class="%s ws1Link" href="' % lop, gon.inline(s.so(x)))

    def tron(s, x):
        return html.unescape(re.sub(r'<[^>]+>', '', s.t(x)))

    # one block -> file -----------------------------------------------------
    def wr(s, ten, css, than, js=None):
        f = ten
        k = 2
        while f in s.ra:
            f = '%s-%d' % (ten, k)
            k += 1
        c = '\n'.join(re.sub(r'^\.', '.w1-freecustom-copN .', rd('templates/goi/%s.css' % x).rstrip('\n'), flags=re.M) for x in css.split())
        out = '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n%s\n</style>\n%s\n' % (c, than)
        if js:
            out += '<script>\n' + rd('templates/goi/%s.js' % js).replace('__TU__', KM['tu']).replace('__DEN__', KM['den']).replace('__BAN_DO__', BAN_DO).replace('/*DONG*/', "\n    pick(t, 'dong', b.getAttribute('data-line'));" if s.nhieu_dong() else '') + '</script>\n'
        s.ra[f] = out

    def dung(s):
        """build every block, then the head; returns {file name: html}"""
        ks = s.K['khoi']
        i = 0
        while i < len(ks):
            loai, ts, L = ks[i]
            sau = ks[i + 1] if i + 1 < len(ks) else None
            if loai == 'ai-chon' and sau and sau[0] == 'dong-tien':
                s.ai_chon(L, sau)
                i += 1
            elif loai == 'dong-tien':
                s.ai_chon(None, ks[i])
            else:
                {'dau-trang': s.dau_trang, 'tinh-gia': s.tinh_gia, 'so-sanh': s.so_sanh, 'ai-chon': s.ai_chon_, 'buoc': s.buoc, 'the': s.the, 'chu': s.chu, 'hoi-dap': s.hoi_dap, 'tep': s.tep, 'diem-giao-dich': s.diem_giao_dich}[loai](ts, L)
            i += 1
        s.head()
        if s.ghi:
            s.luu()
        return s.ra

    def dau_trang(s, ts, L):
        h1 = [l[2:] for _, l in L if l.startswith('# ')]
        gia = [l[4:].strip() for _, l in L if l.startswith('gia:')]
        nut = [l[4:].strip() for _, l in L if l.startswith('nut:')]
        y = [l[2:] for _, l in L if l.startswith('- ')]
        mo = [l for _, l in L if not re.match(r'# |gia:|nut:|- ', l)]
        if len(h1) != 1 or not mo:
            raise Loi('dau trang: can dung 1 dong "# H1" va doan mo dau')
        if len(y) > 4:
            raise Loi('dau trang: toi da 4 gach dau dong')
        co_tinh = any(k[0] == 'tinh-gia' for k in s.K['khoi'])
        chu, _, dich = (nut[0] if nut else 'Tính giá & đăng ký -> #tinh-gia' if co_tinh else 'Đăng ký online -> /dang-ky-online').partition(' -> ')
        if dich.startswith('#') and not co_tinh and not (dich == '#danh-sach' and any(k[0] == 'diem-giao-dich' for k in s.K['khoi'])) and not s.neo_tep(dich):
            raise Loi('nut "%s" tro toi %s ma trang khong co khoi tinh-gia' % (chu, dich))
        g = ''
        if gia:
            ma, _, duoi = (x.strip() for x in gia[0].partition('|'))
            tu, ma = ('' if ma.startswith('=') else 'Từ '), ma.lstrip('= ')
            s.co.add(ma)
            g = '<p class="gsky__price"><span class="gsky__num allowedit">%s%s</span>/tháng%s</p>\n' % (tu, d(s.mm(ma)[0]), ', ' + duoi if duoi else '')
        a = s.anh
        lst = ''.join('<li class="gsky__item%s"><span class="gsky__text allowedit">%s</span></li>\n' % (na(i), s.t(x)) for i, x in enumerate(y))
        go = ' gsky-go' if dich == '#tinh-gia' else ''
        s.wr('dau-trang', 'dau-trang', '''<div class="gsky" role="main"><div class="gsky__container ws1DefaultWidth"><div class="gsky__main">
<div class="gsky__content">
<h1 class="gsky__title ws1Name">%s</h1>
<p class="gsky__desc ws1Des">%s</p>
%s%s<div class="gsky__cta"><a class="gsky__btn%s ws1Link" href="%s">%s</a><a class="gsky__btn gsky__btn--line ws1Link" href="tel:%s">Gọi %s</a></div>
</div>
<div class="gsky__media"><figure class="gsky__pic ws1Img" data-name="img" style="background-image:url('%s')"><img class="gsky__img" src="%s" alt="%s" width="%s" height="%s" fetchpriority="high"></figure>
%s</div>
</div></div></div>''' % (s.t(h1[0]), s.t(' '.join(mo)), g, '<ul class="gsky__list">\n%s</ul>\n' % lst if y else '', go, dich, html.escape(chu, quote=False), HL['tel'], HL['so'],
                         a[0], a[0], html.escape(a[3]), a[1], a[2], '<p class="gsky__cap allowedit">%s</p>' % s.t(a[4]) if a[4] else ''), 'dau-trang')

    def tinh_gia(s, ts, L):
        dong, _, ten = (x.strip() for x in ts.partition('|'))
        o = dong.split()
        if not o or not ten:
            raise Loi('== tinh-gia <sky|meta|fgame|giga|wifi7> [tri] | gói Sky FPT')
        f = 'modules/%s/tinh-gia_copN.html' % s.slug
        cu = ngay.doc(f)
        r = subprocess.run([sys.executable, 'tools/build-goi-tinh-gia.py', s.slug, o[0], ten, *o[1:]], capture_output=True, text=True, cwd=R)
        if r.returncode:
            raise Loi('tinh-gia: ' + r.stderr.strip().split('\n')[-1])
        s.ra['tinh-gia'] = ngay.doc(f)
        open(f, 'w', encoding='utf-8').write(cu) if cu else os.remove(f)

    def tinh_duoc(s):
        """package codes the calculator of this page can pick"""
        o = next((k[1].partition('|')[0].split() for k in s.K['khoi'] if k[0] == 'tinh-gia'), [''])
        return {g['ma'] for g in GOI if g['d'] in o[0].split(',') and g['s'] in ('net', 'tv', *o[1:])}

    def nhieu_dong(s):
        """calculator with several package lines: "Tinh gia" must pick the line first"""
        return any(k[0] == 'tinh-gia' and ',' in k[1].partition('|')[0] for k in s.K['khoi'])

    def bang(s, rows):
        HEAD = rows[0]
        if not re.search(r'giá', HEAD[-1], re.I):
            HEAD = HEAD + ['Giá mỗi tháng']
        o = '<table class="gskc__table"><thead class="gskc__thead"><tr class="gskc__hrow">' + ''.join(
            '<th class="gskc__th allowedit" scope="col">%s</th>' % h for h in HEAD) + '<th class="gskc__th" scope="col"><span class="gskc__sr">Chọn gói</span></th></tr></thead>\n<tbody class="gskc__tbody">\n'
        for i, r in enumerate(rows[1:]):
            m = re.match(r'(.+?)\s*=\s*(.+?)(?:\s*->\s*(\S+))?$', r[0])
            if not m or len(r) != len(HEAD) - 1:
                raise Loi('bang goi: moi dong "| MA GOI = Ten hien | ... |" du %d cot (gia tu dien): %s' % (len(HEAD) - 1, ' | '.join(r)))
            ma, ten, url = m.groups()
            gia, nut = 'Gọi báo giá', '<a class="gskc__btn ws1Link" href="tel:%s" aria-label="Gọi hỏi giá gói %s">Gọi hỏi giá</a>' % (HL['tel'], ten)
            if ma != '-':
                lo, hi = s.mm(ma)
                gia = d(lo) if lo == hi else '%s – %s' % (d(lo), d(hi))
                if ma in s.tinh_duoc():
                    dv = 'tri' if ma.startswith('TRIPLE') else 'tv' if ma.startswith('COMBO') else 'net'
                    dong = next((v for k, v in (('SPEEDX', 'wifi7'), ('SKY', 'sky'), ('META', 'meta'), ('FGAME', 'fgame'), ('GIGA', 'giga')) if k in ma.upper()), 'dn')
                    nut = '<a class="gskc__btn ws1Link" href="#tinh-gia" data-code="%s" data-value="%s"%s aria-label="Tính giá gói %s">Tính giá</a>' % (dv, ma, ' data-line="%s"' % dong if s.nhieu_dong() else '', ten)
                else:
                    chon = '?goi=' + re.sub(r'[^a-z0-9]+', '-', ma.lower()).strip('-') if ma in {g['ma'] for g in GOI} else ''  # same rule as slug() in dls.js
                    nut = '<a class="gskc__btn ws1Link" href="/dang-ky-online%s" aria-label="Đăng ký gói %s">Đăng ký</a>' % (chon, ten)
                if not url:
                    them = ' - V.VIP' if ma.endswith('V.VIP') and 'V.VIP' not in ten else ' An Tâm 7' if 'AN TAM 7' in ma and 'An Tâm' not in ten else ''
                    s.goi.setdefault(ma, ten + them)
            if url:
                nut = '<a class="gskc__btn ws1Link" href="%s" aria-label="Xem gói %s">Xem gói</a>' % (url, ten)
            o += '<tr class="gskc__row%s"><th class="gskc__name" scope="row"><span class="gskc__ten allowedit">%s</span></th>' % (na(i), ten)
            o += ''.join('<td class="gskc__td"><span class="gskc__label allowedit">%s</span><span class="gskc__val allowedit">%s</span></td>' % (HEAD[k + 1], s.t(v)) for k, v in enumerate(r[1:]))
            o += '<td class="gskc__td"><span class="gskc__label allowedit">%s</span><span class="gskc__gia allowedit">%s</span></td><td class="gskc__act">%s</td></tr>\n' % (HEAD[-1], gia, nut)
        return o + '</tbody></table>'

    @staticmethod
    def cat(L, dau='## '):
        """lines -> [[title, lines]]"""
        ra = []
        for i, l in L:
            if l.startswith(dau):
                ra.append([l[len(dau):], []])
            elif not ra:
                raise Loi('dong %d: phai mo dau bang "%s": %s' % (i, dau.strip(), l[:60]))
            else:
                ra[-1][1].append((i, l))
        return ra

    def so_sanh(s, ts, L):
        h = '<div class="gskc"><div class="gskc__container ws1DefaultWidth">\n'
        for i, (h2, X) in enumerate(s.cat(L)):
            X = [l for _, l in X]
            k = [j for j, l in enumerate(X) if l.startswith('|')]
            if not k:
                raise Loi('so-sanh "%s": thieu bang goi' % h2)
            rows = [gon.o_bang(l) for l in X[k[0]:k[-1] + 1] if not re.fullmatch(r'[|\s:-]+', l)]
            truoc, sau = [l for l in X[:k[0]] if l != '{KM}'], X[k[-1] + 1:]
            h += ('<h2 class="gskc__title%s ws1Name">%s</h2>\n' % (' gskc__title--two' if i else '', s.t(h2))
                  + ('<p class="gskc__desc ws1Des">%s</p>\n' % s.t(' '.join(truoc)) if truoc else '')
                  + ('<p class="gskc__km allowedit">%s</p>\n' % KM_CHU if '{KM}' in X[:k[0]] else '') + s.bang(rows) + '\n'
                  + ('<p class="gskc__note allowedit">%s</p>\n' % s.t(' '.join(sau)) if sau else ''))
        s.wr('so-sanh', 'so-sanh', h + '</div></div>', 'so-sanh')

    def muc(s, i, x):
        """list item; the link is split out so Light can edit it"""
        m = re.match(r'(.*?)\[([^\]]+)\]\(([^)]+)\)(.*)$', x)
        if not m:
            return '<li class="gskn__item%s"><span class="gskn__text allowedit">%s</span></li>' % (na(i), s.t(x, 'gskn__link'))
        a, c, u, b = m.groups()
        return '<li class="gskn__item%s"><span class="gskn__text allowedit">%s </span><a class="gskn__link ws1Link" href="%s">%s</a>%s</li>' % (
            na(i), s.t(a), u, c, '<span class="gskn__text allowedit">%s</span>' % s.t(b, 'gskn__link') if b else '')

    def ai_chon(s, L, tien):
        h = '<div class="gskn"><div class="gskn__container ws1DefaultWidth">\n'
        ghi = ''
        if L is not None:
            (h2, X), = s.cat(L)
            cot = s.cat(X, '### ')
            if len(cot) != 2:
                raise Loi('ai-chon "%s": can dung 2 cot "### "' % h2)
            h += '<h2 class="gskn__title ws1Name">%s</h2>\n<div class="gskn__cols">\n' % s.t(h2)
            for t, Y in cot:
                h += '<div class="gskn__col"><h3 class="gskn__sub ws1Name">%s</h3><ul class="gskn__list">%s</ul></div>\n' % (s.t(t), ''.join(s.muc(i, l[2:]) for i, l in enumerate(l for _, l in Y if l.startswith('- '))))
                ghi = ' '.join(l for _, l in Y if not l.startswith('- ')) or ghi
            h += '</div>\n'
        if tien:
            o, _, ten = (x.strip() for x in tien[1].partition('|'))
            m = re.match(r'(.+?)(?:=(\d+))?$', o)
            if not m or not ten:
                raise Loi('== dong-tien SKY[=330000] | Sky')
            V = int(m[2] or 0) or s.mm(m[1])[0]
            (h2, X), = s.cat(tien[2])
            phi, cach, cam = s.luat(m[1])
            TRA = [('Trả sau', d(phi), 'Chỉ đóng phí hoà mạng. Trả online giảm %s. Cước tháng đầu đóng trước ngày 12 của tháng sau.' % d(ON)) if not k else
                   ('Trả trước %d tháng' % k, d(phi + V * k), '%d tháng cước %s + phí hoà mạng %s.' % (k, d(V * k), d(phi)) + ((' Được dùng 13 tháng, chọn nhận thêm 1 camera nếu cần.' if cam else ' Được dùng 13 tháng.') if k == 12 else '')) for k in cach]
            H = ['Cách trả cước', 'Đóng khi lắp xong', 'Gồm']
            rows = ''.join('<tr class="gskn__row%s"><th class="gskn__name" scope="row"><span class="gskn__ten allowedit">%s</span></th><td class="gskn__td"><span class="gskn__label allowedit">%s</span><span class="gskn__gia allowedit">%s</span></td><td class="gskn__td"><span class="gskn__val allowedit">%s</span></td></tr>\n' % (na(i), a, H[1], b, c) for i, (a, b, c) in enumerate(TRA))
            h += '<h2 class="gskn__title%s ws1Name">%s</h2>\n' % (' gskn__title--two' if L is not None else '', s.t(h2))
            h += '<p class="gskn__desc ws1Des">Ví dụ gói %s %s/tháng. Phí hoà mạng %s đóng 1 lần, miễn phí công lắp, không đặt cọc.</p>\n' % (ten, d(V), d(phi))
            h += '<table class="gskn__table"><thead class="gskn__thead"><tr class="gskn__hrow">%s</tr></thead>\n<tbody class="gskn__tbody">\n%s</tbody></table>\n' % (''.join('<th class="gskn__th allowedit" scope="col">%s</th>' % x for x in H), rows)
            ghi = ' '.join(l for _, l in X) or ghi
        if ghi:
            h += '<p class="gskn__note allowedit">%s</p>\n' % s.t(ghi, 'gskn__link')
        s.wr('ai-chon' if L is not None else 'dong-tien', 'ai-chon', h + '</div></div>')

    def ai_chon_(s, ts, L):
        s.ai_chon(L, None)

    def buoc(s, ts, L):
        (h2, X), = s.cat(L)
        mo = [l for _, l in X if not re.match(r'\d+\. ', l)]
        b = [l.split('. ', 1)[1].partition(' :: ') for _, l in X if re.match(r'\d+\. ', l)]
        if not 2 <= len(b) <= 6:
            raise Loi('buoc "%s": can 2-6 dong "1. Viec :: mo ta"' % h2)
        o = ''.join('<li class="gskb__item%s"><span class="gskb__num">%d</span><h3 class="gskb__name ws1Name">%s</h3>%s</li>\n' % (na(i), i + 1, s.t(a), '<p class="gskb__text ws1Des">%s</p>' % s.t(c, 'gskb__link') if c else '') for i, (a, _, c) in enumerate(b))
        s.wr('buoc', 'buoc', '<div class="gskb"><div class="gskb__container ws1DefaultWidth">\n<h2 class="gskb__title ws1Name">%s</h2>\n%s<ol class="gskb__list gskb__list--%d">\n%s</ol>\n</div></div>' % (
            s.t(h2), '<p class="gskb__desc ws1Des">%s</p>\n' % s.t(' '.join(mo), 'gskb__link') if mo else '', 3 if len(b) in (3, 5, 6) else len(b), o))

    def the(s, ts, L):
        (h2, X), = s.cat(L)
        mo = []
        while X and not X[0][1].startswith('### '):
            mo.append(X.pop(0)[1])
        c = s.cat(X, '### ')
        if not 2 <= len(c) <= 6:
            raise Loi('the "%s": can 2-6 the "### "' % h2)
        o = ''
        for i, (t, Y) in enumerate(c):
            Y = [l for _, l in Y]
            p = [l for l in Y if not l.startswith('- ')]
            g = [l[2:] for l in Y if l.startswith('- ')]
            o += '<li class="gske__item%s"><h3 class="gske__name ws1Name">%s</h3>%s%s</li>\n' % (
                na(i), s.t(t), ''.join('<p class="gske__text ws1Des">%s</p>' % s.t(x, 'gske__link') for x in p),
                '<ul class="gske__sub">%s</ul>' % ''.join('<li class="gske__point%s"><span class="gske__val allowedit">%s</span></li>' % (na(k), s.t(x, 'gske__link')) for k, x in enumerate(g)) if g else '')
        s.wr('the', 'the', '<div class="gske"><div class="gske__container ws1DefaultWidth">\n<h2 class="gske__title ws1Name">%s</h2>\n%s<ul class="gske__list gske__list--%d">\n%s</ul>\n</div></div>' % (
            s.t(h2), '<p class="gske__desc ws1Des">%s</p>\n' % s.t(' '.join(mo), 'gske__link') if mo else '', 2 if len(c) in (2, 4) else 3, o))

    def chu(s, ts, L):
        """free text, article syntax (gon.py); every tag gets the class of the block"""
        h = gon.compile_('\n'.join(s.so(l) for _, l in L))
        if 'step-box' in h or '{' in re.sub(r'<(style|script).*?</\1>', '', h, flags=re.S):
            raise Loi('khoi chu: khong dung buoc (co khoi "buoc" rieng) va the gia {THE_..}')
        h = re.sub(r'<p style="background:#FFF4E5[^"]*">', '<p class="gskt__box gskt__box--note allowedit">', h)
        h = re.sub(r'<p style="background:#EAF4FF[^"]*">', '<p class="gskt__box allowedit">', h)
        h = re.sub(r'<p style="text-align:center;"><img src="([^"]+)" alt="([^"]*)" width="(\d+)" height="(\d+)"[^>]*></p>', r'''<figure class="gskt__pic ws1Img" data-name="img" style="background-image:url('\1')"><img class="gskt__img" src="\1" alt="\2" width="\3" height="\4" loading="lazy"></figure>''', h)
        for a, b in (('h2', 'h2 class="gskt__title ws1Name"'), ('h3', 'h3 class="gskt__sub ws1Name"'), ('h4', 'h4 class="gskt__small ws1Name"'), ('p', 'p class="gskt__p allowedit"'), ('ul', 'ul class="gskt__list"'),
                     ('li', 'li class="gskt__item ws1adsitem allowedit"'), ('table', 'table class="gskt__table"'), ('thead', 'thead class="gskt__thead"'), ('tbody', 'tbody class="gskt__tbody"'), ('tr', 'tr class="gskt__row"'),
                     ('th', 'th class="gskt__th allowedit"'), ('td', 'td class="gskt__td allowedit"'), ('strong', 'strong class="gskt__b"')):
            h = h.replace('<%s>' % a, '<%s>' % b)
        h = re.sub(r'(<ul class="gskt__list">\s*<li class="gskt__item ws1adsitem)', r'\1 ws1NoDelete', h)
        h = re.sub(r'<table class="gskt__table">(.*?)</table>', r'<div class="gskt__wrap"><table class="gskt__table">\1</table></div>', h, flags=re.S).replace('<a href="', '<a class="gskt__link ws1Link" href="')
        s.wr('chu', 'chu', '<div class="gskt%s"><div class="gskt__container ws1DefaultWidth"><div class="gskt__inner">\n%s\n</div></div></div>' % (' gskt--tint' if 'nen' in ts.split() else '', h.strip()))

    def neo_tep(s, neo):
        """is this #anchor in a hand-written block of the page"""
        ps = [os.path.join(R, 'ladypage/%s.%s.html' % (s.slug, k[1])) for k in s.K['khoi'] if k[0] == 'tep']
        return any('id="%s"' % neo.lstrip('#') in open(p, encoding='utf-8').read() for p in ps if os.path.exists(p))

    def tep(s, ts, L):
        """a block written by hand: ladypage/<slug>.<name>.html (copN); {MIN:} {MAX:} {GIA:} {PHI} still work"""
        p = 'ladypage/%s.%s.html' % (s.slug, ts)
        if not re.fullmatch(r'[a-z0-9-]+', ts) or not os.path.exists(os.path.join(R, p)):
            raise Loi('== tep <ten>: khong co file ' + p)
        h = s.so(rd(p))
        if 'copN' not in h:
            raise Loi(p + ': thieu copN')
        for ma in re.findall(r'data-offer="([^"]+)"', h):  # package cards: price goes into the schema
            s.goi.setdefault(ma, ma)
        s.ra[ts] = h

    def diem_giao_dich(s, ts, L):
        """all FPT offices by province, with a search box; data/phong-giao-dich.json. {SO} = how many, {NGAY} = date of the list; last line "chu: " = note under the list"""
        import diem_giao_dich as P
        (h2, X), = s.cat(L)
        ds, n, ngay_ = P.tat_ca()
        dien = lambda x: x.replace('{SO}', str(n)).replace('{NGAY}', ngay_)
        chu = [l[4:].strip() for _, l in X if l.startswith('chu:')]
        mo = [l for _, l in X if not l.startswith('chu:')]
        s.wr('diem-giao-dich', 'diem-giao-dich', '''<div class="gspd"><div class="gspd__container ws1DefaultWidth" id="danh-sach">
<h2 class="gspd__title ws1Name">%s</h2>
<p class="gspd__desc ws1Des">%s</p>
<div class="gspd__find"><input type="text" class="gspd__input" placeholder="Gõ tỉnh, quận, phường hoặc tên đường" aria-label="Tìm điểm giao dịch FPT theo tỉnh, quận, phường hoặc tên đường"></div>
<p class="gspd__result" aria-live="polite"></p>
%s%s</div></div>''' % (s.t(dien(h2)), s.t(dien(' '.join(mo))), ds, ''.join('<p class="gspd__note allowedit">%s</p>\n' % s.t(dien(x), 'gspd__tel') for x in chu)), 'diem-giao-dich')

    def hoi_dap(s, ts, L):
        (h2, X), = s.cat(L)
        hoi = [l[4:].strip() for _, l in X if l.startswith('hoi:')]
        FAQ = [(q, ' '.join(l for _, l in A)) for q, A in s.cat([x for x in X if not x[1].startswith('hoi:')], '### ')]
        trong = [q for q, a in FAQ if not a]
        if trong or len(FAQ) < 3:
            raise Loi('hoi-dap: can >= 3 cau, cau nao cung co tra loi: ' + '; '.join(trong))
        s.faq = [(s.tron(q), s.tron(a)) for q, a in FAQ]
        items = '\n'.join('<details class="gskh__item%s"%s><summary class="gskh__q"><h3 class="gskh__h ws1Name">%s</h3><span class="gskh__mark"></span></summary><p class="gskh__a ws1Des">%s</p></details>' % (na(i), '' if i else ' open', s.t(q), s.t(a, 'gskh__link')) for i, (q, a) in enumerate(FAQ))
        s.wr('hoi-dap', 'hoi-dap', '''<div class="gskh"><div class="gskh__container ws1DefaultWidth"><div class="gskh__inner">
<h2 class="gskh__title ws1Name">%s</h2>
<div class="gskh__list">
%s
</div>
<div class="gskh__cta"><p class="gskh__ask allowedit">%s</p><div class="gskh__btns"><a class="gskh__btn ws1Link" href="tel:%s">Gọi %s</a><a class="gskh__btn gskh__btn--line ws1Link" href="https://zalo.me/%s" target="_blank" rel="nofollow noopener">Nhắn Zalo</a></div></div>
</div></div></div>''' % (s.t(h2), items, s.t(hoi[0] if hoi else 'Chưa biết nhà mình hợp gói nào?'), HL['tel'], HL['so'], HL['tel']))

    def head(s):
        """BreadcrumbList is left out: Light prints its own on every page"""
        K = s.K
        s.desc = s.tron(K['desc'])
        ORG = {'@type': 'Organization', 'name': 'FPT WiFi Shop', 'url': S}
        g = [{'@type': 'WebPage', '@id': s.U + '#webpage', 'url': s.U, 'name': K['title'], 'description': s.desc, 'inLanguage': 'vi-VN', 'primaryImageOfPage': S + s.anh[0], 'dateModified': 'NGAY', 'publisher': ORG}]
        sv = {'@type': 'Service', '@id': s.U + '#service', 'name': K.get('dich-vu') or K['kw'][0].upper() + K['kw'][1:], 'serviceType': 'Internet cáp quang', 'areaServed': {'@type': 'Country', 'name': 'Việt Nam'}, 'provider': dict(ORG, telephone='+84933000870')}
        if s.goi:
            sv['offers'] = [{'@type': 'AggregateOffer', 'name': 'Gói ' + n, 'lowPrice': str(s.mm(k)[0]), 'highPrice': str(s.mm(k)[1]), 'priceCurrency': 'VND', 'url': s.U} for k, n in s.goi.items()]
        g.append(sv)
        if s.faq:
            g.append({'@type': 'FAQPage', '@id': s.U + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in s.faq]})
        s.ma_head = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': g}, ensure_ascii=False) + '</script>\n'

    def luu(s):
        cu = {f for f in glob.glob('modules/%s/*_copN.html' % s.slug)}
        for f, h in s.ra.items():
            s.N.ghi('modules/%s/%s_copN.html' % (s.slug, f), h)
            cu.discard('modules/%s/%s_copN.html' % (s.slug, f))
        s.N.ghi_head(s.ma_head)
        for f in cu:
            os.remove(f)

