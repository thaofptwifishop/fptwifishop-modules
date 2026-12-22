#!/usr/bin/env python3
# Build /lien-he: python3 tools/build-lien-he.py -> modules/lien-he/lien-he_copN.html + head/lien-he.html
import json
import os
import re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://fptwifishop.vn/lien-he'
OLD = ['380585', '380591', '380906', '380887', '380896']
FAQ = [
    ('Phí hoà mạng FPT là bao nhiêu?', 'Phí hoà mạng là 300.000đ, gói doanh nghiệp 400.000đ, gói Wi-Fi 7 là 750.000đ. Công lắp miễn phí, không cần đặt cọc.'),
    ('Đăng ký lắp mạng cần giấy tờ gì?', 'Cá nhân, hộ gia đình chỉ cần CCCD, địa chỉ cũ hay mới đều được. Doanh nghiệp cần giấy phép kinh doanh và CCCD của người đại diện.'),
    ('Đăng ký xong bao lâu thì lắp?', 'Một số khu vực lắp được trong ngày. Nơi khác nhân viên sẽ báo thời gian cụ thể khi gọi xác nhận địa chỉ.'),
    ('Mạng FPT bị hỏng thì gọi số nào?', 'Bạn gọi 1900 6600 hoặc báo hỏng trên ứng dụng Hi FPT. Số 0933 000 870 chỉ tư vấn và nhận đăng ký mới.'),
]
BOX = [
    ('new', 'fa-wifi', 'Lắp mạng mới', 'Tư vấn gói cước và đăng ký Internet, truyền hình, camera FPT.', '0933 000 870', 'tel:0933000870',
     '7h – 23h tất cả các ngày. Ngoài giờ bạn nhắn Zalo.',
     [('solid', 'fa-phone-alt', 'Gọi ngay', 'tel:0933000870'), ('zalo', 'fa-comment-dots', 'Nhắn Zalo', 'https://zalo.me/0933000870'), ('line', 'fa-tags', 'Xem bảng giá', '/lap-mang-fpt')]),
    ('old', 'fa-headset', 'Đang dùng mạng FPT', 'Báo hỏng, chuyển địa điểm, đổi gói cước, hoá đơn và thanh toán.', '1900 6600', 'tel:19006600',
     'Tổng đài chăm sóc khách hàng FPT Telecom.',
     [('blue', 'fa-phone-alt', 'Gọi 1900 6600', 'tel:19006600'), ('zalo', 'fa-mobile-alt', 'Hướng dẫn Hi FPT', '/hi-fpt')]),
    ('ctv', 'fa-users', 'Làm cộng tác viên', 'Giới thiệu khách lắp mạng FPT, được hỗ trợ tư vấn và theo dõi đơn.', '', '', '',
     [('line', 'fa-arrow-right', 'Xem chương trình', '/cong-tac-vien')]),
]
CSS = '''.w1-freecustom-copN .lhe{width:100%;padding:4rem 0 4.8rem;background:rgb(243,245,251)}
.w1-freecustom-copN .lhe__container{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.w1-freecustom-copN .lhe__title{margin:0 0 .8rem;color:rgb(29,29,29);font-size:3.2rem;font-weight:700;line-height:1.3;text-align:center}
.w1-freecustom-copN .lhe__desc{max-width:72rem;margin:0 auto 2.8rem;color:rgb(75,85,99);font-size:1.6rem;line-height:1.6;text-align:center}
.w1-freecustom-copN .lhe__boxes{display:flex;flex-wrap:wrap;margin:0 -1rem}
.w1-freecustom-copN .lhe__box{display:flex;flex-direction:column;width:calc(33.333% - 2rem);margin:0 1rem 2rem;padding:2.4rem;border:.2rem solid rgb(227,230,238);border-radius:1.6rem;background:rgb(255,255,255);box-shadow:0 .6rem 1.8rem rgba(30,50,120,.08);box-sizing:border-box}
.w1-freecustom-copN .lhe__box--new{border-color:rgb(194,65,12)}
.w1-freecustom-copN .lhe__top{display:flex;align-items:center;margin:0 0 1rem}
.w1-freecustom-copN .lhe__badge{display:flex;align-items:center;justify-content:center;width:4.4rem;min-width:4.4rem;height:4.4rem;margin-right:1.2rem;border-radius:50%;background:rgb(255,241,230);color:rgb(194,65,12);font-size:2rem}
.w1-freecustom-copN .lhe__badge--old{background:rgb(232,240,255);color:rgb(42,82,201)}
.w1-freecustom-copN .lhe__name{min-width:0;margin:0;color:rgb(29,29,29);font-size:2rem;font-weight:700;line-height:1.35}
.w1-freecustom-copN .lhe__text{margin:0 0 1.2rem;color:rgb(31,42,68);font-size:1.5rem;line-height:1.6}
.w1-freecustom-copN .lhe__num{margin:0;color:rgb(194,65,12);font-size:2.8rem;font-weight:700;line-height:1.3;text-decoration:none}
.w1-freecustom-copN .lhe__num--old{color:rgb(42,82,201)}
.w1-freecustom-copN .lhe__hour{margin:.4rem 0 0;color:rgb(75,85,99);font-size:1.4rem;line-height:1.5}
.w1-freecustom-copN .lhe__btns{display:flex;flex-wrap:wrap;margin:auto -.4rem 0;padding-top:1.6rem}
.w1-freecustom-copN .lhe__btnbox{width:calc(50% - .8rem);margin:0 .4rem .8rem}
.w1-freecustom-copN .lhe__btnbox--full{width:calc(100% - .8rem)}
.w1-freecustom-copN .lhe__btn{display:flex;align-items:center;justify-content:center;width:100%;min-height:4.8rem;padding:.8rem;border:.2rem solid rgb(194,65,12);border-radius:1rem;background:rgb(255,255,255);color:rgb(194,65,12);font-size:1.5rem;font-weight:700;line-height:1.3;text-align:center;text-decoration:none;box-sizing:border-box}
.w1-freecustom-copN .lhe__btn--solid{background:rgb(194,65,12);color:rgb(255,255,255)}
.w1-freecustom-copN .lhe__btn--blue{border-color:rgb(42,82,201);background:rgb(42,82,201);color:rgb(255,255,255)}
.w1-freecustom-copN .lhe__btn--zalo{border-color:rgb(42,82,201);color:rgb(42,82,201)}
.w1-freecustom-copN .lhe__icon{margin-right:.8rem;font-size:1.5rem}
.w1-freecustom-copN .lhe__faq{max-width:80rem;margin:2rem auto 0}
.w1-freecustom-copN .lhe__sub{margin:0 0 1.6rem;color:rgb(29,29,29);font-size:2.4rem;font-weight:700;line-height:1.35;text-align:center}
.w1-freecustom-copN .lhe__item{margin:0 0 1rem;border:.1rem solid rgb(227,230,238);border-radius:1rem;background:rgb(255,255,255)}
.w1-freecustom-copN .lhe__q{display:flex;align-items:center;justify-content:space-between;padding:1.4rem 1.6rem;color:rgb(29,29,29);font-size:1.6rem;font-weight:700;line-height:1.5;cursor:pointer;list-style:none}
.w1-freecustom-copN .lhe__arrow{margin-left:1.2rem;color:rgb(194,65,12);font-size:1.4rem}
.w1-freecustom-copN .lhe__a{margin:0;padding:0 1.6rem 1.6rem;color:rgb(31,42,68);font-size:1.5rem;line-height:1.6}
@media only screen and (max-width:1023px){
.w1-freecustom-copN .lhe__box{width:calc(100% - 2rem)}
}
@media only screen and (max-width:767px){
.w1-freecustom-copN .lhe{padding:2.4rem 0 3.2rem}
.w1-freecustom-copN .lhe__title{font-size:2.4rem}
.w1-freecustom-copN .lhe__desc{margin-bottom:2rem;font-size:1.5rem}
.w1-freecustom-copN .lhe__box{margin-bottom:1.6rem;padding:2rem 1.6rem}
.w1-freecustom-copN .lhe__sub{font-size:2.1rem}
}
@media only screen and (max-width:374px){
.w1-freecustom-copN .lhe__btn{font-size:1.35rem}
}
''' + ','.join('section[data-id="%s"][data-id]' % i for i in OLD) + '{display:none}\n'


