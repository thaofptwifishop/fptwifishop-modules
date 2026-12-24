#!/usr/bin/env python3
# FAQ + head schema of a package landing page: python3 tools/build-goi-hoi-dap.py -> modules/goi-sky-fpt/hoi-dap_copN.html + head/goi-sky-fpt.html
import datetime, glob, json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
C = json.load(open('data/chung.json')); S = 'https://fptwifishop.vn'; U = S + '/goi-sky-fpt'
ANH = '/Files/224/hai-modem-wifi-fpt-tren-ke-go.jpg'
TIT = 'Gói Sky FPT 1 Gbps: giá Sky, F1, F2, F3 và Combo'
DES = 'Gói Sky FPT từ 195.000đ/tháng, tải xuống tới 1 Gbps, kèm modem WiFi 6. Tính giá theo phường, so sánh Sky, F1, F2, F3 và Combo Sky có FPT Play.'
d = lambda v: format(v, ',').replace(',', '.') + 'đ'
G = [n['gia'] for f in sorted(glob.glob('data/tinh-*.json')) for n in json.load(open(f))['nhom'].values()]
P = {}
for ma in ('SKY', 'SKY F1', 'SKY F2', 'SKY F3', 'COMBO SKY V.VIP', 'COMBO SKY F1 V.VIP'):
    v = [g[ma] for g in G if g.get(ma)]; P[ma] = (max(min(v), 195000 if ma == 'SKY' else 0), max(v))
