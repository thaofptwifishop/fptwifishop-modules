#!/usr/bin/env python3
# data/tim-kiem.json – index of the search page /tim-kiem (loaded there from jsDelivr @main, so a push is enough, nothing to paste).
#   python3 tools/tim_kiem.py                    rebuild from data/trang.json, tin-tuc/danh-sach.json, data/tinh-*.json (bai.py, lp.py call it before every push)
#   python3 tools/tim_kiem.py --quet <file.tsv>  also take titles + descriptions from a scan (tools/lay-trang.sh)
#   python3 tools/tim_kiem.py thu "<tu khoa>"    what a visitor sees for these words
# Row: [url, title, description, group, extra words without accents (provinces: old names, commas between), 1 = article about one place]. Groups: g goi + dich vu, k khu vuc, s thiet bi, h ho tro + thong tin, b bai viet.
import html
import json
import os
import re
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R, 'data', 'tim-kiem.json')
doc = lambda p: json.load(open(os.path.join(R, p), encoding='utf-8'))
# group, title shown (empty = title of the page), short text without prices, the words people type for the page
CHINH = {
    '/lap-mang-fpt': ('g', 'Lắp mạng FPT: bảng giá Internet theo khu vực', 'Chọn tỉnh, phường xã để xem đúng giá Internet, combo truyền hình và camera nơi bạn ở.', 'lap wifi dang ky internet cap quang bang gia goi cuoc bao gia bao nhieu tien phuong xa'),
    '/internet-wifi-ca-nhan': ('g', 'Internet FPT cho cá nhân, gia đình', 'So sánh các gói Internet cho phòng trọ, căn hộ, gia đình ít người.', 'goi gia dinh phong tro sinh vien lap wifi bang gia'),
    '/goi-cuoc-fpt-gia-re': ('g', 'Gói cước FPT rẻ nhất', '3 gói rẻ nhất theo từng nhu cầu, xem giá theo khu vực.', 'goi re nhat gia re tiet kiem bang gia'),
    '/goi-sky-fpt': ('g', 'Gói Sky FPT 1 Gbps: Sky, F1, F2, F3', 'Gói phổ biến cho gia đình. Nhà nhiều tầng chọn bản F1, F2, F3 có thêm Mesh WiFi.', 'sky f1 f2 f3 1gbps combo sky bang gia'),
    '/giga-fpt': ('g', 'Gói Giga FPT: Combo Giga và Triple Giga', 'Internet 300 Mbps kèm app truyền hình FPT Play gói V.VIP.', 'giga 300mbps triple combo giga bang gia'),
    '/meta-fpt': ('g', 'Gói Meta FPT: tải lên 1 Gbps', 'Tải lên 1 Gbps, hợp với người livestream, bán hàng online, nhà nhiều camera.', 'meta livestream upload combo meta bang gia'),
    '/f-game-fpt': ('g', 'Gói F-Game FPT cho game thủ', 'Có sẵn Ultra Fast, giảm độ trễ khi chơi game.', 'game choi game ping ultra fast fgame bang gia'),
    '/wifi-7-fpt-speedx': ('g', 'WiFi 7 FPT: gói SpeedX', 'So sánh SpeedX1, SpeedX2, SpeedX10 và modem WiFi 7 đi kèm.', 'speedx speedx1 speedx2 speedx10 wifi7 10gbps bang gia'),
    '/lap-dat-fpt-play': ('g', 'Truyền hình FPT Play, combo Internet + truyền hình', 'Combo Internet kèm app FPT Play gói V.VIP, xem Ngoại hạng Anh.', 'tivi tv combo ngoai hang anh bong da vvip k+ bang gia'),
    '/fpt-camera': ('g', 'Camera FPT: giá camera và gói lưu trữ', 'Camera trong nhà Play 4, ngoài trời IQ4S, lưu video Cloud tại Việt Nam.', 'cam camera an ninh wifi play 4 iq4s cloud an tam bang gia'),
    '/fpt-doanh-nghiep': ('g', 'Internet FPT cho doanh nghiệp', 'Gói cho văn phòng, quán, khách sạn: IP tĩnh, router riêng, hoá đơn VAT.', 'cong ty van phong quan cafe khach san lux super biz ip tinh bang gia'),
    '/khuyen-mai-lap-mang-fpt': ('g', 'Khuyến mãi lắp mạng FPT', 'Các ưu đãi đang áp dụng cho khách đăng ký mới.', 'uu dai giam gia tang camera thang nay ftel30'),
    '/dang-ky-online': ('h', 'Tính chi phí lắp mạng theo phường, xã', 'Chọn phường, gói cước và cách trả để biết lắp xong đóng bao nhiêu.', 'tinh tien chi phi lap dat phi hoa mang bao gia bao nhieu tien dang ky online'),
    '/bao-gia-internet-fpt': ('h', 'Tạo báo giá Internet FPT (Excel, PDF)', 'Tự tạo báo giá 1 đến 4 gói, tải file Excel hoặc PDF.', 'bao gia cong ty file excel pdf doanh nghiep'),
    '/modem-access-point-fpt': ('s', 'Modem và Mesh WiFi FPT', 'Modem WiFi 6, WiFi 7 và thiết bị mở rộng sóng chính hãng FPT.', 'router cuc phat wifi thiet bi mo rong song access point'),
    '/lien-he': ('h', 'Liên hệ: hotline 0933 000 870', 'Đăng ký mới gọi 0933 000 870. Đang dùng mạng FPT cần hỗ trợ gọi 1900 6600.', 'so dien thoai tong dai zalo dia chi van phong'),
    '/gioi-thieu': ('h', '', 'Fptwifishop.vn là kênh tư vấn, đăng ký dịch vụ FPT Telecom.', 've chung toi fptwifishop'),
    '/cong-tac-vien': ('h', 'Đăng ký cộng tác viên FPT', 'Giới thiệu khách lắp mạng, nhận hoa hồng theo hợp đồng.', 'ctv hoa hong ban hang affiliate doi tac'),
    '/tin-tuc': ('h', 'Tin tức và hướng dẫn', 'Khuyến mãi, hướng dẫn dùng modem, xử lý lỗi WiFi, truyền hình FPT Play.', 'bai viet meo'),
    '/chinh-sach-bao-mat': ('h', 'Chính sách bảo mật', 'Website nhận thông tin gì, dùng vào việc gì và quyền của bạn.', 'quy dinh du lieu ca nhan cookie dieu khoan'),
    '/chinh-sach-thanh-toan': ('h', 'Chính sách thanh toán', 'Các khoản đóng khi lắp, hạn đóng cước, cách đóng tiền, hoá đơn.', 'quy dinh dong cuoc dong tien phi hoa mang tra truoc tra sau hoan tien dieu khoan'),
    '/chinh-sach-lap-dat-bao-hanh': ('h', 'Chính sách lắp đặt và bảo hành', 'Các bước lắp, đổi modem hỏng, bảo hành camera, chuyển địa điểm.', 'quy dinh bao tri doi modem quy trinh lap dieu khoan'),
    '/fcitizen': ('g', '', 'Ưu đãi riêng cho cán bộ nhân viên Tập đoàn FPT.', 'nhan vien fpt cbnv uu dai 30%'),
}
AN = {'/', '/chinh-sach-bao-mat-website-fptwifishopvn', '/bang-gia-fpt', '/ngoai-hang-anh', '/dang-ky-lap-mang-fpt', '/tim-kiem', '/meo-thu-thuat', '/wifi'}


