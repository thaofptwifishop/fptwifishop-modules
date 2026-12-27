#!/usr/bin/env python3
# Usage: python3 templates/khuyen-mai/build.py -> modules/khuyen-mai-lap-mang-fpt/*.html
# nguon/ = homepage modules cop284 / cop288 / cop289 (copied 15/12/2026); hero = templates/tinh/hero.html
import os, re, json, sys
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, os.path.join(R, 'tools'))
import km
OUT = os.path.join(R, 'modules', 'khuyen-mai-lap-mang-fpt')
rd = lambda *p: open(os.path.join(*p), encoding='utf-8').read()
def one(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
def wr(n, s):
    assert 'copN' in s and not re.search(r'w1-freecustom-cop\d', s)
    open(os.path.join(OUT, n), 'w', encoding='utf-8').write(s); print(n, len(s.encode()))
K = next(x for x in json.load(open(os.path.join(R, 'data', 'chung.json'), encoding='utf-8'))['dot_khuyen_mai'] if x['ma'] == 'FTEL30')
DEN = K['den']; DENVN = '/'.join(reversed(DEN.split('-')))

# 1. hero
h = rd(R, 'templates', 'tinh', 'hero.html')
li = lambda t, first: '<li class="cop41-hero__item ws1adsitem%s"><i class="cop41-hero__item-icon fas fa-check-circle"></i><span class="cop41-hero__item-text ws1Name">%s</span></li>' % (' ws1NoDelete' if first else '', t)
hl = lambda t: '<b class="cop41-hero__item-hl">%s</b>' % t
ul = lambda cls, L: '<ul class="cop41-hero__list %s">%s</ul>' % (cls, ''.join(li(t, i == 0) for i, t in enumerate(L)))
on = '<p class="cop41-hero__deal ws1Des">Giảm 30% cước đến hết ' + DENVN + '</p>' + ul('cop41-hero-on', [
    'Đăng ký mới ' + hl('Combo Internet + App xem truyền hình FPT Play gói V.VIP') + ': Giga, Sky, Sky F1, Meta',
    'Giảm cước ' + hl('tháng 12/2026 và tháng 1/2027') + ', đăng ký tháng 1 được giảm cước tháng 1',
    'Hoặc chọn ' + hl('tặng Camera AI + Cloud 12 tháng') + ' khi trả trước 12 tháng'])
off = ul('cop41-hero-off', [
    hl('Tặng Camera AI + Cloud 12 tháng') + ' khi trả trước 12 tháng',
    'Hoặc giảm ' + hl('50.000đ') + ' khi trả sau (trừ gói F1, F2, F3)',
    'Miễn phí modem WiFi&nbsp;6, không đặt cọc'])
h = re.sub(r'<ul class="cop41-hero__list">.*?</ul>', lambda m: on + off, h, flags=re.S)
h = one(h, '{{TAG}}', 'Ưu đãi đăng ký mới'); h = one(h, '{{H1}}', 'Khuyến Mãi Lắp Mạng FPT'); h = one(h, 'fas fa-wifi', 'fas fa-gift')
h = one(h, 'font-family:"Montserrat",sans-serif', 'font-family:-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif')
P = '.w1-freecustom-copN '
css = (P + '.cop41-hero__title{margin-bottom:.8rem} ' + P + '.cop41-hero__deal{display:block;margin:0 0 2rem;font-size:3rem;line-height:1.3;font-weight:800;color:#c2410c} '
       + P + '.cop41-hero-off{display:none} ' + P + '.cop41-hero--js-het .cop41-hero__deal{display:none} ' + P + '.cop41-hero--js-het .cop41-hero-on{display:none} '
       + P + '.cop41-hero--js-het .cop41-hero-off{display:flex} @media only screen and (max-width:600px){ ' + P + '.cop41-hero__deal{font-size:2.1rem;margin:0 0 1.4rem} } ')
h = one(h, '</style>', css + '</style>')
js = ("<script> (function () { var DEN = '%s'; function today() { return new Date(Date.now() + 7 * 3600000).toISOString().slice(0, 10); }"
      " function isEdit() { if (/EditViewLight/i.test(location.href)) { return true; } try { if (window.top && window.top !== window && /EditViewLight/i.test(window.top.location.href)) { return true; } } catch (e) { } return false; }"
      " function set(on) { var l = document.querySelectorAll('.cop41-hero'), i; for (i = 0; i < l.length; i++) { l[i].classList.toggle('cop41-hero--js-het', on); } }"
      " window.kmHero = { init: function () { set(!isEdit() && today() > DEN); }, destroy: function () { set(false); } }; window.kmHero.init(); })(); </script>") % DEN
h = re.sub(r'<script>.*</script>\s*$', lambda m: js, h, flags=re.S)
wr('m1-hero_copN.html', h)

# 2. combo cards
c = rd(D, 'nguon', 'cop284.html')
c = re.sub(r'<style>\s*\.fkm-tag.*$', '', c, flags=re.S)
items = re.findall(r'<li class="tch-combo__item .*?(?=<li class="tch-combo__item |</ul><div class="tch-combo__foot">)', c, flags=re.S)
assert len(items) == 4 and 'F-Game' in items[1]
c = one(c, items[1], '')
c = one(c, '.tch-combo__item{display:flex;width:25%;', '.tch-combo__item{display:flex;width:33.3333%;')
c = one(c, '<h2 class="tch-combo__title ws1Name">Combo Internet + Truyền Hình FPT Play</h2>', '<h2 class="tch-combo__title ws1Name">Bảng Giá Combo Khuyến Mãi Lắp Mạng FPT</h2>')
c = one(c, 'tặng Camera AI và Cloud 12 tháng, cùng gói F-Game dành cho game thủ.', 'tặng Camera AI và Cloud 12 tháng.')
c = one(c, 'Giá tham khảo, có thể thay đổi theo khu vực và thời điểm.', 'Giá áp dụng ở đa số tỉnh thành; nội thành Hà Nội và TP.HCM có giá riêng.')
c = one(c, 'Xem tất cả combo truyền hình', 'Xem chi tiết combo truyền hình')
wr('m2-combo_copN.html', c.rstrip() + km.khoi('N12'))

# 3. province picker
wr('m3-chon-tinh_copN.html', rd(R, 'modules', 'trang-chu', 'chon-tinh_copN.html'))

# 4. FAQ
Q = [
 ('Khuyến mãi lắp mạng FPT giảm 30% áp dụng trong bao lâu?', 'Giảm 30%% cước tháng 12/2026 và tháng 1/2027 cho khách đăng ký mới gói Combo từ 01/12/2026 đến %s. Đăng ký tháng 1 được giảm cước tháng 1. Sau đó cước trở về giá gốc của gói.' % DENVN),
 ('Gói nào được giảm 30% cước?', 'Các gói Combo Giga V.VIP, Combo Sky V.VIP, Combo Sky F1 V.VIP và Combo Meta V.VIP. Nội thành Hà Nội và TP.HCM có giá và gói áp dụng riêng, quý khách gọi 0933 000 870 để kiểm tra theo địa chỉ.'),
 ('Có được vừa giảm 30% vừa tặng camera không?', 'Không. Quý khách chọn một trong hai: giảm 30% cước đến hết ' + DENVN + ', hoặc nhận Camera AI và Cloud 12 tháng khi trả trước 12 tháng.'),
 ('Chỉ lắp Internet, không lấy truyền hình thì có ưu đãi gì?', 'Trả trước 12 tháng được tặng 1 tháng cước và 01 Camera AI kèm Cloud 12 tháng. Nếu trả sau hằng tháng, quý khách được giảm 50.000đ (gói F1, F2, F3 không có trả sau).'),
 ('Đăng ký mới cần đóng những khoản nào?', 'Phí hoà mạng 300.000đ. Miễn phí công lắp, modem WiFi 6 đi kèm gói, không đặt cọc.'),
 ('Tôi đang dùng mạng FPT thì có được ưu đãi không?', 'Khách đang dùng dịch vụ FPT vui lòng gọi tổng đài FPT 1900 6600 hoặc xem trên ứng dụng Hi FPT để biết ưu đãi dành cho thuê bao hiện tại.'),
]
f = rd(D, 'nguon', 'cop288.html')
it = ''.join('<li class="tch-faq__item ws1adsitem%s"><details class="tch-faq__details"%s><summary class="tch-faq__q"><h3 class="tch-faq__qtext ws1Name">%s</h3><i class="tch-faq__qicon fas fa-chevron-down"></i></summary><p class="tch-faq__a ws1Des">%s</p></details></li>'
             % (' ws1NoDelete' if i == 0 else '', ' open=""' if i == 0 else '', q, a) for i, (q, a) in enumerate(Q))
f = re.sub(r'(<ul class="tch-faq__list">).*?(</ul>)', lambda m: m.group(1) + it + m.group(2), f, flags=re.S)
f = one(f, 'Hỏi Đáp Khi Đăng Ký Internet FPT</h2>', 'Điều Kiện Và Câu Hỏi Về Khuyến Mãi FPT</h2>')
f = one(f, 'Những thắc mắc khách hàng hay hỏi trước khi đăng ký', 'Thông tin cần biết trước khi chọn ưu đãi')
ld = {'@context': 'https://schema.org', '@type': 'FAQPage', '@id': 'https://fptwifishop.vn/khuyen-mai-lap-mang-fpt#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in Q]}
f = re.sub(r'(<script type="application/ld\+json">).*?(</script>)', lambda m: m.group(1) + json.dumps(ld, ensure_ascii=False) + m.group(2), f, flags=re.S)
wr('m4-faq_copN.html', f)

# 5. form
g = rd(D, 'nguon', 'cop289.html')
g = one(g, 'Đăng Ký Tư Vấn Dịch Vụ FPT Telecom</h2>', 'Để Lại Số Nhận Ưu Đãi Lắp Mạng FPT</h2>')
g = one(g, 'tư vấn gói Internet, truyền hình, camera phù hợp và báo giá cho nhà bạn.', 'tư vấn ưu đãi đang áp dụng tại địa chỉ của bạn.')
g = g.replace('Chưa chọn - form cuối trang', 'Chưa chọn - trang khuyến mãi').replace('Chưa chọn - popup', 'Chưa chọn - popup trang khuyến mãi')
wr('m5-form_copN.html', g)
