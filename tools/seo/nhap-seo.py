#!/usr/bin/env python3
# python3 tools/seo/nhap-seo.py data/tinh-<tinh>.json
# Fills every "TODO" in data["seo"] with a draft built from data (prices as {GIA:..} placeholders, ward/district names from ten_cu).
# Adds seo["_nhap"]: seo-tinh.py refuses to build until Claude has read/edited the draft and removed that key.
import json
import re
import sys
import time
from collections import OrderedDict as O

p = sys.argv[1]
D = json.load(open(p, encoding='utf-8'), object_pairs_hook=O)
S, G, TT = D['seo'], D['nhom'], D.get('thong_tin', {})
TEN, DEF, LAP = D['ten'], D['mac_dinh'], TT.get('lap', 'hen_lich')
TC = D.get('ten_cu') or sys.exit('chay tools/ten-cu.py truoc (data chua co ten_cu)')
V = D.get('vung') or [O(nhan=TEN, ten=TEN, nhom=list(G), gia=DEF)]
merged = len(V) > 1
wards = [w for g in G.values() for w in g['phuong_xa']]


def vn(v):
    return v['ten'] if merged else TEN


def join(xs, last=' và '):
    xs = [x for x in xs if x]
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + last + xs[-1] if xs else ''


def bare(w):
    return re.sub(r'^(Phường|Xã|Đặc khu)\s+', '', w)


def dshort(d):
    return re.sub(r'^(Thành phố|Quận|Thị xã|Huyện)\s+', '', d)


def districts(v):
    seen = O()
    for g in v['nhom']:
        for w in G[g]['phuong_xa']:
            for d in TC.get(w, {}):
                seen.setdefault(d, []).append(w)
    return seen


def urban(v, n):
    ds = districts(v)
    u = [d for d in ds if re.match(r'(Thành phố|Quận|Thị xã)', d)] + [d for d in ds if d.startswith('Huyện')]
    return [dshort(d) for d in u[:n]]


def dlist(v):
    ds = list(districts(v))
    tp = ['TP. ' + dshort(d) for d in ds if d.startswith('Thành phố')]
    tx = [dshort(d) for d in ds if d.startswith('Thị xã')]
    q = [dshort(d) for d in ds if d.startswith('Quận')]
    h = [dshort(d) for d in ds if d.startswith('Huyện')]
    parts = tp + ([('các quận ' if len(q) > 1 else 'quận ') + ', '.join(q)] if q else []) + (['thị xã ' + ', '.join(tx)] if tx else []) + \
        ([('các huyện ' if len(h) > 1 else 'huyện ') + ', '.join(h)] if h else [])
    return join(parts) + ' cũ'


def same_price():
    vals = [json.dumps(G[v['gia']]['gia'], sort_keys=True) for v in V]
    return len(set(vals)) == 1


over = [g for v in V for g in v['nhom'] if g != v['gia']]
over_bgf = O()
for g in over:
    over_bgf.setdefault(G[g].get('ma_bgf', g), []).append(g)
NN = S.get('nhan_nhom', {})
sky_min = min((G[g]['gia']['SKY'], g) for g in G if G[g]['gia'].get('SKY'))
gm = lambda ma, g=DEF: '{GIA:%s}' % ma if g == DEF else '{GIA:%s@%s}' % (ma, g)
U = [x for v in V for x in urban(v, 2 if merged else 4)]
others = [v['ten'] for v in V[1:]]

PKG = [('SKY', 'Internet Sky'), ('SKY F1', 'Sky F1'), ('SKY F2', 'Sky F2'), ('COMBO SKY V.VIP', 'Combo Sky V.VIP'), ('FGAME', 'F-Game')]


def prices(g, ov=True):
    out = []
    for ma, nm in PKG:
        if not G[g]['gia'].get(ma):
            continue
        x = '%s %s/tháng' % (nm, gm(ma, g))
        if ov and ma == 'SKY':
            ex = ['%s ở %s' % (gm('SKY', o), NN.get(o, G[o]['ten'])) for o in over if o in V[0]['nhom'] or merged]
            ex = list(O.fromkeys(ex))
            if ex:
                x += ' (%s)' % '; '.join(ex)
        out.append(x)
    return ', '.join(out)


