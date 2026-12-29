# FPT office cards from data/phong-giao-dich.json. Used by the ladypage block "== diem-giao-dich" (all provinces); CSS/JS: templates/goi/diem-giao-dich.*
import html
import json
import os
import re
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIEN = ('Nam', 'Trung', 'Bắc')


def lay():
    return json.load(open(os.path.join(R, 'data/phong-giao-dich.json'), encoding='utf-8'))


def slug(t):
    t = unicodedata.normalize('NFD', t.lower().replace('đ', 'd').replace('tp. ', ''))
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in t if not unicodedata.combining(c))).strip('-')


def na(i):
    return ' ws1adsitem' + ('' if i else ' ws1NoDelete')


def vi_tri():
    """written address -> "lat,lng" of the pin in our own Google My Maps map (data/ban-do-diem-giao-dich.kml = the file imported there)"""
    k = open(os.path.join(R, 'data/ban-do-diem-giao-dich.kml'), encoding='utf-8').read()
    return {html.unescape(d): '%s,%s' % (lat, lng) for d, lng, lat in re.findall(r'<Data name="Địa chỉ"><value>(.*?)</value>.*?<coordinates>([\d.]+),([\d.]+),0<', k)}


# never embed Google Maps by name or address: it opens the listing (name, phone) of other FPT salespeople. DIEM_GIAO_DICH.md
BAN_DO = '1EACQ79VEk5WJrNXU56hkpn7plXKNKJ0'
VT = vi_tri()


def the(x, i, tinh, h='h4'):
    """map button only for the offices that have a pin"""
    e = html.escape
    q = VT.get('%s, %s' % (re.sub(r'\s*\([^)]*\)', '', x['dia_chi']), tinh))
    return ('<li class="gspd__card%s"><%s class="gspd__name ws1Name">FPT Telecom %s</%s><p class="gspd__addr allowedit">%s</p><p class="gspd__time allowedit">%s</p>%s</li>') % (
        na(i), h, e(x['ten']), h, e(x['dia_chi']), e(x['gio']),
        '<button type="button" class="gspd__map" data-value="%s" aria-label="Xem bản đồ FPT Telecom %s">Xem bản đồ</button>' % (e(q), e(x['ten'])) if q else '')


def nhom(t, h='h4'):
    """cards of one province, split by the provinces it was made of"""
    cu = list(dict.fromkeys(x['tinh_cu'] for x in t['diem']))
    o = ''
    for c in cu:
        v = [x for x in t['diem'] if x['tinh_cu'] == c]
        o += '<div class="gspd__group">%s<ul class="gspd__cards">%s</ul></div>' % (
            '<p class="gspd__old allowedit">%s%s (%d điểm)</p>' % (c, '' if c == t['tinh'] else ' cũ', len(v)) if len(cu) > 1 else '', '\n'.join(the(x, i, t['tinh'], h) for i, x in enumerate(v)))
    return o, [c for c in cu if c != t['tinh']]


def tat_ca():
    D = lay()
    o = ''
    for m in MIEN:
        ds = ''
        for i, t in enumerate(x for x in D['tinh'] if x['mien'] == m):
            than, cu = nhom(t)
            ds += ('<details class="gspd__prov%s" id="%s"><summary class="gspd__sum"><h3 class="gspd__pname ws1Name">%s</h3>%s<span class="gspd__count allowedit">%d điểm</span><span class="gspd__mark"></span></summary><div class="gspd__body">%s</div></details>\n') % (
                na(i), slug(t['tinh']), t['tinh'], '<span class="gspd__was allowedit">gồm %s cũ</span>' % ', '.join(cu) if cu else '', len(t['diem']), than)
        o += '<div class="gspd__region"><p class="gspd__rname allowedit">Miền %s</p>\n%s</div>\n' % (m, ds)
    return o, sum(len(t['diem']) for t in D['tinh']), D['ngay']