def nd(i):
    return ' ws1NoDelete' if i == 0 else ''


def btn(i, b, full):
    k, ic, t, h = b
    c = 'lhe__btn' + ('' if k == 'line' else ' lhe__btn--' + k)
    x = ' target="_blank" rel="noopener"' if h.startswith('https://zalo') else ''
    return ('<div class="lhe__btnbox%s ws1adsitem%s"><a class="%s ws1Link" href="%s"%s><i class="lhe__icon fas %s" aria-hidden="true"></i>'
            '<span class="lhe__btntext allowedit">%s</span></a></div>' % (' lhe__btnbox--full' if full else '', nd(i), c, h, x, ic, t))


def box(i, b):
    key, ic, name, text, num, href, hour, btns = b
    h = '<div class="lhe__box%s ws1adsitem%s"><div class="lhe__top"><span class="lhe__badge%s"><i class="lhe__badgeicon fas %s" aria-hidden="true"></i></span><h2 class="lhe__name ws1Name">%s</h2></div>' % (
        ' lhe__box--new' if key == 'new' else '', nd(i), ' lhe__badge--old' if key == 'old' else '', ic, name)
    h += '<p class="lhe__text ws1Des">%s</p>' % text
    if num:
        h += '<a class="lhe__num%s ws1Link" href="%s"><span class="lhe__numtext allowedit">%s</span></a><p class="lhe__hour allowedit">%s</p>' % (' lhe__num--old' if key == 'old' else '', href, num, hour)
    odd = len(btns) % 2
    return h + '<div class="lhe__btns">' + ''.join(btn(k, x, odd and k == len(btns) - 1) for k, x in enumerate(btns)) + '</div></div>\n'