draft = O()
lap_txt = {'trong_ngay': 'Đa số địa chỉ có mạng ngay trong ngày đăng ký.',
           '24h': 'Tuỳ khu vực, có mạng trong ngày hoặc trong 24 giờ; cần gấp trong ngày thì báo khi gọi để được ưu tiên.',
           'hen_lich': ''}[LAP]
draft['tom_tat'] = ('Lắp mạng FPT ở %s%s có gói Internet Sky %s%s/tháng, Combo Sky V.VIP %s/tháng%s Khi đăng ký chỉ đóng phí hoà mạng 300.000đ, công lắp đặt không tính phí, không đặt cọc, có modem WiFi 6. %s Gọi hoặc nhắn Zalo 0933 000 870 để kiểm tra hạ tầng và hẹn lịch lắp.' % (
    TEN, (' (gồm cả %s)' % join(others)) if merged else '', 'từ ' if len({G[g]['gia'].get('SKY') for g in G}) > 1 else '', gm('SKY', sky_min[1]), gm('COMBO SKY V.VIP'),
    ', cùng một bảng giá ở cả %d phường, xã.' % len(wards) if same_price() and not over else
    ('. Các vùng dùng chung bảng giá, riêng một số phường có giá Sky khác, nên cần chọn đúng phường, xã để xem giá.' if same_price() else
     '. Giá khác nhau giữa các vùng, nên cần chọn đúng phường, xã để xem giá.'), lap_txt)).replace('  ', ' ')
if merged:
    old_full = [re.sub(r'^Tỉnh', 'tỉnh', re.sub(r'^Thành phố', 'thành phố', g['tinh_cu'])) for g in (G[v['gia']] for v in V)]
    draft['mo_dau'] = ('Từ 01/07/2025, %s sáp nhập cùng %s, giữ tên %s. Khách ở %s thường hỏi giá cước FPT ở vùng mình có khác vùng khác không, phường, xã mới của mình là phường, xã nào. '
                       'Bài này tổng hợp giá từng gói, chi phí ban đầu, thủ tục và cách chọn gói, để anh/chị nắm rõ trước khi đăng ký lắp mạng FPT %s.') % (
        old_full[0], join(old_full[1:]), TEN, join(U, ' hay '), TEN)
    draft['gia_h3'] = 'Giá lắp mạng FPT ở %s có khác nhau không?' % join([v['ten'] for v in V])
else:
    draft['mo_dau'] = ('Khách ở %s thường hỏi giá cước FPT ở phường, xã mình là bao nhiêu, đăng ký cần gì và bao lâu có mạng. '
                       'Bài này tổng hợp giá từng gói, chi phí ban đầu, thủ tục và cách chọn gói, để anh/chị nắm rõ trước khi đăng ký lắp mạng FPT %s.') % (join(U, ' hay '), TEN)
    draft['gia_h3'] = 'Giá lắp mạng FPT ở %s bao nhiêu?' % TEN
ov_txt = ''
for b, gs in over_bgf.items():
    o = gs[0]
    ws = [w for g in gs for w in G[g]['phuong_xa']]
    ov_txt = '; chỉ %s có giá gói Internet Sky %s' % (NN.get(o, '%d phường, xã' % len(ws)), gm('SKY', o))
draft['gia_intro'] = ((join([v['ten'] for v in V]) + ' dùng chung một bảng giá' if merged else 'Mọi phường, xã ở %s dùng chung một bảng giá' % TEN) + ov_txt if same_price() else
                      'Giá khác nhau giữa các vùng') + '. Bảng dưới là cước tháng của các gói phổ biến theo bảng giá FPT Telecom hiện tại:'
