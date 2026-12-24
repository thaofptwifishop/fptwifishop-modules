#!/usr/bin/env python3
# "Who should pick it" + first payment of a package landing page: python3 tools/build-goi-ai-chon.py -> modules/goi-sky-fpt/ai-chon_copN.html
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
C = json.load(open('data/chung.json')); PHI = C['phi_hoa_mang']; ON = C['gia_chung']['Giảm thanh toán online']; SKY = 195000
d = lambda v: format(v, ',').replace(',', '.') + 'đ'
HOP = ['Gia đình có nhiều điện thoại, tivi, máy tính dùng cùng lúc.', 'Xem phim, học online, họp video hằng ngày.',
       'Nhà có lầu: lấy bản F1, F2, F3 để mỗi tầng có 1 thiết bị.', 'Nhà dài, tường dày, biệt thự: nên lấy dư 1 thiết bị so với số tầng.']
KHAC = [('Hay livestream, gửi file nặng:', '/meta-fpt', 'gói Meta', 'tải lên 1 Gbps.'), ('Chơi game nhiều:', '/f-game-fpt', 'gói F-Game', 'tối ưu đường truyền cho game.'),
        ('Muốn dùng WiFi 7:', '/wifi-7-fpt-speedx', 'gói SpeedX', 'kèm modem WiFi 7.')]