html = ('<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n'
        '<div class="lhe"><div class="lhe__container ws1DefaultWidth">\n'
        '<h1 class="lhe__title ws1Name">Liên hệ FPT Telecom</h1>\n'
        '<p class="lhe__desc ws1Des">Chọn đúng nhu cầu để được hỗ trợ nhanh nhất.</p>\n'
        '<div class="lhe__boxes">\n' + ''.join(box(i, b) for i, b in enumerate(BOX)) + '</div>\n'
        '<div class="lhe__faq"><h2 class="lhe__sub ws1Name">Câu hỏi thường gặp</h2>\n' +
        ''.join('<details class="lhe__item ws1adsitem%s"><summary class="lhe__q"><span class="lhe__qtext allowedit">%s</span><i class="lhe__arrow fas fa-chevron-down" aria-hidden="true"></i></summary><p class="lhe__a allowedit">%s</p></details>\n' % (nd(i), q, a) for i, (q, a) in enumerate(FAQ)) +
        '</div>\n</div></div>\n<style>\n' + CSS + '</style>\n')
open(os.path.join(R, 'modules/lien-he/lien-he_copN.html'), 'w', encoding='utf-8').write(html)

ld = [{'@context': 'https://schema.org', '@type': 'ContactPage', '@id': URL + '#contact', 'url': URL, 'name': 'Liên hệ FPT Telecom', 'inLanguage': 'vi',
       'isPartOf': {'@id': 'https://fptwifishop.vn/#website'}, 'about': {'@id': 'https://fptwifishop.vn/#organization'}},
      {'@context': 'https://schema.org', '@type': 'FAQPage', '@id': URL + '#faq',
       'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]
open(os.path.join(R, 'head/lien-he.html'), 'w', encoding='utf-8').write('\n'.join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld) + '\n')