notes = ['Giá cập nhật %s theo bảng giá FPT Telecom, có thể thay đổi theo chương trình từng thời điểm.' % time.strftime('%m/%Y')]
for b, gs in over_bgf.items():
    parts = []
    for g in gs:
        v = next(v for v in V if g in v['nhom'])
        parts.append(', '.join(bare(w) for w in G[g]['phuong_xa']) + ((' (%s)' % v['ten']) if merged else ''))
    lab = NN.get(gs[0], '')
    notes.append('%s có giá Sky %s: %s.' % ((lab[0].upper() + lab[1:]) if lab else 'Các phường', gm('SKY', gs[0]), join(parts)))
if G[DEF]['gia'].get('SKY F3'):
    notes.append('Nhà 1 trệt 3 lầu có thêm gói Internet Sky F3 %s/tháng.' % gm('SKY F3'))
notes.append('Gói Sky An Tâm 7 tặng camera và gói Wi-Fi 7 SpeedX1 ở %s hiện báo giá theo từng địa chỉ. Chọn đúng phường, xã ở bảng giá phía trên để xem đủ các gói tại địa chỉ của anh/chị.' % TEN)
draft['ghi_chu_gia'] = ' '.join(notes)

np_ = sum(w.startswith('Phường') for w in wards)
nx = sum(w.startswith('Xã') for w in wards)
dk = [w for w in wards if w.startswith('Đặc khu')]
cnt = '%s hiện có %d đơn vị hành chính cấp xã, gồm %d phường%s%s.' % (TEN, len(wards), np_, (', ' if dk else ' và ') + '%d xã' % nx if nx else '',
                                                                      (' và ' + join(dk)) if dk else '')
if merged:
    p1 = cnt + ' Trên bảng giá phía trên, ' + ' '.join('ô %s gồm các phường, xã thuộc %s.' % (v['nhan'], dlist(v)) for v in V)
    p1 = p1.replace('phía trên, ô', 'phía trên, ô', 1)
    p1 = re.sub(r'\. ô ', '. Ô ', p1)
else:
    p1 = cnt + ' Ô chọn phường ở bảng giá phía trên gồm các phường, xã thuộc %s.' % dlist(V[0])
ex = []
for v in V[:3]:
    ds = districts(v)
    for d, ws in ds.items():
        ws = list(O.fromkeys(ws))
        if re.match(r'(Thành phố|Quận|Thị xã)', d) and 2 <= len(ws) <= 6:
            ph = [bare(w) for w in ws if w.startswith('Phường')]
            xa = [bare(w) for w in ws if not w.startswith('Phường')]
            ex.append('gõ "%s" sẽ ra %s' % (dshort(d), join(([('các phường ' if len(ph) > 1 else 'phường ') + ', '.join(ph)] if ph else []) +
                                                           ([('các xã ' if len(xa) > 1 else 'xã ') + ', '.join(xa)] if xa else []))))
            break
p2 = ('Ô chọn phường nhận cả tên cũ: %s. Không tìm thấy địa chỉ thì gọi hoặc nhắn Zalo {TEL}, em tra giúp.' % '; '.join(ex)) if ex else \
    'Không tìm thấy địa chỉ trong ô chọn phường thì gọi hoặc nhắn Zalo {TEL}, em tra giúp.'
draft['phuong'] = [S['phuong'][0], p1, p2]

faq = []
if merged:
    q = 'Giá mạng FPT ở %s có giống %s không?' % (join(others), V[0]['ten'])
    if same_price():
        a = 'Giống. Cả %d phường, xã, từ %s, đều có %s. Chọn phường, xã ở bảng giá phía trên để xem đủ các gói tại địa chỉ của anh/chị.' % (len(wards), join(U, ' đến '), prices(DEF))
    else:
        a = 'Khác ở một số gói. ' + ' '.join('%s: %s.' % (v['ten'], prices(v['gia'], False)) for v in V) + ' Chọn phường, xã ở bảng giá phía trên để xem đủ các gói tại địa chỉ của anh/chị.'
    faq.append([q, a])
