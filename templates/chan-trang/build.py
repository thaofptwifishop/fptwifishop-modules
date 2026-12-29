#!/usr/bin/env python3
"""Chan trang dung chung (cop290, adsID 1192274, goc o trang chu): python3 templates/chan-trang/build.py -> modules/chan-trang/chan-trang_copN.html
Sua cot link: LINKS ben duoi; van phong: VP; giao dien: chan-trang.css. Dan het NOI (lenh in ra khi chay): cop290 = 365 trang, cop14 = 7 trang cu, con lai moi trang 1 footer rieng."""
import html, json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
T = R / 'templates/chan-trang'
E = lambda s: html.escape(s, quote=False)
H = json.loads((R / 'data/chung.json').read_text(encoding='utf-8'))['hotline']

LINKS = [
    ('Dịch vụ', [
        ('Internet FPT', '/lap-mang-fpt'),
        ('Truyền hình FPT Play', '/lap-dat-fpt-play'),
        ('Camera FPT', '/fpt-camera'),
        ('Internet doanh nghiệp', '/fpt-doanh-nghiep'),
        ('Modem, Mesh WiFi', '/modem-access-point-fpt'),
        ('Khuyến mãi', '/khuyen-mai-lap-mang-fpt')]),
    ('Gói cước', [
        ('Gói Sky', '/goi-sky-fpt'),
        ('Gói Giga', '/giga-fpt'),
        ('Gói Meta', '/meta-fpt'),
        ('Gói F-Game', '/f-game-fpt'),
        ('Gói WiFi 7', '/wifi-7-fpt-speedx'),
        ('Gói giá rẻ nhất', '/goi-cuoc-fpt-gia-re')]),
    ('Hỗ trợ', [
        ('Tính chi phí lắp mạng', '/dang-ky-online'),
        ('Tạo báo giá', '/bao-gia-internet-fpt'),
        ('Đo tốc độ mạng', '/Kiem-tra-mang-Fpt'),
        ('Đổi mật khẩu WiFi', '/doi-mat-khau-wifi-fpt'),
        ('Báo hỏng 1900 6600', '/tong-dai-fpt-lam-viec-may-gio'),
        ('Điểm giao dịch FPT', '/diem-giao-dich-fpt'),
        ('Tin tức, hướng dẫn', '/tin-tuc')]),
    ('Thông tin', [
        ('Giới thiệu', '/gioi-thieu'),
        ('Liên hệ', '/lien-he'),
        ('Cộng tác viên', '/cong-tac-vien'),
        ('Chính sách bảo mật', '/chinh-sach-bao-mat'),
        ('Chính sách thanh toán', '/chinh-sach-thanh-toan'),
        ('Lắp đặt, bảo hành', '/chinh-sach-lap-dat-bao-hanh')]),
]
VP = [
    ('Miền Bắc – Trụ sở chính FPT Telecom', 'Tầng 2, Tòa nhà FPT Cầu Giấy, Số 17 Duy Tân, P. Cầu Giấy, TP. Hà Nội'),
    ('Miền Trung – Văn phòng FPT Telecom Đà Nẵng', 'Lô A4-1, Khu đô thị Công nghệ FPT, P. Ngũ Hành Sơn, TP. Đà Nẵng'),
    ('Miền Nam – Văn phòng FPT Telecom TP.HCM', 'Lô L29B-31B-33B Đường Tân Thuận, KCX Tân Thuận, P. Tân Thuận, TP. Hồ Chí Minh'),
]
SVG = {
    'goi': 'M6.6 10.8a15 15 0 006.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 013 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z',
    'mail': 'M20 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2zm0 4l-8 5-8-5V6l8 5 8-5z',
    'gio': 'M12 2a10 10 0 100 20 10 10 0 000-20zm.5 5v5.3l4.5 2.7-.8 1.2L11 13V7z',
    'zalo': 'M12 3C6.5 3 2 6.8 2 11.5c0 2.6 1.4 5 3.6 6.5L5 21l3.4-1.8c1.1.3 2.3.5 3.6.5 5.5 0 10-3.8 10-8.5S17.5 3 12 3z',
    'vp': 'M12 2a7 7 0 00-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 00-7-7zm0 9.5a2.5 2.5 0 110-5 2.5 2.5 0 010 5z',
}
nd = lambda i: ' ws1NoDelete' if i == 0 else ''
ico = lambda k: '<span class="ft-cop9__icon"><svg class="ft-cop9__isvg" viewBox="0 0 24 24" aria-hidden="true"><path d="%s"></path></svg></span>' % SVG[k]
txt = lambda a, b: '<span class="ft-cop9__itext"><span class="ft-cop9__label ws1Name allowedit">%s</span><span class="ft-cop9__value ws1Des allowedit">%s</span></span>' % (E(a), E(b))