TEN = {'SKY': 'Sky', 'SKY F1': 'Sky F1', 'SKY F2': 'Sky F2', 'SKY F3': 'Sky F3', 'COMBO SKY V.VIP': 'Combo Sky - V.VIP', 'COMBO SKY F1 V.VIP': 'Combo Sky F1 - V.VIP'}
FAQ = [
 ('Gói Sky FPT giá bao nhiêu một tháng?', f"Gói Sky từ {d(P['SKY'][0])} đến {d(P['SKY'][1])}/tháng tuỳ khu vực. Combo Sky có truyền hình từ {d(P['COMBO SKY V.VIP'][0])}/tháng. Bạn chọn phường, xã ở bảng tính giá để xem đúng giá nhà mình."),
 ('Vì sao giá gói Sky mỗi nơi một khác?', 'FPT tính giá theo khu vực, theo tỉnh cũ trước sáp nhập. Nội thành TP.HCM và Hà Nội có giá cao hơn các nơi khác.'),
 ('Sky F1 có nhanh hơn Sky không?', 'Không. Cả hai cùng tải xuống tới 1 Gbps, tải lên 300 Mbps. Sky F1 có thêm 1 thiết bị Mesh nên WiFi phủ thêm được một tầng.'),
 ('Thiết bị Mesh trong gói Sky F1, F2, F3 là loại nào?', 'Là modem WiFi 6 AX3000CV2 giống modem chính, hoặc dòng có 2 ăng-ten. Mỗi tầng 1 thiết bị. Nhà dài, tường dày hoặc biệt thự nên thêm 1 thiết bị.'),
 ('Sky F1, F2, F3 có trả từng tháng được không?', 'Không. Các bản này trả trước 3, 6 hoặc 12 tháng. Muốn trả từng tháng, bạn chọn gói Sky hoặc Combo Sky.'),
 ('Lắp gói Sky ở chung cư thì trả thế nào?', 'Đa số chung cư trả trước 6 tháng, một vài toà nhận trả từng tháng. Giá gói bằng nhà ngoài cùng khu vực. Vài toà có phụ thu riêng của ban quản lý.'),
 ('Vì sao đo tốc độ không đủ 1 Gbps?', 'Thường do điện thoại đời cũ, bắt nhầm sóng 2.4GHz hoặc đứng xa modem. Bạn đứng gần modem, bắt sóng 5GHz rồi đo lại. Vẫn chậm thì gọi 1900 6600 để kỹ thuật viên kiểm tra đường truyền.'),
 ('Đăng ký Combo Sky có được tặng FPT Play Box không?', f"Hiện không còn tặng. Smart TV từ năm 2018 cài ứng dụng FPT Play là xem được. Tivi đời cũ gắn thêm box {d(C['gia_chung']['FPT Play Box'])}."),
]
assert len({q for q, _ in FAQ}) == len(FAQ)
css = '''
.gskh{width:100%;box-sizing:border-box;padding:4.4rem 0;background:#fff;color:#1f2a44}
.gskh__container{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.gskh__inner{max-width:84rem;margin:0 auto}
.gskh__title{margin:0 0 1.6rem;color:#1d1d1d;font-size:2.8rem;font-weight:700;line-height:1.3}
.gskh__item{border-bottom:.1rem solid #e5e7eb}
.gskh__q{display:flex;align-items:center;justify-content:space-between;padding:1.6rem 0;cursor:pointer;list-style:none}
.gskh__q::-webkit-details-marker{display:none}
.gskh__h{margin:0;padding-right:1.6rem;color:#1d1d1d;font-size:1.7rem;font-weight:700;line-height:1.45}
.gskh__mark{min-width:1rem;width:1rem;height:1rem;margin:0 .6rem .4rem 0;border-right:.2rem solid #c2410c;border-bottom:.2rem solid #c2410c;transform:rotate(45deg);box-sizing:border-box}
.gskh__a{margin:0;padding:0 3rem 1.8rem 0;color:#374151;font-size:1.6rem;line-height:1.6}
.gskh__cta{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;margin-top:2.8rem;padding:2rem 2.4rem;border-radius:1.4rem;background:#fff1e6}
.gskh__ask{margin:0;color:#1d1d1d;font-size:1.7rem;font-weight:700;line-height:1.5}
.gskh__btns{display:flex;flex-wrap:wrap}
.gskh__btn{display:flex;align-items:center;justify-content:center;min-height:4.8rem;margin-left:1rem;padding:.6rem 2rem;border:.15rem solid #c2410c;border-radius:1rem;background:#c2410c;color:#fff;font-size:1.6rem;font-weight:700;text-align:center;text-decoration:none;box-sizing:border-box}
.gskh__btn--line{background:#fff;color:#c2410c}
@media only screen and (max-width:767px){
.gskh{padding:2.8rem 0}
.gskh__title{font-size:2.2rem;margin-bottom:.8rem}
.gskh__q{padding:1.4rem 0}
.gskh__h{font-size:1.6rem}
.gskh__a{padding:0 0 1.6rem;font-size:1.5rem}
.gskh__cta{padding:1.6rem}
.gskh__ask{width:100%;margin-bottom:1.2rem;font-size:1.6rem}
.gskh__btns{width:100%;justify-content:space-between}
.gskh__btn{width:calc(50% - .5rem);margin:0;padding:.6rem;font-size:1.5rem}
}'''.strip()
css = re.sub(r'^\.gskh', '.w1-freecustom-copN .gskh', css, flags=re.M)
items = '\n'.join(f'<details class="gskh__item ws1adsitem{"" if i else " ws1NoDelete"}"{"" if i else " open"}><summary class="gskh__q"><h3 class="gskh__h ws1Name">{q}</h3><span class="gskh__mark"></span></summary><p class="gskh__a ws1Des">{a}</p></details>' for i, (q, a) in enumerate(FAQ))
html = f'''<div class="gskh"><div class="gskh__container ws1DefaultWidth"><div class="gskh__inner">
<h2 class="gskh__title ws1Name">Hỏi đáp về gói Sky FPT</h2>
<div class="gskh__list">
{items}
</div>
<div class="gskh__cta"><p class="gskh__ask allowedit">Chưa biết nhà mình hợp gói nào?</p><div class="gskh__btns"><a class="gskh__btn ws1Link" href="tel:{C['hotline']['tel']}">Gọi {C['hotline']['so']}</a><a class="gskh__btn gskh__btn--line ws1Link" href="https://zalo.me/{C['hotline']['tel']}" target="_blank" rel="nofollow noopener">Nhắn Zalo</a></div></div>
</div></div></div>'''
out = f'<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n{css}\n</style>\n{html}\n'
f = 'modules/goi-sky-fpt/hoi-dap_copN.html'; open(f, 'w', encoding='utf-8').write(out); print(f, len(out.encode()))
# BreadcrumbList is left out: Light prints its own on every page.
ORG = {'@type': 'Organization', 'name': 'FPT WiFi Shop', 'url': S}
ld = {'@context': 'https://schema.org', '@graph': [
 {'@type': 'WebPage', '@id': U + '#webpage', 'url': U, 'name': TIT, 'description': DES, 'inLanguage': 'vi-VN', 'primaryImageOfPage': S + ANH, 'dateModified': datetime.date.today().isoformat(), 'publisher': ORG},
 {'@type': 'Service', '@id': U + '#service', 'name': 'Gói Sky FPT', 'serviceType': 'Internet cáp quang', 'areaServed': {'@type': 'Country', 'name': 'Việt Nam'}, 'provider': dict(ORG, telephone='+84933000870'),
  'offers': [{'@type': 'AggregateOffer', 'name': 'Gói ' + TEN[k], 'lowPrice': str(a), 'highPrice': str(b), 'priceCurrency': 'VND', 'url': U} for k, (a, b) in P.items()]},
 {'@type': 'FAQPage', '@id': U + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}
open('head/goi-sky-fpt.html', 'w', encoding='utf-8').write('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n')
print(len(TIT), TIT); print(len(DES), DES)