TRA = [('Trả sau', d(PHI), f'Chỉ đóng phí hoà mạng. Trả online giảm {d(ON)}. Cước tháng đầu đóng trước ngày 12 của tháng sau.')]
TRA += [(f'Trả trước {m} tháng', d(PHI + SKY * m), f'{m} tháng cước {d(SKY * m)} + phí hoà mạng {d(PHI)}.' + (' Được dùng 13 tháng, chọn nhận thêm 1 camera nếu cần.' if m == 12 else '')) for m in (3, 6, 12)]
HEAD = ['Cách trả cước', 'Đóng khi lắp xong', 'Gồm']
na = lambda i: ' ws1adsitem' + ('' if i else ' ws1NoDelete')
hop = ''.join(f'<li class="gskn__item{na(i)}"><span class="gskn__text allowedit">{t}</span></li>' for i, t in enumerate(HOP))
khac = ''.join(f'<li class="gskn__item{na(i)}"><span class="gskn__text allowedit">{a} </span><a class="gskn__link ws1Link" href="{u}">{t}</a><span class="gskn__text allowedit">, {b}</span></li>' for i, (a, u, t, b) in enumerate(KHAC))
rows = ''.join(f'<tr class="gskn__row{na(i)}"><th class="gskn__name" scope="row"><span class="gskn__ten allowedit">{a}</span></th><td class="gskn__td"><span class="gskn__label allowedit">{HEAD[1]}</span><span class="gskn__gia allowedit">{b}</span></td><td class="gskn__td"><span class="gskn__val allowedit">{c}</span></td></tr>\n' for i, (a, b, c) in enumerate(TRA))
css = '''
.gskn{width:100%;box-sizing:border-box;padding:4.4rem 0;background:#fff7f0;color:#1f2a44}
.gskn__container{max-width:120rem;margin:0 auto;padding-left:1.6rem;padding-right:1.6rem;box-sizing:border-box}
.gskn__title{margin:0 0 1.6rem;color:#1d1d1d;font-size:2.8rem;font-weight:700;line-height:1.3}
.gskn__title--two{margin:4rem 0 1rem}
.gskn__cols{display:flex;flex-wrap:wrap;justify-content:space-between}
.gskn__col{width:calc(50% - 1rem);padding:2.2rem 2.4rem;border-radius:1.4rem;background:#fff;box-sizing:border-box}
.gskn__sub{margin:0 0 1.2rem;color:#1d1d1d;font-size:1.9rem;font-weight:700;line-height:1.4}
.gskn__list{margin:0;padding:0;list-style:none}
.gskn__item{margin:0 0 1rem;padding-left:1.4rem;border-left:.3rem solid #fdba8c;font-size:1.6rem;line-height:1.5;list-style:none}
.gskn__link{color:#c2410c;font-weight:700;text-decoration:underline}
.gskn__desc{margin:0 0 1.8rem;max-width:84rem;color:#4b5563;font-size:1.6rem;line-height:1.6}
.gskn__table{width:100%;border-collapse:collapse;background:#fff}
.gskn__th{width:auto;height:auto;overflow:visible;border:0;border-bottom:.2rem solid #c2410c;padding:1.2rem 1.6rem;color:#1d1d1d;font-size:1.5rem;font-weight:700;line-height:1.4;text-align:left}
.gskn__row{border-bottom:.1rem solid #e5e7eb}
.gskn__name{width:22%;height:auto;overflow:visible;border:0;padding:1.5rem 1.6rem;text-align:left;vertical-align:middle}
.gskn__ten{color:#1d1d1d;font-size:1.7rem;font-weight:700;line-height:1.4}
.gskn__td{width:auto;height:auto;overflow:visible;border:0;padding:1.5rem 1.6rem;font-size:1.6rem;line-height:1.5;vertical-align:middle}
.gskn__label{display:none}
.gskn__gia{color:#c2410c;font-size:1.7rem;font-weight:700;white-space:nowrap}
.gskn__note{margin:1.4rem 0 0;color:#4b5563;font-size:1.5rem;line-height:1.6}
@media only screen and (max-width:767px){
.gskn{padding:2.8rem 0}
.gskn__title{font-size:2.2rem}
.gskn__title--two{margin-top:3.2rem}
.gskn__col{width:100%;margin-bottom:1.2rem;padding:1.6rem}
.gskn__item{font-size:1.5rem}
.gskn__desc{margin-bottom:1.4rem;font-size:1.5rem}
.gskn__table{display:block;background:none}
.gskn__thead{display:none}
.gskn__tbody{display:block}
.gskn__row{display:block;margin:0 0 1.2rem;padding:1.4rem;border:.1rem solid #e5e7eb;border-radius:1.2rem;background:#fff}
.gskn__name{display:block;width:100%;box-sizing:border-box;padding:0 0 .6rem}
.gskn__td{display:flex;flex-wrap:wrap;justify-content:space-between;width:100%;box-sizing:border-box;padding:.4rem 0;font-size:1.5rem}
.gskn__label{display:block;color:#5b6475}
}'''.strip()
css = re.sub(r'^\.gskn', '.w1-freecustom-copN .gskn', css, flags=re.M)
html = f'''<div class="gskn"><div class="gskn__container ws1DefaultWidth">
<h2 class="gskn__title ws1Name">Ai nên chọn gói Sky?</h2>
<div class="gskn__cols">
<div class="gskn__col"><h3 class="gskn__sub ws1Name">Gói Sky hợp với</h3><ul class="gskn__list">{hop}</ul></div>
<div class="gskn__col"><h3 class="gskn__sub ws1Name">Nên xem gói khác nếu</h3><ul class="gskn__list">{khac}</ul></div>
</div>
<h2 class="gskn__title gskn__title--two ws1Name">Lắp gói Sky đóng bao nhiêu tiền?</h2>
<p class="gskn__desc ws1Des">Ví dụ gói Sky {d(SKY)}/tháng. Phí hoà mạng {d(PHI)} đóng 1 lần, miễn phí công lắp, không đặt cọc.</p>
<table class="gskn__table"><thead class="gskn__thead"><tr class="gskn__hrow">{''.join(f'<th class="gskn__th allowedit" scope="col">{h}</th>' for h in HEAD)}</tr></thead>
<tbody class="gskn__tbody">
{rows}</tbody></table>
<p class="gskn__note allowedit">Bản F1, F2, F3 không có trả sau, trả trước từ 3 tháng. Modem và Mesh được FPT cho mượn trong thời gian dùng mạng. Giấy tờ chỉ cần CCCD của người đứng tên.</p>
</div></div>'''
out = f'<input type="hidden" class="display-none preventedit" data-ws1light1class="w1-freecustom-copN">\n<style>\n{css}\n</style>\n{html}\n'
f = 'modules/goi-sky-fpt/ai-chon_copN.html'
open(f, 'w', encoding='utf-8').write(out); print(f, len(out.encode()))