def the(k, a, b, href='', them=''):
    if href:
        return '<a class="ft-cop9__item ws1Link ws1adsitem%s" href="%s"%s>%s%s</a>' % (nd(1), href, them, ico(k), txt(a, b))
    return '<div class="ft-cop9__item ws1adsitem">%s%s</div>' % (ico(k), txt(a, b))


lien_he = (the('goi', H['goi_la'] + ' / Zalo', H['so'], 'tel:' + H['tel'])
           + the('mail', 'Email', 'Thaodd3@fpt.com', 'mailto:Thaodd3@fpt.com')
           + the('gio', 'Giờ hỗ trợ', '7h – 23h, tất cả các ngày')
           + the('zalo', 'Ngoài giờ', 'Nhắn Zalo ' + H['so'], 'https://zalo.me/' + H['tel'], ' target="_blank" rel="noopener"'))
cot = ''
for i, (ten, ds) in enumerate(LINKS):
    li = ''.join('<li class="ft-cop9__li ws1adsitem%s"><a class="ft-cop9__link ws1Link ws1Name allowedit" href="%s">%s</a></li>' % (nd(k), u, E(n)) for k, (n, u) in enumerate(ds))
    cot += '<div class="ft-cop9__col ws1adsitem%s"><p class="ft-cop9__heading allowedit">%s</p><ul class="ft-cop9__links">%s</ul></div>' % (nd(i), E(ten), li)
vp = ''.join('<div class="ft-cop9__off ws1adsitem%s">%s%s</div>' % (nd(i), ico('vp'), txt(a, b)) for i, (a, b) in enumerate(VP))
body = (T / 'chan-trang.html').read_text(encoding='utf-8').strip().replace('{{LIEN_HE}}', lien_he).replace('{{COT}}', cot).replace('{{VP}}', vp)
out = '<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN"><style>%s</style>%s\n' % ((T / 'chan-trang.css').read_text(encoding='utf-8').strip(), body)
(R / 'modules/chan-trang').mkdir(exist_ok=True)
(R / 'modules/chan-trang/chan-trang_copN.html').write_text(out, encoding='utf-8')
print(len(out), 'ky tu,', sum(len(d) for _, d in LINKS), 'link')
NOI = {'': 290, 'cong-tac-vien': 14, 'lap-mang-fpt': 107, 'fpt-doanh-nghiep': 229, 'fcitizen': 100, 'fpt-camera': 245, 'lap-dat-fpt-play': 214, 'modem-access-point-fpt': 394,
       'modem-fpt-ax3000cv2': 405, 'modem-fpt-ax3000hv2': 417, 'camera-fpt-iq3s': 305, 'camera-fpt-iq4s': 276, 'camera-fpt-dome5i': 331, 'camera-fpt-se3s': 318, 'camera-fpt-bullet5': 357,
       'dau-ghi-fpt-hybrid-nvr': 383, 'camera-fpt-bullet5i': 344, 'camera-fpt-dome4w': 370, 'camera-fpt-play-4': 261}
print('DAN (tab EditViewLight?url=thu-repo, nap light-tools): await __dangNhieu(%s,SHA)' % json.dumps([[s, [['modules/chan-trang/chan-trang_copN.html', 'cop%d' % c]]] for s, c in NOI.items()], separators=(',', ':')))