def fold(s):
    sys.path.insert(0, os.path.join(R, "tools"))
    import trang
    return trang.fold(s)


def tinh_tu(slug):
    """old province names and old districts of a province, the words people still use"""
    D = doc('data/tinh-%s.json' % slug)
    w = [v.get('tinh_cu', '') for v in D['nhom'].values()] + [k for m in D.get('ten_cu', {}).values() for k in m]
    if slug == 'ho-chi-minh':
        w += ['sai gon', 'hcm', 'tphcm', 'sg']
    if slug == 'ha-noi':
        w += ['hn']
    out = []
    for x in w:
        for y in re.split(r'[,;/]', x):
            y = re.sub(r'^(thanh pho|thi xa|thi tran|quan|huyen|tinh|tp|tx) ', '', fold(y))
            if y and y not in out and not y.isdigit():
                out.append(y)
    return ','.join(out)


def tinh_mo(slug):
    D = doc('data/tinh-%s.json' % slug)
    bo = lambda x: re.sub(r'^(Tỉnh|Thành phố|TP\.?) ', '', x)
    ten = D.get('ten_ngan') or D['ten']
    cu = [x for x in dict.fromkeys(bo(v.get('tinh_cu', '')) for v in D['nhom'].values()) if x and fold(x) not in (fold(ten), fold(bo(D['ten'])))]
    return 'Bảng giá theo phường, xã' + (', gồm %s cũ' % ', '.join(cu) if cu else '') + '.'


