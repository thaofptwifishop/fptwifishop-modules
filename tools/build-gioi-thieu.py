#!/usr/bin/env python3
# Build /gioi-thieu: python3 tools/build-gioi-thieu.py -> modules/gioi-thieu/gioi-thieu_copN.html + head/gioi-thieu.html
import json
import os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(R, 'data/chung.json'), encoding='utf-8'))
URL = 'https://fptwifishop.vn/gioi-thieu'
OLD = ['379818', '379817', '379821', '379825']
HL = C['hotline']
KT = C['khach_dang_dung']
IMG = '/Files/224/tin-tuc/Va%CC%86n%20pho%CC%80ng%20FPT%20Hie%CC%A3%CC%82n%20%C4%90a%CC%A3i.jpg'
TITLE = 'Giới thiệu fptwifishop.vn – Kênh đăng ký dịch vụ FPT Telecom'
DESC = ('fptwifishop.vn là kênh đăng ký trực tuyến dịch vụ FPT Telecom: tư vấn gói cước, đăng ký Internet, '
        'truyền hình FPT Play, camera và Internet doanh nghiệp.')

SV = [
    ('fa-wifi', 'Internet FPT', 'Gói cước cho gia đình, phòng trọ, nhà nhiều tầng, kèm modem Wi-Fi 6.', '/lap-mang-fpt', 'Xem gói Internet'),
    ('fa-tv', 'Truyền hình FPT Play', 'Combo Internet và truyền hình, xem thể thao, phim, kênh trong nước.', '/lap-dat-fpt-play', 'Xem gói truyền hình'),
    ('fa-video', 'Camera FPT', 'Camera trong nhà, ngoài trời, lưu trữ Cloud, xem lại trên điện thoại.', '/fpt-camera', 'Xem camera'),
    ('fa-building', 'Internet doanh nghiệp', 'Gói cho văn phòng, cửa hàng, quán, có IP tĩnh theo nhu cầu.', '/fpt-doanh-nghiep', 'Xem gói doanh nghiệp'),
]
CK = [
    ('fa-hand-holding-usd', 'Không đặt cọc', 'Cước trả sau theo tháng, công lắp %s.' % C['cong_lap']),
    ('fa-file-signature', 'Hợp đồng của FPT Telecom', 'Hợp đồng lập trên hệ thống FPT Telecom, ký biên bản điện tử khi kỹ thuật viên đến lắp.'),
    ('fa-id-card', 'Thủ tục gọn', 'Cá nhân, hộ gia đình chỉ cần CCCD, %s.' % C['cccd']),
    ('fa-tools', 'Modem cho mượn', 'Modem FPT được đổi trong suốt quá trình sử dụng, không phải mua thiết bị.'),
]
BUOC = [
    ('Để lại số hoặc gọi', 'Gọi, nhắn Zalo %s hoặc để lại số trên website.' % HL['so']),
    ('Tư vấn và xác nhận', 'Nhân viên kiểm tra hạ tầng tại địa chỉ, tư vấn gói phù hợp và lên hợp đồng.'),
    ('Lắp đặt tại nhà', 'Kỹ thuật viên FPT đến lắp, kiểm tra tốc độ và ký biên bản điện tử với bạn.'),
]