for b, gs in over_bgf.items():
    o = gs[0]
    same_rest = all(G[o]['gia'].get(k) == G[DEF]['gia'].get(k) for k in set(G[o]['gia']) | set(G[DEF]['gia']) if k != 'SKY')
    names = join([', '.join(bare(w) for w in G[g]['phuong_xa']) for g in gs])
    faq.append(['Phường nào ở %s có giá Internet Sky %s?' % (TEN, gm('SKY', o)),
                'Theo bảng giá FPT Telecom, %s gồm %s áp dụng giá Internet Sky %s/tháng; %s' % (
                    NN.get(o, 'các phường'), names, gm('SKY', o), 'các gói khác giữ nguyên giá.' if same_rest else 'các gói khác xem ở bảng giá phía trên.')])
if LAP != 'hen_lich':
    faq.append(['Cần mạng gấp trong ngày ở %s có được không?' % TEN,
                'Được, tuỳ khu vực. Phần lớn địa chỉ có mạng %s sau khi đăng ký. Cần dùng ngay trong ngày thì anh/chị báo rõ khi gọi hoặc nhắn Zalo {TEL}, em ưu tiên xếp lịch kỹ thuật sớm nhất tại phường, xã của anh/chị.' % (
                    'ngay trong ngày' if LAP == 'trong_ngay' else 'trong ngày hoặc trong vòng 24 giờ')])
faq.append(['Ở chung cư tại %s lắp mạng FPT như thế nào?' % TEN,
            'Anh/chị báo tên toà nhà để em kiểm tra toà nhà đã có hạ tầng FPT chưa. Lắp mạng ở chung cư áp dụng hình thức trả trước 6 tháng. Gọi hoặc nhắn Zalo {TEL} để em báo giá đúng gói tại toà nhà.'])
draft['faq'] = faq
far = [x for x in O.fromkeys(x for v in V for x in urban(v, 8)) if x not in U[:3]]
draft['faq_ha_tang'] = ('Các phường, xã có trong ô chọn phường ở bảng giá phía trên, từ %s đến %s, đều đã có hạ tầng cáp quang FPT. '
                        'Để biết chính xác tại nhà mình, anh/chị gọi hoặc nhắn Zalo {TEL} báo địa chỉ, em kiểm tra và hẹn khảo sát.') % (', '.join(U[:3]), ', '.join(far[:4]))
draft['ket'] = 'Cần lắp mạng FPT ở %s, từ %s: gọi hoặc nhắn Zalo {TEL} để kiểm tra hạ tầng và được báo giá đúng địa chỉ, tư vấn miễn phí.' % (TEN, join(U, ' đến ') if len(U) <= 2 else ', '.join(U[:len(U) // 2]) + ' đến ' + ', '.join(U[len(U) // 2:]))
if G[DEF]['gia'].get('SKY F2') or G[DEF]['gia'].get('SKY F3'):
    draft['chon_goi'] = ('Nhà trệt, phòng trọ dùng <strong>Internet Sky</strong> là đủ; nhà 1 trệt 1 lầu chọn <strong>Internet Sky F1</strong>%s để tầng nào cũng có sóng WiFi Mesh. '
                         'Nhà có người xem bóng đá, phim, truyền hình thì Combo Sky V.VIP ({GIA:COMBO SKY V.VIP}/tháng) đã gồm FPT Play có Ngoại hạng Anh 2026/27. Game thủ chọn F-Game; quán cafe, cửa hàng, nhà nghỉ cần upload nhiều chọn dòng Meta có tốc độ tải lên 1 Gbps.') % (
        ''.join([', nhà 1 trệt 2 lầu chọn <strong>Sky F2</strong>' if G[DEF]['gia'].get('SKY F2') else '', ', nhà 1 trệt 3 lầu chọn <strong>Sky F3</strong>' if G[DEF]['gia'].get('SKY F3') else '']))

n = 0
for k, v in draft.items():
    if k not in S or 'TODO' in json.dumps(S[k], ensure_ascii=False):
        S[k] = v
        n += 1
S['_nhap'] = 'Ban nhap tu dong (tools/seo/nhap-seo.py): doc lai, sua cho tu nhien, them chi tiet that cua tinh, roi xoa khoa nay'
json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('nhap-seo: dien %d o' % n)