GIA = re.compile(r'\d[\d.,]*\s?(?:đ|₫|k|nghìn|ngàn|triệu)(?![\w])', re.I)


def khong_gia(d):
    """prices change, this file does not: drop the sentences that carry one"""
    return ' '.join(c for c in re.split(r'(?<=[.!?])\s+', re.sub(r'\s+', ' ', d).strip()) if not GIA.search(c))


def dung(tsv=''):
    cu = {x[0]: x for x in doc('data/tim-kiem.json')['p']} if os.path.exists(OUT) else {}
    mo = {u: x[2] for u, x in cu.items()}
    if tsv:
        for l in open(tsv, encoding='utf-8'):
            p = l.rstrip('\n').split('\t')
            mo[re.sub(r'^https?://fptwifishop\.vn', '', p[0]) or '/'] = html.unescape(p[2]).strip()
    tin = {x['url']: x for x in doc('tin-tuc/danh-sach.json') if x['url']}
    P, co = [], set()
    for e in doc('data/trang.json') + [{'url': u, 'title': x['title'], 'loai': 'tin-tuc'} for u, x in tin.items() if x.get('status', '').startswith('Đã đăng')]:
        u = e['url']
        if u in co or u in AN or u.startswith('/dang-ky-lap-mang-fpt-') and e['loai'] == 'landing' or 'quet' in e or e.get('canonical') or '/search' in u:
            continue
        if ('noindex' in (e.get('robots') or '') or e['loai'] == 'khac') and u not in CHINH:
            continue
        co.add(u)
        t, d = html.unescape(e.get('title') or '').replace('<br>', ' ').strip(), mo.get(u, '')
        if u in tin:
            t, d = tin[u]['title'] or t, tin[u]['desc'] or d
        n, k = 'b', ''
        if u in CHINH:
            n, ten, d, k = CHINH[u]
            t = ten or t
        elif e['loai'] == 'tinh':
            n, k = 'k', tinh_tu(e['tinh'])
            t, d = 'Lắp mạng FPT ' + (doc('data/tinh-%s.json' % e['tinh']).get('ten_ngan') or doc('data/tinh-%s.json' % e['tinh'])['ten']), tinh_mo(e['tinh'])
        elif e['loai'] == 'san-pham' or re.match(r'/(camera-fpt-[a-z0-9-]{3,9}$|dau-ghi|modem-fpt-ax)', u):
            n = 's'
        elif e['loai'] == 'landing':
            n = 'g'
        d = khong_gia(d)
        if len(d) > 118:
            d = re.sub(r'[\s,.;:–-]+\S*$', '', d[:118]) + '…'
        P.append([u, re.sub(r'\s+', ' ', t), d, n, k] + ([1] if n == 'b' and (e.get('noi') or e.get('tinh')) else []))
    P.sort(key=lambda x: ('gkshb'.index(x[3]), x[0]))
    return P


def ghi(tsv=''):
    P = dung(tsv)
    s = '{"p":[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in P) + '\n]}\n'
    if not os.path.exists(OUT) or open(OUT, encoding='utf-8').read() != s:
        open(OUT, 'w', encoding='utf-8').write(s)
    return P


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['thu']:
        sys.exit(subprocess.run(['node', '-e', "require('%s/tools/tim-kiem-thu.js')(%s)" % (R, json.dumps(' '.join(a[1:])))]).returncode)
    P = ghi(a[a.index('--quet') + 1] if '--quet' in a else '')
    print('data/tim-kiem.json: %d trang, %d KB' % (len(P), os.path.getsize(OUT) // 1024), {k: sum(1 for x in P if x[3] == k) for k in 'gkshb'}, 'thieu mo ta:', [x[0] for x in P if not x[2]][:9])