CSS = '''.w1-freecustom-copN .gth{width:100%;background:rgb(255,255,255);font-family:Poppins,Arial,sans-serif}
.w1-freecustom-copN .gth__container{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.w1-freecustom-copN .gth__hero{padding:4.8rem 0;background:rgb(243,245,251)}
.w1-freecustom-copN .gth__herorow{display:flex;align-items:center;margin:0 -1.6rem}
.w1-freecustom-copN .gth__herotext{width:55%;padding:0 1.6rem;box-sizing:border-box}
.w1-freecustom-copN .gth__heroimgbox{width:45%;padding:0 1.6rem;box-sizing:border-box}
.w1-freecustom-copN .gth__fig{margin:0;background-size:cover;background-position:center;border-radius:1.6rem;overflow:hidden;box-shadow:0 .8rem 2.4rem rgba(30,50,120,.12)}
.w1-freecustom-copN .gth__img{display:block;width:100%;height:auto}
.w1-freecustom-copN .gth__tag{display:inline-block;margin:0 0 1.2rem;padding:.4rem 1.2rem;border-radius:2rem;background:rgb(255,241,230);color:rgb(194,65,12);font-size:1.4rem;font-weight:700}
.w1-freecustom-copN .gth__title{margin:0 0 1.6rem;color:rgb(29,29,29);font-size:3.4rem;font-weight:700;line-height:1.3}
.w1-freecustom-copN .gth__lead{margin:0 0 2.4rem;color:rgb(31,42,68);font-size:1.7rem;line-height:1.7}
.w1-freecustom-copN .gth__btns{display:flex;flex-wrap:wrap;margin:0 -.6rem}
.w1-freecustom-copN .gth__btnbox{margin:0 .6rem 1.2rem}
.w1-freecustom-copN .gth__btn{display:flex;align-items:center;justify-content:center;min-height:4.8rem;padding:.8rem 2.4rem;border:.2rem solid rgb(194,65,12);border-radius:1rem;background:rgb(255,255,255);color:rgb(194,65,12);font-size:1.6rem;font-weight:700;line-height:1.3;text-decoration:none;box-sizing:border-box}
.w1-freecustom-copN .gth__btn--solid{background:rgb(194,65,12);color:rgb(255,255,255)}
.w1-freecustom-copN .gth__btn--zalo{border-color:rgb(42,82,201);color:rgb(42,82,201)}
.w1-freecustom-copN .gth__icon{margin-right:.8rem}
.w1-freecustom-copN .gth__sec{padding:4.8rem 0}
.w1-freecustom-copN .gth__sec--grey{background:rgb(243,245,251)}
.w1-freecustom-copN .gth__h2{margin:0 0 1.2rem;color:rgb(29,29,29);font-size:2.8rem;font-weight:700;line-height:1.35;text-align:center}
.w1-freecustom-copN .gth__sub{max-width:80rem;margin:0 auto 3.2rem;color:rgb(75,85,99);font-size:1.6rem;line-height:1.7;text-align:center}
.w1-freecustom-copN .gth__about{max-width:90rem;margin:0 auto;color:rgb(31,42,68);font-size:1.6rem;line-height:1.8}
.w1-freecustom-copN .gth__about p{margin:0 0 1.2rem}
.w1-freecustom-copN .gth__cards{display:flex;flex-wrap:wrap;margin:0 -1rem}
.w1-freecustom-copN .gth__card{display:flex;flex-direction:column;width:calc(25% - 2rem);margin:0 1rem 2rem;padding:2.4rem 2rem;border:.2rem solid rgb(227,230,238);border-radius:1.6rem;background:rgb(255,255,255);box-shadow:0 .6rem 1.8rem rgba(30,50,120,.06);box-sizing:border-box}
.w1-freecustom-copN .gth__badge{display:flex;align-items:center;justify-content:center;width:5rem;height:5rem;margin:0 0 1.4rem;border-radius:50%;background:rgb(255,241,230);color:rgb(194,65,12);font-size:2.2rem}
.w1-freecustom-copN .gth__badge--blue{background:rgb(232,240,255);color:rgb(42,82,201)}
.w1-freecustom-copN .gth__name{margin:0 0 .8rem;color:rgb(29,29,29);font-size:1.9rem;font-weight:700;line-height:1.4}
.w1-freecustom-copN .gth__text{margin:0 0 1.6rem;color:rgb(31,42,68);font-size:1.5rem;line-height:1.6}
.w1-freecustom-copN .gth__more{display:inline-flex;align-items:center;margin-top:auto;color:rgb(194,65,12);font-size:1.5rem;font-weight:700;text-decoration:none}
.w1-freecustom-copN .gth__more i{margin-left:.6rem;font-size:1.3rem}
.w1-freecustom-copN .gth__steps{display:flex;flex-wrap:wrap;margin:0 -1rem;padding:0;list-style:none}
.w1-freecustom-copN .gth__step{width:calc(33.333% - 2rem);margin:0 1rem 2rem;padding:2.4rem 2rem;border-radius:1.6rem;background:rgb(255,255,255);border:.2rem solid rgb(227,230,238);box-sizing:border-box}
.w1-freecustom-copN .gth__num{display:flex;align-items:center;justify-content:center;width:4.4rem;height:4.4rem;margin:0 0 1.2rem;border-radius:50%;background:rgb(194,65,12);color:rgb(255,255,255);font-size:1.9rem;font-weight:700}
.w1-freecustom-copN .gth__contact{display:flex;flex-wrap:wrap;margin:0 -1rem}
.w1-freecustom-copN .gth__cbox{width:calc(50% - 2rem);margin:0 1rem 2rem;padding:2.4rem;border:.2rem solid rgb(227,230,238);border-radius:1.6rem;background:rgb(255,255,255);box-sizing:border-box}
.w1-freecustom-copN .gth__cbox--new{border-color:rgb(194,65,12)}
.w1-freecustom-copN .gth__tel{display:inline-block;margin:.4rem 0;color:rgb(194,65,12);font-size:2.8rem;font-weight:700;line-height:1.3;text-decoration:none}
.w1-freecustom-copN .gth__tel--blue{color:rgb(42,82,201)}
.w1-freecustom-copN .gth__hour{margin:0;color:rgb(75,85,99);font-size:1.4rem;line-height:1.5}
@media only screen and (max-width:1023px){
.w1-freecustom-copN .gth__herorow{flex-direction:column}
.w1-freecustom-copN .gth__herotext,.w1-freecustom-copN .gth__heroimgbox{width:100%}
.w1-freecustom-copN .gth__heroimgbox{max-width:48rem;margin-top:2.4rem}
.w1-freecustom-copN .gth__card{width:calc(50% - 2rem)}
.w1-freecustom-copN .gth__step{width:calc(100% - 2rem)}
}
@media only screen and (max-width:767px){
.w1-freecustom-copN .gth__hero{padding:2.8rem 0}
.w1-freecustom-copN .gth__title{font-size:2.5rem}
.w1-freecustom-copN .gth__lead{font-size:1.55rem}
.w1-freecustom-copN .gth__btnbox{width:calc(100% - 1.2rem)}
.w1-freecustom-copN .gth__sec{padding:3.2rem 0}
.w1-freecustom-copN .gth__h2{font-size:2.2rem}
.w1-freecustom-copN .gth__card,.w1-freecustom-copN .gth__cbox{width:calc(100% - 2rem)}
}
''' + ','.join('section[data-id="%s"][data-id]' % i for i in OLD) + '{display:none}\n'


def nd(i):
    return ' ws1NoDelete' if i == 0 else ''


def btn(i, kind, ic, text, href):
    c = 'gth__btn' + ('' if kind == 'line' else ' gth__btn--' + kind)
    x = ' target="_blank" rel="noopener"' if href.startswith('https://zalo') else ''
    return ('<div class="gth__btnbox ws1adsitem%s"><a class="%s ws1Link" href="%s"%s><i class="gth__icon fas %s" aria-hidden="true"></i>'
            '<span class="allowedit">%s</span></a></div>' % (nd(i), c, href, x, ic, text))


def card(i, s):
    ic, name, text, href, more = s
    return ('<div class="gth__card ws1adsitem%s"><span class="gth__badge"><i class="fas %s" aria-hidden="true"></i></span>'
            '<h3 class="gth__name ws1Name">%s</h3><p class="gth__text ws1Des">%s</p>'
            '<a class="gth__more ws1Link" href="%s"><span class="allowedit">%s</span><i class="fas fa-arrow-right" aria-hidden="true"></i></a></div>\n') % (nd(i), ic, name, text, href, more)


def cam(i, s):
    ic, name, text = s
    return ('<div class="gth__card ws1adsitem%s"><span class="gth__badge gth__badge--blue"><i class="fas %s" aria-hidden="true"></i></span>'
            '<h3 class="gth__name ws1Name">%s</h3><p class="gth__text ws1Des">%s</p></div>\n') % (nd(i), ic, name, text)


def step(i, s):
    name, text = s
    return ('<li class="gth__step ws1adsitem%s"><span class="gth__num">%d</span><h3 class="gth__name ws1Name">%s</h3>'
            '<p class="gth__text ws1Des">%s</p></li>\n') % (nd(i), i + 1, name, text)


html = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<div class="gth">\n'
        '<div class="gth__hero"><div class="gth__container ws1DefaultWidth"><div class="gth__herorow">\n'
        '<div class="gth__herotext"><span class="gth__tag allowedit">Giới thiệu</span>\n'
        '<h1 class="gth__title ws1Name">Giới thiệu fptwifishop.vn – Kênh đăng ký dịch vụ FPT Telecom trực tuyến</h1>\n'
        '<p class="gth__lead ws1Des">fptwifishop.vn là kênh đăng ký trực tuyến dịch vụ FPT Telecom. Chúng tôi tư vấn gói cước và nhận đăng ký '
        'Internet, truyền hình FPT Play, camera và Internet doanh nghiệp trên toàn quốc, để bạn chọn đúng gói mà không phải ra quầy giao dịch.</p>\n'
        '<div class="gth__btns">' + btn(0, 'solid', 'fa-phone-alt', 'Gọi ' + HL['so'], 'tel:' + HL['tel']) +
        btn(1, 'zalo', 'fa-comment-dots', 'Nhắn Zalo', 'https://zalo.me/' + HL['tel']) +
        btn(2, 'line', 'fa-tags', 'Xem gói cước', '/lap-mang-fpt') + '</div></div>\n'
        '<div class="gth__heroimgbox"><figure class="gth__fig ws1Img" data-name="img" style="background-image: url(&quot;%s&quot;);">'
        '<img class="gth__img" src="%s" alt="Nhân viên FPT Telecom giới thiệu kênh đăng ký trực tuyến fptwifishop.vn" width="1024" height="1024" loading="eager"></figure></div>\n'
        '</div></div></div>\n' % (IMG, IMG) +
        '<div class="gth__sec"><div class="gth__container ws1DefaultWidth">\n'
        '<h2 class="gth__h2 ws1Name">Về FPT Telecom</h2>\n<div class="gth__about ws1Des">'
        '<p>FPT Telecom (Công ty Cổ phần Viễn thông FPT) thành lập năm 1997, là một trong những nhà cung cấp dịch vụ viễn thông và Internet hàng đầu Việt Nam. '
        'Hạ tầng cáp quang FPT phủ khắp các tỉnh thành, phục vụ hàng triệu hộ gia đình và doanh nghiệp.</p>'
        '<p>Bên cạnh Internet cáp quang, FPT Telecom cung cấp truyền hình FPT Play, camera FPT và các giải pháp Internet cho doanh nghiệp, '
        'cùng ứng dụng Hi FPT để khách hàng tự quản lý dịch vụ.</p></div>\n</div></div>\n'
        '<div class="gth__sec gth__sec--grey"><div class="gth__container ws1DefaultWidth">\n'
        '<h2 class="gth__h2 ws1Name">fptwifishop.vn hỗ trợ đăng ký dịch vụ nào?</h2>\n'
        '<p class="gth__sub ws1Des">Mỗi dịch vụ có trang riêng với bảng giá và ưu đãi đang áp dụng.</p>\n'
        '<div class="gth__cards">\n' + ''.join(card(i, s) for i, s in enumerate(SV)) + '</div>\n</div></div>\n'
        '<div class="gth__sec"><div class="gth__container ws1DefaultWidth">\n'
        '<h2 class="gth__h2 ws1Name">Đăng ký qua fptwifishop.vn có gì?</h2>\n'
        '<div class="gth__cards">\n' + ''.join(cam(i, s) for i, s in enumerate(CK)) + '</div>\n</div></div>\n'
        '<div class="gth__sec gth__sec--grey"><div class="gth__container ws1DefaultWidth">\n'
        '<h2 class="gth__h2 ws1Name">Đăng ký trong 3 bước</h2>\n'
        '<ol class="gth__steps">\n' + ''.join(step(i, s) for i, s in enumerate(BUOC)) + '</ol>\n</div></div>\n'
        '<div class="gth__sec"><div class="gth__container ws1DefaultWidth">\n'
        '<h2 class="gth__h2 ws1Name">Liên hệ</h2>\n<div class="gth__contact">\n'
        '<div class="gth__cbox gth__cbox--new ws1adsitem ws1NoDelete"><h3 class="gth__name ws1Name">Đăng ký mới, tư vấn gói cước</h3>'
        '<a class="gth__tel ws1Link" href="tel:%s"><span class="allowedit">%s</span></a><p class="gth__hour allowedit">%s, %s.</p></div>\n'
        '<div class="gth__cbox ws1adsitem"><h3 class="gth__name ws1Name">Đang dùng FPT: báo hỏng, hoá đơn</h3>'
        '<a class="gth__tel gth__tel--blue ws1Link" href="tel:%s"><span class="allowedit">%s</span></a>'
        '<p class="gth__hour allowedit">Tổng đài FPT Telecom hoặc ứng dụng <a class="ws1Link" href="%s">Hi FPT</a>. Xem thêm trang <a class="ws1Link" href="/lien-he">Liên hệ</a>.</p></div>\n'
        '</div>\n</div></div>\n</div>\n<style>\n' % (HL['tel'], HL['so'], 'Gọi hoặc nhắn Zalo', HL['gio'].split(' (')[0], KT['tong_dai'].replace(' ', ''), KT['tong_dai'], KT['url']) +
        CSS + '</style>\n')
os.makedirs(os.path.join(R, 'modules/gioi-thieu'), exist_ok=True)
open(os.path.join(R, 'modules/gioi-thieu/gioi-thieu_copN.html'), 'w', encoding='utf-8').write(html)

ld = {'@context': 'https://schema.org', '@type': 'AboutPage', '@id': URL + '#about', 'url': URL, 'name': TITLE, 'description': DESC,
      'inLanguage': 'vi', 'isPartOf': {'@id': 'https://fptwifishop.vn/#website'}, 'about': {'@id': 'https://fptwifishop.vn/#organization'},
      'primaryImageOfPage': {'@type': 'ImageObject', 'url': 'https://fptwifishop.vn' + IMG}}
open(os.path.join(R, 'head/gioi-thieu.html'), 'w', encoding='utf-8').write(
    '<script type="application/ld+json">%s</script>\n' % json.dumps(ld, ensure_ascii=False))
print(len(html), 'title', len(TITLE), 'desc', len(DESC))
